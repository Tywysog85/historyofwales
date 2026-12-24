"""The fuller place pages, monuments of Wales, batch 31, part 66 (src/place_long.py explains the format; it takes every
file's LONG, whatever its era): ONE shared page for three scheduled monuments between the Dyfi and the Dysynni in the
old county of Merioneth: Eglwys Gwyddelod Stone Circle above the old road from Pennal to Llanegryn (ME229), Croes Faen
Standing Stone by the A493 near Tywyn (ME088) and Waen Fach Standing Stone in Llanegryn (ME223). Page id
"eglwys-gwyddelod-and-the-stones-of-tywyn", pinned at Eglwys Gwyddelod.
Written from Cadw's scheduled-monument records (Cadw's text as reproduced by AncientMonuments.uk under the Open
Government Licence; taken from /tmp/mon/research/night31.md because Cadw, Coflein and AncientMonuments.uk are blocked
from the cloud; no Coflein record numbers were gathered, so no Coflein cite is given) and printed accounts read on the
Internet Archive: the report of the Cambrian Archaeological Association's Machynlleth meeting, Archaeologia
Cambrensis, third series, vol. XII (1866), pp. 542-543 (the excursion of Friday 31 August 1866 from Pennal along the
old road to Aberdovey, and the circle "known by the natives as the Irishman's church (Eglwys Gwyddelod)"; the OCR
reads "Trishman's"), and Samuel Lewis, A Topographical Dictionary of Wales (London, 1834), vol. 2, 'Pennal',
'Towyn (Tywyn-Meirionydd)', 'Llanegrin (Llan-Egryn)' and 'Rhyderin (Rhyd-yr-hin)'. The RCAHMW Merioneth Inventory
(1921) was not found on the Internet Archive and was not used. New GPC entry: Gwyddel (read on geiriadur.ac.uk).
Reused keys: m40-gpc-eglwys, m40-gpc-croes, m16-gpc-maen, m09-gpc-gwaun, m62-gpc-bach; m14-cadw-cerrigarthur
(Cerrig Arthur, Barmouth) and m54-cadw-moelyllyn (Moel y Llyn, Ceredigion) for the family of circles.
Care taken: Cadw's "probably" and "may" stay for every date; Croes Faen is given both of Cadw's readings (Bronze Age
stone or early medieval or medieval cross-shaft), as Cadw gives them; no alignment or purpose is claimed beyond Cadw's
words; the 1866 report's reading of the circle as a grave circle is kept to the report. No dig, finder or find is
claimed at any of the three; none is recorded in the Cadw texts. Lewis's Talgarth battle and the 1866 report's Pennal
tumulus are each kept to their own writer.
Distances from lat/lon (Cadw: Eglwys Gwyddelod 52.58280,-3.97520; Croes Faen 52.59351,-4.07280; Waen Fach
52.62335,-4.07787; the site's own pins: Pennal 52.585,-3.931 (places3.py), Tywyn, St Cadfan's church 52.585,-4.088
(stones.py)): Eglwys Gwyddelod to Pennal 1.9 miles E; Eglwys Gwyddelod to Croes Faen 4.2 miles W; Croes Faen to Waen
Fach 2.1 miles N; Eglwys Gwyddelod to Waen Fach 5.1 miles WNW; Croes Faen to St Cadfan's church 0.9 mile SW; Waen
Fach to St Cadfan's church 2.7 miles S; Eglwys Gwyddelod to St Cadfan's church 4.7 miles W.
House rules (EDITORIAL.md): Britons and Cymry; Cymraeg and the Cymry on English pages; miles, metres only for sizes
and heights; the site speaks as "I" and never says how "I" feels; no opening times or prices. New sources have the
prefix m66-. No Wikipedia.
Each page is written as (English, Cymraeg) pairs, so the two languages always pair up line by line.
"""
from person_long_common import src

LONG, CITES = {}, {}

_CADW = ("Cadw’s scheduled-monument record (Open Government Licence), as reproduced by AncientMonuments.uk",
         "Cofnod heneb gofrestredig Cadw (Trwydded Llywodraeth Agored), fel y’i hatgynhyrchir gan AncientMonuments.uk")
_IA = "https://archive.org/details/"
_AM = "https://ancientmonuments.uk/"
_LEWBY = ("Samuel Lewis (scan on the Internet Archive)", "Samuel Lewis (sgan ar yr Internet Archive)")
_ACBY = ("Archaeologia Cambrensis (scan on the Internet Archive)", "Archaeologia Cambrensis (sgan ar yr Internet Archive)")
_GPCBY = ("Geiriadur Prifysgol Cymru, University of Wales", "Geiriadur Prifysgol Cymru, Prifysgol Cymru")
_GPCU = "https://geiriadur.ac.uk/gpc/servlet?func=entry&id="

_EG = "m66-cadw-eglwys"
_CF = "m66-cadw-croesfaen"
_WF = "m66-cadw-waenfach"
_AC = "m66-ac1866"
_LP = "m66-lewis-pennal"
_LT = "m66-lewis-towyn"
_LE = "m66-lewis-llanegrin"
_LR = "m66-lewis-rhyderin"
_GGW = "m66-gpc-gwyddel"
# the site's existing keys, used by name
_GEG = "m40-gpc-eglwys"
_GCR = "m40-gpc-croes"
_GMA = "m16-gpc-maen"
_GWA = "m09-gpc-gwaun"
_GBA = "m62-gpc-bach"
_CA = "m14-cadw-cerrigarthur"
_MY = "m54-cadw-moelyllyn"
_ALL = _EG + "," + _CF + "," + _WF
_STONES = _CF + "," + _WF


def _page(pairs):
    return dict(en=[a for a, b in pairs], cy=[b for a, b in pairs])


# ---------- the sources ----------
CITES[_EG] = src(
    "Cadw: ME229", "Cadw: ME229", "Eglwys Gwyddelod Stone Circle, Pennal, scheduled monument ME229", *_CADW,
    "Cadw’s description: the remains of a stone circle, probably dating to the Bronze Age (c. 2300–800 BC), situated on a small partially artificial terrace immediately above and to the north-west of the old road from Pennal to Llanegryn. The circle measures roughly 8.5 m in diameter overall and comprises eight stones: five earthfast and standing; two, on the north-west arc, loose and recumbent; and one, on the north-east, earthfast and fallen, either from its original position in the circle or from the rock outcrop above. It has an irregular interior with several loose and earthfast stones.",
    "Disgrifiad Cadw: gweddillion cylch cerrig, o’r Oes Efydd yn ôl pob tebyg (tua 2300–800 CC), ar deras bach rhannol artiffisial yn union uwchben yr hen ffordd o Bennal i Lanegryn ac i’r gogledd-orllewin ohoni. Mae’r cylch tua 8.5 m ar ei draws i gyd ac mae’n cynnwys wyth maen: pump yn sownd yn y ddaear ac yn sefyll; dau, ar yr arc gogledd-orllewinol, yn rhydd ac yn gorwedd; ac un, ar y gogledd-ddwyrain, yn sownd yn y ddaear ond wedi syrthio, naill ai o’i le gwreiddiol yn y cylch neu o’r brigiad craig uwchben. Mae’r tu mewn yn afreolaidd, â sawl maen rhydd a sownd ynddo.",
    url=_AM + "129484-eglwys-gwyddelod-stone-circle-pennal")
