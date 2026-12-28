"""The fuller place pages, monuments of Wales, batch 32, part 68 (src/place_long.py explains the format; it takes every
file's LONG, whatever its era): ONE shared page for four scheduled standing stones of the Neath and Margam country:
Carreg Bica Standing Stone, Dyffryn Clydach (GM382), Carreg Hir Standing Stone, Pen-Rhiw-Tyn, Briton Ferry (GM170),
the Standing Stones 300m West of Cefncelfi, Cilybebyll (GM342), and Ty'n-y-Cellar Standing Stone, Margam (GM179).
Page id "carreg-bica-and-the-standing-stones-of-neath-and-margam", pinned at Carreg Bica.
Written from Cadw's scheduled-monument records (Cadw's text as reproduced by AncientMonuments.uk under the Open
Government Licence; taken from /tmp/mon/research/night32.md because Cadw, Coflein and AncientMonuments.uk are blocked
from the cloud) and printed accounts read on the Internet Archive: C. J. Evans, The Story of Glamorgan (Cardiff, 1908),
pp. 232-235 (Neath, the description of 1835, Nidum, Sarn Helen, the castle in 1231) and pp. 258-259 (the meini hirion
of the county); Samuel Lewis, A Topographical Dictionary of Wales (London, 1834), vol. 1, 'Briton-Ferry', 'Cadoxton,
or Llan-Catwg' and 'Kilybebill', and vol. 2, 'Margam'; Thomas Gray, The Buried City of Kenfig (New York and London,
1909), pp. 190-192 (Ty'n-y-Seler), pp. 306-307 (another Carreg Bica, on Margam Mountain) and p. 318 (Water Street).
Mynydd Drumau and the Easter story of Carreg Bica already have their own page (place-drumau.html, src/place_long_ancient_g.py):
they are linked, not retold.
Reused keys: gqd-cadw-bica, gqd-coflein-bica, gqd-cadw-neathabbey, gqd-past-rockart (Mynydd Drumau page);
m27-lewis-kilybebill, m27-cadw-penyralltwen, m27-cadw-carnllechart (Carn Llechart page); m64-cadw-maencattwg (Maen
Cattwg page); pl-cadw-margam (Margam Stones Museum); d10s-cadw-llia (Maen Llia); m06-gpc-pica, m09-gpc-carreg,
m35-gpc-hir, m12-gpc-tyddyn, m16-gpc-maen (Geiriadur Prifysgol Cymru).
Care taken: Cadw's "probably" stays for every date; no alignment or purpose is claimed for any stone. Evans's 'huge one
in a field called Water Street at Margam' and his 'one in a field near Briton Ferry' are given as his list, not matched
to Cadw's stones. Gray's Carreg Bica on Margam Mountain is a different stone and is told as his. Gray's views (a Roman
road, a direction mark) stay his. The Cefncelfi stones are given only the sizes Cadw gives (no heights). No dig or find
is claimed at any of the four. Lewis's word for the axe is written [bronze axe].
Distances from lat/lon (Cadw: Carreg Bica 51.67939,-3.84571; Carreg Hir 51.64280,-3.81579; Cefncelfi 51.71237,-3.82256;
Ty'n-y-Cellar 51.53982,-3.72821; site lists: Neath Abbey 51.661,-3.826; Neath 51.663,-3.804; Neath Castle 51.6651,
-3.80348; Briton Ferry 51.633,-3.819; Margam Stones Museum 51.563,-3.728; Margam Castle 51.5627,-3.7254; Kenfig Castle
51.52922,-3.72981; Port Talbot 51.592,-3.780; Carn Llechart 51.73990,-3.88902): Carreg Bica to Neath Abbey 1.5 miles
SSE; to Neath 2.1 miles ESE; to Carreg Hir 2.8 miles SSE; to Cefncelfi 2.5 miles NNE; to Ty'n-y-Cellar 10.9 miles SSE;
to Carn Llechart 4.6 miles NNW; Carreg Hir to Briton Ferry 0.7 miles SSW; to Neath 1.5 miles NNE; to Neath Abbey
1.3 miles NNW; Cefncelfi to Neath 3.5 miles SSE; to Carn Llechart 3.4 miles NW; Ty'n-y-Cellar to Margam Stones Museum
1.6 miles N; to Margam Castle 1.6 miles N; to Kenfig Castle 0.7 miles S; to Port Talbot 4.2 miles NNW.
House rules (EDITORIAL.md): Britons and Cymry; Cymraeg and the Cymry on English pages; miles, metres only for sizes
and heights; the site speaks as "I" and never says how "I" feels; no opening times or prices. New sources have the
prefix m68-. No Wikipedia.
Each page is written as (English, Cymraeg) pairs, so the two languages always pair up line by line.
"""
from person_long_common import src

LONG, CITES = {}, {}

_CADW = ("Cadw’s scheduled-monument record (Open Government Licence), as reproduced by AncientMonuments.uk",
         "Cofnod heneb gofrestredig Cadw (Trwydded Llywodraeth Agored), fel y’i hatgynhyrchir gan AncientMonuments.uk")
_IA = "https://archive.org/details/"
_AM = "https://ancientmonuments.uk/"
_EVBY = ("C. J. Evans (scan on the Internet Archive)", "C. J. Evans (sgan ar yr Internet Archive)")
_EVT = "C. J. Evans, The Story of Glamorgan (Cardiff: The Educational Publishing Company, 1908)"
_EVU = _IA + "storyofglamorgan00evaniala"
_LWBY = ("Samuel Lewis (scan on the Internet Archive)", "Samuel Lewis (sgan ar yr Internet Archive)")
_GRBY = ("Thomas Gray (scan on the Internet Archive)", "Thomas Gray (sgan ar yr Internet Archive)")
_GRT = "Thomas Gray, The Buried City of Kenfig (New York: D. Appleton and Company, 1909)"
_GRU = _IA + "buriedcityofkenf00grayrich"

_BI = "m68-cadw-bica"
_CH = "m68-cadw-carreghir"
_CF = "m68-cadw-cefncelfi"
_TC = "m68-cadw-tynycellar"
_EVS = "m68-evans-stones"
_EVN = "m68-evans-neath1835"
_EVC = "m68-evans-neathcastle"
_LCX = "m68-lewis-cadoxton"
_LBF = "m68-lewis-britonferry"
_LMG = "m68-lewis-margam"
_GRS = "m68-gray-tynyseler"
_GRB = "m68-gray-carregbica"
_GRW = "m68-gray-waterstreet"
_GQB = "gqd-cadw-bica"
_GQC = "gqd-coflein-bica"
_GNA = "gqd-cadw-neathabbey"
_GRA = "gqd-past-rockart"
_LK = "m27-lewis-kilybebill"
_PA = "m27-cadw-penyralltwen"
_CL = "m27-cadw-carnllechart"
_MC = "m64-cadw-maencattwg"
_MM = "pl-cadw-margam"
_LLIA = "d10s-cadw-llia"
_PICA = "m06-gpc-pica"
_CAR = "m09-gpc-carreg"
_HIR = "m35-gpc-hir"
_TYD = "m12-gpc-tyddyn"
_MAEN = "m16-gpc-maen"
_ALL = _BI + "," + _CH + "," + _CF + "," + _TC


def _page(pairs):
    return dict(en=[a for a, b in pairs], cy=[b for a, b in pairs])


# ---------- the sources ----------
CITES[_BI] = src(
    "Cadw: GM382", "Cadw: GM382", "Carreg Bica Standing Stone, Dyffryn Clydach, scheduled monument GM382", *_CADW,
    "Cadw’s description: the remains of a standing stone, which probably dates to the Bronze Age (c. 2300–800 BC). It is situated on level ground at 253 m above OD on Mynydd Drumau. The stone is a monolithic slab of local sandstone with a rectangular base 1.2 m by 0.6 m and rising 4.3 m high to a blunt point.",
    "Disgrifiad Cadw: gweddillion maen hir, o’r Oes Efydd yn ôl pob tebyg (tua 2300–800 CC). Saif ar dir gwastad 253 m uwchben y môr ar Fynydd Drumau. Slab unfaen o dywodfaen lleol yw’r maen, â gwaelod petryal 1.2 m wrth 0.6 m, yn codi 4.3 m o uchder i bwynt pŵl.",
    url=_AM + "128658-carreg-bica-standing-stone-dyffryn-clydach")
CITES[_CH] = src(
    "Cadw: GM170", "Cadw: GM170", "Carreg Hir Standing Stone, Pen-Rhiw-Tyn, Briton Ferry, scheduled monument GM170", *_CADW,
    "Cadw’s description: the remains of a standing stone, which probably dates to the Bronze Age (c. 2300–800 BC). The stone is a boulder of Pennant sandstone and measures 2.8 m high by 1.7 m wide and 0.8 m thick. It is situated on top of a low mound.",
    "Disgrifiad Cadw: gweddillion maen hir, o’r Oes Efydd yn ôl pob tebyg (tua 2300–800 CC). Clogfaen o dywodfaen Pennant yw’r maen, 2.8 m o uchder, 1.7 m o led a 0.8 m o drwch. Saif ar ben twmpath isel.",
    url=_AM + "128664-carreg-hir-standing-stone-pen-rhiw-tyn-briton-ferry")
