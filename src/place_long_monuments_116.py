"""The fuller place pages, monuments of Wales, batch 48, part 116 (src/place_long.py explains the format; it takes every
file's LONG, whatever its era): ONE shared page for six scheduled medieval churchyard crosses of Gwent Uwch Coed, east
and south of Abergavenny: St Cadoc's, Llangattock Lingoed (MM319, community of Grosmont); St James's, Llanvetherine
(MM317, community of Grosmont); St Mabli's, Llanvapley (MM318, community of Llanarth); St Faith's, Llanfoist (MM306,
community of Llanfoist Fawr); St Mary's, Llanfair Kilgeddin (MM326, community of Llanover); St Peter's, Bryngwyn (MM323,
community of Llanarth).
Page id "churchyard-crosses-of-llanvetherine-llanvapley-and-llanfoist", pinned at the Llanvetherine cross (MM317).
Written from Cadw's scheduled-monument records (Cadw's text as reproduced by AncientMonuments.uk under the Open
Government Licence; taken from /tmp/mon/research/night48.md because Cadw and Coflein are blocked from the cloud) and
printed accounts read on the Internet Archive, every page number checked on the page image or the printed index:
Elizabeth Harcourt Mitchell, The Crosses of Monmouthshire (Newport, 1893), p. 5 (her thanks), p. 7 (Llanfoist,
Llangattock Lingoed), p. 8 (Llanvapley, Llanvetherine), p. 10 (Bryngwyn), p. 11 (Llanvair Kilgedin); William Coxe, An
Historical Tour in Monmouthshire (London, 1801), p. 43 (the canal to Llanfoist), p. 160 (Lanvair Kilgeden), p. 164 (the
Blorenge and Upper Llanfoist), p. 283 (the two roads from Abergavenny to Monmouth), pp. 327-328 (White Castle); Samuel
Lewis, A Topographical Dictionary of England, 7th edition (London, 1848), vol. 1 'Bryngwyn' and vol. 3 'Llanfoist',
'Llangattock-Llingoed', 'Llanvair-Kilgidin', 'Llanvapley' and 'Llanvetherine'; S. Baring-Gould and J. Fisher, The Lives
of the British Saints, vol. 3 (London, 1911), p. 20 (S. Ffwyst) and p. 390 (S. Mable).
Site keys reused: sp-gwytherin-lbs and sp-gwytherin-llandaf (src/saintpages_03e.py), f10a-cadw-llanvetherine
(src/five_b10a.py), m114-lbs-cadoc (src/place_long_monuments_114.py), m101-mitchell-intro, m113-coxe-intro
(src/place_long_monuments_113.py), g55-bbcarts-acor and g76-cadw-blaenavon (the Blaenavon iron and the Llanfoist canal
line, src/five_b12b.py).
Care taken: Cadw's metres and Mitchell's feet and inches are each kept to their writer; Lewis's distances for Llanfoist,
Llanvair-Kilgidin and Bryngwyn are left out (the scan's figures are unclear); Coxe's derivation of White Castle's name is
given as what he says is said; the Lives of the British Saints' words on Ffwyst and Saint Faith are kept as theirs; no
link is drawn between Miss Crawley of Bryngwyn and the rector Lewis names; the Book of Llandaff grant of Llanvetherine is
told in one line and left to the saint's own page.
Distances from lat/lon (Cadw: MM317 51.84964,-2.92444; MM319 51.87541,-2.92872; MM318 51.82171,-2.92007; MM306
51.81289,-3.03646; MM326 51.77287,-2.93509; MM323 51.77915,-2.88471; MM100 Raglan 51.76459,-2.85140; MM116 Llanarth
51.79368,-2.90657; site pins: White Castle 51.8466,-2.9010; Abergavenny Castle 51.8197,-3.0175; Grosmont Castle
51.9154,-2.866): Llanvetherine to Llangattock Lingoed 1.8 N; Llanvetherine to White Castle 1.0 ESE; Llanvetherine to
Llanvapley 1.9 S; Llangattock Lingoed to Grosmont Castle 3.8 NE; Llanvapley to Llanfoist 5.0 W; Llanfoist to Abergavenny
Castle 0.9 ENE; Llanvapley to Llanfair Kilgeddin 3.4 S; Llanfair Kilgeddin to Bryngwyn 2.2 ENE; Bryngwyn to Raglan
cross 1.7 SE; Bryngwyn to Llanarth cross 1.4 NW.
House rules (EDITORIAL.md): Britons and Cymry; Cymraeg and the Cymry on English pages; miles, metres only for sizes
(feet and inches only where an old writer gave them); the site speaks as "I" and never says how "I" feels; no opening
times or prices. New sources have the prefix m116-. No Wikipedia.
Each page is written as (English, Cymraeg) pairs, so the two languages always pair up line by line.
"""
from person_long_common import src

LONG, CITES = {}, {}

_CADW = ("Cadw’s scheduled-monument record (Open Government Licence), as reproduced by AncientMonuments.uk",
         "Cofnod heneb gofrestredig Cadw (Trwydded Llywodraeth Agored), fel y’i hatgynhyrchir gan AncientMonuments.uk")
_EM = ("Elizabeth Harcourt Mitchell (scan on the Internet Archive)", "Elizabeth Harcourt Mitchell (sgan ar yr Internet Archive)")
_CX = ("William Coxe (scan on the Internet Archive)", "William Coxe (sgan ar yr Internet Archive)")
_LW = ("Samuel Lewis (scan on the Internet Archive)", "Samuel Lewis (sgan ar yr Internet Archive)")
_BGF = ("S. Baring-Gould and J. Fisher (scan on the Internet Archive)", "S. Baring-Gould a J. Fisher (sgan ar yr Internet Archive)")
_IA = "https://archive.org/details/"
_AM = "https://ancientmonuments.uk/"
_EMT = "Elizabeth Harcourt Mitchell, The Crosses of Monmouthshire (Newport: Caerleon and Monmouthshire Antiquarian Association, 1893)"
_CXT = "William Coxe, An Historical Tour in Monmouthshire (London, 1801)"
_LWT = "Samuel Lewis, A Topographical Dictionary of England, 7th edition (London, 1848)"

_CLG = "m116-cadw-lingoed"
_CLV = "m116-cadw-llanvetherine"
_CLP = "m116-cadw-llanvapley"
_CLF = "m116-cadw-llanfoist"
_CLK = "m116-cadw-kilgeddin"
_CBG = "m116-cadw-bryngwyn"
_M5 = "m116-mitchell-p5"
_M7 = "m116-mitchell-p7"
_M8 = "m116-mitchell-p8"
_M10 = "m116-mitchell-bryngwyn"
_M11 = "m116-mitchell-kilgedin"
_X43 = "m116-coxe-canal"
_X160 = "m116-coxe-kilgeden"
_X164 = "m116-coxe-blorenge"
_X283 = "m116-coxe-roads"
_XWC = "m116-coxe-whitecastle"
_LLV = "m116-lewis-llanvetherine"
_LLP = "m116-lewis-llanvapley"
_LLG = "m116-lewis-lingoed"
_LLF = "m116-lewis-llanfoist"
_LLK = "m116-lewis-kilgidin"
_LBG = "m116-lewis-bryngwyn"
_BFF = "m116-lbs-ffwyst"
_BMA = "m116-lbs-mable"
_GWL = "sp-gwytherin-lbs"
_GWD = "sp-gwytherin-llandaf"
_F10 = "f10a-cadw-llanvetherine"
_CAD = "m114-lbs-cadoc"
_MI = "m101-mitchell-intro"
_CXI = "m113-coxe-intro"
_BLA = "g55-bbcarts-acor,g76-cadw-blaenavon"
_ALL = ",".join([_CLG, _CLV, _CLP, _CLF, _CLK, _CBG])
_MALL = ",".join([_M7, _M8, _M10, _M11])


def _page(pairs):
    return dict(en=[a for a, b in pairs], cy=[b for a, b in pairs])


# ---------- the sources ----------
CITES[_CLG] = src(
    "Cadw: MM319", "Cadw: MM319", "St Cadoc’s Churchyard Cross, Llangattock Lingoed, Grosmont, scheduled monument MM319", *_CADW,
    "Cadw’s description: a cross base in the churchyard of St Cadoc’s church, Llangattock Lingoed. Four ashlar-built steps 3.43 m square at ground level, surmounted by a square/octagonal socket-stone 0.76 m wide by 0.57 m high with large, keeled, broached (or bull-nosed) stops at the corners and cable moulding around the stops and top edge. The lowest step is deeply chamfered on the underside. The cross-shaft does not survive.",
    "Disgrifiad Cadw: bôn croes ym mynwent eglwys Sant Cadog, Llangatwg Lingoed. Pedwar gris o gerrig nadd 3.43 m wrth 3.43 m ar lefel y ddaear, ac arnynt garreg soced sgwâr/wythochrog 0.76 m o led a 0.57 m o uchder, â stopiau broetsiog (neu drwyn tarw) mawr cilbrennog ar y corneli a mowldin rhaff o amgylch y stopiau a’r ymyl uchaf. Mae ochr isaf y gris isaf wedi’i siamffro’n ddwfn. Nid yw coes y groes wedi goroesi.",
    url=_AM + "131573-st-cadocs-churchyard-cross-llangattock-lingoed-grosmont")
CITES[_CLV] = src(
    "Cadw: MM317", "Cadw: MM317", "St James’s Churchyard Cross, Llanvetherine, Grosmont, scheduled monument MM317", *_CADW,
    "Cadw’s description: a cross base in the churchyard of St James the Elder’s church, Llanvetherine. Four ashlar-built steps 3.54 m square at ground level, surmounted by a square/octagonal socket-stone 0.99 m wide by 0.85 m high with large, incised, broached (or bull-nosed) stops at the corners and cable moulding around the stops and top edge. The lowest step is deeply chamfered on the underside. The cross-shaft does not survive.",
    "Disgrifiad Cadw: bôn croes ym mynwent eglwys Sant Iago Hynaf, Llanwytherin. Pedwar gris o gerrig nadd 3.54 m wrth 3.54 m ar lefel y ddaear, ac arnynt garreg soced sgwâr/wythochrog 0.99 m o led a 0.85 m o uchder, â stopiau broetsiog (neu drwyn tarw) mawr wedi’u torri i mewn ar y corneli a mowldin rhaff o amgylch y stopiau a’r ymyl uchaf. Mae ochr isaf y gris isaf wedi’i siamffro’n ddwfn. Nid yw coes y groes wedi goroesi.",
    url=_AM + "131580-st-jamess-churchyard-cross-llanvetherine-grosmont")
CITES[_CLP] = src(
    "Cadw: MM318", "Cadw: MM318", "St Mabli’s Churchyard Cross, Llanvapley, Llanarth, scheduled monument MM318", *_CADW,
    "Cadw’s description: a cross base in the churchyard of St Mabli’s church, Llanvapley. Four ashlar-built steps 4.0 m square at ground level, surmounted by a square/octagonal socket-stone 0.92 m wide by 0.67 m high with large, keeled, broached (or bull-nosed) stops at the corners and cable moulding around the stops and top edge. The lowest step is deeply chamfered on the underside. The cross-shaft does not survive.",
    "Disgrifiad Cadw: bôn croes ym mynwent eglwys Santes Mabli, Llanfable. Pedwar gris o gerrig nadd 4.0 m wrth 4.0 m ar lefel y ddaear, ac arnynt garreg soced sgwâr/wythochrog 0.92 m o led a 0.67 m o uchder, â stopiau broetsiog (neu drwyn tarw) mawr cilbrennog ar y corneli a mowldin rhaff o amgylch y stopiau a’r ymyl uchaf. Mae ochr isaf y gris isaf wedi’i siamffro’n ddwfn. Nid yw coes y groes wedi goroesi.",
    url=_AM + "131582-st-mablis-churchyard-cross-llanvapley-llanarth")