CITES[_CF] = src(
    "Cadw: ME088", "Cadw: ME088", "Croes Faen Standing Stone, Tywyn, scheduled monument ME088", *_CADW,
    "Cadw’s description: the remains of a standing stone, which may date to the Bronze Age (c. 2300–800 BC) or may be the remnants of an early medieval or medieval cross-shaft. It is a little over 2 m high with a diameter of approximately 0.75 m. Its surface comprises six facets of varying width, which could be either cut or natural. The top is flat and there is no trace of a socket. It occupies a low-lying position close to the main A493.",
    "Disgrifiad Cadw: gweddillion maen hir, a all fod o’r Oes Efydd (tua 2300–800 CC) neu a all fod yn weddillion coes croes o’r Oesoedd Canol cynnar neu’r Oesoedd Canol. Mae ychydig dros 2 m o uchder ac oddeutu 0.75 m ar ei draws. Mae chwe wyneb o led amrywiol i’w arwyneb, a allai fod wedi’u naddu neu’n naturiol. Mae’r brig yn wastad ac nid oes ôl soced. Saif mewn man isel yn agos at y briffordd A493.",
    url=_AM + "129152-croes-faen-standing-stone-tywyn")
CITES[_WF] = src(
    "Cadw: ME223", "Cadw: ME223", "Waen Fach Standing Stone, Llanegryn, scheduled monument ME223", *_CADW,
    "Cadw’s description: the remains of a large, impressive and well-preserved standing stone, which probably dates to the Early Bronze Age (c. 2000–1500 BC). It is some 1.9 m high, 1.3 m wide and 0.8 m thick, with the longer axis aligned east to west. It is situated in a valley-bottom position on a locally prominent knoll.",
    "Disgrifiad Cadw: gweddillion maen hir mawr, trawiadol ac mewn cyflwr da, o’r Oes Efydd Gynnar yn ôl pob tebyg (tua 2000–1500 CC). Mae tua 1.9 m o uchder, 1.3 m o led a 0.8 m o drwch, a’i echel hwyaf yn rhedeg o’r dwyrain i’r gorllewin. Saif ar waelod cwm ar fryncyn sy’n amlwg yn lleol.",
    url=_AM + "132026-waen-fach-standing-stone-llanegryn")
CITES[_AC] = src(
    "Arch. Camb., 1866, pp. 542–543", "Arch. Camb., 1866, tt. 542–543",
    "‘Machynlleth Meeting.—Report’, Cambrian Archaeological Association, Archaeologia Cambrensis, third series, vol. XII (1866), pp. 542–543 (Friday, 31 August)", *_ACBY,
    "The excursion began at the Roman station at Pennal: ‘The farm-house called Cefn Gaer is built almost on the most perfect portion that remains of the agger’; remains of a hypocaust exposed for the visit, its ‘rude pillars’ of bricks without mortar; ‘Numerous Roman coins have been found at different periods’. Near Pennal church ‘is a tumulus, under which is said to be buried the body of Thomas ap Griffiths’, with ‘also a tradition that it covers the bones of some Aberystwith men who had attacked their neighbours on the other side of the river’. ‘From this spot a picturesque drive along the old road to Aberdovey brought the excursionists to a circle of meinihirion, situated very picturesquely on a ledge of rock. The stones are of various sizes, none of them remarkable for their height, and resemble the usual circle surrounding a grave’; ‘instead of being called, as usual, a druidical temple, it is known by the natives as the Irishman’s church (Eglwys Gwyddelod). Although cyttiau are frequently ascribed to this people, this is apparently the only instance of a church being thus assigned.’ The drive to Cefn March Arthur, ‘with which and a small adjoining lake many curious traditions are connected’, was stopped by ‘a violent storm’; the party went on to Penmaen Dovey and back to Machynlleth.",
    "Dechreuodd y daith yn yr orsaf Rufeinig ym Mhennal: mae ffermdy Cefn Gaer wedi’i godi bron ar y rhan fwyaf cyflawn o’r clawdd sydd ar ôl; dadorchuddiwyd gweddillion hypocawst ar gyfer yr ymweliad, a’i bileri garw o frics heb forter; cafwyd llawer o ddarnau arian Rhufeinig ar wahanol adegau. Ger eglwys Pennal mae twmpath y dywedir bod corff Thomas ap Griffiths wedi’i gladdu dano, a thraddodiad hefyd ei fod yn cuddio esgyrn rhai o wŷr Aberystwyth a ymosododd ar eu cymdogion yr ochr arall i’r afon. O’r fan honno daeth taith hyfryd ar hyd yr hen ffordd i Aberdyfi â’r teithwyr at gylch o feini hirion, mewn lle hardd ar silff o graig. Mae’r meini o wahanol faint, a’r un ohonynt yn nodedig am ei uchder, ac maent yn debyg i’r cylch arferol o gwmpas bedd; yn lle cael ei alw, fel arfer, yn deml dderwyddol, fe’i gelwir gan y brodorion yn Eglwys Gwyddelod. Er bod cytiau’n aml yn cael eu priodoli i’r bobl hyn, dyma’r unig enghraifft, mae’n debyg, o briodoli eglwys iddynt. Rhwystrwyd y daith i Gefn March Arthur, y mae llawer o draddodiadau hynod ynghlwm wrtho ac wrth lyn bach gerllaw, gan storm ffyrnig; aeth y cwmni ymlaen i Benmaen Dyfi ac yn ôl i Fachynlleth.",
    url=_IA + "sim_archaeologia-cambrensis_1866-10_12_48")
CITES[_LP] = src(
    "Lewis, 1834, ‘Pennal’", "Lewis, 1834, ‘Pennal’",
    "Samuel Lewis, A Topographical Dictionary of Wales, vol. 2 (London, 1834), ‘Pennal’", *_LEWBY,
    "‘A parish, comprising the Upper and Lower divisions, in the hundred of Estimaner, county of Merioneth, North Wales, 4 miles (W.) from Machynlleth, containing 776 inhabitants’; situated on the river Dovey and intersected by the turnpike road from Machynlleth to Aberdovey and Towyn; ‘a tract of hilly and rocky ground but little adapted for purposes of agriculture’; the hills ‘afford only a scanty pasturage for sheep and young cattle’; peat ‘forms the principal fuel of the inhabitants’. The church of St Peter ‘was rebuilt about fifty years ago, with the materials of an ancient Roman fortress, called Cevn Caer’; of Cevn Caer ‘nothing but the site is remaining. Several coins of Domitian, Augustus, and Tiberius have been dug up in this spot; and in a turbary at no great distance from it was found a spear head’; from it ‘a fine view of the river Dovey to its mouth, and of Cardigan bay’.",
    "Yn ôl Lewis, plwyf o ddwy ran, Uchaf ac Isaf, yng nghantref Ystumanner, Sir Feirionnydd, bedair milltir i’r gorllewin o Fachynlleth, â 776 o drigolion; ar afon Dyfi, a’r ffordd dyrpeg o Fachynlleth i Aberdyfi a Thywyn yn ei groesi; tir bryniog a chreigiog nad yw’n addas iawn i amaethu; nid yw’r llethrau’n rhoi ond porfa brin i ddefaid a gwartheg ifanc; mawn yw prif danwydd y trigolion. Ailgodwyd eglwys Sant Pedr tua hanner can mlynedd ynghynt â deunydd hen gaer Rufeinig o’r enw Cefn Caer; o Gefn Caer nid oes dim ond y safle ar ôl; codwyd yno ddarnau arian Domitian, Awgwstws a Tiberius, a chafwyd pen gwaywffon mewn mawnog heb fod ymhell; oddi yno ceir golygfa wych o afon Dyfi hyd ei haber ac o Fae Ceredigion.",
    url=_IA + "topographicaldic12lewi")