CITES[_CF] = src(
    "Cadw: GM342", "Cadw: GM342", "Standing Stones 300m West of Cefncelfi, Cilybebyll, scheduled monument GM342", *_CADW,
    "Cadw’s description: the remains of two standing stones, which probably date to the Bronze Age (c. 2300–800 BC). Stone A (the southernmost stone) stands in a marshy field known as Cae’refail; it is of Pennant sandstone and measures 0.6 m by 0.45 m. Stone B (the northernmost stone) is embedded within a field boundary; it is of Pennant sandstone and measures 0.8 m by 0.5 m.",
    "Disgrifiad Cadw: gweddillion dau faen hir, o’r Oes Efydd yn ôl pob tebyg (tua 2300–800 CC). Saif maen A (y deheuol) mewn cae corsiog o’r enw Cae’refail; mae o dywodfaen Pennant ac yn mesur 0.6 m wrth 0.45 m. Mae maen B (y gogleddol) wedi’i gau yn rhan o glawdd cae; mae o dywodfaen Pennant ac yn mesur 0.8 m wrth 0.5 m.",
    url=_AM + "131649-standing-stones-300m-west-of-cefncelfi-cilybebyll")
CITES[_TC] = src(
    "Cadw: GM179", "Cadw: GM179", "Ty’n-y-Cellar Standing Stone, Margam, scheduled monument GM179", *_CADW,
    "Cadw’s description: the remains of a standing stone, which probably dates to the Bronze Age (c. 2300–800 BC). The stone is an undressed boulder of approximately rectangular section. It measures 1.4 m long by 0.9 m at the base, increasing to 1.6 m long at a height of 0.7 m. The top slopes from 2.5 m high at the south east to 2.1 m at the north west.",
    "Disgrifiad Cadw: gweddillion maen hir, o’r Oes Efydd yn ôl pob tebyg (tua 2300–800 CC). Clogfaen heb ei naddu yw’r maen, o drawstoriad go betryal. Mae’n 1.4 m o hyd wrth 0.9 m wrth ei fôn, gan ledu i 1.6 m o hyd ar uchder o 0.7 m. Mae’r brig yn goleddu o 2.5 m o uchder yn y de-ddwyrain i 2.1 m yn y gogledd-orllewin.",
    url=_AM + "131997-tyn-y-cellar-standing-stone-margam")
CITES[_EVS] = src(
    "Evans, 1908, pp. 258–259", "Evans, 1908, tt. 258–259", _EVT + ", pp. 258–259", *_EVBY,
    "‘The Meini Hirion are long huge stones in a natural condition, standing up on end in the ground. It is difficult to say for what purpose they were erected. Some say they mark the burial place of some great Briton, others that they mark some great event, and yet others say that they served as landmarks or boundary stones.’ ‘The chief examples in the county are Garreg Bica (the Pointed Stone) on Mynydd y Drummau near Skewen, which stands thirteen feet from the ground; y Maen Hir on Cefn Gelligaer; a huge one in a field called Water Street at Margam; one near Neath Abbey which is marked with a cross; and one in a field near Briton Ferry.’",
    "Yn ôl Evans, meini hirion yw meini mawr hir yn eu cyflwr naturiol, yn sefyll ar eu pennau yn y ddaear; anodd dweud i ba bwrpas y codwyd hwy: dywed rhai eu bod yn nodi bedd rhyw Frython mawr, eraill eu bod yn nodi rhyw ddigwyddiad mawr, ac eraill eto mai nodau tir neu feini terfyn oeddent. Prif enghreifftiau’r sir yw Carreg Bica (y Maen Pigfain) ar Fynydd Drumau ger Sgiwen, sy’n sefyll dair troedfedd ar ddeg o’r ddaear; y Maen Hir ar Gefn Gelli-gaer; un anferth mewn cae o’r enw Water Street ym Margam; un ger Abaty Nedd sydd wedi’i nodi â chroes; ac un mewn cae ger Llansawel.",
    url=_EVU)
CITES[_EVN] = src(
    "Evans, 1908, pp. 232–234", "Evans, 1908, tt. 232–234", _EVT + ", pp. 232–234", *_EVBY,
    "Evans prints a description of the district ‘written at least 60 years ago’, headed ‘Neath in 1835’: ‘Towards the north, looking from Neath, the broad top of March Howell towers above all the surrounding hills; and, southward, the view is bounded by two lofty eminences called the Foel and Mynydd y Gaer.’ ‘Iron stone is found in considerable quantities, and the hard sandstone of the coal formation affords cheap and durable material for building.’",
    "Mae Evans yn argraffu disgrifiad o’r ardal a ysgrifennwyd o leiaf drigain mlynedd ynghynt, dan y pennawd ‘Neath in 1835’: o edrych tua’r gogledd o Gastell-nedd, mae copa llydan Mynydd Marchywel yn codi uwchlaw’r holl fryniau o’i gwmpas, a thua’r de mae dau fryn uchel, y Foel a Mynydd y Gaer, yn cau’r olygfa; ceir mwyn haearn yn helaeth, ac mae tywodfaen caled y glo yn rhoi defnydd adeiladu rhad a pharhaol.",
    url=_EVU)
CITES[_EVC] = src(
    "Evans, 1908, p. 235", "Evans, 1908, t. 235", _EVT + ", p. 235", *_EVBY,
    "‘From Nidum ran the Roman road Sarn Helen.’ ‘Neath Castle stood on low ground near the river, on the left bank.’ ‘In 1231, during Llewelyn ab Iorwerth’s expedition against the English, it was taken and burnt.’",
    "O Nidum yr âi’r ffordd Rufeinig Sarn Helen. Safai Castell Castell-nedd ar dir isel ger yr afon, ar y lan chwith. Yn 1231, yn ystod ymgyrch Llywelyn ab Iorwerth yn erbyn y Saeson, fe’i cipiwyd a’i losgi.",
    url=_EVU)
CITES[_LCX] = src(
    "Lewis, 1834: Cadoxton", "Lewis, 1834: Llangatwg Nedd",
    "Samuel Lewis, A Topographical Dictionary of Wales, vol. 1 (London, 1834), ‘Cadoxton, or Llan-Catwg’", *_LWBY,
    "A parish in the hundred of Neath, one mile north of Neath, ‘comprising the hamlets of Blaenhonddan, Coed-frank, Dyfryn-Clydach, Lower Dylas, Upper Dylas, Neath-Genol (or Middle), Lower Neath, Upper Neath, and Ynisymond’, with 4536 inhabitants; it ‘derives its name from St. Catwg, to whom the church is dedicated, is beautifully situated on the north-western bank of the river Neath, along which it extends for a distance of fifteen miles, from its entrance into the county at Pont Neath Vaughan to its influx into the sea below Briton Ferry’; Neath Abbey is ‘situated on the western bank of the river Neath’; Leland describes Neath Abbey ‘as the fairest Abbey in all Wales’; ‘On the summit of the Drymmeu mountain, to the north of Neath abbey, was formerly a kistvaen, five feet long and four feet wide, in which, on its being opened a few years since, were found a heap of bones, and an ancient [bronze axe], very much corroded’.",
    "Plwyf yng nghantref Castell-nedd, filltir i’r gogledd o Gastell-nedd, yn cynnwys pentrefannau Blaenhonddan, Coed-ffranc, Dyffryn Clydach, Dulais Isaf, Dulais Uchaf, Nedd Ganol, Nedd Isaf, Nedd Uchaf ac Ynysymwn, â 4536 o drigolion; mae’n cymryd ei enw o Gatwg Sant, nawddsant yr eglwys, ac yn ymestyn ar hyd glan ogledd-orllewinol afon Nedd am bymtheng milltir, o Bontneddfechan hyd at y môr islaw Llansawel; saif Abaty Nedd ar lan orllewinol afon Nedd; disgrifiodd Leland Abaty Nedd fel yr abaty tecaf yng Nghymru gyfan; ar gopa Mynydd Drumau, i’r gogledd o Abaty Nedd, roedd cistfaen gynt, pum troedfedd o hyd a phedair o led, a phan agorwyd hi ychydig flynyddoedd ynghynt cafwyd ynddi domen o esgyrn a [bwyell efydd] hynafol wedi rhydu’n drwm.",
    url=_IA + "topographicaldic11lewi")
CITES[_LBF] = src(
    "Lewis, 1834: Briton-Ferry", "Lewis, 1834: Llansawel",
    "Samuel Lewis, A Topographical Dictionary of Wales, vol. 1 (London, 1834), ‘Briton-Ferry’", *_LWBY,
    "A parish in the hundred of Neath, 2¾ miles south-west by south of Neath, with 416 inhabitants: ‘This place, called in the Welsh language Llansawyl, derives its name from an ancient ferry over the river Neath, established here from time immemorial’; ‘persons on horseback and on foot save this distance between Swansea and the eastern part of the county by crossing Briton Ferry, the fare of which is one penny for each man and the same for each horse’; the Neath canal ends here, its wharfs ‘at a place called Giant’s Grave’; the mansion of Briton Ferry ‘for many generations was the property and residence of the Mansels’.",
    "Plwyf yng nghantref Castell-nedd, 2¾ milltir i’r de-orllewin wrth y de o Gastell-nedd, â 416 o drigolion: gelwir y lle yn Gymraeg yn Llansawel, ac mae’r enw Saesneg yn dod o fferi hynafol dros afon Nedd a fu yno er cyn cof; arbedai marchogion a cherddwyr bellter rhwng Abertawe a dwyrain y sir drwy groesi’r fferi, am geiniog y dyn a cheiniog y ceffyl; daw camlas Castell-nedd i ben yma, a’i glanfeydd mewn lle o’r enw Giant’s Grave; bu plasty Llansawel am genedlaethau yn eiddo ac yn gartref i’r Manseliaid.",
    url=_IA + "topographicaldic11lewi")