CITES[_CLF] = src(
    "Cadw: MM306", "Cadw: MM306", "St Faith’s Churchyard Cross, Llanfoist, Llanfoist Fawr, scheduled monument MM306", *_CADW,
    "Cadw’s description: a free standing cross in the churchyard of St Faith’s church, Llanfoist. The octagonal medieval cross-shaft survives to a height of 2.18 m, is 0.28 m wide at the base, tapering to 0.24 m at the top, and has large pyramid stops at the base. The base comprises four ashlar-built steps, 3.40 m square at ground level, surmounted by an octagonal socket-stone 0.92 m wide by 0.63 m high, with large broached, or bull-nosed, stops at the corners. The lowest step has a deeply chamfered underside.",
    "Disgrifiad Cadw: croes annibynnol ym mynwent eglwys Sant Ffwyst (Santes Ffydd), Llan-ffwyst. Mae’r goes groes ganoloesol wythochrog wedi goroesi i uchder o 2.18 m; mae’n 0.28 m o led wrth ei bôn, yn meinhau i 0.24 m ar y brig, ac mae stopiau pyramid mawr wrth ei bôn. Mae’r sylfaen yn bedwar gris o gerrig nadd, 3.40 m wrth 3.40 m ar lefel y ddaear, ac arnynt garreg soced wythochrog 0.92 m o led a 0.63 m o uchder, â stopiau broetsiog, neu drwyn tarw, mawr ar y corneli. Mae ochr isaf y gris isaf wedi’i siamffro’n ddwfn.",
    url=_AM + "131577-st-faiths-churchyard-cross-llanfoist-llanfoist-fawr")
CITES[_CLK] = src(
    "Cadw: MM326", "Cadw: MM326", "St Mary’s Churchyard Cross, Llanfair Kilgeddin, Llanover, scheduled monument MM326", *_CADW,
    "Cadw’s description: a free standing cross in the churchyard of St Mary’s church, Llanfair Kilgeddin. The medieval cross comprises four ashlar-built steps 3.40 m square at ground level, surmounted by a square/octagonal socket-stone 0.86 m wide by 0.72 m high with large, keeled, broached (or bull-nosed) stops at the corners and cable moulding around the stops and top edge. The lowest step is deeply chamfered on the underside. The octagonal medieval cross-shaft survives to a height of 0.76 m.",
    "Disgrifiad Cadw: croes annibynnol ym mynwent eglwys y Santes Fair, Llanfair Cilgedin. Pedwar gris o gerrig nadd 3.40 m wrth 3.40 m ar lefel y ddaear yw’r groes ganoloesol, ac arnynt garreg soced sgwâr/wythochrog 0.86 m o led a 0.72 m o uchder, â stopiau broetsiog (neu drwyn tarw) mawr cilbrennog ar y corneli a mowldin rhaff o amgylch y stopiau a’r ymyl uchaf. Mae ochr isaf y gris isaf wedi’i siamffro’n ddwfn. Mae’r goes groes ganoloesol wythochrog wedi goroesi i uchder o 0.76 m.",
    url=_AM + "131585-st-marys-churchyard-cross-llanfair-cilgedyn-llanover")
CITES[_CBG] = src(
    "Cadw: MM323", "Cadw: MM323", "St Peter’s Churchyard Cross, Bryngwyn, Llanarth, scheduled monument MM323", *_CADW,
    "Cadw’s description: a cross base in the churchyard of St Peter’s church, Bryngwyn. One ashlar-built step 1.07 m square by 0.19 m high, surmounted by a square-octagonal socket-stone some 0.81 m wide by 0.51 m high, with large, plain broached stops and a chamfered top. The socket supports a modern cross-shaft and head; originally it would have been a medieval cross. The cross was recorded in its current position in 1893.",
    "Disgrifiad Cadw: bôn croes ym mynwent eglwys Sant Pedr, Bryngwyn. Un gris o gerrig nadd 1.07 m wrth 1.07 m a 0.19 m o uchder, ac arno garreg soced sgwâr-wythochrog tua 0.81 m o led a 0.51 m o uchder, â stopiau broetsiog plaen mawr a brig wedi’i siamffro. Mae’r soced yn dal coes a phen croes modern; yn wreiddiol croes ganoloesol fyddai hi. Cofnodwyd y groes yn ei safle presennol yn 1893.",
    url=_AM + "131594-st-peters-churchyard-cross-bryngwyn-llanarth")
CITES[_M5] = src(
    "Mitchell, Crosses of Monmouthshire (1893), p. 5", "Mitchell, Crosses of Monmouthshire (1893), t. 5",
    _EMT + ", introduction, p. 5", *_EM,
    "Her thanks: ‘Miss Crawley of Bryngwyn for guidance and information concerning the wayside crosses in her neighbourhood’; ‘and above all to my husband, Frank Johnstone Mitchell, F.S.A., who by his unwearied help (especially in measurements) and his hearty sympathy in the whole undertaking made the days spent in these investigations some of the happiest of my life.’ Signed Elizabeth Harcourt Mitchell, Llanfrechfa Grange, Caerleon, 1893.",
    "Ei diolchiadau: i Miss Crawley o Fryngwyn am arweiniad a gwybodaeth am y croesau ymyl ffordd yn ei hardal; ac yn anad dim i’w gŵr, Frank Johnstone Mitchell, F.S.A., a wnaeth, drwy ei gymorth diflino (yn enwedig gyda’r mesuriadau) a’i gydymdeimlad calonnog â’r holl waith, y dyddiau a dreuliwyd ar yr ymchwil hon yn rhai o ddyddiau hapusaf ei bywyd. Llofnodwyd gan Elizabeth Harcourt Mitchell, Llanfrechfa Grange, Caerllion, 1893.",
    url=_IA + "crossesofmonmout00mitc")
CITES[_M7] = src(
    "Mitchell, Crosses of Monmouthshire (1893), p. 7", "Mitchell, Crosses of Monmouthshire (1893), t. 7",
    _EMT + ", ‘Abergavenny Deanery’: Llanfoist and Llangattock Lingoed, p. 7", *_EM,
    "Llanfoist: ‘A handsome square base, broached and ribbed at the corners, 2 feet 2 inches high, and 3 feet square: standing on four steps of good hewn stone, the lower one bevilled. They are respectively 11 feet 4 inches, 8 feet 4 inches, 6 feet 4 inches, and 4 feet 4 inches square; and 1 foot 3 inches, 10 inches, 9 inches, and 8 inches high. About 7 feet of the ancient shaft remain. It stands on the South side of the Church.’ Llangattock Lingoed: ‘Remains of a churchyard cross on the South side of Church, much dilapidated. Good base with corners moulded and ribbed, 2 feet 6 inches square and 1 foot 10 inches high. Standing on four steps, respectively 11 feet 5 inches, 11 feet, 6 feet, and 4 feet square; and 1 foot 10 inches, 8 inches, 8 inches, and 8 inches high. The lowest one is bevilled underneath.’",
    "Llan-ffwyst: bôn sgwâr hardd, broetsiog ac asennog ar y corneli, 2 droedfedd 2 fodfedd o uchder a 3 troedfedd sgwâr, yn sefyll ar bedwar gris o gerrig nadd da, a’r isaf yn befel. Maent yn 11 troedfedd 4 modfedd, 8 troedfedd 4 modfedd, 6 troedfedd 4 modfedd a 4 troedfedd 4 modfedd sgwâr, ac yn 1 droedfedd 3 modfedd, 10 modfedd, 9 modfedd ac 8 modfedd o uchder. Erys tua 7 troedfedd o’r hen goes. Saif ar ochr ddeheuol yr eglwys. Llangatwg Lingoed: olion croes mynwent ar ochr ddeheuol yr eglwys, wedi dadfeilio’n fawr. Bôn da â’i gorneli wedi’u mowldio a’u hasennu, 2 droedfedd 6 modfedd sgwâr ac 1 droedfedd 10 modfedd o uchder, yn sefyll ar bedwar gris, 11 troedfedd 5 modfedd, 11 troedfedd, 6 troedfedd a 4 troedfedd sgwâr, ac 1 droedfedd 10 modfedd, 8 modfedd, 8 modfedd ac 8 modfedd o uchder. Mae’r isaf yn befel oddi tano.",
    url=_IA + "crossesofmonmout00mitc")
CITES[_M8] = src(
    "Mitchell, Crosses of Monmouthshire (1893), p. 8", "Mitchell, Crosses of Monmouthshire (1893), t. 8",
    _EMT + ", ‘Abergavenny Deanery’: Llanvapley and Llanvetherine, p. 8", *_EM,
    "Llanvapley: ‘A good base, 3 feet square and 2 feet 4 inches high, with corners ribbed and moulded in the usual manner. Four steps, the lowest (bevilled) 12 feet square and 1 foot 4 inches high. They are much dilapidated and overgrown with a great quantity of herbage. On South side of Church.’ Llanvetherine: ‘Base, 3 feet 2 inches square and 2 feet 8 inches high, broached at corners. There are four steps much worn but handsome, the lowest is bevilled and is 11 feet 6 inches square. On South side of Church.’",
    "Llanfable: bôn da, 3 troedfedd sgwâr a 2 droedfedd 4 modfedd o uchder, â’i gorneli wedi’u hasennu a’u mowldio yn y dull arferol. Pedwar gris, a’r isaf (yn befel) yn 12 troedfedd sgwâr ac 1 droedfedd 4 modfedd o uchder. Maent wedi dadfeilio’n fawr ac wedi’u gordyfu gan lawer iawn o lystyfiant. Ar ochr ddeheuol yr eglwys. Llanwytherin: bôn, 3 troedfedd 2 fodfedd sgwâr a 2 droedfedd 8 modfedd o uchder, broetsiog ar y corneli. Mae pedwar gris, wedi treulio’n fawr ond yn hardd; mae’r isaf yn befel ac yn 11 troedfedd 6 modfedd sgwâr. Ar ochr ddeheuol yr eglwys.",
    url=_IA + "crossesofmonmout00mitc")
CITES[_M10] = src(
    "Mitchell, Crosses of Monmouthshire (1893), p. 10", "Mitchell, Crosses of Monmouthshire (1893), t. 10",
    _EMT + ", ‘Abergavenny Deanery, South West’: Bryngwyn, p. 10", *_EM,
    "‘Has a restored churchyard cross on the South side of the Church. The base is ancient, with the usual broached corners. It is 2 feet 8 inches square and 1 foot 9 inches high.’",
    "Mae ganddi groes mynwent wedi’i hadfer ar ochr ddeheuol yr eglwys. Mae’r bôn yn hynafol, â’r corneli broetsiog arferol. Mae’n 2 droedfedd 8 modfedd sgwâr ac 1 droedfedd 9 modfedd o uchder.",
    url=_IA + "crossesofmonmout00mitc")