CITES[_LT] = src(
    "Lewis, 1834, ‘Towyn’", "Lewis, 1834, ‘Towyn’",
    "Samuel Lewis, A Topographical Dictionary of Wales, vol. 2 (London, 1834), ‘Towyn (Tywyn-Meirionydd)’", *_LEWBY,
    "‘A market town and parish in the hundred of Estimaner, county of Merioneth’, 2,694 inhabitants; the parish ‘comprises a wide tract of about thirty thousand acres, is bounded on the north by the river Dysynni, on the south by the Dovey, on the west by Cardigan bay, and on the east by the parishes of Talyllyn and Pennal’; ‘the summits of Cader Idris appear with majestic grandeur’. In the churchyard: St Cadvan’s Stone, and ‘In the cemetery was also another upright stone rudely carved, which commemorated some warrior.’ ‘The Roman road from Cevn Caer, a Roman station in the parish of Pennal, to the village of Carreg, on the opposite bank of the river Dovey, passes through this parish, near Talgarth. Near this place a battle was fought’ between the Lancastrian Welsh under ‘Thomas ab Grufydd ab Nicholas, of Dynevor’ and the Yorkists under ‘Henry ab Gwilym, of Court Henry’, ‘in which the former gained a decisive victory’; ‘A tumulus in the grounds of Talgarth is said to have been raised over the body of Thomas ab Grufydd, and some of his followers’. Craig y Deryn, ‘the Rock of Birds’, about four miles up the vale of Dysynni: ‘Its summit was once occupied by an ancient fortress or strong hold, of which there are some vestiges’.",
    "Yn ôl Lewis, tref farchnad a phlwyf yng nghantref Ystumanner, Sir Feirionnydd, â 2,694 o drigolion; mae’r plwyf yn ymestyn dros tua deng mil ar hugain o erwau, a’i ffiniau yw afon Dysynni i’r gogledd, Dyfi i’r de, Bae Ceredigion i’r gorllewin a phlwyfi Tal-y-llyn a Phennal i’r dwyrain; mae copaon Cadair Idris yn codi’n fawreddog y tu ôl i’r dref. Yn y fynwent: Carreg Cadfan, ac yno hefyd faen unionsyth arall wedi’i gerfio’n arw, a goffâi ryw ryfelwr. Mae’r ffordd Rufeinig o Gefn Caer ym mhlwyf Pennal i bentref y Garreg yr ochr arall i afon Dyfi yn croesi’r plwyf ger Talgarth; gerllaw ymladdwyd brwydr rhwng Cymry plaid Lancaster dan Thomas ap Gruffudd ap Nicolas o Ddinefwr a phlaid Efrog dan Harri ap Gwilym o Gwrt Henri, a’r cyntaf a enillodd yn llwyr; dywedir i dwmpath yn nhiroedd Talgarth gael ei godi dros gorff Thomas ap Gruffudd a rhai o’i ddilynwyr. Craig yr Aderyn, tua phedair milltir i fyny Dyffryn Dysynni: bu hen gaer neu amddiffynfa ar ei chopa, y mae peth ôl ohoni.",
    url=_IA + "topographicaldic12lewi")
CITES[_LE] = src(
    "Lewis, 1834, ‘Llanegrin’", "Lewis, 1834, ‘Llanegrin’",
    "Samuel Lewis, A Topographical Dictionary of Wales, vol. 2 (London, 1834), ‘Llanegrin (Llan-Egryn)’", *_LEWBY,
    "‘A parish in the hundred of Talybont, county of Merioneth, North Wales, 5 miles (N.) from Towyn, containing 764 inhabitants’; about five miles long and two broad, about ten thousand acres, ‘part of which is mountainous land, while some is so low as to be subject to occasional inundation’; ‘The beautiful little river Dyssynny, which has its source at the foot of the lofty Cader Idris, meanders through it’; ‘About three-fifths of the land are unenclosed and uncultivated’; the church of St Egryn ‘about a mile from the village, on an eminence’, its screen and rood-loft ‘said to have been brought hither from Cymmer abbey’; ‘Talybont, in this parish, is supposed to have been anciently a mansion of the princes of North Wales, and the residence of Llewelyn, who dated one of his charters from this place’, with ‘a large artificial mound, on which a watch-tower is said to have formerly stood’.",
    "Yn ôl Lewis, plwyf yng nghantref Tal-y-bont, Sir Feirionnydd, bum milltir i’r gogledd o Dywyn, â 764 o drigolion; tua phum milltir o hyd a dwy o led, tua deng mil o erwau, rhan ohono’n fynydd-dir a rhan mor isel nes ei bod dan ddŵr ar adegau; mae afon fach hardd Dysynni, sy’n tarddu wrth droed Cadair Idris, yn ymdroelli trwyddo; mae tua thri phumed o’r tir heb ei gau na’i drin; eglwys Sant Egryn tua milltir o’r pentref ar godiad tir, a dywedir i’w sgrin a’i chroglofft ddod o Abaty Cymer; tybir bod Tal-y-bont yn y plwyf yn un o lysoedd tywysogion Gwynedd gynt, ac yn gartref i Lywelyn, a ddyddiodd un o’i siarteri yno, ac mae yno dwmpath mawr artiffisial y dywedir i dŵr gwylio sefyll arno.",
    url=_IA + "topographicaldic12lewi")
CITES[_LR] = src(
    "Lewis, 1834, ‘Rhyderin’", "Lewis, 1834, ‘Rhyderin’",
    "Samuel Lewis, A Topographical Dictionary of Wales, vol. 2 (London, 1834), ‘Rhyderin (Rhyd-yr-hin)’", *_LEWBY,
    "‘A township in the parish of Llanegrin’, 475 inhabitants; ‘The name is derived from a dangerous ford by which the Dysynni was crossed at this place’; the hamlet has ‘the sea on the west, and the river Dysynni on the east and south, so as to form a peninsula’; ‘It contains the church, which is seated on the declivity of a lofty mountain near the Dysynni’.",
    "Yn ôl Lewis, trefgordd ym mhlwyf Llanegryn, â 475 o drigolion; daw’r enw o ryd beryglus lle croesid Dysynni yno; mae’r môr i’r gorllewin ohoni ac afon Dysynni i’r dwyrain a’r de, nes ei bod yn benrhyn; mae’r eglwys ynddi, ar lethr mynydd uchel ger Dysynni.",
    url=_IA + "topographicaldic12lewi")
CITES[_GGW] = src(
    "Geiriadur Prifysgol Cymru: Gwyddel", "Geiriadur Prifysgol Cymru: Gwyddel",
    "Geiriadur Prifysgol Cymru (University of Wales Dictionary), ‘Gwyddel’ (1)", *_GPCBY,
    "Gwyddel, masculine noun, plural Gwyddelod, Gwyddeliaid, Gwyddyl: ‘Brodor o Iwerddon, un o’r genedl Wyddelig: Irishman’. Recorded from the twelfth century.",
    "Gwyddel, enw gwrywaidd, lluosog Gwyddelod, Gwyddeliaid, Gwyddyl: ‘Brodor o Iwerddon, un o’r genedl Wyddelig’. Wedi’i gofnodi o’r ddeuddegfed ganrif.",
    url=_GPCU + "57879", lang="cy")