CITES[_LMG] = src(
    "Lewis, 1834: Margam", "Lewis, 1834: Margam",
    "Samuel Lewis, A Topographical Dictionary of Wales, vol. 2 (London, 1834), ‘Margam’", *_LWBY,
    "A parish in the hundred of Newcastle, nine miles south-south-east of Neath, with 2902 inhabitants; it was ‘at a very remote period, erected into a bishoprick, which continued for five successions, and then merged in that of Llandaf. Some writers ascribe this to Morgan, or Morcant, son of the renowned King Arthur, who is said to have occasionally resided here’; its original name meant ‘“The Oak Summit,” so called from a noble wood of oak that covers the breast of a mountain, upwards of eight hundred feet in height’; Dugdale and the Annals of Margam ‘both date the foundation in 1147, and attribute it to Robert Earl of Gloucester’; King John exempted the abbey from a levy ‘on account of the hospitality he had received here, on his way to Ireland’; on the top of the mountain the inscribed stone of Bodvoc, ‘and there is another near Eglwys Nunyd (or the Nuns’ church, formerly a convent of nuns, now a farm-house, on the road from Margam to Kenvig), with the inscription, also in Roman capitals, “pvmpeivs carantorivs.”’",
    "Plwyf yng nghantref y Castellnewydd, naw milltir i’r de-de-ddwyrain o Gastell-nedd, â 2902 o drigolion; codwyd esgobaeth yno ers talwm iawn, a barhaodd am bum olyniaeth cyn ymuno ag esgobaeth Llandaf, a phriodola rhai awduron hi i Forgan, neu Forgant, mab y Brenin Arthur enwog, y dywedir iddo fyw yno o bryd i’w gilydd; ystyr ei enw gwreiddiol oedd Copa’r Derw, o goedwig dderw ardderchog ar fron mynydd dros wyth can troedfedd o uchder; mae Dugdale ac Annales de Margan yn dyddio’r sefydlu i 1147 ac yn ei briodoli i Robert, Iarll Caerloyw; esgusododd y Brenin John yr abaty rhag treth am y croeso a gafodd yno ar ei ffordd i Iwerddon; ar ben y mynydd mae carreg arysgrifedig Bodvoc, ac un arall ger Eglwys Nunydd (eglwys y lleianod, cwfaint gynt, ffermdy erbyn hynny, ar y ffordd o Fargam i Gynffig) â’r arysgrif, hithau mewn priflythrennau Rhufeinig, ‘pvmpeivs carantorivs’.",
    url=_IA + "topographicaldic12lewi")
CITES[_GRS] = src(
    "Gray, 1909, pp. 190–192", "Gray, 1909, tt. 190–192", _GRT + ", pp. 190–192", *_GRBY,
    "‘A considerable part of Kenfig borough lies in Margam parish, and in this part is a farm having a name which had long puzzled me — Ty’n-y-seler; on the Ordnance Survey, Ty’n-y-Cellar. It stands on the west side of the Roman road Heol-y-troedwyr, “Soldier’s Lane,” or, as it is now called, Water Street.’ A lease of 1692 by Sir Edward Mansell is of a messuage in the parish of Margam ‘called “The Cellar.” This is Ty’n Seler.’ ‘Here, then, we have the key to the meaning of Ty’n-y-Seler, the farm or homestead assigned to the cellarer of Margam Abbey’; ‘The cellarer was the manager, in fact, of the monastic establishment; he was the purveyor of all foodstuffs for the community’; ‘John de la Warre, cellarer of Margam Abbey, became Abbot in A.D. 1237, and Bishop of Llandaff in A.D. 1253.’ ‘Properly it should be Tyddyn-y-Seler — the homestead of the cellar’.",
    "Yn ôl Gray, mae rhan helaeth o fwrdeistref Cynffig ym mhlwyf Margam, ac yn y rhan honno mae fferm a’i henw wedi’i ddrysu ers tro: Ty’n-y-seler, Ty’n-y-Cellar ar fap yr Arolwg Ordnans. Saif ar ochr orllewinol yr hyn a eilw Gray yn ffordd Rufeinig Heol-y-troedwyr, a elwir bellach yn Water Street. Mae prydles o 1692 gan Syr Edward Mansel yn sôn am dŷ ym mhlwyf Margam o’r enw ‘The Cellar’, sef Ty’n Seler. Yr allwedd i’r enw, meddai, yw’r fferm a neilltuwyd i seleriwr Abaty Margam, rheolwr y fynachlog a fu’n gofalu am fwyd y gymuned; daeth John de la Warre, seleriwr Margam, yn abad yn 1237 ac yn Esgob Llandaf yn 1253. Yn gywir, meddai, Tyddyn-y-Seler yw’r enw, tyddyn y seler.",
    url=_GRU)
CITES[_GRB] = src(
    "Gray, 1909, pp. 306–307", "Gray, 1909, tt. 306–307", _GRT + ", pp. 306–307", *_GRBY,
    "On the trackway across Margam Mountain: ‘On the way, as the road dips down from Heol-y-Moch and in the hollow, is the Carreg Bica, or pointed stone, evidently a direction mark necessary in the dense mists which so often cover the mountain-tops like a pall, impenetrable and bewildering.’ His note: ‘Carreg Bica: I believe this to be Middlecrosse, referred to in the Margam MSS. The pointed-stone; the name originally was probably pointing-stone.’",
    "Ar y llwybr dros Fynydd Margam: wrth i’r ffordd ddisgyn o Heol-y-Moch, yn y pant, mae Carreg Bica, y maen pigfain, a oedd yn ôl Gray yn amlwg yn nod cyfeiriad yn y niwl trwchus sydd mor aml yn gorchuddio copaon y mynyddoedd. Yn ei nodyn mae Gray yn tybio mai dyma’r ‘Middlecrosse’ a enwir yn llawysgrifau Margam, ac mai ‘pointing-stone’, maen yn pwyntio, oedd yr enw yn wreiddiol.",
    url=_GRU)
CITES[_GRW] = src(
    "Gray, 1909, p. 318", "Gray, 1909, t. 318", _GRT + ", p. 318", *_GRBY,
    "Gray gives the Cymraeg name of the road as Heol-y-Troedwyr, ‘the road of the footmen, or infantry’, with the note ‘Called in English, Water Street’; the monks’ leat from Margam ran beside the road past Eglwys Nunydd and Kenfig farms, ‘crossing it eventually at the modern Pont Bwrlac, near Ty’n y-Seler, and falling into the Kenfig river near the castle’.",
    "Mae Gray yn rhoi enw Cymraeg y ffordd fel Heol-y-Troedwyr, ffordd y gwŷr traed, gyda’r nodyn mai Water Street yw ei henw Saesneg; rhedai ffrwd y mynachod o Fargam wrth ochr y ffordd heibio i ffermydd Eglwys Nunydd a Chynffig, gan ei chroesi yn y diwedd ym Mhont Bwrlac ger Ty’n-y-Seler a disgyn i afon Cynffig ger y castell.",
    url=_GRU)