CITES[_M11] = src(
    "Mitchell, Crosses of Monmouthshire (1893), p. 11", "Mitchell, Crosses of Monmouthshire (1893), t. 11",
    _EMT + ", ‘Abergavenny Deanery, South West’: Llanvair Kilgedin, p. 11", *_EM,
    "‘Base and about 2 feet 6 inches of shaft, mounted on four rough steps broken and worn. The base is 2 feet 9 inches square and 2 feet 4 inches high. The lowest step, which is hollowed out to serve as a seat, is 11 feet square. The four steps are 6 feet 4 inches high.’",
    "Bôn a thua 2 droedfedd 6 modfedd o goes, ar bedwar gris garw wedi torri a threulio. Mae’r bôn yn 2 droedfedd 9 modfedd sgwâr a 2 droedfedd 4 modfedd o uchder. Mae’r gris isaf, sydd wedi’i gafnu i fod yn sedd, yn 11 troedfedd sgwâr. Mae’r pedwar gris yn 6 troedfedd 4 modfedd o uchder.",
    url=_IA + "crossesofmonmout00mitc")
CITES[_X43] = src(
    "Coxe, Tour in Monmouthshire (1801), p. 43", "Coxe, Tour in Monmouthshire (1801), t. 43",
    _CXT + ", ch. 7, p. 43", *_CX,
    "‘A new canal from Brecknock now forming, which is intended to join the Monmouthshire canal near Pont y Pool, runs parallel to the right bank of the Usk, from Brecknock to Lanfoist, above Abergavenny, and from thence above Lanellen and Lanover, by Mamhilad to Pont y Moel.’",
    "Mae camlas newydd o Aberhonddu sy’n cael ei llunio yn awr, i ymuno â chamlas Sir Fynwy ger Pont-y-pŵl, yn rhedeg yn gyfochrog â glan dde Wysg, o Aberhonddu i Lan-ffwyst uwchlaw’r Fenni, ac oddi yno uwchlaw Llanelen a Llanofer, heibio i Famheilad i Bont-y-moel.",
    url=_IA + "historicaltourin00coxe")
CITES[_X160] = src(
    "Coxe, Tour in Monmouthshire (1801), p. 160", "Coxe, Tour in Monmouthshire (1801), t. 160",
    _CXT + ", ch. 16, p. 160", *_CX,
    "‘In company with Mr. Rickards, proprietor of Lansanfraed, I made an excursion from Clytha house. We walked to the banks of the Usk, nearly opposite to the church of Lanvair Kilgeden, which is singularly picturesque, from its solitary situation in the midst of fields, at a distance from any house, and surrounded by venerable yews. Here the river, which had hitherto flowed in a sinuous course, is interrupted by the Clytha hills, turns at right angles, and runs in a strait direction under the precipitous and woody ridge on which the castle is situated. We descended in a boat to Trostrey forge…’",
    "Yng nghwmni Mr Rickards, perchennog Llansanffraid, aeth ar daith o dŷ Clytha. Cerddasant at lannau Wysg, bron gyferbyn ag eglwys Llanfair Cilgedin, sy’n hynod o hardd am ei bod yn sefyll ar ei phen ei hun yng nghanol caeau, ymhell o unrhyw dŷ, a choed yw hynafol o’i hamgylch. Yma mae bryniau Clytha yn torri ar draws yr afon, a fu’n ymdroelli hyd hynny; mae’n troi ar ongl sgwâr ac yn rhedeg yn syth o dan y grib serth goediog lle saif y castell. Aethant i lawr mewn cwch i efail Trostre.",
    url=_IA + "historicaltourin00coxe")
CITES[_X164] = src(
    "Coxe, Tour in Monmouthshire (1801), p. 164", "Coxe, Tour in Monmouthshire (1801), t. 164",
    _CXT + ", ch. 17, ‘Abergavenny. Circumjacent Mountains. The Blorenge’, p. 164", *_CX,
    "‘To the west rises the Blorenge, magnificent from its height and continuity… The highest part towers above the Usk, and the town of Abergavenny; its sides are concave; the summit is covered with russet herbage, without a single bush; the midland parts are chequered with underwood, intermixed with fertile meadows, and the base is clothed with timber trees. At the northern extremity, the rich knoll of Upper Lanfoist presents a wood of fine oak, ash, and elm, forming an extensive mantle of thick and dark foliage.’",
    "I’r gorllewin cyfyd y Blorens, yn odidog o ran ei huchder a’i hyd. Mae’r rhan uchaf yn codi uwchben Wysg a thref y Fenni; mae ei hochrau’n geugrwm; mae’r copa dan borfa goch, heb un llwyn; mae’r rhannau canol yn frith o brysgwydd ymhlith dolydd ffrwythlon, a’r godre dan goed praff. Ar y pen gogleddol mae bryncyn cyfoethog Llan-ffwyst Uchaf yn dangos coed derw, onnen a llwyfen braf, fel mantell eang o ddail trwchus tywyll.",
    url=_IA + "historicaltourin00coxe")
CITES[_X283] = src(
    "Coxe, Tour in Monmouthshire (1801), p. 283", "Coxe, Tour in Monmouthshire (1801), t. 283",
    _CXT + ", ch. 30, ‘Upper and Lower Roads from Abergavenny to Monmouth’, p. 283", *_CX,
    "‘TWO high roads lead from Abergavenny to Monmouth; the lower, which is the longest, passes at a small distance from the left bank of the Usk, leaving Coldbrook House, Lansanfraed, and Clytha on the left, near which place it turns to the east, through Bringwin and Tregaer… The upper road, which is shorter, but more hilly, skirts the northern side of the Little Skyrrid, passes through Lanvaply, Landeilo Cresseney, and Rockfield, and joins the lower road near the gate of the Monnow.’",
    "Mae dwy briffordd yn arwain o’r Fenni i Drefynwy; mae’r isaf, yr hwyaf, yn mynd heb fod ymhell o lan chwith Wysg, gan adael Coldbrook, Llansanffraid a Chlytha ar y chwith, ac yn troi tua’r dwyrain yno, drwy Fryngwyn a Thregaer. Mae’r ffordd uchaf, sy’n fyrrach ond yn fwy bryniog, yn mynd heibio i ochr ogleddol yr Ysgyryd Fach, drwy Lanfable, Llandeilo Gresynni a Llanfihangel Ystum Llywern, ac yn ymuno â’r ffordd isaf ger porth Mynwy.",
    url=_IA + "historicaltourin00coxe")
CITES[_XWC] = src(
    "Coxe, Tour in Monmouthshire (1801), pp. 327–328", "Coxe, Tour in Monmouthshire (1801), tt. 327–328",
    _CXT + ", ch. 34, ‘White Castle’, pp. 327–328", *_CX,
    "p. 327: ‘The ruins of White Castle are situated a mile and a half to the north of Landeilo Cresseney, eight miles to the east of Monmouth, and seven to the west of Abergavenny. They occupy the ridge of an eminence, surrounded with a deep moat… strengthened with six round towers.’ p. 328: ‘It is called in ancient documents Whyt Castle, Castell Blaunch, or Blanch, and Album Castrum; and is said to derive its name from sir Gwyn ap Gwaithvoed, its possessor at the time of the Norman invasion. Hence it was called Castell Gwyn, and as Gwyn in the Welsh tongue signifies White, obtained the name of White Castle.’",
    "t. 327: saif adfeilion y Castell Gwyn filltir a hanner i’r gogledd o Landeilo Gresynni, wyth milltir i’r dwyrain o Drefynwy a saith i’r gorllewin o’r Fenni, ar grib bryncyn â ffos ddofn o’i amgylch, wedi’u cryfhau â chwe thŵr crwn. t. 328: fe’i gelwir mewn hen ddogfennau yn Whyt Castle, Castell Blaunch neu Blanch, ac Album Castrum; a dywedir iddo gael ei enw gan Syr Gwyn ap Gwaethfoed, ei berchennog adeg goresgyniad y Normaniaid; felly y’i galwyd yn Gastell Gwyn, ac am mai ‘white’ yw ystyr gwyn yn Gymraeg, cafodd yr enw White Castle.",
    url=_IA + "historicaltourin00coxe")
CITES[_LLV] = src(
    "Lewis, Topographical Dictionary (1848), vol. 3, ‘Llanvetherine’", "Lewis, Topographical Dictionary (1848), cyf. 3, ‘Llanvetherine’",
    _LWT + ", vol. 3, ‘Llanvetherine’", *_LW,
    "‘LLANVETHERINE (St. James the Elder), a parish, in the union, division, and hundred of Abergavenny… 5 miles (N. E. by E.) from Abergavenny; containing 212 inhabitants. The parish is bounded on the east by the river Trothy, and situated on the road from Ross to Abergavenny… the substratum contains stone, which is quarried for paving… The church is an ancient structure, consisting of a nave and chancel, with a square tower: in the interior are several tombstones sculptured in bas-relief to the Powell family, and on the outside is a tombstone with a rudely-executed effigy of the patron saint.’",
    "Llanwytherin (Sant Iago Hynaf), plwyf yng nghwmwd y Fenni, 5 milltir (G.Dd. wrth Dd.) o’r Fenni, â 212 o drigolion; afon Troddi yn ffin iddo ar y dwyrain, ac ar y ffordd o Rosan ar Wy i’r Fenni; mae carreg yn y graig a gloddir ar gyfer palmant; mae’r eglwys yn adeilad hynafol, yn gorff a changell â thŵr sgwâr; y tu mewn mae sawl carreg fedd â cherfwaith boglynnog i deulu Powell, a’r tu allan mae carreg fedd â delw arw o nawddsant yr eglwys.",
    url=_IA + "topographicaldic00lewi3")
CITES[_LLP] = src(
    "Lewis, Topographical Dictionary (1848), vol. 3, ‘Llanvapley’", "Lewis, Topographical Dictionary (1848), cyf. 3, ‘Llanvapley’",
    _LWT + ", vol. 3, ‘Llanvapley’", *_LW,
    "‘LLANVAPLEY (St. Mapley), a parish, in the union, division, and hundred of Abergavenny… 4 miles (E.) from Abergavenny; containing 124 inhabitants. This parish, which is situated on the old road from Abergavenny to Monmouth, comprises by measurement 819 acres, of arable and pasture land in nearly equal portions; the soil is chiefly clay, producing good wheat, and the surface is considerably undulated. The river Trothy passes on the east… The church is in the early English style.’",
    "Llanfable (Santes Mabli), plwyf yng nghwmwd y Fenni, 4 milltir (Dn.) o’r Fenni, â 124 o drigolion; ar yr hen ffordd o’r Fenni i Drefynwy; 819 erw, tir âr a phorfa bron yn gyfartal; pridd clai yn bennaf, yn tyfu gwenith da, a’r tir yn donnog iawn; afon Troddi yn llifo heibio ar y dwyrain; mae’r eglwys yn y dull Seisnig cynnar.",
    url=_IA + "topographicaldic00lewi3")