# ---------- the page ----------
LONG["eglwys-gwyddelod-and-the-stones-of-tywyn"] = _page([
    ("Between the River Dyfi and the River Dysynni, in the south-west corner of the old county of Merioneth, three scheduled monuments of the Bronze Age stand in the country of Pennal, Tywyn and Llanegryn. On a small terrace above the old road from Pennal to Llanegryn is the stone circle called Eglwys Gwyddelod; beside the main road near Tywyn stands the six-sided stone of Croes Faen; and in a valley bottom in Llanegryn stands the great stone of Waen Fach.[[cite:" + _ALL + "]]",
     "Rhwng afon Dyfi ac afon Dysynni, yng nghornel de-orllewinol hen Sir Feirionnydd, saif tair heneb gofrestredig o’r Oes Efydd yng ngwlad Pennal, Tywyn a Llanegryn. Ar deras bach uwchben yr hen ffordd o Bennal i Lanegryn mae’r cylch cerrig a elwir Eglwys Gwyddelod; wrth y briffordd ger Tywyn saif maen chwe-wynebog Croes Faen; ac ar waelod cwm yn Llanegryn saif maen mawr Waen Fach.[[cite:" + _ALL + "]]"),
    ("This page tells the three together, from the Dyfi in the east to the Dysynni in the north-west. Their Cadw records are short, so their story is told here with the country round them: the circle as the Cambrian Archaeological Association found it on a summer excursion in 1866, when the report set down the name the people of the district gave it, and the parishes of Pennal, Tywyn and Llanegryn as Samuel Lewis described them in 1834.[[cite:" + _ALL + "," + _AC + "," + _LP + "," + _LT + "," + _LE + "]]",
     "Mae’r dudalen hon yn adrodd hanes y tair gyda’i gilydd, o Ddyfi yn y dwyrain i Ddysynni yn y gogledd-orllewin. Mae cofnodion Cadw amdanynt yn fyr, felly adroddir eu hanes yma gyda’r wlad o’u cwmpas: y cylch fel y’i cafodd Cymdeithas Hynafiaethau Cymru ar daith haf yn 1866, pan gofnododd yr adroddiad yr enw a roddai pobl yr ardal arno, a phlwyfi Pennal, Tywyn a Llanegryn fel y’u disgrifiwyd gan Samuel Lewis yn 1834.[[cite:" + _ALL + "," + _AC + "," + _LP + "," + _LT + "," + _LE + "]]"),
    ("|| Kind | A stone circle of eight stones and two single standing stones[[cite:" + _ALL + "]]",
     "|| Math | Cylch cerrig o wyth maen a dau faen hir unigol[[cite:" + _ALL + "]]"),
    ("|| Monuments | Eglwys Gwyddelod Stone Circle (ME229); Croes Faen Standing Stone (ME088); Waen Fach Standing Stone (ME223)[[cite:" + _ALL + "]]",
     "|| Henebion | Cylch Cerrig Eglwys Gwyddelod (ME229); Maen Hir Croes Faen (ME088); Maen Hir Waen Fach (ME223)[[cite:" + _ALL + "]]"),
    ("|| Where | Pennal, Tywyn and Llanegryn, between the Dyfi and the Dysynni, in the old county of Merioneth[[cite:" + _ALL + "," + _LT + "]]",
     "|| Ble | Pennal, Tywyn a Llanegryn, rhwng Dyfi a Dysynni, yn hen Sir Feirionnydd[[cite:" + _ALL + "," + _LT + "]]"),
    ("|| Date | Eglwys Gwyddelod probably Bronze Age, c. 2300–800 BC; Waen Fach probably Early Bronze Age, c. 2000–1500 BC; Croes Faen either Bronze Age or an early medieval or medieval cross-shaft (Cadw)[[cite:" + _ALL + "]]",
     "|| Dyddiad | Eglwys Gwyddelod o’r Oes Efydd yn ôl pob tebyg, tua 2300–800 CC; Waen Fach o’r Oes Efydd Gynnar yn ôl pob tebyg, tua 2000–1500 CC; Croes Faen naill ai o’r Oes Efydd neu’n goes croes o’r Oesoedd Canol cynnar neu’r Oesoedd Canol (Cadw)[[cite:" + _ALL + "]]"),
    ("|| Tallest | Croes Faen, a little over 2 metres high[[cite:" + _CF + "]]",
     "|| Talaf | Croes Faen, ychydig dros 2 fetr o uchder[[cite:" + _CF + "]]"),
    ("|| Recorded | Cadw scheduled monument records; the circle by the Cambrian Archaeological Association (1866); the parishes by Samuel Lewis (1834)[[cite:" + _ALL + "," + _AC + "," + _LP + "," + _LT + "," + _LE + "]]",
     "|| Cofnodwyd | Cofnodion henebion cofrestredig Cadw; y cylch gan Gymdeithas Hynafiaethau Cymru (1866); y plwyfi gan Samuel Lewis (1834)[[cite:" + _ALL + "," + _AC + "," + _LP + "," + _LT + "," + _LE + "]]"),

    ("## Where Is Eglwys Gwyddelod?",
     "## Ble Mae Eglwys Gwyddelod?"),
    ("Eglwys Gwyddelod stands 1.9 miles west of the village of Pennal, on the north side of the Dyfi estuary. Cadw places it on a small, partly artificial terrace immediately above the old road from Pennal to Llanegryn, on the north-west side of the road, with a rock outcrop above it. When the members of the Cambrian Archaeological Association came to it in 1866, they found it ‘situated very picturesquely on a ledge of rock’.[[cite:" + _EG + "," + _AC + "]]",
     "Saif Eglwys Gwyddelod 1.9 milltir i’r gorllewin o bentref Pennal, ar ochr ogleddol aber Dyfi. Mae Cadw yn ei osod ar deras bach, rhannol artiffisial, yn union uwchben yr hen ffordd o Bennal i Lanegryn, ar ochr ogledd-orllewinol y ffordd, a brigiad craig uwch ei ben. Pan ddaeth aelodau Cymdeithas Hynafiaethau Cymru ato yn 1866, cawsant ef mewn lle hardd iawn ar silff o graig.[[cite:" + _EG + "," + _AC + "]]"),
    ("The country round it is the parish of Pennal as Samuel Lewis knew it in 1834: a parish of 776 people, four miles west of Machynlleth, lying on the River Dovey and crossed by the turnpike road from Machynlleth to Aberdovey and Towyn. He called it ‘a tract of hilly and rocky ground but little adapted for purposes of agriculture’, where the slopes of the hills ‘afford only a scanty pasturage for sheep and young cattle’ and where peat, dug in various parts of the parish, was the principal fuel of the people.[[cite:" + _LP + "]]",
     "Y wlad o’i gwmpas yw plwyf Pennal fel yr oedd Samuel Lewis yn ei adnabod yn 1834: plwyf o 776 o bobl, bedair milltir i’r gorllewin o Fachynlleth, ar lan afon Dyfi, a’r ffordd dyrpeg o Fachynlleth i Aberdyfi a Thywyn yn ei groesi. Disgrifiodd ef yn dir bryniog a chreigiog nad oedd yn addas iawn i amaethu, lle nad oedd llethrau’r bryniau’n rhoi ond porfa brin i ddefaid a gwartheg ifanc, a lle mai mawn, a dorrid mewn sawl rhan o’r plwyf, oedd prif danwydd y bobl.[[cite:" + _LP + "]]"),
    ("Lewis set Pennal in the hundred of Estimaner, the same hundred as Towyn, and divided it into an Upper and a Lower part: 258 people lived in the Upper division and 518 in the Lower. The petty sessions for the whole hundred were held at Pennal every other month. From the site of the Roman fort near the village, he wrote, there was ‘a fine view of the river Dovey to its mouth, and of Cardigan bay, with the Cardiganshire coast’.[[cite:" + _LP + "]]",
     "Gosododd Lewis Bennal yng nghantref Ystumanner, yr un cantref â Thywyn, a’i rannu’n rhan Uchaf a rhan Isaf: roedd 258 o bobl yn byw yn y rhan Uchaf a 518 yn yr Isaf. Cynhelid llys sesiwn fach y cantref cyfan ym Mhennal bob yn ail fis. O safle’r gaer Rufeinig ger y pentref, ysgrifennodd, ceid golygfa wych o afon Dyfi hyd ei haber ac o Fae Ceredigion, gydag arfordir Sir Aberteifi a’r wlad gerllaw.[[cite:" + _LP + "]]"),

    ("## What Is the Stone Circle Like?",
     "## Sut Le Yw’r Cylch Cerrig?"),
    ("Cadw records Eglwys Gwyddelod as the remains of a stone circle, probably of the Bronze Age, c. 2300–800 BC. It is a small ring, roughly 8.5 metres across overall, and eight stones belong to it. Five are earthfast and still standing. Two, on the north-west arc of the ring, are loose and lie flat. The eighth, on the north-east, is earthfast but fallen, and Cadw leaves open whether it fell from its first place in the circle or came down from the rock outcrop above.[[cite:" + _EG + "]]",
     "Mae Cadw yn cofnodi Eglwys Gwyddelod yn weddillion cylch cerrig, o’r Oes Efydd yn ôl pob tebyg, tua 2300–800 CC. Cylch bach ydyw, tua 8.5 metr ar ei draws i gyd, ac mae wyth maen yn perthyn iddo. Mae pump yn sownd yn y ddaear ac yn sefyll o hyd. Mae dau, ar arc gogledd-orllewinol y cylch, yn rhydd ac yn gorwedd. Mae’r wythfed, ar y gogledd-ddwyrain, yn sownd yn y ddaear ond wedi syrthio, ac mae Cadw yn gadael yn agored ai o’i le cyntaf yn y cylch y syrthiodd ynteu o’r brigiad craig uwchben.[[cite:" + _EG + "]]"),
    ("Inside the ring the ground is irregular, with several loose and earthfast stones lying within it. The 1866 report described the stones: ‘The stones are of various sizes, none of them remarkable for their height’. The report found that they ‘resemble the usual circle surrounding a grave’, and noted that here the grave had not been placed, as he thought usual, on the higher ground above. That reading is the report’s own; Cadw records no burial and no dig at the circle.[[cite:" + _EG + "," + _AC + "]]",
     "Mae’r tir y tu mewn i’r cylch yn afreolaidd, a sawl maen rhydd a sownd yn gorwedd ynddo. Disgrifiodd adroddiad 1866 y meini: yn ei eiriau ef, ‘mae’r meini o wahanol faint, a’r un ohonynt yn nodedig am ei uchder’. Darllenodd awdur yr adroddiad y cylch yn un tebyg i’r cylch arferol o gwmpas bedd, a nododd nad oedd y bedd yma, fel y tybiai ef oedd yn arferol, wedi’i osod ar y tir uwch uwchben. Darlleniad yr adroddiad ei hun yw hwnnw; nid yw Cadw yn cofnodi claddiad na chloddio yn y cylch.[[cite:" + _EG + "," + _AC + "]]"),
    ("Cadw dates the circle only as ‘probably’ Bronze Age, and that is how it is given here. The terrace it stands on is partly artificial, so the ground under the ring was worked as well as the stones that were set on it.[[cite:" + _EG + "]]",
     "Mae Cadw yn dyddio’r cylch yn unig fel un o’r Oes Efydd ‘yn ôl pob tebyg’, a dyna sut y’i rhoddir yma. Mae’r teras y saif arno’n rhannol artiffisial, felly gweithiwyd y tir o dan y cylch yn ogystal â gosod y meini arno.[[cite:" + _EG + "]]"),

    ("## Why Is It Called the Church of the Gwyddelod?",
     "## Pam y Gelwir Ef yn Eglwys y Gwyddelod?"),
    ("The name is Cymraeg (Welsh). Eglwys is the word for a church, a building for Christian worship, borrowed long ago from the Latin ecclesia. Gwyddelod is the plural of Gwyddel, which Geiriadur Prifysgol Cymru gives as a native of Ireland, an Irishman, a word recorded in Cymraeg from the twelfth century. Eglwys Gwyddelod is the church of the Irishmen.[[cite:" + _GEG + "," + _GGW + "]]",
     "Cymraeg yw’r enw. Eglwys yw’r gair am adeilad addoli Cristnogol, a fenthycwyd ers talwm o’r Lladin ecclesia. Gwyddelod yw lluosog Gwyddel, a rydd Geiriadur Prifysgol Cymru fel brodor o Iwerddon, gair a gofnodwyd yn y Gymraeg o’r ddeuddegfed ganrif. Eglwys Gwyddelod yw eglwys y Gwyddyl.[[cite:" + _GEG + "," + _GGW + "]]"),
    ("The 1866 report is the record of how the people of the district named it. It noted that ‘instead of being called, as usual, a druidical temple, it is known by the natives as the Irishman’s church (Eglwys Gwyddelod)’. It went on: ‘Although cyttiau are frequently ascribed to this people, this is apparently the only instance of a church being thus assigned.’ The report set this circle apart: elsewhere the name of the Gwyddyl was given to cyttiau, huts; here it was given to a ring of standing stones, and as a church.[[cite:" + _AC + "]]",
     "Adroddiad 1866 yw’r cofnod o’r modd yr enwodd pobl yr ardal ef. Nododd, yn lle cael ei alw’n deml dderwyddol fel arfer, ei fod yn cael ei adnabod gan y brodorion fel Eglwys Gwyddelod. Aeth ymlaen i ddweud, er bod cytiau’n aml yn cael eu priodoli i’r bobl hyn, mai dyma’r unig enghraifft, mae’n debyg, o briodoli eglwys iddynt. Gosododd yr adroddiad y cylch hwn ar wahân: mewn mannau eraill rhoddwyd enw’r Gwyddyl i gytiau; yma fe’i rhoddwyd i gylch o feini hirion, a hynny fel eglwys.[[cite:" + _AC + "]]"),
    ("Eglwys Gwyddelod is still the name under which Cadw has scheduled the circle. The report of 1866 called it ‘a circle of meinihirion’, the long stones: the Cymraeg maen hir, a standing stone, in the plural meini hirion.[[cite:" + _EG + "," + _AC + "," + _GMA + "]]",
     "Eglwys Gwyddelod yw’r enw o hyd y mae Cadw wedi cofrestru’r cylch dano. Galwodd adroddiad 1866 ef yn gylch o ‘meinihirion’, y meini hirion: sef y gair Cymraeg maen hir, carreg ar ei sefyll, yn y lluosog meini hirion.[[cite:" + _EG + "," + _AC + "," + _GMA + "]]"),

    ("## The Association’s Excursion of 1866",
     "## Taith y Gymdeithas yn 1866"),
    ("In the last week of August 1866 the Cambrian Archaeological Association held its yearly meeting at Machynlleth, with Professor Babington in the chair throughout the week. On Friday 31 August the members set out for Pennal. Their first stop was the Roman station there, where, the report says, ‘The farm-house called Cefn Gaer is built almost on the most perfect portion that remains of the agger’, the bank of the fort, which could be traced round its whole circuit with a little care.[[cite:" + _AC + "]]",
     "Yn wythnos olaf Awst 1866 cynhaliodd Cymdeithas Hynafiaethau Cymru ei chyfarfod blynyddol ym Machynlleth, a’r Athro Babington yn y gadair trwy’r wythnos. Ddydd Gwener 31 Awst aeth yr aelodau i Bennal. Eu harhosfa gyntaf oedd yr orsaf Rufeinig yno, lle, medd yr adroddiad, roedd ffermdy Cefn Gaer wedi’i godi bron ar y rhan fwyaf cyflawn o glawdd y gaer, y gellid ei olrhain o’i chwmpas i gyd gydag ychydig o ofal.[[cite:" + _AC + "]]"),
    ("In one corner of the fort, near the ricks in the farmyard, the remains of a hypocaust had been opened for the visit, its ‘rude pillars’ made of bricks simply laid on one another without mortar. Some of the tiles bore a kind of wavy pattern, and the report noted that ‘Numerous Roman coins have been found at different periods’, though none were then known to remain in the neighbourhood.[[cite:" + _AC + "]]",
     "Mewn un gornel o’r gaer, ger y teisi yn y buarth, roedd gweddillion hypocawst wedi’u hagor ar gyfer yr ymweliad, a’i bileri garw o frics wedi’u gosod ar ei gilydd heb forter. Roedd math o batrwm tonnog ar rai o’r teils, a nododd yr adroddiad fod llawer o ddarnau arian Rhufeinig wedi’u cael ar wahanol adegau, er nad oedd yr un ohonynt yn hysbys yn yr ardal bryd hynny.[[cite:" + _AC + "]]"),
    ("Near Pennal church the members were shown a tumulus ‘under which is said to be buried the body of Thomas ap Griffiths’, and they heard ‘also a tradition that it covers the bones of some Aberystwith men who had attacked their neighbours on the other side of the river’. Then, in the report’s words, ‘From this spot a picturesque drive along the old road to Aberdovey brought the excursionists to a circle of meinihirion’: Eglwys Gwyddelod, beside the old road where Cadw places it today.[[cite:" + _AC + "," + _EG + "]]",
     "Ger eglwys Pennal dangoswyd twmpath i’r aelodau y dywedid bod corff Thomas ap Griffiths wedi’i gladdu dano, a chlywsant hefyd draddodiad ei fod yn cuddio esgyrn rhai o wŷr Aberystwyth a ymosododd ar eu cymdogion yr ochr arall i’r afon. Yna, yng ngeiriau’r adroddiad, daeth taith hyfryd ar hyd yr hen ffordd i Aberdyfi â’r teithwyr at gylch o feini hirion: Eglwys Gwyddelod, wrth ymyl yr hen ffordd lle mae Cadw yn ei gosod heddiw.[[cite:" + _AC + "," + _EG + "]]"),
    ("The day was meant to go further. The party was to have gone on to Cefn March Arthur, ‘with which and a small adjoining lake many curious traditions are connected’, but ‘a violent storm put an end to this portion of the programme’. The name remembers Arthur, and the report leaves its traditions untold. The carriages went on instead to Penmaen Dovey, and then back to Machynlleth, where the members looked at the Parliament House of Glyndŵr.[[cite:" + _AC + "]]",
     "Bwriadwyd i’r diwrnod fynd ymhellach. Roedd y cwmni i fod i fynd ymlaen i Gefn March Arthur, y mae llawer o draddodiadau hynod ynghlwm wrtho ac wrth lyn bach gerllaw, ond rhoddodd storm ffyrnig derfyn ar y rhan honno o’r rhaglen. Mae’r enw’n cofio Arthur, ac nid yw’r adroddiad yn adrodd ei draddodiadau. Aeth y cerbydau ymlaen yn hytrach i Benmaen Dyfi, ac yna’n ôl i Fachynlleth, lle bu’r aelodau’n edrych ar Senedd-dy Glyndŵr.[[cite:" + _AC + "]]"),

    ("## Pennal and the Fort of Cefn Caer",
     "## Pennal a Chaer Cefn Caer"),
    ("Samuel Lewis had already written of the fort in 1834, under the name Cevn Caer. Of it, he wrote, ‘nothing but the site is remaining’, but ‘Several coins of Domitian, Augustus, and Tiberius have been dug up in this spot; and in a turbary at no great distance from it was found a spear head’. The fort had given more than coins to the parish: the church of St Peter, he wrote, ‘was rebuilt about fifty years ago, with the materials of an ancient Roman fortress, called Cevn Caer’, though stucco covered the walls so that the Roman bricks could not be seen.[[cite:" + _LP + "]]",
     "Roedd Samuel Lewis eisoes wedi ysgrifennu am y gaer yn 1834, dan yr enw Cevn Caer. Ohoni, ysgrifennodd, nid oedd dim ond y safle ar ôl, ond codwyd yno ddarnau arian Domitian, Awgwstws a Tiberius, a chafwyd pen gwaywffon mewn mawnog heb fod ymhell. Rhoddodd y gaer fwy na darnau arian i’r plwyf: ailgodwyd eglwys Sant Pedr, meddai, tua hanner can mlynedd ynghynt â deunydd yr hen gaer Rufeinig o’r enw Cevn Caer, er bod stwco’n gorchuddio’r muriau fel na ellid gweld y brics Rhufeinig.[[cite:" + _LP + "]]"),
    ("Lewis also traced a Roman road from Cevn Caer through the next parish: ‘The Roman road from Cevn Caer, a Roman station in the parish of Pennal, to the village of Carreg, on the opposite bank of the river Dovey, passes through this parish, near Talgarth’, the parish being Towyn. The old road beside Eglwys Gwyddelod is one of the ways through this same country between Pennal and the coast.[[cite:" + _LT + "," + _EG + "]]",
     "Olrheiniodd Lewis hefyd ffordd Rufeinig o Gefn Caer trwy’r plwyf nesaf: yn ei eiriau ef, mae’r ffordd Rufeinig o Gefn Caer, gorsaf Rufeinig ym mhlwyf Pennal, i bentref y Garreg yr ochr arall i afon Dyfi, yn croesi’r plwyf hwn ger Talgarth, sef plwyf Tywyn. Mae’r hen ffordd wrth ymyl Eglwys Gwyddelod yn un o’r ffyrdd trwy’r un wlad hon rhwng Pennal a’r arfordir.[[cite:" + _LT + "," + _EG + "]]"),

    ("## What Is Croes Faen?",
     "## Beth Yw Croes Faen?"),
    ("Croes Faen stands 4.2 miles west of Eglwys Gwyddelod and 0.9 mile north-east of St Cadfan’s church in Tywyn, in a low-lying place close to the main A493 road. Cadw records it as a standing stone a little over 2 metres high and about 0.75 metres across. It is not a flat slab but a pillar: its surface has six facets of varying width, which, Cadw notes, could be either cut or natural. The top is flat, and there is no trace of a socket.[[cite:" + _CF + "]]",
     "Saif Croes Faen 4.2 milltir i’r gorllewin o Eglwys Gwyddelod a 0.9 milltir i’r gogledd-ddwyrain o eglwys Sant Cadfan yn Nhywyn, mewn man isel yn agos at y briffordd A493. Mae Cadw yn ei gofnodi’n faen hir ychydig dros 2 fetr o uchder a thua 0.75 metr ar ei draws. Nid slab gwastad mohono ond colofn: mae chwe wyneb o led amrywiol i’w arwyneb, a allai, medd Cadw, fod wedi’u naddu neu’n naturiol. Mae’r brig yn wastad, ac nid oes ôl soced.[[cite:" + _CF + "]]"),
    ("!! mon-croes-faen", "!! mon-croes-faen"),
    ("Cadw gives the stone two possible ages. It may be a standing stone of the Bronze Age, c. 2300–800 BC, or it may be the remnant of an early medieval or medieval cross-shaft. Both readings are Cadw’s own, and the stone is scheduled as a standing stone. The name holds the second reading in its words: croes is the Cymraeg word for a cross, including a cross set up as a monument, and faen is maen, a stone, softened after the feminine croes. Croes Faen is the cross stone.[[cite:" + _CF + "," + _GCR + "," + _GMA + "]]",
     "Mae Cadw yn rhoi dau oed posibl i’r maen. Gall fod yn faen hir o’r Oes Efydd, tua 2300–800 CC, neu gall fod yn weddill coes croes o’r Oesoedd Canol cynnar neu’r Oesoedd Canol. Mae’r ddau ddarlleniad yn eiddo i Cadw, ac fe’i cofrestrwyd yn faen hir. Mae’r enw’n cadw’r ail ddarlleniad yn ei eiriau: croes yw’r gair Cymraeg am groes, gan gynnwys croes a godwyd yn gofeb, a faen yw maen wedi’i dreiglo ar ôl yr enw benywaidd croes. Croes Faen yw maen y groes.[[cite:" + _CF + "," + _GCR + "," + _GMA + "]]"),
    ("Lewis wrote of St Cadvan’s Stone in the churchyard, told on the site’s Tywyn and Cadfan pages, and added: ‘In the cemetery was also another upright stone rudely carved, which commemorated some warrior.’ Croes Faen, six-sided, stands outside the town, by the road to the north-east.[[cite:" + _LT + "," + _CF + "]]",
     "Ysgrifennodd Lewis am Garreg Cadfan yn y fynwent, a adroddir ar dudalennau Tywyn a Chadfan ar y wefan hon, ac ychwanegodd fod yn y fynwent hefyd faen unionsyth arall wedi’i gerfio’n arw, a goffâi ryw ryfelwr. Saif Croes Faen, â’i chwe wyneb, y tu allan i’r dref, wrth y ffordd tua’r gogledd-ddwyrain.[[cite:" + _LT + "," + _CF + "]]"),

    ("## Tywyn Parish in 1834",
     "## Plwyf Tywyn yn 1834"),
    ("Croes Faen stands in the parish that Lewis described as a market town and parish of 2,694 people in the hundred of Estimaner. The parish, he wrote, ‘comprises a wide tract of about thirty thousand acres, is bounded on the north by the river Dysynni, on the south by the Dovey, on the west by Cardigan bay, and on the east by the parishes of Talyllyn and Pennal’. Behind the town ‘the summits of Cader Idris appear with majestic grandeur’, and in front it looks out over Cardigan Bay.[[cite:" + _LT + "]]",
     "Saif Croes Faen yn y plwyf a ddisgrifiodd Lewis fel tref farchnad a phlwyf o 2,694 o bobl yng nghantref Ystumanner. Roedd y plwyf, ysgrifennodd, yn ymestyn dros tua deng mil ar hugain o erwau, a’i ffiniau oedd afon Dysynni i’r gogledd, Dyfi i’r de, Bae Ceredigion i’r gorllewin a phlwyfi Tal-y-llyn a Phennal i’r dwyrain. Y tu ôl i’r dref mae copaon Cadair Idris yn codi’n fawreddog, ac o’i blaen mae’n edrych allan dros Fae Ceredigion.[[cite:" + _LT + "]]"),
    ("Lewis recorded a battle and old strongholds in the parish. Near Talgarth, he wrote, ‘a battle was fought’ between the Welsh followers of the house of Lancaster under ‘Thomas ab Grufydd ab Nicholas, of Dynevor’ and the Yorkists under ‘Henry ab Gwilym, of Court Henry’, ‘in which the former gained a decisive victory’; and ‘A tumulus in the grounds of Talgarth is said to have been raised over the body of Thomas ab Grufydd, and some of his followers’. Up the vale of the Dysynni, about four miles from the town, rises Craig y Deryn, ‘the Rock of Birds’, whose summit, Lewis wrote, ‘was once occupied by an ancient fortress or strong hold, of which there are some vestiges’.[[cite:" + _LT + "]]",
     "Cofnododd Lewis frwydr a hen amddiffynfeydd yn y plwyf. Ger Talgarth, ysgrifennodd, ymladdwyd brwydr rhwng Cymry plaid Lancaster dan Thomas ap Gruffudd ap Nicolas o Ddinefwr a phlaid Efrog dan Harri ap Gwilym o Gwrt Henri, a’r cyntaf a enillodd yn llwyr; a dywedir i dwmpath yn nhiroedd Talgarth gael ei godi dros gorff Thomas ap Gruffudd a rhai o’i ddilynwyr. I fyny Dyffryn Dysynni, tua phedair milltir o’r dref, cyfyd Craig yr Aderyn, y bu ar ei chopa, yn ôl Lewis, hen gaer neu amddiffynfa, y mae peth ôl ohoni.[[cite:" + _LT + "]]"),

    ("## What Is Waen Fach?",
     "## Beth Yw Waen Fach?"),
    ("Waen Fach stands 2.1 miles north of Croes Faen and 2.7 miles north of St Cadfan’s church in Tywyn, in the community of Llanegryn. Cadw calls it ‘a large, impressive and well-preserved standing stone’ and dates it, probably, to the Early Bronze Age, c. 2000–1500 BC, the narrowest date of the three monuments on this page. It is some 1.9 metres high, 1.3 metres wide and 0.8 metres thick, a broad and heavy block, with its longer axis running east to west.[[cite:" + _WF + "]]",
     "Saif Waen Fach 2.1 milltir i’r gogledd o Groes Faen a 2.7 milltir i’r gogledd o eglwys Sant Cadfan yn Nhywyn, yng nghymuned Llanegryn. Mae Cadw yn ei alw’n faen hir mawr, trawiadol ac mewn cyflwr da, ac yn ei ddyddio, yn ôl pob tebyg, i’r Oes Efydd Gynnar, tua 2000–1500 CC, y dyddiad cyfyngaf o’r tair heneb ar y dudalen hon. Mae tua 1.9 metr o uchder, 1.3 metr o led a 0.8 metr o drwch, yn floc llydan a thrwm, a’i echel hwyaf yn rhedeg o’r dwyrain i’r gorllewin.[[cite:" + _WF + "]]"),
    ("Cadw places it in a valley-bottom position on a locally prominent knoll: low in the valley, yet set on a rise of ground that lifts it above the land round it. The name describes the ground: Waen is a softened form of gwaun, which Geiriadur Prifysgol Cymru gives as high, wet level ground or moorland, and also low-lying marshy ground or meadow; fach is bach, small, softened after the feminine gwaun. Waen Fach is the little meadow, or the little moor.[[cite:" + _WF + "," + _GWA + "," + _GBA + "]]",
     "Mae Cadw yn ei osod ar waelod cwm ar fryncyn sy’n amlwg yn lleol: yn isel yn y cwm, ond wedi’i osod ar godiad tir sy’n ei godi uwchlaw’r tir o’i gwmpas. Mae’r enw’n disgrifio’r tir: ffurf dreigledig ar gwaun yw Waen, a rydd Geiriadur Prifysgol Cymru fel gwastatir uchel gwlyb neu weundir, a hefyd tir isel gwlyb, doldir neu weirglodd; bach yw fach, wedi’i dreiglo ar ôl yr enw benywaidd gwaun. Waen Fach yw’r weirglodd fach, neu’r waun fach.[[cite:" + _WF + "," + _GWA + "," + _GBA + "]]"),

    ("## Llanegryn and the Dysynni",
     "## Llanegryn a Dysynni"),
    ("Lewis described Llanegryn in 1834 as a parish of 764 people in the hundred of Talybont, five miles north of Towyn, about five miles long and two broad, ‘part of which is mountainous land, while some is so low as to be subject to occasional inundation’. Through it, he wrote, ‘The beautiful little river Dyssynny, which has its source at the foot of the lofty Cader Idris, meanders’, and about three-fifths of the land was then unenclosed and uncultivated, where peat was dug for fuel.[[cite:" + _LE + "]]",
     "Disgrifiodd Lewis Lanegryn yn 1834 fel plwyf o 764 o bobl yng nghantref Tal-y-bont, bum milltir i’r gogledd o Dywyn, tua phum milltir o hyd a dwy o led, rhan ohono’n fynydd-dir a rhan mor isel nes ei bod dan ddŵr ar adegau. Trwyddo, ysgrifennodd, mae afon fach hardd Dysynni, sy’n tarddu wrth droed Cadair Idris, yn ymdroelli, ac roedd tua thri phumed o’r tir bryd hynny heb ei gau na’i drin, a mawn yn cael ei dorri yno’n danwydd.[[cite:" + _LE + "]]"),
    ("The parish held a seat of the princes in Lewis’s telling. ‘Talybont, in this parish,’ he wrote, ‘is supposed to have been anciently a mansion of the princes of North Wales, and the residence of Llewelyn, who dated one of his charters from this place’; on the farm stood ‘a large artificial mound, on which a watch-tower is said to have formerly stood’. The church of St Egryn stands about a mile from the village on a rise of ground, and its carved screen and rood loft are told in full on the site’s Llanegryn page.[[cite:" + _LE + "]]",
     "Yn ôl Lewis roedd un o lysoedd y tywysogion yn y plwyf. Tybir, ysgrifennodd, fod Tal-y-bont yn y plwyf hwn yn un o lysoedd tywysogion Gwynedd gynt, ac yn gartref i Lywelyn, a ddyddiodd un o’i siarteri yno; ar y fferm roedd twmpath mawr artiffisial y dywedir i dŵr gwylio sefyll arno. Saif eglwys Sant Egryn tua milltir o’r pentref ar godiad tir, ac adroddir hanes llawn ei sgrin a’i chroglofft gerfiedig ar dudalen Llanegryn ar y wefan hon.[[cite:" + _LE + "]]"),
    ("Towards the sea lay the township that Lewis called Rhyderin, or Rhyd-yr-hin, the western part of Llanegryn. Its name, he wrote, ‘is derived from a dangerous ford by which the Dysynni was crossed at this place’; the sea bounded it on the west and the river on the east and south, ‘so as to form a peninsula’, and the parish church stood within it, on the slope of a mountain near the Dysynni.[[cite:" + _LR + "]]",
     "Tua’r môr roedd y drefgordd a alwodd Lewis yn Rhyderin, neu Ryd-yr-hin, rhan orllewinol Llanegryn. Daw ei henw, ysgrifennodd, o ryd beryglus lle croesid Dysynni yno; roedd y môr yn ffin iddi ar y gorllewin a’r afon ar y dwyrain a’r de, nes ei bod yn benrhyn, ac roedd eglwys y plwyf o’i mewn, ar lethr mynydd ger Dysynni.[[cite:" + _LR + "]]"),

    ("## Stone Circles and Standing Stones of Wales",
     "## Cylchoedd Cerrig a Meini Hirion Cymru"),
    ("These three monuments belong to a wide family across Wales. In the hills of Barmouth, on a natural shelf in an east-facing slope, stands the stone circle of Cerrig Arthur, whose name Cadw gives as Arthur’s stones; south of the Dyfi, in a saddle of the Ceredigion hills, the oval ring of Moel y Llyn is marked by 33 upright stones, none more than 0.4 metres high. Their stories are told on their own pages on this site, with the standing stones of Wales as a whole.[[cite:" + _CA + "," + _MY + "]]",
     "Mae’r tair heneb hyn yn perthyn i deulu eang ledled Cymru. Ym mryniau’r Bermo, ar silff naturiol mewn llethr sy’n wynebu’r dwyrain, saif cylch cerrig Cerrig Arthur, a’i enw, medd Cadw, yn golygu cerrig Arthur; i’r de o Ddyfi, mewn bwlch ym mryniau Ceredigion, mae 33 o feini unionsyth, yr un yn fwy na 0.4 metr o uchder, yn nodi cylch hirgrwn Moel y Llyn. Adroddir eu hanes ar eu tudalennau eu hunain ar y wefan hon, gyda meini hirion Cymru i gyd.[[cite:" + _CA + "," + _MY + "]]"),

    ("## The Stones Between the Dyfi and the Dysynni Today",
     "## Y Meini Rhwng Dyfi a Dysynni Heddiw"),
    ("From the terrace above the old road west of Pennal to the knoll in the valley at Waen Fach, these three monuments mark the country between the Dyfi and the Dysynni, 5.1 miles apart from end to end. Their builders set a ring of eight stones on a worked terrace under a rock outcrop, raised a broad block on a rise in a valley bottom, and perhaps set up the six-sided pillar by the road north-east of Tywyn. Long after them the Romans built their fort at Cefn Caer, Talybont was remembered as a seat of the princes, and in 1866 the visiting antiquaries set down the name that the people of the district gave the circle: Eglwys Gwyddelod, the church of the Irishmen. The stones still stand on the hills and in the valleys of Pennal, Tywyn and Llanegryn, under Cadair Idris, above Cardigan Bay.[[cite:" + _ALL + "," + _AC + "," + _LP + "," + _LE + "]]",
     "O’r teras uwchben yr hen ffordd i’r gorllewin o Bennal i’r bryncyn yn y cwm yn Waen Fach, mae’r tair heneb hyn yn nodi’r wlad rhwng Dyfi a Dysynni, 5.1 milltir o un pen i’r llall. Gosododd eu codwyr gylch o wyth maen ar deras wedi’i weithio o dan frigiad craig, codi bloc llydan ar godiad tir ar waelod cwm, a gosod efallai’r golofn chwe-wynebog wrth y ffordd i’r gogledd-ddwyrain o Dywyn. Ymhell ar eu hôl cododd y Rhufeiniaid eu caer yng Nghefn Caer, cofiwyd Tal-y-bont fel llys y tywysogion, ac yn 1866 cofnododd yr hynafiaethwyr a ddaeth heibio yr enw a roddai pobl yr ardal ar y cylch: Eglwys Gwyddelod. Mae’r meini’n sefyll o hyd ar fryniau ac yng nghymoedd Pennal, Tywyn a Llanegryn, dan Gadair Idris, uwchben Bae Ceredigion.[[cite:" + _ALL + "," + _AC + "," + _LP + "," + _LE + "]]"),

    ("-> place-pennal.html | Pennal",
     "-> place-pennal.html | Pennal"),
    ("-> place-stone-rows-of-arthog-and-cregennen.html | The Stone Rows and Standing Stones of Arthog and Cregennen",
     "-> place-stone-rows-of-arthog-and-cregennen.html | Rhesi Cerrig a Meini Hirion Arthog a Chregennan"),
    ("-> story-pennal-letter.html | The Pennal Letter: the long read",
     "-> story-pennal-letter.html | Llythyr Pennal: yr erthygl hir"),
    ("-> town-tywyn.html | Tywyn",
     "-> town-tywyn.html | Tywyn"),
    ("-> person-cadfan.html | Cadfan",
     "-> person-cadfan.html | Cadfan"),
    ("-> story-llanegryn-and-its-rood-screen.html | Llanegryn and Its Rood Screen",
     "-> story-llanegryn-and-its-rood-screen.html | Llanegryn a’i Chroglofft"),
    ("-> town-aberdyfi.html | Aberdyfi",
     "-> town-aberdyfi.html | Aberdyfi"),
    ("-> town-machynlleth.html | Machynlleth",
     "-> town-machynlleth.html | Machynlleth"),
    ("-> place-carneddau-hengwm-and-the-circles-of-ardudwy.html | Carneddau Hengwm and the Stone Circles of Ardudwy",
     "-> place-carneddau-hengwm-and-the-circles-of-ardudwy.html | Carneddau Hengwm a Chylchoedd Cerrig Ardudwy"),
    ("-> place-stone-circles-of-the-ceredigion-hills.html | Stone Circles of the Ceredigion Hills",
     "-> place-stone-circles-of-the-ceredigion-hills.html | Cylchoedd Cerrig Bryniau Ceredigion"),
    ("-> story-stones.html | The Standing Stones of Wales",
     "-> story-stones.html | Meini Hirion Cymru"),
])