LONG["carreg-bica-and-the-standing-stones-of-neath-and-margam"] = _page([
    ("Between the Tawe and the Kenfig river, in the country of Neath, Briton Ferry and Margam, four standing stones of the Bronze Age are protected by law, and this page tells them together. On the ridge of Mynydd Drumau above Skewen rises Carreg Bica, a slab of sandstone 4.3 metres high. At Pen-rhiw-tyn, Briton Ferry, on a low mound, stands Carreg Hir. In the parish of Cilybebyll, west of Cefncelfi, two smaller stones stand in a marshy field and a field bank. And at Margam, near Kenfig, a broad boulder stands at the farm of Ty’n-y-Cellar.[[cite:" + _ALL + "]]",
     "Rhwng afon Tawe ac afon Cynffig, yng ngwlad Castell-nedd, Llansawel a Margam, mae pedwar maen hir o’r Oes Efydd wedi’u gwarchod gan y gyfraith, ac mae’r dudalen hon yn eu hadrodd gyda’i gilydd. Ar gefnen Mynydd Drumau uwchben Sgiwen cwyd Carreg Bica, slab o dywodfaen 4.3 metr o uchder. Ym Mhen-rhiw-tyn, Llansawel, ar dwmpath isel, saif Carreg Hir. Ym mhlwyf Cilybebyll, i’r gorllewin o Gefncelfi, saif dau faen llai mewn cae corsiog ac mewn clawdd cae. Ac ym Margam, ger Cynffig, saif clogfaen llydan ar fferm Ty’n-y-Cellar.[[cite:" + _ALL + "]]"),
    ("Cadw’s records of the four are short, so their story is told here with the country round them: the parishes that Samuel Lewis described in 1834, the list of the county’s great stones that C. J. Evans drew up in 1908, the town of Neath with its abbey and castle, the ferry over the Neath at Llansawel, and the abbey lands of Margam, where Thomas Gray found the meaning of the name Ty’n-y-Cellar in 1909.[[cite:" + _ALL + "," + _LCX + "," + _EVS + "," + _GRS + "]]",
     "Mae cofnodion Cadw am y pedwar yn fyr, felly adroddir eu hanes yma gyda’r wlad o’u cwmpas: y plwyfi a ddisgrifiodd Samuel Lewis yn 1834, y rhestr o feini mawr y sir a luniodd C. J. Evans yn 1908, tref Castell-nedd a’i habaty a’i chastell, y fferi dros afon Nedd yn Llansawel, a thiroedd abaty Margam, lle cafodd Thomas Gray ystyr yr enw Ty’n-y-Cellar yn 1909.[[cite:" + _ALL + "," + _LCX + "," + _EVS + "," + _GRS + "]]"),
    ("|| Kind | Four scheduled standing-stone monuments, one of them a pair of stones[[cite:" + _ALL + "]]",
     "|| Math | Pedair heneb gofrestredig o feini hirion, ac un ohonynt yn bâr o feini[[cite:" + _ALL + "]]"),
    ("|| Monuments | Carreg Bica Standing Stone, Dyffryn Clydach (GM382); Carreg Hir Standing Stone, Pen-Rhiw-Tyn, Briton Ferry (GM170); Standing Stones 300m West of Cefncelfi, Cilybebyll (GM342); Ty’n-y-Cellar Standing Stone, Margam (GM179)[[cite:" + _ALL + "]]",
     "|| Henebion | Maen Hir Carreg Bica, Dyffryn Clydach (GM382); Maen Hir Carreg Hir, Pen-rhiw-tyn, Llansawel (GM170); Meini Hirion 300m i’r Gorllewin o Gefncelfi, Cilybebyll (GM342); Maen Hir Ty’n-y-Cellar, Margam (GM179)[[cite:" + _ALL + "]]"),
    ("|| Where | Neath Port Talbot: Mynydd Drumau above Skewen; Pen-rhiw-tyn, Briton Ferry; Cefncelfi in Cilybebyll; Ty’n-y-Cellar at Margam, near Kenfig[[cite:" + _ALL + "]]",
     "|| Ble | Castell-nedd Port Talbot: Mynydd Drumau uwchben Sgiwen; Pen-rhiw-tyn, Llansawel; Cefncelfi yng Nghilybebyll; Ty’n-y-Cellar ym Margam, ger Cynffig[[cite:" + _ALL + "]]"),
    ("|| Date | Probably Bronze Age, c. 2300–800 BC (Cadw)[[cite:" + _ALL + "]]",
     "|| Dyddiad | O’r Oes Efydd yn ôl pob tebyg, tua 2300–800 CC (Cadw)[[cite:" + _ALL + "]]"),
    ("|| Tallest | Carreg Bica, 4.3 metres high[[cite:" + _BI + "]]",
     "|| Talaf | Carreg Bica, 4.3 metr o uchder[[cite:" + _BI + "]]"),
    ("|| Recorded | Cadw scheduled monument records; Samuel Lewis (1834); C. J. Evans (1908); Thomas Gray (1909)[[cite:" + _ALL + "," + _LCX + "," + _EVS + "," + _GRS + "]]",
     "|| Cofnodwyd | Cofnodion henebion cofrestredig Cadw; Samuel Lewis (1834); C. J. Evans (1908); Thomas Gray (1909)[[cite:" + _ALL + "," + _LCX + "," + _EVS + "," + _GRS + "]]"),

    ("## Where Are Carreg Bica and the Stones of Neath and Margam?",
     "## Ble Mae Carreg Bica a Meini Castell-nedd a Margam?"),
    ("Carreg Bica, the pin of this page, stands on Mynydd Drumau, the hill that Lewis placed ‘to the north of Neath abbey’. The ruins of Neath Abbey are 1.5 miles to the south-south-east of the stone, and the town of Neath is 2.1 miles to the east-south-east. The burial chamber of Carn Llechart, above Pontardawe, is 4.6 miles to the north-north-west.[[cite:" + _BI + "," + _LCX + "," + _GNA + "," + _CL + "]]",
     "Mae Carreg Bica, pin y dudalen hon, yn sefyll ar Fynydd Drumau, y bryn a osododd Lewis i’r gogledd o Abaty Nedd. Mae adfeilion Abaty Nedd 1.5 milltir i’r de-de-ddwyrain o’r maen, ac mae tref Castell-nedd 2.1 milltir i’r dwyrain-de-ddwyrain. Mae siambr gladdu Carn Llechart, uwchben Pontardawe, 4.6 milltir i’r gogledd-gogledd-orllewin.[[cite:" + _BI + "," + _LCX + "," + _GNA + "," + _CL + "]]"),
    ("The other three lie round it. Carreg Hir is 2.8 miles to the south-south-east, near the mouth of the Neath, 0.7 miles north-north-east of Briton Ferry and 1.5 miles south-south-west of the town of Neath. The two Cefncelfi stones are 2.5 miles to the north-north-east of Carreg Bica, in the parish of Cilybebyll, 3.5 miles north-north-west of Neath. Ty’n-y-Cellar is the farthest, 10.9 miles to the south-south-east, beyond Port Talbot, on the old abbey lands of Margam: it stands 1.6 miles south of the Margam Stones Museum and 0.7 miles north of Kenfig Castle.[[cite:" + _CH + "," + _CF + "," + _TC + "]]",
     "Mae’r tri arall o’i gwmpas. Mae Carreg Hir 2.8 milltir i’r de-de-ddwyrain, ger aber Nedd, 0.7 milltir i’r gogledd-gogledd-ddwyrain o Lansawel ac 1.5 milltir i’r de-de-orllewin o dref Castell-nedd. Mae dau faen Cefncelfi 2.5 milltir i’r gogledd-gogledd-ddwyrain o Garreg Bica, ym mhlwyf Cilybebyll, 3.5 milltir i’r gogledd-gogledd-orllewin o Gastell-nedd. Ty’n-y-Cellar yw’r pellaf, 10.9 milltir i’r de-de-ddwyrain, y tu hwnt i Bort Talbot, ar hen diroedd abaty Margam: saif 1.6 milltir i’r de o Amgueddfa Meini Margam a 0.7 milltir i’r gogledd o Gastell Cynffig.[[cite:" + _CH + "," + _CF + "," + _TC + "]]"),

    ("## Carreg Bica on Mynydd Drumau",
     "## Carreg Bica ar Fynydd Drumau"),
    ("Cadw records Carreg Bica as ‘a monolithic slab of local sandstone’, standing on level ground at 253 metres above the sea on Mynydd Drumau. Its base is rectangular, 1.2 metres by 0.6 metres, and from it the stone rises 4.3 metres ‘to a blunt point’. It is the tallest of the four stones on this page by far.[[cite:" + _BI + "]]",
     "Mae Cadw yn cofnodi Carreg Bica fel slab unfaen o dywodfaen lleol, yn sefyll ar dir gwastad 253 metr uwchben y môr ar Fynydd Drumau. Mae ei waelod yn betryal, 1.2 metr wrth 0.6 metr, ac oddi yno cwyd y maen 4.3 metr i bwynt pŵl. Dyma’r talaf o bell ffordd o’r pedwar maen ar y dudalen hon.[[cite:" + _BI + "]]"),
    ("C. J. Evans, writing The Story of Glamorgan in 1908, put it first in his list of the chief standing stones of the county: ‘Garreg Bica (the Pointed Stone) on Mynydd y Drummau near Skewen, which stands thirteen feet from the ground’.[[cite:" + _EVS + "]]",
     "Rhoddodd C. J. Evans, wrth ysgrifennu The Story of Glamorgan yn 1908, y maen yn gyntaf yn ei restr o brif feini hirion y sir: Carreg Bica, y Maen Pigfain, ar Fynydd Drumau ger Sgiwen, sy’n sefyll, meddai, dair troedfedd ar ddeg o’r ddaear.[[cite:" + _EVS + "]]"),
    ("The stone has more than one name. The Royal Commission’s national record lists it as Carreg Bica, as Maen Bredwan or Maen Bradwen, and as the Hoat Stone, and notes that in 1978 it was serving as a gatepost. Cadw records that a charter of 1203 to William de Braose names the stone as a mark on the boundary between Gower and Glamorgan.[[cite:" + _GQC + "," + _GQB + "]]",
     "Mae gan y maen fwy nag un enw. Mae cofnod cenedlaethol y Comisiwn Brenhinol yn ei restru fel Carreg Bica, fel Maen Bredwan neu Faen Bradwen, ac fel yr Hoat Stone, ac yn nodi ei fod yn 1978 yn gwasanaethu fel postyn giât. Mae Cadw yn cofnodi bod siarter 1203 i William de Braose yn enwi’r maen yn nod ar y ffin rhwng Gŵyr a Morgannwg.[[cite:" + _GQC + "," + _GQB + "]]"),
    ("The hill, its cairns and the Easter story of the stone that goes down to the river Neath to drink are told in full on the page for Mynydd Drumau. Lewis’s account of 1834 shows how long the hilltop has been known for its burials: ‘On the summit of the Drymmeu mountain, to the north of Neath abbey, was formerly a kistvaen, five feet long and four feet wide, in which, on its being opened a few years since, were found a heap of bones, and an ancient [bronze axe], very much corroded’.[[cite:" + _LCX + "]]",
     "Adroddir hanes y bryn, ei garneddau a stori’r Pasg am y maen sy’n mynd i lawr i afon Nedd i yfed yn llawn ar dudalen Mynydd Drumau. Mae disgrifiad Lewis yn 1834 yn dangos ers pa hyd y mae copa’r bryn yn hysbys am ei gladdedigaethau: ar gopa Mynydd Drumau, i’r gogledd o Abaty Nedd, meddai, roedd cistfaen gynt, pum troedfedd o hyd a phedair o led, a phan agorwyd hi ychydig flynyddoedd ynghynt cafwyd ynddi domen o esgyrn a [bwyell efydd] hynafol wedi rhydu’n drwm.[[cite:" + _LCX + "]]"),

    ("## What Does Carreg Bica Mean?",
     "## Beth Yw Ystyr Carreg Bica?"),
    ("Carreg is the everyday Cymraeg (Welsh) word for a stone, and bica is the soft-mutated form of pica, which the University of Wales dictionary gives as ‘pointed, sharp’, a word of the speech of the south, as in ‘carreg bica’, a pointed stone. Evans turned the name into English the same way: ‘the Pointed Stone’. The name describes the stone exactly, a tall slab that narrows to its point.[[cite:" + _CAR + "," + _PICA + "," + _EVS + "," + _BI + "]]",
     "Carreg yw’r gair Cymraeg bob dydd am faen, a bica yw ffurf dreigledig pica, a rydd Geiriadur Prifysgol Cymru fel ‘pigog, llym’, gair o iaith y de, fel yn ‘carreg bica’, maen pigfain. Trodd Evans yr enw i’r Saesneg yr un ffordd: ‘the Pointed Stone’. Mae’r enw’n disgrifio’r maen yn union, slab tal sy’n meinhau i’w bwynt.[[cite:" + _CAR + "," + _PICA + "," + _EVS + "," + _BI + "]]"),
    ("The same name was given to another stone in this country. Thomas Gray, tracing an old trackway across Margam Mountain in 1909, wrote that ‘as the road dips down from Heol-y-Moch and in the hollow, is the Carreg Bica, or pointed stone’, which he took to be ‘evidently a direction mark necessary in the dense mists which so often cover the mountain-tops’. In a note he gave his belief that this Margam stone was the ‘Middlecrosse’ named in the Margam manuscripts. That stone is not one of the four on this page, but it shows that the people of Morgannwg gave the same plain name to more than one tall stone.[[cite:" + _GRB + "]]",
     "Rhoddwyd yr un enw i faen arall yn y wlad hon. Wrth ddilyn hen lwybr dros Fynydd Margam yn 1909, ysgrifennodd Thomas Gray fod Carreg Bica, y maen pigfain, yn sefyll yn y pant wrth i’r ffordd ddisgyn o Heol-y-Moch, a thybiai ef mai nod cyfeiriad ydoedd yn amlwg, yn y niwl trwchus sydd mor aml yn gorchuddio copaon y mynyddoedd. Mewn nodyn rhoddodd ei gred mai’r maen hwn ym Margam oedd y ‘Middlecrosse’ a enwir yn llawysgrifau Margam. Nid yw’r maen hwnnw’n un o’r pedwar ar y dudalen hon, ond mae’n dangos bod pobl Morgannwg wedi rhoi’r un enw plaen i fwy nag un maen tal.[[cite:" + _GRB + "]]"),

    ("## The Parish of Cadoxton and Dyffryn Clydach",
     "## Plwyf Llangatwg Nedd a Dyffryn Clydach"),
    ("Cadw names Carreg Bica’s place as Dyffryn Clydach, and that name is old. In 1834 Lewis listed ‘Dyfryn-Clydach’ among the hamlets of the great parish of Cadoxton, or Llan-Catwg, beside Blaenhonddan, Coed-frank, the two Dylas hamlets, the three hamlets of Neath, and Ynisymond. The parish, he wrote, ‘derives its name from St. Catwg, to whom the church is dedicated, is beautifully situated on the north-western bank of the river Neath, along which it extends for a distance of fifteen miles’.[[cite:" + _BI + "," + _LCX + "]]",
     "Mae Cadw yn enwi lle Carreg Bica yn Ddyffryn Clydach, ac mae’r enw hwnnw’n hen. Yn 1834 rhestrodd Lewis Ddyffryn Clydach ymhlith pentrefannau plwyf mawr Llangatwg Nedd, wrth ochr Blaenhonddan, Coed-ffranc, dau bentrefan Dulais, tri phentrefan Nedd, ac Ynysymwn. Yn ei eiriau ef, mae’r plwyf yn cymryd ei enw o Gatwg Sant, nawddsant yr eglwys, ac yn gorwedd yn hardd ar lan ogledd-orllewinol afon Nedd, gan ymestyn ar ei hyd am bymtheng milltir.[[cite:" + _BI + "," + _LCX + "]]"),
    ("The parish ran, in Lewis’s words, ‘from its entrance into the county at Pont Neath Vaughan to its influx into the sea below Briton Ferry’, and within it, on the western bank of the river, stood Neath Abbey. Cadw records that it was founded in 1130 by Richard de Granville for monks from Savigny, who joined the Cistercians in 1147, and the Tudor traveller John Leland called it, in Lewis’s quotation, ‘the fairest Abbey in all Wales’.[[cite:" + _LCX + "," + _GNA + "]]",
     "Ymestynnai’r plwyf, yn ôl Lewis, o’r man lle daw afon Nedd i’r sir ym Mhontneddfechan hyd at ei haber yn y môr islaw Llansawel, ac ynddo, ar lan orllewinol yr afon, safai Abaty Nedd. Mae Cadw yn cofnodi iddo gael ei sefydlu yn 1130 gan Richard de Granville i fynachod o Savigny, a ymunodd â’r Sistersiaid yn 1147, a galwodd y teithiwr Tuduraidd John Leland ef, yn nyfyniad Lewis, yr abaty tecaf yng Nghymru gyfan.[[cite:" + _LCX + "," + _GNA + "]]"),
    ("Evans’s list of 1908 holds another stone in this country that he does not name: ‘one near Neath Abbey which is marked with a cross’. He gives no more than that, and no Cadw record on this page matches it, but it shows that the country round the abbey kept more than one old stone in his day.[[cite:" + _EVS + "]]",
     "Mae rhestr Evans yn 1908 yn cynnwys maen arall yn y wlad hon nad yw’n ei enwi: un ger Abaty Nedd sydd wedi’i nodi â chroes. Nid yw’n rhoi mwy na hynny, ac nid oes cofnod gan Cadw ar y dudalen hon sy’n cyfateb iddo, ond mae’n dangos bod y wlad o gwmpas yr abaty yn cadw mwy nag un hen faen yn ei ddydd ef.[[cite:" + _EVS + "]]"),

    ("## Carreg Hir at Pen-rhiw-tyn",
     "## Carreg Hir ym Mhen-rhiw-tyn"),
    ("Carreg Hir, the long stone, stands at Pen-rhiw-tyn, Briton Ferry. Hir, in the University of Wales dictionary, is ‘long, tall’, the same word that gives maen hir, the standing stone. Cadw records ‘a boulder of Pennant sandstone’, 2.8 metres high, 1.7 metres wide and 0.8 metres thick, and notes that ‘it is situated on top of a low mound’.[[cite:" + _CH + "," + _HIR + "," + _MAEN + "]]",
     "Mae Carreg Hir yn sefyll ym Mhen-rhiw-tyn, Llansawel. Ystyr hir, yng Ngeiriadur Prifysgol Cymru, yw o hyd mawr neu dal, a’r un gair sy’n rhoi maen hir, y garreg ar ei sefyll. Mae Cadw yn cofnodi clogfaen o dywodfaen Pennant, 2.8 metr o uchder, 1.7 metr o led a 0.8 metr o drwch, ac yn nodi ei fod yn sefyll ar ben twmpath isel.[[cite:" + _CH + "," + _HIR + "," + _MAEN + "]]"),
    ("It is the second tallest of the four, a broad, heavy stone rather than a slender one: wider than Carreg Bica at the base, but only two thirds of its height. Of the four, it is the only one that Cadw records on a mound.[[cite:" + _CH + "," + _BI + "]]",
     "Dyma’r ail dalaf o’r pedwar, maen llydan, trwm yn hytrach nag un main: lletach na Charreg Bica wrth ei fôn, ond dim ond dwy ran o dair o’i uchder. O’r pedwar, dyma’r unig un y mae Cadw yn ei gofnodi ar dwmpath.[[cite:" + _CH + "," + _BI + "]]"),
    ("Evans’s list of 1908 ends with ‘one in a field near Briton Ferry’. He does not name it or say where the field lay, so it is given here as his record. The stone at Pen-rhiw-tyn is 0.7 miles from Briton Ferry and 1.3 miles from the ruins of Neath Abbey, between the two.[[cite:" + _EVS + "," + _CH + "]]",
     "Daw rhestr Evans yn 1908 i ben gydag un mewn cae ger Llansawel. Nid yw’n ei enwi nac yn dweud ble roedd y cae, felly fe’i rhoddir yma fel ei gofnod ef. Mae’r maen ym Mhen-rhiw-tyn 0.7 milltir o Lansawel ac 1.3 milltir o adfeilion Abaty Nedd, rhwng y ddau.[[cite:" + _EVS + "," + _CH + "]]"),

    ("## Briton Ferry, or Llansawel",
     "## Llansawel"),
    ("Below the stone lies the mouth of the Neath. Lewis wrote in 1834 that the place, ‘called in the Welsh language Llansawyl, derives its name from an ancient ferry over the river Neath, established here from time immemorial’. The Cymraeg name is the church of Sawyl; the English name is the ferry.[[cite:" + _LBF + "]]",
     "Islaw’r maen mae aber Nedd. Ysgrifennodd Lewis yn 1834 mai Llansawel yw enw Cymraeg y lle, ac mai o fferi hynafol dros afon Nedd, a fu yno er cyn cof, y daw’r enw Saesneg. Eglwys Sawyl yw’r enw Cymraeg; y fferi yw’r enw Saesneg.[[cite:" + _LBF + "]]"),
    ("The ferry was still working in Lewis’s day. ‘persons on horseback and on foot’, he wrote, ‘save this distance between Swansea and the eastern part of the county by crossing Briton Ferry, the fare of which is one penny for each man and the same for each horse.’ The Neath canal ended here, with its wharfs ‘at a place called Giant’s Grave’, and the mansion of Briton Ferry had been for many generations the home of the Mansels.[[cite:" + _LBF + "]]",
     "Roedd y fferi’n dal i weithio yn nydd Lewis. Yn ei eiriau ef, arbedai marchogion a cherddwyr y pellter rhwng Abertawe a dwyrain y sir drwy groesi’r fferi yn Llansawel, am geiniog y dyn a cheiniog y ceffyl. Deuai camlas Castell-nedd i ben yma, a’i glanfeydd mewn lle o’r enw Giant’s Grave, a bu plasty Llansawel am genedlaethau yn gartref i’r Manseliaid.[[cite:" + _LBF + "]]"),

    ("## Neath Below the Stones",
     "## Castell-nedd islaw’r Meini"),
    ("Carreg Bica and Carreg Hir stand on either side of the town of Neath, 2.1 and 1.5 miles from it. Evans gave Neath as the Nidum of the Romans and wrote that ‘From Nidum ran the Roman road Sarn Helen’. Neath Castle, he wrote, ‘stood on low ground near the river, on the left bank’, and ‘In 1231, during Llewelyn ab Iorwerth’s expedition against the English, it was taken and burnt.’[[cite:" + _EVC + "]]",
     "Saif Carreg Bica a Charreg Hir bob ochr i dref Castell-nedd, 2.1 ac 1.5 milltir ohoni. Rhoddodd Evans Gastell-nedd fel Nidum y Rhufeiniaid, gan ysgrifennu mai o Nidum yr âi’r ffordd Rufeinig Sarn Helen. Safai Castell Castell-nedd, meddai, ar dir isel ger yr afon, ar y lan chwith, ac yn 1231, yn ystod ymgyrch Llywelyn ab Iorwerth yn erbyn y Saeson, fe’i cipiwyd a’i losgi.[[cite:" + _EVC + "]]"),
    ("Evans also printed an older description of the district, headed ‘Neath in 1835’, which gives the country of these stones as it looked then: ‘Towards the north, looking from Neath, the broad top of March Howell towers above all the surrounding hills; and, southward, the view is bounded by two lofty eminences called the Foel and Mynydd y Gaer.’ The same writer noted that ‘the hard sandstone of the coal formation affords cheap and durable material for building’.[[cite:" + _EVN + "]]",
     "Argraffodd Evans hefyd ddisgrifiad hŷn o’r ardal, dan y pennawd ‘Neath in 1835’, sy’n dangos gwlad y meini hyn fel yr oedd bryd hynny: o edrych tua’r gogledd o Gastell-nedd, mae copa llydan Mynydd Marchywel yn codi uwchlaw’r holl fryniau o’i gwmpas, a thua’r de mae dau fryn uchel, y Foel a Mynydd y Gaer, yn cau’r olygfa. Nododd yr un awdur fod tywodfaen caled y glo yn rhoi defnydd adeiladu rhad a pharhaol.[[cite:" + _EVN + "]]"),
    ("Three of the four stones on this page are of sandstone. Cadw records Carreg Bica as local sandstone, and Carreg Hir and both stones at Cefncelfi as Pennant sandstone. The builders of the Bronze Age raised them from the rock of their own hills.[[cite:" + _BI + "," + _CH + "," + _CF + "]]",
     "Mae tri o’r pedwar maen ar y dudalen hon o dywodfaen. Mae Cadw yn cofnodi Carreg Bica fel tywodfaen lleol, a Charreg Hir a’r ddau faen yng Nghefncelfi fel tywodfaen Pennant. Cododd adeiladwyr yr Oes Efydd hwy o graig eu bryniau eu hunain.[[cite:" + _BI + "," + _CH + "," + _CF + "]]"),

    ("## The Two Stones West of Cefncelfi",
     "## Y Ddau Faen i’r Gorllewin o Gefncelfi"),
    ("North of Neath, in the parish of Cilybebyll, two standing stones lie about 300 metres west of the farm of Cefncelfi, and Cadw schedules them together. Both are of Pennant sandstone. The southern stone, which Cadw calls Stone A, ‘stands in a marshy field known as Cae’refail’ and measures 0.6 metres by 0.45 metres. The northern stone, Stone B, ‘is embedded within a field boundary’ and measures 0.8 metres by 0.5 metres.[[cite:" + _CF + "]]",
     "I’r gogledd o Gastell-nedd, ym mhlwyf Cilybebyll, mae dau faen hir tua 300 metr i’r gorllewin o fferm Cefncelfi, ac mae Cadw yn eu cofrestru gyda’i gilydd. Mae’r ddau o dywodfaen Pennant. Saif y maen deheuol, a eilw Cadw yn Faen A, mewn cae corsiog o’r enw Cae’refail, ac mae’n mesur 0.6 metr wrth 0.45 metr. Mae’r maen gogleddol, Maen B, wedi’i gau yn rhan o glawdd cae, ac mae’n mesur 0.8 metr wrth 0.5 metr.[[cite:" + _CF + "]]"),
    ("These are the smallest of the stones on this page by the sizes Cadw gives. One stands in a field that carries its own Cymraeg name, Cae’refail, and the other is set within a field boundary. Cadw counts both as one scheduled monument, the only pair among the four.[[cite:" + _CF + "]]",
     "Dyma’r lleiaf o’r meini ar y dudalen hon yn ôl mesuriadau Cadw. Saif un mewn cae sy’n dwyn ei enw Cymraeg ei hun, Cae’refail, ac mae’r llall wedi’i osod mewn clawdd cae. Mae Cadw yn cyfrif y ddau yn un heneb gofrestredig, yr unig bâr ymhlith y pedwar.[[cite:" + _CF + "]]"),
    ("Lewis described the parish in 1834. Its name, he wrote, ‘signifies “the retreat of the tents”’, and it ‘is situated in a pleasant glen, opening at its southern extremity into the Vale of Neath, and is separated from the parish of Llanguicke by the river Tawy’, crossed by the one-arched bridge of Pontardawe.[[cite:" + _LK + "]]",
     "Disgrifiodd Lewis y plwyf yn 1834. Ystyr ei enw, meddai, yw ‘encil y pebyll’, ac mae’n gorwedd mewn glyn dymunol sy’n agor yn ei ben deheuol i Gwm Nedd, ac wedi’i wahanu oddi wrth blwyf Llan-giwg gan afon Tawe, a groesir gan bont unfwa Pontardawe.[[cite:" + _LK + "]]"),
    ("The same parish holds older monuments too. Lewis recorded that ‘On the hill called March Hywel are several tumuli’, and that in one of them an urn of unbaked clay was found, holding ashes, bones and charcoal: the March Howell of the description of 1835, the broad hill north of Neath. And in Cilybebyll stands the Neolithic burial chamber of Pen-yr-Alltwen, raised by the first farmers long before the standing stones, and told with Carn Llechart on its own page.[[cite:" + _LK + "," + _EVN + "," + _PA + "]]",
     "Mae henebion hŷn yn yr un plwyf hefyd. Cofnododd Lewis fod sawl twmpath ar y bryn a elwir Marchywel, a bod wrn o glai heb ei grasu wedi’i chael yn un ohonynt, yn dal lludw, esgyrn a golosg: Mynydd Marchywel disgrifiad 1835, y bryn llydan i’r gogledd o Gastell-nedd. Ac yng Nghilybebyll saif siambr gladdu Neolithig Pen-yr-Alltwen, a godwyd gan y ffermwyr cyntaf ymhell cyn y meini hirion, ac a adroddir gyda Charn Llechart ar ei thudalen ei hun.[[cite:" + _LK + "," + _EVN + "," + _PA + "]]"),

    ("## Ty’n-y-Cellar at Margam",
     "## Ty’n-y-Cellar ym Margam"),
    ("The fourth stone stands far to the south, between Margam and Kenfig. Cadw records ‘an undressed boulder of approximately rectangular section’. It measures 1.4 metres long by 0.9 metres at the base, widening to 1.6 metres long at a height of 0.7 metres, so that it grows broader as it rises. Its top slopes from 2.5 metres high at the south-east to 2.1 metres at the north-west.[[cite:" + _TC + "]]",
     "Saif y pedwerydd maen ymhell i’r de, rhwng Margam a Chynffig. Mae Cadw yn cofnodi clogfaen heb ei naddu, o drawstoriad go betryal. Mae’n 1.4 metr o hyd wrth 0.9 metr wrth ei fôn, gan ledu i 1.6 metr o hyd ar uchder o 0.7 metr, fel ei fod yn lletach wrth godi. Mae ei frig yn goleddu o 2.5 metr o uchder yn y de-ddwyrain i 2.1 metr yn y gogledd-orllewin.[[cite:" + _TC + "]]"),
    ("!! mon-tyn-y-cellar-stone", "!! mon-tyn-y-cellar-stone"),
    ("The stone takes its name from the farm, and the farm’s name has its own history. Thomas Gray, the historian of Kenfig, wrote in 1909: ‘A considerable part of Kenfig borough lies in Margam parish, and in this part is a farm having a name which had long puzzled me — Ty’n-y-seler; on the Ordnance Survey, Ty’n-y-Cellar.’[[cite:" + _GRS + "]]",
     "Mae’r maen yn cymryd ei enw o’r fferm, ac mae gan enw’r fferm ei hanes ei hun. Ysgrifennodd Thomas Gray, hanesydd Cynffig, yn 1909 fod rhan helaeth o fwrdeistref Cynffig ym mhlwyf Margam, ac yn y rhan honno fferm a’i henw wedi’i ddrysu ers tro: Ty’n-y-seler, neu Ty’n-y-Cellar ar fap yr Arolwg Ordnans.[[cite:" + _GRS + "]]"),
    ("Gray found the answer in the old Margam deeds. A lease of 1692 by Sir Edward Mansell was of a house in the parish of Margam ‘called “The Cellar.” This is Ty’n Seler.’ ‘Here, then,’ Gray wrote, ‘we have the key to the meaning of Ty’n-y-Seler, the farm or homestead assigned to the cellarer of Margam Abbey’. Properly, he wrote, the name ‘should be Tyddyn-y-Seler — the homestead of the cellar’. Tyddyn, in the University of Wales dictionary, is a homestead, smallholding or small farm.[[cite:" + _GRS + "," + _TYD + "]]",
     "Cafodd Gray yr ateb yn hen weithredoedd Margam. Roedd prydles o 1692 gan Syr Edward Mansel yn ymwneud â thŷ ym mhlwyf Margam o’r enw ‘The Cellar’, sef Ty’n Seler. Yma, meddai Gray, mae’r allwedd i ystyr Ty’n-y-Seler: y fferm a neilltuwyd i seleriwr Abaty Margam. Yn gywir, meddai, Tyddyn-y-Seler yw’r enw, tyddyn y seler. Ystyr tyddyn, yng Ngeiriadur Prifysgol Cymru, yw ffermdy ynghyd â thir, daliad llai na fferm, crofft.[[cite:" + _GRS + "," + _TYD + "]]"),
    ("The cellarer was no small officer. ‘The cellarer was the manager, in fact, of the monastic establishment’, Gray wrote; ‘he was the purveyor of all foodstuffs for the community’. One cellarer of Margam rose high: ‘John de la Warre, cellarer of Margam Abbey, became Abbot in A.D. 1237, and Bishop of Llandaff in A.D. 1253.’ The stone at Ty’n-y-Cellar stands on land that Gray tied to that office of Margam Abbey.[[cite:" + _GRS + "]]",
     "Nid swyddog bach oedd y seleriwr. Yn ôl Gray, ef mewn gwirionedd oedd rheolwr y fynachlog, a fu’n gofalu am holl fwyd y gymuned. Cododd un seleriwr o Fargam yn uchel: daeth John de la Warre, seleriwr Abaty Margam, yn abad yn 1237 ac yn Esgob Llandaf yn 1253. Saif y maen yn Nhy’n-y-Cellar ar dir a gysylltodd Gray â’r swydd honno yn Abaty Margam.[[cite:" + _GRS + "]]"),
    ("Gray placed the farm ‘on the west side of the Roman road Heol-y-troedwyr, “Soldier’s Lane,” or, as it is now called, Water Street’. He gave the Cymraeg name as ‘the road of the footmen, or infantry’, and wrote that the monks’ water channel from Margam ran beside it, crossing it ‘at the modern Pont Bwrlac, near Ty’n y-Seler, and falling into the Kenfig river near the castle’.[[cite:" + _GRS + "," + _GRW + "]]",
     "Gosododd Gray y fferm ar ochr orllewinol yr hyn a eilw ef yn ffordd Rufeinig Heol-y-troedwyr, a elwir bellach yn Water Street. Rhoddodd ystyr yr enw Cymraeg fel ffordd y gwŷr traed, ac ysgrifennodd fod ffrwd ddŵr y mynachod o Fargam yn rhedeg wrth ei hochr, gan ei chroesi ym Mhont Bwrlac ger Ty’n-y-Seler a disgyn i afon Cynffig ger y castell.[[cite:" + _GRS + "," + _GRW + "]]"),
    ("Evans, the year before, had listed among the chief standing stones of Glamorgan ‘a huge one in a field called Water Street at Margam’. He named no farm, so his stone is given here in his own words, beside Gray’s account of the farm of Ty’n-y-Cellar on Water Street.[[cite:" + _EVS + "," + _GRS + "]]",
     "Y flwyddyn gynt, roedd Evans wedi rhestru ymhlith prif feini hirion Morgannwg un anferth mewn cae o’r enw Water Street ym Margam. Nid enwodd fferm, felly rhoddir ei faen yma yn ei eiriau ei hun, wrth ochr disgrifiad Gray o fferm Ty’n-y-Cellar ar Water Street.[[cite:" + _EVS + "," + _GRS + "]]"),

    ("## Margam, the Oak Summit",
     "## Margam, Copa’r Derw"),
    ("Margam’s Christian story is old. Lewis wrote in 1834 that it was ‘at a very remote period, erected into a bishoprick, which continued for five successions, and then merged in that of Llandaf’, and that ‘Some writers ascribe this to Morgan, or Morcant, son of the renowned King Arthur, who is said to have occasionally resided here’. Its original name, he wrote, meant ‘“The Oak Summit,” so called from a noble wood of oak that covers the breast of a mountain, upwards of eight hundred feet in height’.[[cite:" + _LMG + "]]",
     "Mae hanes Cristnogol Margam yn hen. Ysgrifennodd Lewis yn 1834 i esgobaeth gael ei chodi yno ers talwm iawn, a barhaodd am bum olyniaeth cyn ymuno ag esgobaeth Llandaf, a bod rhai awduron yn ei phriodoli i Forgan, neu Forgant, mab y Brenin Arthur enwog, y dywedir iddo fyw yno o bryd i’w gilydd. Ystyr ei enw gwreiddiol, meddai, oedd Copa’r Derw, o goedwig dderw ardderchog sy’n gorchuddio bron mynydd dros wyth can troedfedd o uchder.[[cite:" + _LMG + "]]"),
    ("The abbey came later. Lewis gave the date that Dugdale and the Annals of Margam agree on: they ‘both date the foundation in 1147, and attribute it to Robert Earl of Gloucester’. Its monks were known for their welcome: when King John raised a levy from the Cistercian houses, Lewis wrote, Margam was exempted ‘on account of the hospitality he had received here, on his way to Ireland’.[[cite:" + _LMG + "]]",
     "Daeth yr abaty yn ddiweddarach. Rhoddodd Lewis y dyddiad y mae Dugdale ac Annales de Margan yn cytuno arno: mae’r ddau’n dyddio’r sefydlu i 1147 ac yn ei briodoli i Robert, Iarll Caerloyw. Roedd ei fynachod yn enwog am eu croeso: pan gododd y Brenin John dreth ar dai’r Sistersiaid, meddai Lewis, esgusodwyd Margam oherwydd y croeso a gafodd yno ar ei ffordd i Iwerddon.[[cite:" + _LMG + "]]"),
    ("The country round Ty’n-y-Cellar keeps the inscribed stones of the early Britons too. Lewis recorded the stone of Bodvoc on the top of the mountain, ‘and there is another near Eglwys Nunyd (or the Nuns’ church, formerly a convent of nuns, now a farm-house, on the road from Margam to Kenvig), with the inscription, also in Roman capitals, “pvmpeivs carantorivs.”’ Today the Margam Stones Museum keeps nearly thirty inscribed stones and crosses, some from the 500s, among them the Cross of Cynfelin.[[cite:" + _LMG + "," + _MM + "]]",
     "Mae’r wlad o gwmpas Ty’n-y-Cellar yn cadw meini arysgrifedig y Brythoniaid cynnar hefyd. Cofnododd Lewis garreg Bodvoc ar ben y mynydd, ac un arall ger Eglwys Nunydd (eglwys y lleianod, cwfaint gynt, ffermdy erbyn ei ddydd ef, ar y ffordd o Fargam i Gynffig), â’r arysgrif, hithau mewn priflythrennau Rhufeinig, ‘pvmpeivs carantorivs’. Heddiw mae Amgueddfa Meini Margam yn cadw bron i ddeg ar hugain o feini a chroesau arysgrifedig, rhai o’r 500au, yn eu plith Groes Cynfelin.[[cite:" + _LMG + "," + _MM + "]]"),
    ("So the stone at Ty’n-y-Cellar stands in a country of many ages: a boulder of the Bronze Age, on land that Gray tied to the cellarer of a Cistercian abbey, beside the road that Gray called Heol-y-troedwyr, 0.7 miles from Kenfig Castle.[[cite:" + _TC + "," + _GRS + "]]",
     "Felly saif y maen yn Nhy’n-y-Cellar mewn gwlad o lawer oes: clogfaen o’r Oes Efydd, ar dir a gysylltodd Gray â seleriwr abaty Sistersaidd, wrth y ffordd a alwodd Gray yn Heol-y-troedwyr, 0.7 milltir o Gastell Cynffig.[[cite:" + _TC + "," + _GRS + "]]"),

    ("## How Old Are the Stones?",
     "## Pa mor Hen Yw’r Meini?"),
    ("Cadw dates all four the same way: each ‘probably dates to the Bronze Age (c. 2300 - 800 BC)’. No dig at any of them is recorded in their Cadw texts, and Cadw’s ‘probably’ stays with every date.[[cite:" + _ALL + "]]",
     "Mae Cadw yn dyddio’r pedwar yn yr un ffordd: pob un o’r Oes Efydd yn ôl pob tebyg, tua 2300–800 CC. Nid oes cloddio yn unrhyw un ohonynt yn eu cofnodion gan Cadw, ac mae ‘yn ôl pob tebyg’ Cadw yn aros gyda phob dyddiad.[[cite:" + _ALL + "]]"),
    ("Evans wrote of the meini hirion of Glamorgan that ‘It is difficult to say for what purpose they were erected. Some say they mark the burial place of some great Briton, others that they mark some great event, and yet others say that they served as landmarks or boundary stones.’ Carreg Bica, at least, served the last of these in the Middle Ages, when the charter of 1203 named it as a mark on the bounds of Gower.[[cite:" + _EVS + "," + _GQB + "]]",
     "Ysgrifennodd Evans am feini hirion Morgannwg ei bod yn anodd dweud i ba bwrpas y codwyd hwy: dywed rhai eu bod yn nodi bedd rhyw Frython mawr, eraill eu bod yn nodi rhyw ddigwyddiad mawr, ac eraill eto mai nodau tir neu feini terfyn oeddent. Gwasanaethodd Carreg Bica o leiaf y diben olaf yn yr Oesoedd Canol, pan enwodd siarter 1203 hi’n nod ar ffiniau Gŵyr.[[cite:" + _EVS + "," + _GQB + "]]"),

    ("## The Stones of Morgannwg",
     "## Meini Morgannwg"),
    ("These four belong to a larger company. Evans’s list of 1908 named, beside Carreg Bica, the Water Street stone and the Briton Ferry stone, ‘y Maen Hir on Cefn Gelligaer’, and added that ‘Many other examples of less size are scattered over the county, particularly in Gower’. The cup-marked stone of Maen Cattwg at Gelligaer is told on its own page, and recent surveys of the summits of Mynydd Drumau and the hills round about have found cup-marked stones and the signs of a ritual landscape at least 4,000 years old across the Neath valley.[[cite:" + _EVS + "," + _MC + "," + _GRA + "]]",
     "Mae’r pedwar hyn yn perthyn i gwmni mwy. Enwodd rhestr Evans yn 1908, wrth ochr Carreg Bica, faen Water Street a maen Llansawel, ‘y Maen Hir ar Gefn Gelli-gaer’, gan ychwanegu bod llawer o enghreifftiau llai wedi’u gwasgaru dros y sir, yn enwedig yng Ngŵyr. Adroddir hanes maen cwpanau Maen Cattwg yng Ngelli-gaer ar ei dudalen ei hun, ac mae arolygon diweddar o gopaon Mynydd Drumau a’r bryniau o’u cwmpas wedi cael meini â phantiau cwpan ac arwyddion tirwedd ddefodol o leiaf 4,000 oed ar draws cwm Nedd.[[cite:" + _EVS + "," + _MC + "," + _GRA + "]]"),
    ("The older tombs of the first farmers stand among them: the Carn Llechart tomb above the Tawe is 4.6 miles from Carreg Bica and 3.4 miles from the Cefncelfi stones, and the Pen-yr-Alltwen tomb stands in Cilybebyll. Farther off, in Brycheiniog, stands Maen Llia, another tall standing stone that Cadw dates probably to the Bronze Age, told on its own page on this site.[[cite:" + _CL + "," + _PA + "," + _LLIA + "]]",
     "Mae beddrodau hŷn y ffermwyr cyntaf yn sefyll yn eu plith: mae beddrod Carn Llechart uwchben Tawe 4.6 milltir o Garreg Bica a 3.4 milltir o feini Cefncelfi, ac mae beddrod Pen-yr-Alltwen yn sefyll yng Nghilybebyll. Ymhellach, ym Mrycheiniog, saif Maen Llia, maen hir tal arall y mae Cadw yn ei ddyddio i’r Oes Efydd yn ôl pob tebyg, a adroddir ar ei dudalen ei hun ar y wefan hon.[[cite:" + _CL + "," + _PA + "," + _LLIA + "]]"),

    ("## Carreg Bica and the Stones of Neath and Margam Today",
     "## Carreg Bica a Meini Castell-nedd a Margam Heddiw"),
    ("From the ridge of Mynydd Drumau to the abbey fields of Margam, these four monuments mark the Neath country and Margam. Their builders raised a tall pointed slab of local sandstone on the hill above Skewen, a broad boulder of Pennant sandstone on a mound near the mouth of the Neath, two smaller stones in the parish of Cilybebyll, and a heavy boulder by Kenfig. Long after them the monks of Neath and Margam farmed the land below, a charter of 1203 took Carreg Bica as a mark on the bounds of Gower, the people of Llansawel crossed the river by the ferry, and the homestead of Margam’s cellarer gave its name to the farm of Ty’n-y-Cellar, and the farm to the stone. The Cymry named the tallest of them in their own tongue, Carreg Bica, the pointed stone, and the four still stand, each in its own place: on the ridge, on the mound, in the marshy field and the field bank, and beside the old road to Kenfig.[[cite:" + _ALL + "," + _GQB + "," + _LBF + "," + _GRS + "," + _PICA + "]]",
     "O gefnen Mynydd Drumau i gaeau abaty Margam, mae’r pedair heneb hyn yn nodi gwlad Nedd a Margam. Cododd eu hadeiladwyr slab tal pigfain o dywodfaen lleol ar y bryn uwchben Sgiwen, clogfaen llydan o dywodfaen Pennant ar dwmpath ger aber Nedd, dau faen llai ym mhlwyf Cilybebyll, a chlogfaen trwm ger Cynffig. Ymhell ar eu hôl bu mynachod Nedd a Margam yn ffermio’r tir islaw, cymerodd siarter 1203 Garreg Bica yn nod ar ffiniau Gŵyr, croesodd pobl Llansawel yr afon ar y fferi, a rhoddodd tyddyn seleriwr Margam ei enw i fferm Ty’n-y-Cellar, a’r fferm i’r maen. Enwodd y Cymry’r talaf ohonynt yn eu hiaith eu hunain, Carreg Bica, y maen pigfain, ac mae’r pedwar yn dal i sefyll, pob un yn ei le ei hun: ar y gefnen, ar y twmpath, yn y cae corsiog ac yn y clawdd, ac wrth yr hen ffordd i Gynffig.[[cite:" + _ALL + "," + _GQB + "," + _LBF + "," + _GRS + "," + _PICA + "]]"),

    ("-> place-drumau.html | Mynydd Drumau",
     "-> place-drumau.html | Mynydd Drumau"),
    ("-> place-neathabbey.html | Neath Abbey",
     "-> place-neathabbey.html | Abaty Nedd"),
    ("-> place-neath-castle.html | Neath Castle",
     "-> place-neath-castle.html | Castell Castell-nedd"),
    ("-> town-neath.html | Neath (town)",
     "-> town-neath.html | Castell-nedd (tref)"),
    ("-> town-briton-ferry.html | Briton Ferry",
     "-> town-briton-ferry.html | Llansawel"),
    ("-> town-pontardawe.html | Pontardawe",
     "-> town-pontardawe.html | Pontardawe"),
    ("-> place-carn-llechart-and-pen-yr-alltwen.html | Carn Llechart and Pen-yr-Alltwen: Tombs Above the Tawe",
     "-> place-carn-llechart-and-pen-yr-alltwen.html | Carn Llechart a Phen-yr-Alltwen: Beddrodau uwchben Tawe"),
    ("-> place-margam.html | Margam Stones",
     "-> place-margam.html | Meini Margam"),
    ("-> place-margam-castle.html | Margam Castle",
     "-> place-margam-castle.html | Castell Margam"),
    ("-> town-margam.html | Margam (village)",
     "-> town-margam.html | Margam (pentref)"),
    ("-> place-kenfig-castle.html | Kenfig Castle",
     "-> place-kenfig-castle.html | Castell Cynffig"),
    ("-> story-kenfig-under-the-sand.html | Kenfig: the Town Under the Sand",
     "-> story-kenfig-under-the-sand.html | Cynffig: y Dref dan y Tywod"),
    ("-> town-port-talbot.html | Port Talbot",
     "-> town-port-talbot.html | Port Talbot"),
    ("-> place-maen-cattwg-and-the-cup-marked-stones-of-glamorgan.html | Maen Cattwg and the Cup-Marked Stones of Glamorgan",
     "-> place-maen-cattwg-and-the-cup-marked-stones-of-glamorgan.html | Maen Cattwg a Meini Cwpanog Morgannwg"),
    ("-> place-maen-llia-standing-stone.html | Maen Llia Standing Stone",
     "-> place-maen-llia-standing-stone.html | Maen Hir Maen Llia"),
    ("-> story-stones.html | The Standing Stones of Wales",
     "-> story-stones.html | Meini Hirion Cymru"),
    ("-> place-carved-stones-of-court-herbert-llanmihangel-and-tarren-deusant.html | Carved Stones of Court Herbert, Llanmihangel and Tarren Deusant",
     "-> place-carved-stones-of-court-herbert-llanmihangel-and-tarren-deusant.html | Cerrig Cerfiedig Court Herbert, Llanfihangel a Tharren Deusant"),
])