CITES[_LLG] = src(
    "Lewis, Topographical Dictionary (1848), vol. 3, ‘Llangattock-Llingoed’", "Lewis, Topographical Dictionary (1848), cyf. 3, ‘Llangattock-Llingoed’",
    _LWT + ", vol. 3, ‘Llangattock-Llingoed’", *_LW,
    "‘LLANGATTOCK-LLINGOED (St. Cadocus), a parish, in the union, division, and hundred of Abergavenny… 6 miles (N. E.) from Abergavenny; containing 203 inhabitants. The parish comprises by estimation 1391 acres… the surface is moderately undulated, and portions of the higher grounds present exceedingly fine views. There are some quarries of stone, which is raised for building and for the roads… The church is an ancient structure.’",
    "Llangatwg Lingoed (Sant Cadog), plwyf yng nghwmwd y Fenni, 6 milltir (G.Dd.) o’r Fenni, â 203 o drigolion; tua 1391 erw; mae’r tir yn weddol donnog, a rhannau o’r tir uchel yn rhoi golygfeydd hynod o braf; mae chwareli carreg ar gyfer adeiladu a’r ffyrdd; mae’r eglwys yn adeilad hynafol.",
    url=_IA + "topographicaldic00lewi3")
CITES[_LLF] = src(
    "Lewis, Topographical Dictionary (1848), vol. 3, ‘Llanfoist’", "Lewis, Topographical Dictionary (1848), cyf. 3, ‘Llanfoist’",
    _LWT + ", vol. 3, ‘Llanfoist’", *_LW,
    "‘LLANFOIST (St. Faith), a parish, in the union, division, and hundred of Abergavenny… containing 1500 inhabitants. This parish is bordered on the north by the river Usk, and intersected by the road from Abergavenny to Merthyr-Tydvil; it abounds with coal, ironstone, and limestone, and the produce is chiefly forwarded to the Blaenavon iron-works, in the parish of Llanover. There are also quarries of good building-stone, of which large quantities are sent to Abergavenny and Hereford. The Brecon and Abergavenny canal… passes through the parish; as does also the tram-road from Hereford. The parish includes the greater portion of the Blorenge mountain, 1720 feet high; along the brow proceeds a tram-road, and down the centre are four inclined planes, passing over the Abergavenny canal, to the village of Llanfoist, where are extensive limekilns. From the summit of the mountain the views are extremely beautiful… The church is an ancient structure.’",
    "Llan-ffwyst (Santes Ffydd), plwyf yng nghwmwd y Fenni, â 1500 o drigolion; afon Wysg yn ffin iddo ar y gogledd, a’r ffordd o’r Fenni i Ferthyr Tudful yn ei groesi; mae’n llawn glo, mwyn haearn a chalchfaen, a’r cynnyrch yn mynd yn bennaf i waith haearn Blaenafon, ym mhlwyf Llanofer; chwareli carreg adeiladu dda, a llawer ohoni’n mynd i’r Fenni a Henffordd; mae camlas Aberhonddu a’r Fenni a’r dramffordd o Henffordd yn mynd drwy’r plwyf; mae’r rhan fwyaf o fynydd y Blorens, 1720 troedfedd o uchder, yn y plwyf; ar hyd ei ael mae tramffordd, ac i lawr ei ganol bedair inclein dros y gamlas i bentref Llan-ffwyst, lle mae odynau calch helaeth; o gopa’r mynydd mae’r golygfeydd yn hynod o hardd; mae’r eglwys yn adeilad hynafol.",
    url=_IA + "topographicaldic00lewi3")
CITES[_LLK] = src(
    "Lewis, Topographical Dictionary (1848), vol. 3, ‘Llanvair-Kilgidin’", "Lewis, Topographical Dictionary (1848), cyf. 3, ‘Llanvair-Kilgidin’",
    _LWT + ", vol. 3, ‘Llanvair-Kilgidin’", *_LW,
    "‘LLANVAIR-KILGIDIN (St. Mary), a parish… union and hundred of Abergavenny… containing 276 inhabitants. The parish comprises 1790 acres… It is intersected by the new road from Abergavenny to Usk, and bounded on the north-west and south-east by the Usk river, over which, at the former point, is a bridge of stone, and at the latter a suspension-bridge… the surface is a good deal undulated, and the views from the higher grounds are interesting… The church consists of a nave and chancel, separated by a carved screen: in the churchyard are some fine yew-trees.’",
    "Llanfair Cilgedin (y Santes Fair), plwyf yng nghwmwd y Fenni, â 276 o drigolion; 1790 erw; y ffordd newydd o’r Fenni i Frynbuga yn ei groesi, ac afon Wysg yn ffin iddo ar y gogledd-orllewin a’r de-ddwyrain, â phont garreg drosti yn y naill fan a phont grog yn y llall; mae’r tir yn donnog iawn a’r golygfeydd o’r tir uchel yn ddiddorol; mae’r eglwys yn gorff a changell â sgrîn gerfiedig rhyngddynt, ac yn y fynwent mae coed yw braf.",
    url=_IA + "topographicaldic00lewi3")
CITES[_LBG] = src(
    "Lewis, Topographical Dictionary (1848), vol. 1, ‘Bryngwyn’", "Lewis, Topographical Dictionary (1848), cyf. 1, ‘Bryngwyn’",
    _LWT + ", vol. 1, ‘Bryngwyn’", *_LW,
    "‘BRYNGWYN (St. Peter), a parish, in the union of Abergavenny, division and hundred of Raglan… containing 306 inhabitants. The parish is situated near the left bank of the river Usk, and intersected by the old and new roads from Monmouth to Abergavenny… the surface is boldly undulated, and from some elevated portions, especially from a place called Camp Hill, very beautiful views are obtained… Petty-sessions for the division of Raglan are held on the third Monday in each month, at Cross Buchan, in the parish… The church is an ancient structure.’",
    "Bryngwyn (Sant Pedr), plwyf yng nghwmwd Rhaglan, â 306 o drigolion; ger glan chwith afon Wysg, a’r hen ffordd a’r ffordd newydd o Drefynwy i’r Fenni yn ei groesi; mae’r tir yn donnog iawn, ac o rannau uchel, yn enwedig o le a elwir Camp Hill, ceir golygfeydd hardd iawn; cynhelir sesiynau bach adran Rhaglan ar drydydd dydd Llun pob mis yn Cross Buchan yn y plwyf; mae’r eglwys yn adeilad hynafol.",
    url=_IA + "topographicaldic00lewi1")
CITES[_BFF] = src(
    "Baring-Gould and Fisher, Lives of the British Saints, 3, p. 20", "Baring-Gould a Fisher, Lives of the British Saints, 3, t. 20",
    "S. Baring-Gould and J. Fisher, The Lives of the British Saints, vol. 3 (London, 1911), p. 20, ‘S. Ffwyst’", *_BGF,
    "‘In the Iolo MSS. Ffwyst is entered as a saint of Gwent, without pedigree, implying that he is the patron of Llanffwyst, now Llanfoist near Abergavenny, Monmouthshire. The church is now given as under the invocation of S. Faith… Faith being the nearest approach to the name.’",
    "Yn Llawysgrifau Iolo cofnodir Ffwyst yn sant o Went, heb ach, sy’n awgrymu mai ef yw nawddsant Llanffwyst, Llan-ffwyst heddiw, ger y Fenni. Rhoddir yr eglwys bellach dan enw Santes Ffydd, am mai Ffydd (Faith) yw’r enw agosaf at ei enw ef.",
    url=_IA + "livesofbritishsa03bariuoft")
CITES[_BMA] = src(
    "Baring-Gould and Fisher, Lives of the British Saints, 3, p. 390", "Baring-Gould a Fisher, Lives of the British Saints, 3, t. 390",
    "S. Baring-Gould and J. Fisher, The Lives of the British Saints, vol. 3 (London, 1911), p. 390, ‘S. Mable, Virgin’", *_BGF,
    "‘MABLE is mentioned in the Iolo MSS. as a Saint in Gwent, but without pedigree… the church of Llanvapley, in Monmouthshire, is under her invocation.’ Footnote: ‘Cefn Mabley is the name of a well-known mansion on the Rumney in Glamorgan.’",
    "Enwir Mabli yn Llawysgrifau Iolo yn santes yng Ngwent, heb ach; mae eglwys Llanfable yn Sir Fynwy dan ei nawdd hi. Troednodyn: Cefn Mabli yw enw plasty adnabyddus ar afon Rhymni ym Morgannwg.",
    url=_IA + "livesofbritishsa03bariuoft")