PLACES = [
    ("eglwys-gwyddelod-and-the-stones-of-tywyn", "Eglwys Gwyddelod and the Stones of Tywyn and Llanegryn", "Eglwys Gwyddelod a Meini Hirion Tywyn a Llanegryn", "ancient", 52.58280, -3.97520,
     "Bronze Age", "stone", "",
     "Three Bronze Age monuments between the Dyfi and the Dysynni: the stone circle of Eglwys Gwyddelod above the old road west of Pennal, the six-sided stone of Croes Faen near Tywyn, and the great standing stone of Waen Fach in Llanegryn.",
     "Tair heneb o’r Oes Efydd rhwng Dyfi a Dysynni: cylch cerrig Eglwys Gwyddelod uwchben yr hen ffordd i’r gorllewin o Bennal, maen chwe-wynebog Croes Faen ger Tywyn, a maen hir mawr Waen Fach yn Llanegryn."),
]

PHOTOS = {
 'eglwys-gwyddelod-and-the-stones-of-tywyn': ('Eglwys y Gwyddelod - geograph.org.uk - 2199096.jpg', 'The stones of Eglwys Gwyddelod above the old road from Pennal to Llanegryn', 'Meini Eglwys Gwyddelod uwchben yr hen ffordd o Bennal i Lanegryn', "Alan Richards, CC BY-SA 2.0"),
}