PLACES = [
    ("carreg-bica-and-the-standing-stones-of-neath-and-margam", "Carreg Bica and the Standing Stones of Neath and Margam", "Carreg Bica a Meini Hirion Castell-nedd a Margam", "ancient", 51.67939, -3.84571,
     "Bronze Age", "stone", "",
     "Four Bronze Age standing-stone sites of the Neath and Margam country: Carreg Bica on Mynydd Drumau, Carreg Hir at Briton Ferry, the pair west of Cefncelfi in Cilybebyll, and the stone at Ty’n-y-Cellar near Kenfig.",
     "Pedwar safle meini hirion o’r Oes Efydd yng ngwlad Castell-nedd a Margam: Carreg Bica ar Fynydd Drumau, Carreg Hir yn Llansawel, y pâr i’r gorllewin o Gefncelfi yng Nghilybebyll, a’r maen yn Nhy’n-y-Cellar ger Cynffig."),
]

PHOTOS = {
 'carreg-bica-and-the-standing-stones-of-neath-and-margam': ('Carreg Bica Standing Stone - geograph.org.uk - 3363270.jpg', 'Carreg Bica, the tall standing stone on Mynydd Drumau above Neath', 'Carreg Bica, y maen hir tal ar Fynydd Drumau uwchben Castell-nedd', "Rude Health, CC BY-SA 2.0"),
}