# ---------- the page ----------
LONG["churchyard-crosses-of-llanvetherine-llanvapley-and-llanfoist"] = _page([
    ("East and south of Abergavenny, six parish churches of Gwent Uwch Coed keep the stepped bases of their medieval churchyard crosses. Three stand in the parishes north-east and east of the town, at Llangattock Lingoed, Llanvetherine and Llanvapley; two stand near the Usk, at Llanfair Kilgeddin and Bryngwyn; and one, at Llanfoist under the Blorenge, still carries a tall length of its old shaft.[[cite:" + _ALL + "]]",
     "I’r dwyrain ac i’r de o’r Fenni, mae chwe eglwys blwyf yng Ngwent Uwch Coed yn cadw grisiau a bonion eu croesau mynwent canoloesol. Mae tair yn y plwyfi i’r gogledd-ddwyrain ac i’r dwyrain o’r dref, yn Llangatwg Lingoed, Llanwytherin a Llanfable; mae dwy ger Wysg, yn Llanfair Cilgedin a Bryngwyn; ac mae un, yn Llan-ffwyst o dan y Blorens, yn dal i gario darn hir o’i hen goes.[[cite:" + _ALL + "]]"),
    ("I tell them from Cadw’s records and from four older books: Elizabeth Harcourt Mitchell’s Crosses of Monmouthshire of 1893, for which her husband, Frank Johnstone Mitchell, gave what she called ‘unwearied help (especially in measurements)’; Archdeacon William Coxe’s Historical Tour in Monmouthshire of 1801; Samuel Lewis’s Topographical Dictionary of 1848; and The Lives of the British Saints. What a churchyard cross meant to a parish, and how the crosses lost their heads in the seventeenth century, is told on the page for Llanarth, Bettws Newydd and Raglan.[[cite:" + _M5 + "," + _MI + "]]",
     "Rwy’n eu hadrodd o gofnodion Cadw ac o bedwar llyfr hŷn: Crosses of Monmouthshire gan Elizabeth Harcourt Mitchell yn 1893, a gafodd gan ei gŵr, Frank Johnstone Mitchell, yr hyn a alwodd hi yn gymorth diflino (yn enwedig gyda’r mesuriadau); Historical Tour in Monmouthshire yr Archddiacon William Coxe yn 1801; Topographical Dictionary Samuel Lewis yn 1848; a The Lives of the British Saints. Mae’r hyn a olygai croes mynwent i blwyf, a sut y collodd y croesau eu pennau yn yr ail ganrif ar bymtheg, wedi’i adrodd ar dudalen Llanarth, Betws Newydd a Rhaglan.[[cite:" + _M5 + "," + _MI + "]]"),
    ("|| Kind | Six churchyard crosses on their steps; two keep part of the medieval shaft[[cite:" + _ALL + "]]",
     "|| Math | Chwe chroes mynwent ar eu grisiau; mae dwy’n cadw rhan o’r goes ganoloesol[[cite:" + _ALL + "]]"),
    ("|| Monuments | St Cadoc’s, Llangattock Lingoed (MM319); St James’s, Llanvetherine (MM317); St Mabli’s, Llanvapley (MM318); St Faith’s, Llanfoist (MM306); St Mary’s, Llanfair Kilgeddin (MM326); St Peter’s, Bryngwyn (MM323)[[cite:" + _ALL + "]]",
     "|| Henebion | Sant Cadog, Llangatwg Lingoed (MM319); Sant Iago, Llanwytherin (MM317); Santes Mabli, Llanfable (MM318); Sant Ffwyst (Santes Ffydd), Llan-ffwyst (MM306); y Santes Fair, Llanfair Cilgedin (MM326); Sant Pedr, Bryngwyn (MM323)[[cite:" + _ALL + "]]"),
    ("|| Communities | Grosmont (Llangattock Lingoed, Llanvetherine); Llanarth (Llanvapley, Bryngwyn); Llanfoist Fawr (Llanfoist); Llanover (Llanfair Kilgeddin)[[cite:" + _ALL + "]]",
     "|| Cymunedau | Y Grysmwnt (Llangatwg Lingoed, Llanwytherin); Llanarth (Llanfable, Bryngwyn); Llan-ffwyst Fawr (Llan-ffwyst); Llanofer (Llanfair Cilgedin)[[cite:" + _ALL + "]]"),
    ("|| Where | Llanvetherine; Llangattock Lingoed 1.8 miles north of it; Llanvapley 1.9 miles south of it; Llanfoist 5.0 miles west of Llanvapley; Llanfair Kilgeddin 3.4 miles south of Llanvapley; Bryngwyn 2.2 miles east-north-east of Llanfair Kilgeddin[[cite:" + _ALL + "]]",
     "|| Lleoliad | Llanwytherin; Llangatwg Lingoed 1.8 milltir i’r gogledd ohoni; Llanfable 1.9 milltir i’r de ohoni; Llan-ffwyst 5.0 milltir i’r gorllewin o Lanfable; Llanfair Cilgedin 3.4 milltir i’r de o Lanfable; Bryngwyn 2.2 milltir i’r dwyrain-gogledd-ddwyrain o Lanfair Cilgedin[[cite:" + _ALL + "]]"),
    ("|| Date | Cadw: medieval[[cite:" + _ALL + "]]",
     "|| Dyddiad | Cadw: canoloesol[[cite:" + _ALL + "]]"),
    ("|| Recorded | All six by Elizabeth Harcourt Mitchell, The Crosses of Monmouthshire (1893)[[cite:" + _MALL + "]]",
     "|| Cofnodwyd | Y chwech gan Elizabeth Harcourt Mitchell, The Crosses of Monmouthshire (1893)[[cite:" + _MALL + "]]"),

    ("## A Family of Steps and Sockets",
     "## Teulu o Risiau a Socedi"),
    ("Cadw describes four of these crosses, Llangattock Lingoed, Llanvetherine, Llanvapley and Llanfair Kilgeddin, in almost the same words. Each has four ashlar-built steps, between 3.40 and 4.0 metres square at ground level, the lowest step deeply chamfered on the underside. On the steps sits a socket-stone, square below and octagonal above, with large broached, or bull-nosed, stops at the corners and cable moulding around the stops and the top edge.[[cite:" + _CLG + "," + _CLV + "," + _CLP + "," + _CLK + "]]",
     "Mae Cadw yn disgrifio pedair o’r croesau hyn, Llangatwg Lingoed, Llanwytherin, Llanfable a Llanfair Cilgedin, bron yn yr un geiriau. Mae gan bob un bedwar gris o gerrig nadd, rhwng 3.40 a 4.0 metr o led bob ochr ar lefel y ddaear, ac ochr isaf y gris isaf wedi’i siamffro’n ddwfn. Ar y grisiau saif carreg soced, sgwâr oddi tani ac wythochrog uwchben, â stopiau broetsiog, neu drwyn tarw, mawr ar y corneli a mowldin rhaff o amgylch y stopiau a’r ymyl uchaf.[[cite:" + _CLG + "," + _CLV + "," + _CLP + "," + _CLK + "]]"),
    ("Llanfoist has the same four steps, 3.40 metres square, the same deep chamfer under the lowest, and broached stops on an octagonal socket-stone, and above them it keeps 2.18 metres of its medieval shaft. Bryngwyn is the odd one of the six: a single step 1.07 metres square, a socket-stone with plain broached stops and a chamfered top, and a modern shaft and head.[[cite:" + _CLF + "," + _CBG + "]]",
     "Mae gan Lan-ffwyst yr un pedwar gris, 3.40 metr wrth 3.40 metr, yr un siamffr dwfn dan yr isaf, a stopiau broetsiog ar garreg soced wythochrog, ac uwch eu pennau mae’n cadw 2.18 metr o’i choes ganoloesol. Bryngwyn yw’r un wahanol o’r chwech: un gris 1.07 metr wrth 1.07 metr, carreg soced â stopiau broetsiog plaen a brig wedi’i siamffro, a choes a phen modern.[[cite:" + _CLF + "," + _CBG + "]]"),
    ("Mitchell recorded all six in 1893, five of them in so many words on the south side of their churches, and she measured them in feet and inches. Her figures and Cadw’s metres are given below, each to its own writer.[[cite:" + _MALL + "]]",
     "Cofnododd Mitchell y chwech yn 1893, a dywed yn blaen fod pump ohonynt ar ochr ddeheuol eu heglwysi; mesurodd hwy mewn troedfeddi a modfeddi. Rhoddir ei ffigurau hi a metrau Cadw isod, pob un i’w awdur ei hun.[[cite:" + _MALL + "]]"),

    ("## Llanvetherine, the Church of Gwytherin",
     "## Llanwytherin, Eglwys Gwytherin"),
    ("Llanvetherine lies 5 miles north-east by east of Abergavenny, as Lewis gave it. He found the parish ‘bounded on the east by the river Trothy, and situated on the road from Ross to Abergavenny’, with 212 people in 1848, and noted that the stone beneath it ‘is quarried for paving’.[[cite:" + _LLV + "]]",
     "Mae Llanwytherin 5 milltir i’r gogledd-ddwyrain wrth ddwyrain o’r Fenni, fel y rhoddodd Lewis hi. Cafodd ef fod afon Troddi yn ffin i’r plwyf ar y dwyrain a’i fod ar y ffordd o Rosan ar Wy i’r Fenni, â 212 o bobl yn 1848, a nododd fod y garreg oddi tano yn cael ei chloddio ar gyfer palmant.[[cite:" + _LLV + "]]"),
    ("The name is the church of Gwytherin. The Lives of the British Saints write that the parish name was spoken ‘Llanverin’, that the church was granted to the Church of Llandaff in the time of Bishop Nudd under the name Ecclesia Gueithirin, and that the fourteenth-century additions to the Book of Llandaff write it Llanwytheryn. The saint’s name, they add, comes from the Latin Victorinus. The grant, with its bounds along the Trothy, is told on Saint Gwytherin’s own page.[[cite:" + _GWL + "," + _GWD + "]]",
     "Eglwys Gwytherin yw ystyr yr enw. Mae The Lives of the British Saints yn ysgrifennu mai ‘Llanverin’ oedd ynganiad enw’r plwyf, i’r eglwys gael ei rhoi i Eglwys Llandaf yn amser yr Esgob Nudd dan yr enw Ecclesia Gueithirin, a bod ychwanegiadau’r bedwaredd ganrif ar ddeg at Lyfr Llandaf yn ei ysgrifennu’n Llanwytheryn. Daw enw’r sant, meddant, o’r Lladin Victorinus. Mae’r rhodd, a’i therfynau ar hyd y Troddi, wedi’i hadrodd ar dudalen Sant Gwytherin ei hun.[[cite:" + _GWL + "," + _GWD + "]]"),
    ("Today the church is dedicated to St James the Elder, as Lewis and Cadw both give it, but the saint of the name is still in the churchyard. Lewis wrote that ‘on the outside is a tombstone with a rudely-executed effigy of the patron saint’, and The Lives of the British Saints describe it as the effigy of a priest, once in the chancel and now in the churchyard, bearing the words ‘S. Vetterinus’ and ‘Iacob P’sona’.[[cite:" + _LLV + "," + _CLV + "," + _GWL + "]]",
     "Heddiw mae’r eglwys wedi’i chysegru i Sant Iago Hynaf, fel y mae Lewis a Cadw ill dau yn ei rhoi, ond mae sant yr enw yn y fynwent o hyd. Ysgrifennodd Lewis fod carreg fedd y tu allan â delw arw o nawddsant yr eglwys arni, ac mae The Lives of the British Saints yn ei disgrifio fel delw offeiriad, a fu unwaith yn y gangell ac sydd bellach yn y fynwent, â’r geiriau ‘S. Vetterinus’ ac ‘Iacob P’sona’ arni.[[cite:" + _LLV + "," + _CLV + "," + _GWL + "]]"),
    ("Inside, Lewis saw ‘several tombstones sculptured in bas-relief to the Powell family’. Cadw’s listing of the church names them: early seventeenth-century tombstones on each side of the altar with effigies of the Rev. David Powell, who died in 1621, and Mary Powell his wife. Cadw dates most of the church to the late fifteenth century, with a fifteenth-century wagon roof in the chancel, fragments of medieval glass in the east window, and a north window of 1976 showing St James and St Gwitherin side by side.[[cite:" + _LLV + "," + _F10 + "]]",
     "Y tu mewn, gwelodd Lewis sawl carreg fedd â cherfwaith boglynnog i deulu Powell. Mae rhestriad Cadw o’r eglwys yn eu henwi: cerrig beddau o ddechrau’r ail ganrif ar bymtheg bob ochr i’r allor, â delwau o’r Parch. David Powell, a fu farw yn 1621, a Mary Powell ei wraig. Mae Cadw yn dyddio’r rhan fwyaf o’r eglwys i ddiwedd y bymthegfed ganrif, â tho talcen crwn o’r bymthegfed ganrif yn y gangell, darnau o wydr canoloesol yn y ffenestr ddwyreiniol, a ffenestr ogleddol o 1976 yn dangos Sant Iago a Sant Gwytherin ochr yn ochr.[[cite:" + _LLV + "," + _F10 + "]]"),

    ("## The Llanvetherine Cross",
     "## Croes Llanwytherin"),
    ("The cross stands in the churchyard on the four steps, 3.54 metres square at ground level. Its socket-stone is the largest of the six, 0.99 metres wide and 0.85 metres high, and on its corners Cadw records large incised broached stops, with cable moulding around the stops and the top edge. The lowest step is deeply chamfered underneath, and the shaft is gone.[[cite:" + _CLV + "]]",
     "Saif y groes yn y fynwent ar ei phedwar gris, 3.54 metr wrth 3.54 metr ar lefel y ddaear. Ei charreg soced yw’r fwyaf o’r chwech, 0.99 metr o led a 0.85 metr o uchder, ac ar ei chorneli mae Cadw yn cofnodi stopiau broetsiog mawr wedi’u torri i mewn, â mowldin rhaff o amgylch y stopiau a’r ymyl uchaf. Mae ochr isaf y gris isaf wedi’i siamffro’n ddwfn, ac mae’r goes wedi mynd.[[cite:" + _CLV + "]]"),
    ("Mitchell wrote of a ‘Base, 3 feet 2 inches square and 2 feet 8 inches high, broached at corners. There are four steps much worn but handsome, the lowest is bevilled and is 11 feet 6 inches square. On South side of Church.’[[cite:" + _M8 + "]]",
     "Ysgrifennodd Mitchell am fôn 3 troedfedd 2 fodfedd sgwâr a 2 droedfedd 8 modfedd o uchder, broetsiog ar y corneli. Yn ei geiriau hi, ‘Mae pedwar gris, wedi treulio’n fawr ond yn hardd; mae’r isaf yn befel ac yn 11 troedfedd 6 modfedd sgwâr. Ar ochr ddeheuol yr eglwys.’[[cite:" + _M8 + "]]"),

    ("## White Castle Near Llanvetherine",
     "## Y Castell Gwyn ger Llanwytherin"),
    ("1.0 mile east-south-east of the Llanvetherine cross stand the ruins of White Castle. Coxe placed them ‘a mile and a half to the north of Landeilo Cresseney’, on ‘the ridge of an eminence, surrounded with a deep moat’, and strengthened with six round towers.[[cite:" + _XWC + "]]",
     "1.0 milltir i’r dwyrain-dde-ddwyrain o groes Llanwytherin saif adfeilion y Castell Gwyn. Gosododd Coxe hwy filltir a hanner i’r gogledd o Landeilo Gresynni, ar grib bryncyn â ffos ddofn o’i amgylch, wedi’u cryfhau â chwe thŵr crwn.[[cite:" + _XWC + "]]"),
    ("He gave its names from old documents, Whyt Castle, Castell Blaunch and Album Castrum, and wrote that it ‘is said to derive its name from sir Gwyn ap Gwaithvoed, its possessor at the time of the Norman invasion. Hence it was called Castell Gwyn, and as Gwyn in the Welsh tongue signifies White, obtained the name of White Castle.’[[cite:" + _XWC + "]]",
     "Rhoddodd ei enwau o hen ddogfennau, Whyt Castle, Castell Blaunch ac Album Castrum, ac ysgrifennodd y dywedir iddo gael ei enw gan Syr Gwyn ap Gwaethfoed, ei berchennog adeg goresgyniad y Normaniaid; felly y’i galwyd yn Gastell Gwyn, ac am mai ‘white’ yw ystyr gwyn yn Gymraeg, cafodd yr enw White Castle.[[cite:" + _XWC + "]]"),

    ("## Llangattock Lingoed, a Church of Cadog",
     "## Llangatwg Lingoed, Eglwys Cadog"),
    ("1.8 miles north of Llanvetherine is Llangattock Lingoed, the church of Cadog. Lewis gave it to ‘St. Cadocus’ and found 203 people in a parish whose ‘surface is moderately undulated, and portions of the higher grounds present exceedingly fine views’, with quarries of stone ‘raised for building and for the roads’. ‘The church is an ancient structure,’ he wrote.[[cite:" + _LLG + "]]",
     "1.8 milltir i’r gogledd o Lanwytherin mae Llangatwg Lingoed, eglwys Cadog. Rhoddodd Lewis hi i ‘St. Cadocus’ a chafodd 203 o bobl mewn plwyf â’i dir yn weddol donnog, a rhannau o’r tir uchel yn rhoi golygfeydd hynod o braf, â chwareli carreg ar gyfer adeiladu a’r ffyrdd. Adeilad hynafol yw’r eglwys, meddai.[[cite:" + _LLG + "]]"),
    ("!! mon-llangattock-lingoed-churchyard-cross", "!! mon-llangattock-lingoed-churchyard-cross"),
    ("The Lives of the British Saints list it among the Welsh churches ‘under the patronage of S. Cadoc or Catwg’, as ‘Llangattock Lingoed (? formerly Llangatwg Lennig)’, beside Llangattock nigh Usk, Llangattock Feibion Afel, Caerleon, Raglan and Trevethin in Gwent and Llancarfan in Glamorgan.[[cite:" + _CAD + "]] Grosmont Castle stands 3.8 miles to the north-east.",
     "Mae The Lives of the British Saints yn ei rhestru ymhlith eglwysi Cymru dan nawdd Sant Cadog neu Gatwg, fel Llangatwg Lingoed (gynt Llangatwg Lennig, efallai), ochr yn ochr â Llangatwg Dyffryn Wysg, Llangatwg Feibion Afel, Caerllion, Rhaglan a Threfddyn yng Ngwent a Llancarfan ym Morgannwg.[[cite:" + _CAD + "]] Saif Castell y Grysmwnt 3.8 milltir i’r gogledd-ddwyrain."),
    ("The cross stands on four steps 3.43 metres square at ground level, the lowest deeply chamfered underneath. Its socket-stone, 0.76 metres wide and 0.57 metres high, has large keeled broached stops at the corners and cable moulding around the stops and the top edge. The shaft does not survive.[[cite:" + _CLG + "]]",
     "Saif y groes ar bedwar gris 3.43 metr wrth 3.43 metr ar lefel y ddaear, ac ochr isaf yr isaf wedi’i siamffro’n ddwfn. Mae gan ei charreg soced, 0.76 metr o led a 0.57 metr o uchder, stopiau broetsiog cilbrennog mawr ar y corneli a mowldin rhaff o amgylch y stopiau a’r ymyl uchaf. Nid yw’r goes wedi goroesi.[[cite:" + _CLG + "]]"),
    ("Mitchell found the ‘Remains of a churchyard cross on the South side of Church, much dilapidated’, with a ‘Good base with corners moulded and ribbed, 2 feet 6 inches square and 1 foot 10 inches high’. She gave the four steps as ‘11 feet 5 inches, 11 feet, 6 feet, and 4 feet square; and 1 foot 10 inches, 8 inches, 8 inches, and 8 inches high. The lowest one is bevilled underneath.’[[cite:" + _M7 + "]]",
     "Cafodd Mitchell olion croes mynwent ar ochr ddeheuol yr eglwys, wedi dadfeilio’n fawr, â bôn da a’i gorneli wedi’u mowldio a’u hasennu, 2 droedfedd 6 modfedd sgwâr ac 1 droedfedd 10 modfedd o uchder. Rhoddodd y pedwar gris yn 11 troedfedd 5 modfedd, 11 troedfedd, 6 troedfedd a 4 troedfedd sgwâr, ac 1 droedfedd 10 modfedd, 8 modfedd, 8 modfedd ac 8 modfedd o uchder, a’r isaf yn befel oddi tano.[[cite:" + _M7 + "]]"),

    ("## Llanvapley and Saint Mabli",
     "## Llanfable a Santes Mabli"),
    ("1.9 miles south of Llanvetherine is Llanvapley, the church of Mabli. Lewis gave it to ‘St. Mapley’ and set it ‘on the old road from Abergavenny to Monmouth’, a parish of 819 acres of arable and pasture ‘in nearly equal portions’, its clay ‘producing good wheat’, with the Trothy passing on the east. ‘The church is in the early English style,’ he wrote.[[cite:" + _LLP + "]]",
     "1.9 milltir i’r de o Lanwytherin mae Llanfable, eglwys Mabli. Rhoddodd Lewis hi i ‘St. Mapley’ a’i gosod ar yr hen ffordd o’r Fenni i Drefynwy, plwyf o 819 erw o dir âr a phorfa bron yn gyfartal, a’i glai yn tyfu gwenith da, â’r Troddi yn llifo heibio ar y dwyrain. Mae’r eglwys, meddai, yn y dull Seisnig cynnar.[[cite:" + _LLP + "]]"),
    ("Coxe knew the same road. Of the two high roads from Abergavenny to Monmouth, the upper, ‘which is shorter, but more hilly, skirts the northern side of the Little Skyrrid, passes through Lanvaply, Landeilo Cresseney, and Rockfield, and joins the lower road near the gate of the Monnow.’[[cite:" + _X283 + "]]",
     "Roedd Coxe yn adnabod yr un ffordd. O’r ddwy briffordd o’r Fenni i Drefynwy, mae’r uchaf, sy’n fyrrach ond yn fwy bryniog, meddai, yn mynd heibio i ochr ogleddol yr Ysgyryd Fach, drwy Lanfable, Llandeilo Gresynni a Llanfihangel Ystum Llywern, ac yn ymuno â’r ffordd isaf ger porth Mynwy.[[cite:" + _X283 + "]]"),
    ("The Lives of the British Saints write that Mable ‘is mentioned in the Iolo MSS. as a Saint in Gwent’, a virgin, and that ‘the church of Llanvapley, in Monmouthshire, is under her invocation’. Her name is in Glamorgan too: they note that ‘Cefn Mabley is the name of a well-known mansion on the Rumney’. Cadw gives the church as St Mabli’s.[[cite:" + _BMA + "," + _CLP + "]]",
     "Mae The Lives of the British Saints yn ysgrifennu bod Mabli yn cael ei henwi yn Llawysgrifau Iolo yn santes yng Ngwent, yn wyryf, a bod eglwys Llanfable yn Sir Fynwy dan ei nawdd hi. Mae ei henw ym Morgannwg hefyd: maent yn nodi mai Cefn Mabli yw enw plasty adnabyddus ar afon Rhymni. Mae Cadw yn rhoi’r eglwys yn eglwys Santes Mabli.[[cite:" + _BMA + "," + _CLP + "]]"),
    ("Her cross has the broadest steps of the six, 4.0 metres square at ground level, the lowest deeply chamfered underneath. The socket-stone, 0.92 metres wide and 0.67 metres high, has large keeled broached stops and cable moulding around the stops and the top edge, and the shaft is gone.[[cite:" + _CLP + "]]",
     "Gan ei chroes hi y mae grisiau lletaf y chwech, 4.0 metr wrth 4.0 metr ar lefel y ddaear, ac ochr isaf yr isaf wedi’i siamffro’n ddwfn. Mae gan y garreg soced, 0.92 metr o led a 0.67 metr o uchder, stopiau broetsiog cilbrennog mawr a mowldin rhaff o amgylch y stopiau a’r ymyl uchaf, ac mae’r goes wedi mynd.[[cite:" + _CLP + "]]"),
    ("Mitchell called it ‘A good base, 3 feet square and 2 feet 4 inches high, with corners ribbed and moulded in the usual manner’, on four steps, ‘the lowest (bevilled) 12 feet square and 1 foot 4 inches high’. In 1893 the steps were ‘much dilapidated and overgrown with a great quantity of herbage’.[[cite:" + _M8 + "]]",
     "Galwodd Mitchell hi yn fôn da, 3 troedfedd sgwâr a 2 droedfedd 4 modfedd o uchder, â’i gorneli wedi’u hasennu a’u mowldio yn y dull arferol, ar bedwar gris, a’r isaf (yn befel) yn 12 troedfedd sgwâr ac 1 droedfedd 4 modfedd o uchder. Yn 1893 roedd y grisiau wedi dadfeilio’n fawr ac wedi’u gordyfu gan lawer iawn o lystyfiant.[[cite:" + _M8 + "]]"),

    ("## Llanfoist Under the Blorenge",
     "## Llan-ffwyst o dan y Blorens"),
    ("5.0 miles west of Llanvapley, Llanfoist lies below the Blorenge, 0.9 miles west-south-west of Abergavenny Castle. Its saint is Ffwyst. The Lives of the British Saints write that ‘In the Iolo MSS. Ffwyst is entered as a saint of Gwent, without pedigree, implying that he is the patron of Llanffwyst, now Llanfoist near Abergavenny’. The church is now given to St Faith, they explain, ‘Faith being the nearest approach to the name’, and Lewis and Cadw both name it St Faith’s.[[cite:" + _BFF + "," + _LLF + "," + _CLF + "]]",
     "5.0 milltir i’r gorllewin o Lanfable, mae Llan-ffwyst o dan y Blorens, 0.9 milltir i’r gorllewin-dde-orllewin o Gastell y Fenni. Ffwyst yw ei sant. Mae The Lives of the British Saints yn ysgrifennu bod Ffwyst yn cael ei gofnodi yn Llawysgrifau Iolo yn sant o Went, heb ach, sy’n awgrymu mai ef yw nawddsant Llanffwyst, Llan-ffwyst heddiw ger y Fenni. Rhoddir yr eglwys bellach i Santes Ffydd, meddant, am mai Ffydd (Faith) yw’r enw agosaf at ei enw ef, ac mae Lewis a Cadw ill dau yn ei henwi’n eglwys Santes Ffydd.[[cite:" + _BFF + "," + _LLF + "," + _CLF + "]]"),
    ("Coxe saw the Blorenge rise to the west of Abergavenny, ‘magnificent from its height and continuity’, its summit ‘covered with russet herbage, without a single bush’, and at its northern end ‘the rich knoll of Upper Lanfoist presents a wood of fine oak, ash, and elm, forming an extensive mantle of thick and dark foliage’.[[cite:" + _X164 + "]]",
     "Gwelodd Coxe y Blorens yn codi i’r gorllewin o’r Fenni, yn odidog o ran ei huchder a’i hyd, a’i chopa dan borfa goch heb un llwyn, ac ar ei phen gogleddol, meddai, mae bryncyn cyfoethog Llan-ffwyst Uchaf yn dangos coed derw, onnen a llwyfen braf, fel mantell eang o ddail trwchus tywyll.[[cite:" + _X164 + "]]"),
    ("In his day the canal was coming. ‘A new canal from Brecknock now forming,’ he wrote, ‘runs parallel to the right bank of the Usk, from Brecknock to Lanfoist, above Abergavenny, and from thence above Lanellen and Lanover, by Mamhilad to Pont y Moel.’[[cite:" + _X43 + "]]",
     "Yn ei ddydd ef roedd y gamlas ar ddod. Ysgrifennodd fod camlas newydd o Aberhonddu, a oedd yn cael ei llunio, yn rhedeg yn gyfochrog â glan dde Wysg, o Aberhonddu i Lan-ffwyst uwchlaw’r Fenni, ac oddi yno uwchlaw Llanelen a Llanofer, heibio i Famheilad i Bont-y-moel.[[cite:" + _X43 + "]]"),
    ("By 1848 Lewis found 1,500 people in a parish that ‘abounds with coal, ironstone, and limestone’, the produce ‘chiefly forwarded to the Blaenavon iron-works’. The Brecon and Abergavenny canal and the tram-road from Hereford passed through it. The parish took in most of the Blorenge, which he gave as ‘1720 feet high’; ‘along the brow proceeds a tram-road, and down the centre are four inclined planes, passing over the Abergavenny canal, to the village of Llanfoist, where are extensive limekilns.’ Of the old parish church he wrote only that it ‘is an ancient structure’.[[cite:" + _LLF + "]]",
     "Erbyn 1848 cafodd Lewis 1,500 o bobl mewn plwyf llawn glo, mwyn haearn a chalchfaen, a’r cynnyrch yn mynd yn bennaf i waith haearn Blaenafon. Roedd camlas Aberhonddu a’r Fenni a’r dramffordd o Henffordd yn mynd drwyddo. Roedd y rhan fwyaf o’r Blorens yn y plwyf, a rhoddodd ef ei huchder yn 1720 troedfedd; ar hyd ei hael, meddai, mae tramffordd, ac i lawr ei chanol bedair inclein dros gamlas y Fenni i bentref Llan-ffwyst, lle mae odynau calch helaeth. Am yr hen eglwys blwyf, dim ond dweud ei bod yn adeilad hynafol a wnaeth.[[cite:" + _LLF + "]]"),
    ("It was at Llanfoist that Blaenavon’s iron once came down to the canal.[[cite:" + _BLA + "]]",
     "Yn Llan-ffwyst y deuai haearn Blaenafon i lawr at y gamlas gynt.[[cite:" + _BLA + "]]"),

    ("## The Llanfoist Cross",
     "## Croes Llan-ffwyst"),
    ("Of the six, the Llanfoist cross keeps the most of its medieval self. Cadw records an octagonal medieval shaft 2.18 metres high, 0.28 metres wide at the base and tapering to 0.24 metres at the top, with large pyramid stops at its foot. It rises from an octagonal socket-stone 0.92 metres wide and 0.63 metres high, with large broached stops at the corners, on four ashlar-built steps 3.40 metres square at ground level, the lowest deeply chamfered underneath.[[cite:" + _CLF + "]]",
     "O’r chwech, croes Llan-ffwyst sy’n cadw fwyaf ohoni ei hun o’r oesoedd canol. Mae Cadw yn cofnodi coes ganoloesol wythochrog 2.18 metr o uchder, 0.28 metr o led wrth ei bôn ac yn meinhau i 0.24 metr ar y brig, â stopiau pyramid mawr wrth ei throed. Cyfyd o garreg soced wythochrog 0.92 metr o led a 0.63 metr o uchder, â stopiau broetsiog mawr ar y corneli, ar bedwar gris o gerrig nadd 3.40 metr wrth 3.40 metr ar lefel y ddaear, ac ochr isaf yr isaf wedi’i siamffro’n ddwfn.[[cite:" + _CLF + "]]"),
    ("!! mon-llanfoist-churchyard-cross", "!! mon-llanfoist-churchyard-cross"),
    ("Mitchell saw ‘A handsome square base, broached and ribbed at the corners, 2 feet 2 inches high, and 3 feet square: standing on four steps of good hewn stone, the lower one bevilled’. She gave the steps as 11 feet 4 inches, 8 feet 4 inches, 6 feet 4 inches and 4 feet 4 inches square, and 1 foot 3 inches, 10, 9 and 8 inches high. ‘About 7 feet of the ancient shaft remain. It stands on the South side of the Church.’[[cite:" + _M7 + "]]",
     "Gwelodd Mitchell fôn sgwâr hardd, broetsiog ac asennog ar y corneli, 2 droedfedd 2 fodfedd o uchder a 3 troedfedd sgwâr, yn sefyll ar bedwar gris o gerrig nadd da, a’r isaf yn befel. Rhoddodd y grisiau yn 11 troedfedd 4 modfedd, 8 troedfedd 4 modfedd, 6 troedfedd 4 modfedd a 4 troedfedd 4 modfedd sgwâr, ac yn 1 droedfedd 3 modfedd, 10, 9 ac 8 modfedd o uchder. Yn ei geiriau hi, ‘Erys tua 7 troedfedd o’r hen goes. Saif ar ochr ddeheuol yr eglwys.’[[cite:" + _M7 + "]]"),

    ("## Llanfair Kilgeddin by the Usk",
     "## Llanfair Cilgedin ger Wysg"),
    ("3.4 miles south of Llanvapley, down by the Usk, is Llanfair Kilgeddin, the church of Mary. Coxe walked with Mr Rickards of Llansantffraed from Clytha House to the banks of the Usk, ‘nearly opposite to the church of Lanvair Kilgeden, which is singularly picturesque, from its solitary situation in the midst of fields, at a distance from any house, and surrounded by venerable yews’. There, he wrote, the river ‘is interrupted by the Clytha hills, turns at right angles, and runs in a strait direction under the precipitous and woody ridge’, and he went down the river by boat to Trostrey forge.[[cite:" + _X160 + "]]",
     "3.4 milltir i’r de o Lanfable, i lawr ger Wysg, mae Llanfair Cilgedin, eglwys Fair. Cerddodd Coxe gyda Mr Rickards o Lansanffraid o dŷ Clytha at lannau Wysg, bron gyferbyn ag eglwys Llanfair Cilgedin, sydd, meddai, yn hynod o hardd am ei bod yn sefyll ar ei phen ei hun yng nghanol caeau, ymhell o unrhyw dŷ, a choed yw hynafol o’i hamgylch. Yno, ysgrifennodd, mae bryniau Clytha yn torri ar draws yr afon, sy’n troi ar ongl sgwâr ac yn rhedeg yn syth o dan y grib serth goediog, ac aeth i lawr yr afon mewn cwch i efail Trostre.[[cite:" + _X160 + "]]"),
    ("Lewis found the parish ‘bounded on the north-west and south-east by the Usk river, over which, at the former point, is a bridge of stone, and at the latter a suspension-bridge’, crossed by the new road from Abergavenny to Usk, with 276 people. ‘The church consists of a nave and chancel, separated by a carved screen: in the churchyard are some fine yew-trees.’[[cite:" + _LLK + "]]",
     "Cafodd Lewis fod afon Wysg yn ffin i’r plwyf ar y gogledd-orllewin a’r de-ddwyrain, â phont garreg drosti yn y naill fan a phont grog yn y llall, a’r ffordd newydd o’r Fenni i Frynbuga yn ei groesi, â 276 o bobl. Mae’r eglwys, meddai, yn gorff a changell â sgrîn gerfiedig rhyngddynt, ac yn y fynwent mae coed yw braf.[[cite:" + _LLK + "]]"),
    ("Among the yews stands the cross. Cadw records four ashlar-built steps 3.40 metres square at ground level, the lowest deeply chamfered underneath, and a socket-stone 0.86 metres wide and 0.72 metres high with large keeled broached stops and cable moulding around the stops and the top edge. Above it, 0.76 metres of the octagonal medieval shaft survive.[[cite:" + _CLK + "]]",
     "Ymhlith y coed yw saif y groes. Mae Cadw yn cofnodi pedwar gris o gerrig nadd 3.40 metr wrth 3.40 metr ar lefel y ddaear, ac ochr isaf yr isaf wedi’i siamffro’n ddwfn, a charreg soced 0.86 metr o led a 0.72 metr o uchder â stopiau broetsiog cilbrennog mawr a mowldin rhaff o amgylch y stopiau a’r ymyl uchaf. Uwch ei phen mae 0.76 metr o’r goes ganoloesol wythochrog wedi goroesi.[[cite:" + _CLK + "]]"),
    ("Mitchell saw the ‘Base and about 2 feet 6 inches of shaft, mounted on four rough steps broken and worn’, the base 2 feet 9 inches square and 2 feet 4 inches high, and she noted: ‘The lowest step, which is hollowed out to serve as a seat, is 11 feet square.’ The four steps together, she wrote, were 6 feet 4 inches high.[[cite:" + _M11 + "]]",
     "Gwelodd Mitchell y bôn a thua 2 droedfedd 6 modfedd o goes, ar bedwar gris garw wedi torri a threulio, a’r bôn yn 2 droedfedd 9 modfedd sgwâr a 2 droedfedd 4 modfedd o uchder, a nododd fod y gris isaf, sydd wedi’i gafnu i fod yn sedd, yn 11 troedfedd sgwâr. Roedd y pedwar gris gyda’i gilydd, meddai, yn 6 troedfedd 4 modfedd o uchder.[[cite:" + _M11 + "]]"),

    ("## Bryngwyn and Miss Crawley",
     "## Bryngwyn a Miss Crawley"),
    ("2.2 miles east-north-east of Llanfair Kilgeddin is Bryngwyn, the church of St Peter. Lewis found 306 people in a parish ‘situated near the left bank of the river Usk, and intersected by the old and new roads from Monmouth to Abergavenny’. Its surface was ‘boldly undulated, and from some elevated portions, especially from a place called Camp Hill, very beautiful views are obtained’, and the petty sessions for the division of Raglan met on the third Monday of each month ‘at Cross Buchan, in the parish’.[[cite:" + _LBG + "]] Coxe’s lower road from Abergavenny to Monmouth turned east near Clytha ‘through Bringwin and Tregaer’.[[cite:" + _X283 + "]]",
     "2.2 milltir i’r dwyrain-gogledd-ddwyrain o Lanfair Cilgedin mae Bryngwyn, eglwys Sant Pedr. Cafodd Lewis 306 o bobl mewn plwyf ger glan chwith afon Wysg, a’r hen ffordd a’r ffordd newydd o Drefynwy i’r Fenni yn ei groesi. Roedd ei dir yn donnog iawn, ac o rannau uchel, yn enwedig o le a elwir Camp Hill, ceid golygfeydd hardd iawn, a chyfarfyddai sesiynau bach adran Rhaglan ar drydydd dydd Llun pob mis yn Cross Buchan yn y plwyf.[[cite:" + _LBG + "]] Trodd ffordd isaf Coxe o’r Fenni i Drefynwy tua’r dwyrain ger Clytha, drwy Fryngwyn a Thregaer.[[cite:" + _X283 + "]]"),
    ("Here the cross is different from its neighbours. Cadw records one ashlar-built step, 1.07 metres square and 0.19 metres high, and on it a square-octagonal socket-stone about 0.81 metres wide and 0.51 metres high, with large, plain broached stops and a chamfered top. The socket carries a modern shaft and head; the cross was recorded in its present position in 1893.[[cite:" + _CBG + "]]",
     "Yma mae’r groes yn wahanol i’w chymdogion. Mae Cadw yn cofnodi un gris o gerrig nadd, 1.07 metr wrth 1.07 metr a 0.19 metr o uchder, ac arno garreg soced sgwâr-wythochrog tua 0.81 metr o led a 0.51 metr o uchder, â stopiau broetsiog plaen mawr a brig wedi’i siamffro. Mae’r soced yn dal coes a phen modern; cofnodwyd y groes yn ei safle presennol yn 1893.[[cite:" + _CBG + "]]"),
    ("That record was Mitchell’s: ‘Has a restored churchyard cross on the South side of the Church. The base is ancient, with the usual broached corners. It is 2 feet 8 inches square and 1 foot 9 inches high.’[[cite:" + _M10 + "]]",
     "Mitchell a’i cofnododd: mae ganddi, meddai, groes mynwent wedi’i hadfer ar ochr ddeheuol yr eglwys; mae’r bôn yn hynafol, â’r corneli broetsiog arferol, ac mae’n 2 droedfedd 8 modfedd sgwâr ac 1 droedfedd 9 modfedd o uchder.[[cite:" + _M10 + "]]"),
    ("Bryngwyn had a part in her book beyond its own cross. Among those she thanked was ‘Miss Crawley of Bryngwyn for guidance and information concerning the wayside crosses in her neighbourhood’, and it was through Miss Crawley that the story of the cross on Cross Llwyd Farm reached her. Raglan churchyard cross stands 1.7 miles south-east of Bryngwyn, and Llanarth’s 1.4 miles north-west; both are told on their own page.[[cite:" + _M5 + ",m113-mitchell-wayside]]",
     "Roedd gan Fryngwyn ran yn ei llyfr y tu hwnt i’w chroes ei hun. Ymhlith y rhai y diolchodd iddynt roedd Miss Crawley o Fryngwyn, am arweiniad a gwybodaeth am y croesau ymyl ffordd yn ei hardal, a thrwy Miss Crawley y daeth hanes y groes ar Fferm Croes Llwyd ati. Saif croes mynwent Rhaglan 1.7 milltir i’r de-ddwyrain o Fryngwyn, a chroes Llanarth 1.4 milltir i’r gogledd-orllewin; mae’r ddwy wedi’u hadrodd ar eu tudalen eu hunain.[[cite:" + _M5 + ",m113-mitchell-wayside]]"),

    ("## Six Crosses of Gwent Uwch Coed",
     "## Chwe Chroes Gwent Uwch Coed"),
    ("Much of Gwent spoke Cymraeg (Welsh) when Coxe toured it, and the names of its churches still carry their saints.[[cite:" + _CXI + "]] At Llanvetherine the name keeps Gwytherin, whose church was given to Llandaff in the days of Bishop Nudd, and a carved priest marked ‘S. Vetterinus’ is in the churchyard. At Llangattock Lingoed the church belongs to Cadog, at Llanvapley to Mabli, a saint of Gwent, and at Llanfoist to Ffwyst, whose name stands behind its dedication to St Faith.[[cite:" + _GWL + "," + _CAD + "," + _BMA + "," + _BFF + "]]",
     "Siaradai llawer o Went Gymraeg pan deithiodd Coxe drwyddi, ac mae enwau ei heglwysi yn dal i gario eu saint.[[cite:" + _CXI + "]] Yn Llanwytherin mae’r enw yn cadw Gwytherin, y rhoddwyd ei eglwys i Landaf yn nyddiau’r Esgob Nudd, ac mae offeiriad cerfiedig â’r geiriau ‘S. Vetterinus’ arno yn y fynwent. Yn Llangatwg Lingoed mae’r eglwys yn eiddo i Gadog, yn Llanfable i Fabli, santes o Went, ac yn Llan-ffwyst i Ffwyst, y mae ei enw y tu ôl i’w chysegriad i Santes Ffydd.[[cite:" + _GWL + "," + _CAD + "," + _BMA + "," + _BFF + "]]"),
    ("In 1893 Mitchell found the cross at Llanvetherine worn but handsome, at Llanvapley overgrown, at Llangattock Lingoed dilapidated, at Llanfair Kilgeddin with its lowest step hollowed into a seat, at Bryngwyn restored, and at Llanfoist still holding about seven feet of its ancient shaft. Cadw’s records show the same stones today, four of them so alike in their steps, sockets and cable-moulded stops that they read as one family. Under the Blorenge and along the Trothy and the Usk, the six crosses still stand where the people of these parishes once came in procession and heard the words of life from the steps, in the churchyards of the saints of Gwent.[[cite:" + _MALL + "," + _ALL + "," + _MI + "]]",
     "Yn 1893 cafodd Mitchell y groes yn Llanwytherin wedi treulio ond yn hardd, yn Llanfable wedi’i gordyfu, yn Llangatwg Lingoed wedi dadfeilio, yn Llanfair Cilgedin a’i gris isaf wedi’i gafnu’n sedd, ym Mryngwyn wedi’i hadfer, ac yn Llan-ffwyst yn dal tua saith troedfedd o’i hen goes. Mae cofnodion Cadw yn dangos yr un cerrig heddiw, pedair ohonynt mor debyg yn eu grisiau, eu socedi a’u stopiau â mowldin rhaff nes eu bod yn darllen fel un teulu. O dan y Blorens ac ar hyd y Troddi a Wysg, mae’r chwe chroes yn dal i sefyll lle deuai pobl y plwyfi hyn gynt mewn gorymdaith a chlywed geiriau’r bywyd o’r grisiau, ym mynwentydd saint Gwent.[[cite:" + _MALL + "," + _ALL + "," + _MI + "]]"),

    ("-> person-gwytherin.html | Saint Gwytherin", "-> person-gwytherin.html | Sant Gwytherin"),
    ("-> person-cadog.html | Saint Cadog", "-> person-cadog.html | Sant Cadog"),
    ("-> place-white-castle.html | White Castle", "-> place-white-castle.html | Y Castell Gwyn"),
    ("-> place-grosmont-castle.html | Grosmont Castle", "-> place-grosmont-castle.html | Castell y Grysmwnt"),
    ("-> town-abergavenny.html | Abergavenny", "-> town-abergavenny.html | Y Fenni"),
    ("-> place-abergavenny-castle.html | Abergavenny Castle", "-> place-abergavenny-castle.html | Castell y Fenni"),
    ("-> story-brecknock-abergavenny-canal.html | The Brecknock and Abergavenny Canal", "-> story-brecknock-abergavenny-canal.html | Camlas Aberhonddu a’r Fenni"),
    ("-> place-blaenavon.html | Blaenavon", "-> place-blaenavon.html | Blaenafon"),
    ("-> story-book-of-llandaff.html | The Book of Llandaff", "-> story-book-of-llandaff.html | Llyfr Llandaf"),
    ("-> place-cantref-gwent-uwch-coed.html | The Cantref of Gwent Uwch Coed", "-> place-cantref-gwent-uwch-coed.html | Cantref Gwent Uwch Coed"),
    ("-> place-churchyard-crosses-of-llanarth-bettws-newydd-and-raglan.html | Churchyard Crosses of Llanarth, Bettws Newydd and Raglan",
     "-> place-churchyard-crosses-of-llanarth-bettws-newydd-and-raglan.html | Croesau Mynwent Llanarth, Betws Newydd a Rhaglan"),
    ("-> place-churchyard-crosses-of-llanover-llanwenarth-and-cwmyoy.html | Churchyard Crosses of Llanover, Llanwenarth and Cwmyoy",
     "-> place-churchyard-crosses-of-llanover-llanwenarth-and-cwmyoy.html | Croesau Mynwent Llanofer, Llanwenarth a Chwm-iou"),
    ("-> place-crosses-of-mitchel-troy-penallt-kilgwrrwg-and-st-arvans.html | Crosses of Mitchel Troy, Penallt, Kilgwrrwg and St Arvans",
     "-> place-crosses-of-mitchel-troy-penallt-kilgwrrwg-and-st-arvans.html | Croesau Llanfihangel Troddi, Penallt, Cilgwrrwg a Sain Arfan"),
    ("-> place-churchyard-crosses-of-dingestow-llangovan-and-trellech.html | Churchyard Crosses of Dingestow, Llangovan and Trellech",
     "-> place-churchyard-crosses-of-dingestow-llangovan-and-trellech.html | Croesau Mynwent Llanddingad, Llangofen a Thryleg"),
    ("-> place-churchyard-crosses-of-magor-undy-portskewett-and-penterry.html | Churchyard Crosses of Magor, Undy, Portskewett and Penterry",
     "-> place-churchyard-crosses-of-magor-undy-portskewett-and-penterry.html | Croesau Mynwent Magwyr, Gwndy, Porthsgiwed a Phenterri"),
])

PLACES = [
    ("churchyard-crosses-of-llanvetherine-llanvapley-and-llanfoist", "Churchyard Crosses of Llanvetherine, Llanvapley, Llanfoist", "Croesau Mynwent Llanwytherin, Llanfable a Llan-ffwyst", "medieval", 51.84964, -2.92444,
     "Medieval", "cross", "",
     "Six scheduled medieval churchyard crosses east and south of Abergavenny, at Llanvetherine, Llangattock Lingoed, Llanvapley, Llanfoist, Llanfair Kilgeddin and Bryngwyn, in the churches of Gwytherin, Cadog, Mabli and Ffwyst.",
     "Chwe chroes mynwent ganoloesol gofrestredig i’r dwyrain ac i’r de o’r Fenni, yn Llanwytherin, Llangatwg Lingoed, Llanfable, Llan-ffwyst, Llanfair Cilgedin a Bryngwyn, yn eglwysi Gwytherin, Cadog, Mabli a Ffwyst."),
]

PHOTOS = {
 'churchyard-crosses-of-llanvetherine-llanvapley-and-llanfoist': ('Remains of a medieval churchyard cross, Llanvapley - geograph.org.uk - 6612315.jpg', 'The churchyard cross at Llanvapley', 'Croes y fynwent yn Llanfable', 'Jaggery, CC BY-SA 2.0'),
}
