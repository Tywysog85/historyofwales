"""The fuller place pages, monuments of Wales, batch 37, part 85 (src/place_long.py explains the format; it takes every
file's LONG, whatever its era): ONE shared page for five scheduled monuments in the hills west of Rhayader: Maen Serth
(Carn Bica), Esgair Dderw (RD043), Rhos y Gelynnen Stone Row (RD195), Cefn Llanerchi Standing Stones (RD198), Nant
Gwynllyn Standing Stone (RD196) and Nant y Llyn Stone Row (RD197), all in the community Cadw names as Rhayader. Page id
"maen-serth-and-the-stone-rows-of-rhayader", pinned at Maen Serth.
Written from Cadw's scheduled-monument records (Cadw's text as reproduced by AncientMonuments.uk under the Open
Government Licence; taken from /tmp/mon/research/night37.md because Cadw and Coflein are blocked from the cloud; no
Coflein record numbers were gathered, so no Coflein cite is given) and printed accounts read on the Internet Archive:
Jonathan Williams, The History of Radnorshire (Tenby, 1859), pp. 234-237 (Cwmdauddwr; page images checked for every
quotation); Lewis Davies, Radnorshire (Cambridge County Geographies, 1912), p. 13, pp. 28-29, pp. 97-98, pp. 119-120;
Samuel Lewis, A Topographical Dictionary of Wales (London, 1834), vol. 1, 'Cwm-toyddwr (Cwm-dauddwr)', and vol. 2,
'Rhaiadr'; Geiriadur Prifysgol Cymru for serth, celyn and derw (read on geiriadur.ac.uk).
Reused keys: cb32-brut-rhayader, cb32-lloyd-rhayader (src/place_long_castle_b32.py); cf-elfa-lloyd-v2
(src/place_long_cantref_elfael.py); m06-gpc-pica, m16-gpc-maen, m16-gpc-nant, m29-gpc-llyn, m16-gpc-gwyn (earlier
monument files).
Care taken: Cadw's "may date" stays for Maen Serth and "probably" for the four others; Maen Serth's measurements are
Cadw's, and Davies's older figures are given as his; Williams does not name the stone, so his words are given as his
account of a crossed stone on the hill in Cwmdauddwr, and the names Carn Bica and Carreg Bica are Cadw's and Davies's;
the murder of Einion Clud is told as the tradition Cadw, Williams and Davies give, and the year 1177 from the Brut; the
Cadw record's own word for Einion is never used (he is lord of Elfael); no stone is said to be aligned on anything
beyond the compass lines Cadw gives; the Nant y Llyn cist is told on its own page (file 49) and only linked; the
Abernant-y-beddau stone is told only from Williams and Davies and is not a scheduled monument of this page; Williams's
guesses about druids are left out. "Cwmdauddwr" and "Cwm-toyddwr" are kept in quotations; the page text uses
Cwmdeuddwr (CY Cwmteuddwr).
Distances from lat/lon (Cadw: Maen Serth 52.31687,-3.55199; Rhos y Gelynnen 52.25492,-3.60507; Cefn Llanerchi
52.25869,-3.61539; Nant Gwynllyn 52.31525,-3.56791; Nant y Llyn row 52.30797,-3.56930; file 49: Nant y Llyn cist
52.30825,-3.56908, Beddau Folau 52.28148,-3.58170; site places: Rhayader Castle 52.30072,-3.51451; Abbey Cwmhir
52.331,-3.390): Maen Serth to Rhayader Castle 1.9 miles (the stone lies NW of the castle, bearing 305 from the
castle); Maen Serth to Nant Gwynllyn 0.7 W (261); Maen Serth to Nant y Llyn 1.0 SW (230); Nant Gwynllyn to Nant y Llyn
0.5 S (187); Maen Serth to Rhos y Gelynnen 4.8 SSW (208); Rhos y Gelynnen to Cefn Llanerchi 0.5 WNW (301); Nant y Llyn
to Rhos y Gelynnen 4.0 SSW (202); Nant y Llyn row to the cist about 35 m; Maen Serth to Beddau Folau 2.7 SSW (207);
Rhos y Gelynnen to Beddau Folau 2.1 NNE (28); Rhos y Gelynnen to Rhayader Castle 5.0 (row lies SW of the castle,
bearing 50 from the row); Maen Serth to Abbey Cwmhir 6.9 E (82).
House rules (EDITORIAL.md): Britons and Cymry; Cymraeg and the Cymry on English pages; miles, metres only for sizes
and heights; the site speaks as "I" and never says how "I" feels; no opening times or prices. New sources have the
prefix m85-. No Wikipedia.
Each page is written as (English, Cymraeg) pairs, so the two languages always pair up line by line.
"""
from person_long_common import src

LONG, CITES = {}, {}

_CADW = ("Cadw’s scheduled-monument record (Open Government Licence), as reproduced by AncientMonuments.uk",
         "Cofnod heneb gofrestredig Cadw (Trwydded Llywodraeth Agored), fel y’i hatgynhyrchir gan AncientMonuments.uk")
_IA = "https://archive.org/details/"
_AM = "https://ancientmonuments.uk/"
_WILB = ("Jonathan Williams (scan on the Internet Archive)", "Jonathan Williams (sgan ar yr Internet Archive)")
_WIL = "Jonathan Williams, The History of Radnorshire (Tenby: R. Mason, 1859)"
_DAVB = ("Lewis Davies (scan on the Internet Archive)", "Lewis Davies (sgan ar yr Internet Archive)")
_DAV = "Lewis Davies, Radnorshire, Cambridge County Geographies (Cambridge: Cambridge University Press, 1912)"
_LEWIS = ("Samuel Lewis (scan on the Internet Archive)", "Samuel Lewis (sgan ar yr Internet Archive)")
_GPCB = ("Geiriadur Prifysgol Cymru, the University of Wales Dictionary of the Welsh Language", "Geiriadur Prifysgol Cymru")
_GPCU = "https://geiriadur.ac.uk/gpc/servlet?func=entry&id="

_MS = "m85-cadw-maenserth"
_RG = "m85-cadw-rhosygelynnen"
_CL = "m85-cadw-cefnllanerchi"
_NG = "m85-cadw-nantgwynllyn"
_NL = "m85-cadw-nantyllyn"
_WM = "m85-williams-cwmdauddwr"
_WS = "m85-williams-stone"
_WA = "m85-williams-abernant"
_DH = "m85-davies-hills"
_DE = "m85-davies-elan"
_DM = "m85-davies-menhirs"
_DC = "m85-davies-einon"
_LC = "m85-lewis-cwmtoyddwr"
_LR = "m85-lewis-rhaiadr"
_GS = "m85-gpc-serth"
_GC = "m85-gpc-celyn"
_GD = "m85-gpc-derw"
_BR = "cb32-brut-rhayader"
_LL = "cb32-lloyd-rhayader"
_LE = "cf-elfa-lloyd-v2"
_GPI = "m06-gpc-pica"
_GMA = "m16-gpc-maen"
_GNA = "m16-gpc-nant"
_GLL = "m29-gpc-llyn"
_GWY = "m16-gpc-gwyn"
_ROWS = _RG + "," + _CL + "," + _NL
_CN = "m49-cadw-nantyllyn"
_CB = "m49-cadw-beddaufolau"
_BY = "m73-cadw-brynymaen"
_BT = "m73-cadw-bryntwppa"
_CW = "srs-cw-rhayader"
_SM = "m85-cadw-saithmaen"
_ALL = _MS + "," + _NG + "," + _ROWS


def _page(pairs):
    return dict(en=[a for a, b in pairs], cy=[b for a, b in pairs])


# ---------- the sources ----------
CITES[_MS] = src(
    "Cadw: RD043", "Cadw: RD043", "Maen Serth (Carn Bica), Esgair Dderw, Rhayader, scheduled monument RD043", *_CADW,
    "Cadw’s description: the remains of a standing stone, which may date originally to the Bronze Age (c. 2300–800 BC) but which bears an inscribed cross of early-medieval type. The stone is also known as Carn Bica. At some stage during the 20th century it was reset in concrete. It now stands 2.1 m high and is 0.53 m wide and 0.18 m thick, though part of the top is broken away. It is aligned north to south, with an incised cross on its east face, the centre of which is 1.54 m above the base. The upper and right-hand parts of the cross are missing, while the lower is 0.12 m long and the left-hand 0.15 m long. The cross was traditionally associated with the murder of Einion Clud, lord of Elfael, in 1177; Cadw also dates it on stylistic grounds to the 7th to 9th centuries AD.",
    "Disgrifiad Cadw: gweddillion maen hir, a all ddyddio yn wreiddiol o’r Oes Efydd (tua 2300–800 CC) ond sy’n dwyn croes wedi’i naddu o fath canoloesol cynnar. Gelwir y maen hefyd yn Garn Bica. Rywbryd yn yr ugeinfed ganrif ailosodwyd ef mewn concrit. Mae bellach yn 2.1 m o uchder, 0.53 m o led a 0.18 m o drwch, er bod rhan o’r pen wedi torri i ffwrdd. Mae’n rhedeg o’r gogledd i’r de, a chroes wedi’i naddu ar ei wyneb dwyreiniol, a’i chanol 1.54 m uwchlaw’r bôn. Mae rhannau uchaf a de’r groes ar goll, a’r fraich isaf yn 0.12 m o hyd a’r fraich chwith yn 0.15 m. Cysylltid y groes yn draddodiadol â llofruddio Einion Clud, arglwydd Elfael, yn 1177; mae Cadw hefyd yn ei dyddio ar sail ei harddull i’r seithfed hyd y nawfed ganrif OC.",
    url=_AM + "130423-maen-serth-esgair-dderw-rhayader")
CITES[_RG] = src(
    "Cadw: RD195", "Cadw: RD195", "Rhos y Gelynnen Stone Row, Rhayader, scheduled monument RD195", *_CADW,
    "Cadw’s description: the remains of a stone row, which probably date to the Bronze Age (c. 2300–800 BC), on the summit of Rhos y Gelynnen, forming an important element in a wider prehistoric funerary and ritual landscape. The row comprises five standing stones aligned east to west, three upright and two fallen. The total length of the row is 9.1 m.",
    "Disgrifiad Cadw: gweddillion rhes gerrig, o’r Oes Efydd yn ôl pob tebyg (tua 2300–800 CC), ar gopa Rhos y Gelynnen, yn elfen bwysig mewn tirwedd angladdol a defodol gynhanesyddol ehangach. Mae’r rhes yn cynnwys pum maen hir yn rhedeg o’r dwyrain i’r gorllewin, tri ar eu sefyll a dau wedi syrthio. Mae’r rhes yn 9.1 m o hyd i gyd.",
    url=_AM + "131244-rhos-y-gelynnen-stone-row-rhayader")
CITES[_CL] = src(
    "Cadw: RD198", "Cadw: RD198", "Cefn Llanerchi Standing Stones, Rhayader, scheduled monument RD198", *_CADW,
    "Cadw’s description: the remains of a stone alignment, probably dating to the Bronze Age (c. 2300–800 BC). There are two stones which once stood upright and are associated with the Rhos y Gelynnen stone row and ring cairn to the south-east. The northern stone (I) is some 0.6 m by 0.3 m at the base and is 2.3 m long, tapering to a wedge at the apex. Stone II, which has fallen and lies partly buried, is some 3.70 m long and 0.5 m wide.",
    "Disgrifiad Cadw: gweddillion rhes o feini, o’r Oes Efydd yn ôl pob tebyg (tua 2300–800 CC). Mae dau faen a safai unwaith ar eu traed, ac maent yn gysylltiedig â rhes gerrig a charnedd gylchog Rhos y Gelynnen i’r de-ddwyrain. Mae’r maen gogleddol (I) tua 0.6 m wrth 0.3 m wrth y bôn a 2.3 m o hyd, yn meinhau i letem ar y brig. Mae maen II, sydd wedi syrthio ac yn gorwedd yn rhannol dan y ddaear, tua 3.70 m o hyd a 0.5 m o led.",
    url=_AM + "128872-cefn-llanerchi-standing-stones-rhayader")
CITES[_NG] = src(
    "Cadw: RD196", "Cadw: RD196", "Nant Gwynllyn Standing Stone, Rhayader, scheduled monument RD196", *_CADW,
    "Cadw’s description: the remains of a standing stone, which probably dates to the Bronze Age (c. 2300–800 BC), situated at the head of the valley, approximately 30 m south of Nant Gwynllyn. It is some 1.5 m high, 2.0 m wide and 0.4 m thick, with the longer axis aligned east to west.",
    "Disgrifiad Cadw: gweddillion maen hir, o’r Oes Efydd yn ôl pob tebyg (tua 2300–800 CC), ym mhen y cwm, tua 30 m i’r de o Nant Gwynllyn. Mae tua 1.5 m o uchder, 2.0 m o led a 0.4 m o drwch, a’i echel hwyaf yn rhedeg o’r dwyrain i’r gorllewin.",
    url=_AM + "130670-nant-gwynllyn-standing-stone-rhayader")
CITES[_NL] = src(
    "Cadw: RD197", "Cadw: RD197", "Nant y Llyn Stone Row, Rhayader, scheduled monument RD197", *_CADW,
    "Cadw’s description: the remains of a stone alignment, probably dating to the Bronze Age (c. 2300–800 BC), on a prominent knoll overlooking the head of Pant Nant y Llyn. There are three standing stones aligned north-east to south-west and some 5.7 m in length.",
    "Disgrifiad Cadw: gweddillion rhes o feini, o’r Oes Efydd yn ôl pob tebyg (tua 2300–800 CC), ar fryncyn amlwg uwchlaw pen Pant Nant y Llyn. Mae tri maen hir yn rhedeg o’r gogledd-ddwyrain i’r de-orllewin, tua 5.7 m o hyd.",
    url=_AM + "130691-nant-y-llyn-stone-row-rhayader")
CITES[_SM] = src(
    "Cadw: BR065", "Cadw: BR065", "Saith-Maen Standing Stones, Llanafanfawr, scheduled monument BR065", *_CADW,
    "Cadw’s description: the remains of a stone row, which probably date to the Bronze Age (c. 2300–800 BC). The row contains eight small stones set in a straight line, 7 m long and orientated east–west. The largest of the stones is 0.61 m wide and 0.51 m high, while the smallest is 0.1 m wide and only partly visible above the turf. An excavation in 1977 investigated the largest stone and the gap between the eastern two stones.",
    "Disgrifiad Cadw: gweddillion rhes gerrig, o’r Oes Efydd yn ôl pob tebyg (tua 2300–800 CC). Mae’r rhes yn cynnwys wyth maen bach mewn llinell syth, 7 m o hyd ac yn rhedeg o’r dwyrain i’r gorllewin. Mae’r maen mwyaf yn 0.61 m o led a 0.51 m o uchder, a’r lleiaf yn 0.1 m o led a dim ond rhan ohono i’w gweld uwchben y dywarchen. Yn 1977 cloddiwyd o gwmpas y maen mwyaf a’r bwlch rhwng y ddau faen dwyreiniol.",
    url=_AM + "131442-saith-maen-standing-stones-llanafanfawr")
CITES[_WM] = src(
    "Williams, History of Radnorshire, pp. 234–235", "Williams, History of Radnorshire, tt. 234–235", _WIL + ", pp. 234–235, ‘Cwmdauddwr (Llansantfraid)’", *_WILB,
    "Cwmdauddwr ‘is the most western parish, not only in the hundred of Rhayader, but also in the county of Radnor, and derives its name from being situated between the two rivers Wye and Elan’; it is bounded on the east by the Wye, on the south by the Elan, and on the west by that river and the brook Clarwen; its two townships are the Grainge and the Parish, also called Dyffryn-Wy and Dyffryn-Elan; the Grainge is the part with which Rhys, Prince of South Wales, endowed his abbey of Strata Florida. ‘At a place on the hills, about three miles west from the town of Rhayader, near the line of the old road that led to Aberystwyth, named Gwaith-y-mwynau, i.e., the miners’ works, great quantities of lead ore, impregnated with silver, were found in the reign of Charles I., which were melted and coined for the pay of the royal army’.",
    "Cwmdeuddwr yw’r plwyf mwyaf gorllewinol, nid yn unig yng nghantref Rhaeadr ond yn Sir Faesyfed gyfan, a chaiff ei enw am ei fod rhwng dwy afon, Gwy ac Elan; Gwy yw ei ffin ddwyreiniol, Elan ei ffin ddeheuol, ac Elan a nant Claerwen ei ffin orllewinol; ei ddwy dreflan yw’r Grange a’r Plwyf, a elwir hefyd Dyffryn Gwy a Dyffryn Elan; y Grange yw’r rhan a roddodd Rhys, Tywysog Deheubarth, i’w abaty yn Ystrad Fflur. Mewn lle ar y bryniau, tua thair milltir i’r gorllewin o dref Rhaeadr, ger llinell yr hen ffordd i Aberystwyth, a elwir Gwaith-y-mwynau, cafwyd llawer iawn o fwyn plwm ac arian ynddo yn nheyrnasiad Siarl I, a’i doddi a’i fathu i dalu byddin y brenin.",
    url=_IA + "historyradnorsh00willgoog")
CITES[_WS] = src(
    "Williams, History of Radnorshire, pp. 235–236", "Williams, History of Radnorshire, tt. 235–236", _WIL + ", pp. 235–236, ‘Cwmdauddwr’: the crossed stone and the barrow", *_WILB,
    "‘On the top of the hill, not far distant from the turbary, is a huge stone, set erect in the ground, and having upon it the figure of a cross. It is supposed to be commemorative of the base assassination committed by the Flemings and Normans on Eineon Clyd, regulus of Elfael, brother of Cadwallon, regulus of Moelynaidd, on his return from Cardigan, where he had assisted in the celebration of the festivities and tournaments instituted by his father-in-law, Rhys, Prince of South Wales.’ ‘Near to Gwaith-y-mwynau there is a considerable tumulus, or barrow … for from thence may distinctly be seen the castle of Rhayader’.",
    "Ar ben y bryn, heb fod ymhell o’r fawnog, mae maen anferth wedi’i osod ar ei sefyll yn y ddaear, a llun croes arno. Tybir ei fod yn coffáu’r llofruddiaeth ysgeler a gyflawnodd y Fflemingiaid a’r Normaniaid ar Einion Clud, arglwydd Elfael, brawd Cadwallon, arglwydd Maelienydd, wrth iddo ddychwelyd o Aberteifi, lle bu’n cynorthwyo i ddathlu’r gwleddoedd a’r twrnameintiau a sefydlodd ei dad-yng-nghyfraith, Rhys, Tywysog Deheubarth. Ger Gwaith-y-mwynau mae tomen neu grug sylweddol, ac oddi yno gellir gweld castell Rhaeadr yn eglur.",
    url=_IA + "historyradnorsh00willgoog")
CITES[_WA] = src(
    "Williams, History of Radnorshire, pp. 236–237", "Williams, History of Radnorshire, tt. 236–237", _WIL + ", pp. 236–237, ‘Cwmdauddwr’: Capel Madoc and Abernant-y-beddau", *_WILB,
    "At Nant Madoc, about three miles west from Abercython along the Elan, ‘the ruins of Capel Madoc are at this day distinctly to be seen’; its monks, it is recorded, visited their brethren at Strata Florida, ‘marching over the hills in procession, and making the rocks re-echo their loud and chaunted hymns. Their road over the mountains may at this day be traced.’ ‘The next piece of antiquity that occurs in point of time is situated on the confines of this parish, where it comes in contact with Cardiganshire, at a place named Aber-nant-y-beddau. It consists of a huge stone set erect in the ground, and bearing upon it this inscription:— “Mae tribedd tribedog / Ar Lannerch dirion feillionog, / Lle claddwyd y tri Chawr mawr / O Sir Frecheiniog / Owen, Milfyd, a Madog.”’",
    "Yn Nant Madog, tua thair milltir i’r gorllewin o Abercython ar hyd Elan, gellir gweld adfeilion Capel Madog yn eglur hyd heddiw; cofnodir bod ei fynaich yn ymweld â’u brodyr yn Ystrad Fflur, gan orymdeithio dros y bryniau a pheri i’r creigiau atseinio â’u hemynau uchel; gellir olrhain eu ffordd dros y mynyddoedd hyd heddiw. Ar ffin y plwyf â Cheredigion, mewn lle a elwir Aber-nant-y-beddau, mae maen anferth ar ei sefyll yn y ddaear, a’r arysgrif hon arno: ‘Mae tribedd tribedog / Ar Lannerch dirion feillionog, / Lle claddwyd y tri Chawr mawr / O Sir Frecheiniog / Owen, Milfyd, a Madog.’",
    url=_IA + "historyradnorsh00willgoog")
CITES[_DH] = src(
    "Davies, Radnorshire (1912), p. 13", "Davies, Radnorshire (1912), t. 13", _DAV + ", p. 13", *_DAVB,
    "‘To the west of Rhayader, and overlooking the Elan reservoirs, is a separate group of mountains attaining almost the same height. Among them are Moel-Fryn (“the bleak hill”) 1708, Bwlch-y-Gader (“the hollow of the chair”) 1765, and Pen-y-Bwlch (“the head of the hollow”) 1633 feet.’ The lesser heights ‘are generally designated by the Welsh terms rhos (a swampy moor), esgair (ridge), craig (rock), bryn (hill), waun (moor), carn (cairn), moel (a bleak spot), and cefn (back). Some of these are very noted for their prehistoric remains’.",
    "I’r gorllewin o Raeadr, uwchlaw cronfeydd Elan, mae grŵp ar wahân o fynyddoedd sydd bron mor uchel: yn eu plith mae Moelfryn (1708 troedfedd), Bwlch-y-gadair (1765) a Phen-y-bwlch (1633). Enwir y bryniau llai fel arfer â’r termau Cymraeg rhos (gwaun gorsiog), esgair (crib), craig, bryn, waun, carn, moel a cefn; mae rhai ohonynt yn enwog iawn am eu holion cynhanesyddol.",
    url=_IA + "radnorshire00daviuoft")
CITES[_DE] = src(
    "Davies, Radnorshire (1912), pp. 28–29", "Davies, Radnorshire (1912), tt. 28–29", _DAV + ", pp. 28–29", *_DAVB,
    "‘The Elan rises in a morass between Rhayader and Cwmystwyth, on the Cardigan border. The scenery of its narrow vale is strikingly wild.’ The houses of Nantgwyllt and Cwm Elan ‘now lie fathoms deep beneath the waters of the Birmingham reservoirs, which have practically taken up the whole of the lower course of the Elan and its tributary, the Claerwen. Their surplus water flows into the Wye … about a mile below Rhayader town.’",
    "Mae Elan yn tarddu mewn cors rhwng Rhaeadr a Chwmystwyth, ar ffin Ceredigion, ac mae golygfeydd ei chwm cul yn hynod wyllt. Mae tai Nantgwyllt a Chwm Elan bellach yn gorwedd yn ddwfn dan ddyfroedd cronfeydd Birmingham, sydd wedi llyncu bron holl gwrs isaf Elan a’i hisafon, Claerwen; mae’r dŵr dros ben yn llifo i Wy tua milltir islaw tref Rhaeadr.",
    url=_IA + "radnorshire00daviuoft")
CITES[_DM] = src(
    "Davies, Radnorshire (1912), pp. 97–98", "Davies, Radnorshire (1912), tt. 97–98", _DAV + ", pp. 97–98", *_DAVB,
    "‘Other stone relics are the menhirs (meini-hirion, or long stones), of which specimens are seen at Cwmdauddwr (Carreg Bica), Glascwm, Abernant-y-Beddau, and Llandrindod, while only recently another has been discovered in a hedge at Newbridge-on-Wye. The “Carreg Bica” of Cwmdauddwr is 7 feet 2 inches long by 12 inches wide, and has a cross roughly outlined upon it.’",
    "Creiriau carreg eraill yw’r meini hirion, a cheir enghreifftiau yng Nghwmteuddwr (Carreg Bica), Glasgwm, Aber-nant-y-beddau a Llandrindod, a chafwyd un arall yn ddiweddar mewn clawdd yn y Bontnewydd ar Wy. Mae ‘Carreg Bica’ Cwmteuddwr yn 7 troedfedd 2 fodfedd o hyd wrth 12 modfedd o led, ac mae croes wedi’i hamlinellu’n fras arni.",
    url=_IA + "radnorshire00daviuoft")
CITES[_DC] = src(
    "Davies, Radnorshire (1912), pp. 119–120", "Davies, Radnorshire (1912), tt. 119–120", _DAV + ", pp. 119–120", *_DAVB,
    "Boughrood Castle in the Wye valley ‘was one of the first mortared castles built by a Welsh prince, its construction being credited to Einon Clyd, the Lord of Elvael, murdered by the Normans at Cwmdauddwr, whose assassination is commemorated by the crossed stone still standing in that parish. In order to guard the Wye Valley from depredations from the north Rhayader Castle was built in 1178 by another Welsh prince, Rhys ap Gruffydd, better known as the Lord Rhys.’",
    "Roedd Castell Bochrwyd yn nyffryn Gwy yn un o’r cestyll morter cyntaf a gododd tywysog Cymreig, a phriodolir ei godi i Einion Clud, Arglwydd Elfael, a lofruddiwyd gan y Normaniaid yng Nghwmteuddwr, ac a goffeir gan y maen croesog sy’n dal i sefyll yn y plwyf hwnnw. I warchod dyffryn Gwy rhag ymosodiadau o’r gogledd codwyd Castell Rhaeadr yn 1178 gan dywysog Cymreig arall, Rhys ap Gruffudd, a adwaenir yn well fel yr Arglwydd Rhys.",
    url=_IA + "radnorshire00daviuoft")
CITES[_LC] = src(
    "Lewis, 1834, ‘Cwm-toyddwr’", "Lewis, 1834, ‘Cwm-toyddwr’", "Samuel Lewis, A Topographical Dictionary of Wales, vol. 1 (London, 1834), ‘Cwm-toyddwr (Cwm-dauddwr)’", *_LEWIS,
    "‘CWM-TOYDDWR (CWM-DAUDDWR), otherwise LLANSANTFRAID CWM-TOYDDWR, a parish in the hundred of Rhaiadr, county of Radnor … containing 867 inhabitants. The name of this place, signifying “the dingle of the two rivers,” or “the church of St. Bridget in the dingle of the two rivers,” is derived from that of the saint to whom the church is dedicated, and its situation near the confluence of the rivers Wye and Elain’. The parish ‘extends nearly ten miles in length’; ‘a very inconsiderable portion only is under cultivation; the remainder, being chiefly mountainous, affords excellent pasturage to numerous flocks of sheep and herds of cattle’; ‘some of the loftiest hills command a fine view, extending to the Brecknockshire Beacons, and the mountains of Plinlimmon and Cader Idris’; ‘the high road from Rhaiadr to Aberystwith, passing through the parish, gives a facility of intercourse with the neighbouring places’; the church of St Bridget was rebuilt in 1778.",
    "‘CWM-TOYDDWR (CWM-DAUDDWR)’, neu Lansanffraid Cwmteuddwr, plwyf yng nghantref Rhaeadr, Sir Faesyfed, â 867 o drigolion; ystyr yr enw yw ‘cwm y ddau ddŵr’, neu ‘eglwys Sant Ffraid yng nghwm y ddau ddŵr’, o enw’r santes y cysegrwyd yr eglwys iddi a’i safle ger cymer Gwy ac Elan; mae’r plwyf bron yn ddeng milltir o hyd; ychydig iawn ohono sydd wedi’i drin, a’r gweddill, yn fynyddig gan mwyaf, yn borfa ragorol i ddiadelloedd mawr o ddefaid a gyrroedd o wartheg; o rai o’r bryniau uchaf mae golygfa hyd at Fannau Brycheiniog, Pumlumon a Chadair Idris; mae’r briffordd o Raeadr i Aberystwyth yn croesi’r plwyf; ailadeiladwyd eglwys Sant Ffraid yn 1778.",
    url=_IA + "topographicaldic11lewi")
CITES[_LR] = src(
    "Lewis, 1834, ‘Rhaiadr’", "Lewis, 1834, ‘Rhaiadr’", "Samuel Lewis, A Topographical Dictionary of Wales, vol. 2 (London, 1834), ‘Rhaiadr’", *_LEWIS,
    "‘RHAIADR, a borough, market town, and parish, in the hundred of Rhaiadr, county of Radnor … This place, the name of which signifies a cataract, is by the Welsh more commonly called “Rhaiadr Gwy,” from its situation on the river Wye, the water of which, rushing with great violence over a ledge of rocks that obstructed its course, formed a cataract, of which the roaring might be heard at a considerable distance, till, on the erection of a stone bridge at this place, in the year 1780, a wider channel was opened for the stream’. ‘The town is situated on the eastern bank of the river Wye’; in the suburb of Llansantfraid, on the opposite bank, were two establishments ‘for the manufacture of flannel and coarse grey cloth’.",
    "‘RHAIADR’, bwrdeistref, tref farchnad a phlwyf yng nghantref Rhaeadr, Sir Faesyfed; ystyr yr enw yw rhaeadr, ac fe’i gelwir yn amlach gan y Cymry yn ‘Rhaeadr Gwy’, am ei bod ar afon Gwy, a’i dŵr yn rhuthro’n ffyrnig dros silff o greigiau ac yn ffurfio rhaeadr y clywid ei rhu o bell, nes codi pont garreg yno yn 1780 ac agor sianel ehangach i’r afon; saif y dref ar lan ddwyreiniol Gwy; yn y faestref, Llansanffraid, ar y lan gyferbyn, roedd dau weithdy gwneud gwlanen a brethyn llwyd bras.",
    url=_IA + "topographicaldic12lewi")
CITES[_GS] = src(
    "GPC: serth", "GPC: serth", "Geiriadur Prifysgol Cymru, ‘serth¹’", *_GPCB,
    "serth, adjective: ‘steep, sloping, precipitous, high; straight, vertical, upright’; Welsh ‘yn gogwyddo neu’n goleddfu’n fawr … syth, fertigol, unionsyth, yn ei sefyll’.",
    "serth, ansoddair: ‘Yn gogwyddo neu’n goleddfu’n fawr (am dir, &c.), a rhediad mawr ynddo, llethrog, llechweddog, clogwynog, uchel; syth, fertigol, unionsyth, yn ei sefyll’.",
    url=_GPCU + "93038", lang="cy")
CITES[_GC] = src(
    "GPC: celyn", "GPC: celyn", "Geiriadur Prifysgol Cymru, ‘celyn¹’", *_GPCB,
    "celyn, plural or collective noun (singular feminine celynnen): evergreen shrubs or small trees with tough, prickly, glossy dark-green leaves and red berries: ‘holly’.",
    "celyn, enw lluosog neu dorfol (unigol benywaidd celynnen): ‘Llwyni neu goed bychain bytholwyrdd a dail gwydn pigog o wyrdd tywyll gloyw arnynt … sy’n ffrwytho’n aeron cochion’: holly.",
    url=_GPCU + "21144-1", lang="cy")
CITES[_GD] = src(
    "GPC: derw", "GPC: derw", "Geiriadur Prifysgol Cymru, ‘derw¹’", *_GPCB,
    "derw, plural or collective noun (singular derwen): ‘oaks, oak-trees’; hard-hearted, rough-barked trees that grow commonly in Britain.",
    "derw, enw lluosog neu dorfol (unigol derwen): ‘Coed caled eu rhuddin a garw eu rhisgl a dyf yn gyffredin ym Mhrydain, deri’: oaks, oak-trees.",
    url=_GPCU + "33869-1", lang="cy")


# ---------- the page ----------
LONG["maen-serth-and-the-stone-rows-of-rhayader"] = _page([
    ("In the hills west of Rhayader, between the Wye and the Elan, five monuments of stone are protected by law, and this page tells them together. The greatest is Maen Serth, a tall slab on the ridge of Esgair Dderw with a cross cut on its eastern face, which the tradition of the country ties to the killing of Einion Clud, lord of Elfael, in 1177. Below it stand a single stone by Nant Gwynllyn and a short row of three stones above Nant y Llyn. Further south, on Rhos y Gelynnen, a row of five stones runs from east to west, and on Cefn Llanerchi, just beyond it, lie two great stones that once stood upright.[[cite:" + _ALL + "]]",
     "Yn y bryniau i’r gorllewin o Raeadr Gwy, rhwng Gwy ac Elan, mae pum heneb o garreg wedi’u gwarchod gan y gyfraith, ac mae’r dudalen hon yn eu hadrodd gyda’i gilydd. Y fwyaf yw Maen Serth, slab tal ar gefnen Esgair Dderw a chroes wedi’i naddu ar ei wyneb dwyreiniol, maen y mae traddodiad y wlad yn ei gysylltu â lladd Einion Clud, arglwydd Elfael, yn 1177. Islaw iddo saif maen unigol ger Nant Gwynllyn a rhes fer o dri maen uwchlaw Nant y Llyn. Ymhellach i’r de, ar Ros y Gelynnen, mae rhes o bum maen yn rhedeg o’r dwyrain i’r gorllewin, ac ar Gefn Llanerchi, ychydig y tu hwnt iddi, mae dau faen mawr a safai unwaith ar eu traed.[[cite:" + _ALL + "]]"),
    ("Cadw’s records of the five are short, so I tell them here with the country round them as the old writers saw it: Jonathan Williams, whose History of Radnorshire went parish by parish through the county; Samuel Lewis, whose Topographical Dictionary of Wales described Cwmdeuddwr and Rhayader in 1834; and Lewis Davies, who wrote the Cambridge account of Radnorshire in 1912. Their pages hold the rivers, the roads, the castle and the story of the cross.[[cite:" + _ALL + "," + _WM + "," + _LC + "," + _DM + "]]",
     "Mae cofnodion Cadw am y pump yn fyr, felly rwy’n eu hadrodd yma gyda’r wlad o’u cwmpas fel y gwelodd yr hen awduron hi: Jonathan Williams, a aeth o blwyf i blwyf drwy’r sir yn ei History of Radnorshire; Samuel Lewis, a ddisgrifiodd Gwmteuddwr a Rhaeadr Gwy yn ei Topographical Dictionary of Wales yn 1834; a Lewis Davies, a ysgrifennodd gyfrol Caergrawnt ar Sir Faesyfed yn 1912. Yn eu tudalennau mae’r afonydd, y ffyrdd, y castell a hanes y groes.[[cite:" + _ALL + "," + _WM + "," + _LC + "," + _DM + "]]"),
    ("|| Kind | A standing stone with an incised cross, a single standing stone, two stone rows and a pair of stones, one fallen[[cite:" + _ALL + "]]",
     "|| Math | Maen hir â chroes wedi’i naddu, maen hir unigol, dwy res gerrig a phâr o feini, un wedi syrthio[[cite:" + _ALL + "]]"),
    ("|| Monuments | Maen Serth (Carn Bica), Esgair Dderw (RD043); Rhos y Gelynnen Stone Row (RD195); Cefn Llanerchi Standing Stones (RD198); Nant Gwynllyn Standing Stone (RD196); Nant y Llyn Stone Row (RD197)[[cite:" + _ALL + "]]",
     "|| Henebion | Maen Serth (Carn Bica), Esgair Dderw (RD043); Rhes Gerrig Rhos y Gelynnen (RD195); Meini Hirion Cefn Llanerchi (RD198); Maen Hir Nant Gwynllyn (RD196); Rhes Gerrig Nant y Llyn (RD197)[[cite:" + _ALL + "]]"),
    ("|| Where | The hills west of Rhayader, in the community Cadw names as Rhayader; Maen Serth is 1.9 miles north-west of Rhayader Castle[[cite:" + _ALL + "]]",
     "|| Ble | Y bryniau i’r gorllewin o Raeadr Gwy, yn y gymuned a elwir gan Cadw yn Rhaeadr; mae Maen Serth 1.9 milltir i’r gogledd-orllewin o Gastell Rhaeadr[[cite:" + _ALL + "]]"),
    ("|| Date | Maen Serth may date originally to the Bronze Age; the other four probably Bronze Age (c. 2300–800 BC)[[cite:" + _ALL + "]]",
     "|| Dyddiad | Gall Maen Serth ddyddio yn wreiddiol o’r Oes Efydd; y pedair arall o’r Oes Efydd yn ôl pob tebyg (tua 2300–800 CC)[[cite:" + _ALL + "]]"),
    ("|| Cross | Incised on the east face of Maen Serth, of early-medieval type[[cite:" + _MS + "]]",
     "|| Croes | Wedi’i naddu ar wyneb dwyreiniol Maen Serth, o fath canoloesol cynnar[[cite:" + _MS + "]]"),
    ("|| Tradition | The killing of Einion Clud, lord of Elfael, in 1177[[cite:" + _MS + "," + _BR + "]]",
     "|| Traddodiad | Lladd Einion Clud, arglwydd Elfael, yn 1177[[cite:" + _MS + "," + _BR + "]]"),

    ("## Where Are Maen Serth and the Stone Rows of Rhayader?",
     "## Ble Mae Maen Serth a Rhesi Meini Rhaeadr Gwy?"),
    ("Maen Serth, the pin of this page, stands 1.9 miles north-west of the site of Rhayader Castle. Nant Gwynllyn standing stone is 0.7 miles west of it, and Nant y Llyn stone row 1.0 mile to its south-west; the two are only half a mile apart, Nant y Llyn lying due south of Nant Gwynllyn. The row on Rhos y Gelynnen is 4.8 miles south-south-west of Maen Serth and 5.0 miles south-west of the castle, and the stones of Cefn Llanerchi are 0.5 miles west-north-west of that row. So the five fall into two groups: three in the hills nearest the town, and two on the high ground further south.[[cite:" + _ALL + "]]",
     "Saif Maen Serth, pin y dudalen hon, 1.9 milltir i’r gogledd-orllewin o safle Castell Rhaeadr. Mae maen hir Nant Gwynllyn 0.7 milltir i’r gorllewin ohono, a rhes gerrig Nant y Llyn 1.0 filltir i’r de-orllewin; dim ond hanner milltir sydd rhwng y ddau, a Nant y Llyn yn union i’r de o Nant Gwynllyn. Mae’r rhes ar Ros y Gelynnen 4.8 milltir i’r de-dde-orllewin o Faen Serth a 5.0 milltir i’r de-orllewin o’r castell, ac mae meini Cefn Llanerchi 0.5 milltir i’r gorllewin-ogledd-orllewin o’r rhes honno. Felly mae’r pump yn ddau grŵp: tri yn y bryniau agosaf at y dref, a dau ar y tir uchel ymhellach i’r de.[[cite:" + _ALL + "]]"),
    ("Davies described these hills in 1912: ‘To the west of Rhayader, and overlooking the Elan reservoirs, is a separate group of mountains attaining almost the same height’ as the heights of Radnor Forest. Among them he named Moel-Fryn, ‘the bleak hill’, at 1,708 feet, Bwlch-y-Gader, ‘the hollow of the chair’, at 1,765 feet, and Pen-y-Bwlch, ‘the head of the hollow’, at 1,633 feet.[[cite:" + _DH + "]]",
     "Disgrifiodd Davies y bryniau hyn yn 1912. I’r gorllewin o Raeadr, meddai, uwchlaw cronfeydd Elan, mae grŵp ar wahân o fynyddoedd sydd bron mor uchel â bryniau Fforest Clud. Yn eu plith enwodd Foelfryn, ‘y bryn llwm’, 1,708 troedfedd, Bwlch-y-gadair, ‘pant y gadair’, 1,765 troedfedd, a Phen-y-bwlch, ‘pen y pant’, 1,633 troedfedd.[[cite:" + _DH + "]]"),

    ("## The Land Between the Wye and the Elan",
     "## Y Tir Rhwng Gwy ac Elan"),
    ("The northern three of these monuments stand in the hills of the old parish of Cwmdeuddwr, across the Wye from Rhayader. Williams wrote that Cwmdauddwr ‘is the most western parish, not only in the hundred of Rhayader, but also in the county of Radnor, and derives its name from being situated between the two rivers Wye and Elan.’ The Wye was its boundary on the east, the Elan on the south, and on the west the Elan again and the brook Clarwen.[[cite:" + _WM + "," + _DC + "]]",
     "Saif tair heneb ogleddol y dudalen hon ym mryniau hen blwyf Cwmteuddwr, dros afon Gwy o Raeadr. Ysgrifennodd Williams mai Cwmteuddwr yw’r plwyf mwyaf gorllewinol, nid yn unig yng nghantref Rhaeadr ond yn Sir Faesyfed gyfan, a’i fod yn cael ei enw am ei fod rhwng dwy afon, Gwy ac Elan. Gwy oedd ei ffin ar y dwyrain, Elan ar y de, ac ar y gorllewin Elan eto a nant Claerwen.[[cite:" + _WM + "," + _DC + "]]"),
    ("Lewis gave the full name in 1834, Llansantfraid Cwm-toyddwr, and its meaning: ‘“the dingle of the two rivers,” or “the church of St. Bridget in the dingle of the two rivers”’, from the saint of its church and from its place near the meeting of the Wye and the Elan. The parish, he wrote, ‘extends nearly ten miles in length’, and only a small part of it was ploughed; the rest, ‘being chiefly mountainous, affords excellent pasturage to numerous flocks of sheep and herds of cattle’. From the highest hills the view reached ‘to the Brecknockshire Beacons, and the mountains of Plinlimmon and Cader Idris.’[[cite:" + _LC + "]]",
     "Rhoddodd Lewis yr enw llawn yn 1834, Llansanffraid Cwmteuddwr, a’i ystyr: ‘cwm y ddau ddŵr’, neu ‘eglwys Sant Ffraid yng nghwm y ddau ddŵr’, o santes yr eglwys ac o’i safle ger cymer Gwy ac Elan. Roedd y plwyf, meddai, bron yn ddeng milltir o hyd, a dim ond rhan fach ohono a gâi ei aredig; roedd y gweddill, yn fynyddig gan mwyaf, yn borfa ragorol i ddiadelloedd mawr o ddefaid a gyrroedd o wartheg. O’r bryniau uchaf roedd yr olygfa’n cyrraedd hyd at Fannau Brycheiniog, Pumlumon a Chadair Idris.[[cite:" + _LC + "]]"),
    ("Williams added that the parish had two townships, the Grainge and the Parish, called also Dyffryn-Wy and Dyffryn-Elan, the vale of the Wye and the vale of the Elan. The Grainge was the land with which Rhys, Prince of South Wales, endowed his abbey of Strata Florida.[[cite:" + _WM + "]]",
     "Ychwanegodd Williams fod gan y plwyf ddwy dreflan, y Grange a’r Plwyf, a elwid hefyd Dyffryn Gwy a Dyffryn Elan. Y Grange oedd y tir a roddodd Rhys, Tywysog Deheubarth, i’w abaty yn Ystrad Fflur.[[cite:" + _WM + "]]"),
    ("South of the parish runs the Elan. ‘The Elan rises in a morass between Rhayader and Cwmystwyth, on the Cardigan border,’ Davies wrote, and ‘The scenery of its narrow vale is strikingly wild.’ By his day the lower course of the Elan and of the Claerwen had been taken up by the Birmingham reservoirs, and the houses of Nantgwyllt and Cwm Elan lay ‘fathoms deep beneath the waters’. The surplus water, he wrote, flows into the Wye ‘about a mile below Rhayader town.’[[cite:" + _DE + "]]",
     "I’r de o’r plwyf mae Elan yn llifo. Mae Elan yn tarddu, meddai Davies, mewn cors rhwng Rhaeadr a Chwmystwyth, ar ffin Ceredigion, ac mae golygfeydd ei chwm cul yn hynod wyllt. Erbyn ei ddydd ef roedd cronfeydd Birmingham wedi llyncu cwrs isaf Elan a Chlaerwen, ac roedd tai Nantgwyllt a Chwm Elan yn gorwedd yn ddwfn dan y dyfroedd. Mae’r dŵr dros ben, meddai, yn llifo i Wy tua milltir islaw tref Rhaeadr.[[cite:" + _DE + "]]"),

    ("## What Is Maen Serth?",
     "## Beth Yw Maen Serth?"),
    ("Cadw records Maen Serth as the remains of a standing stone ‘which may date originally to the Bronze Age (c. 2300–800 BC) but which bears an inscribed cross of early-medieval type.’ The stone is also known as Carn Bica. It now stands 2.1 metres high, 0.53 metres wide and only 0.18 metres thick, a tall, thin slab, and part of its top is broken away. At some stage in the twentieth century it was reset in concrete.[[cite:" + _MS + "]]",
     "Mae Cadw yn cofnodi Maen Serth fel gweddillion maen hir a all ddyddio yn wreiddiol o’r Oes Efydd (tua 2300–800 CC) ond sy’n dwyn croes wedi’i naddu o fath canoloesol cynnar. Gelwir y maen hefyd yn Garn Bica. Mae bellach yn 2.1 metr o uchder, 0.53 metr o led a dim ond 0.18 metr o drwch, slab tal a thenau, ac mae rhan o’i ben wedi torri i ffwrdd. Rywbryd yn yr ugeinfed ganrif ailosodwyd ef mewn concrit.[[cite:" + _MS + "]]"),
    ("The slab runs north to south, so that its broad faces look east and west. On the east face is the incised cross, its centre 1.54 metres above the base. The upper arm and the right-hand arm of the cross are missing; the lower arm is 0.12 metres long and the left-hand arm 0.15 metres.[[cite:" + _MS + "]]",
     "Mae’r slab yn rhedeg o’r gogledd i’r de, fel bod ei wynebau llydan yn edrych tua’r dwyrain a’r gorllewin. Ar yr wyneb dwyreiniol mae’r groes wedi’i naddu, a’i chanol 1.54 metr uwchlaw’r bôn. Mae braich uchaf a braich dde’r groes ar goll; mae’r fraich isaf yn 0.12 metr o hyd a’r fraich chwith yn 0.15 metr.[[cite:" + _MS + "]]"),
    ("Davies measured it in the older way in 1912. He listed it among the menhirs of the county, ‘meini-hirion, or long stones’, and wrote: ‘The “Carreg Bica” of Cwmdauddwr is 7 feet 2 inches long by 12 inches wide, and has a cross roughly outlined upon it.’ His figure of seven feet two inches is his own; Cadw’s height of 2.1 metres is taken from the stone as it stands now in its concrete base.[[cite:" + _DM + "," + _MS + "]]",
     "Mesurodd Davies ef yn yr hen ffordd yn 1912. Rhestrodd ef ymhlith meini hirion y sir, ac ysgrifennodd fod ‘Carreg Bica’ Cwmteuddwr yn 7 troedfedd 2 fodfedd o hyd wrth 12 modfedd o led, a bod croes wedi’i hamlinellu’n fras arni. Ei ffigur ef ei hun yw’r saith troedfedd a dwy fodfedd; daw uchder Cadw o 2.1 metr o’r maen fel y saif heddiw yn ei fôn concrit.[[cite:" + _DM + "," + _MS + "]]"),
    ("Long before Davies, Williams described a crossed stone in the parish: ‘On the top of the hill, not far distant from the turbary, is a huge stone, set erect in the ground, and having upon it the figure of a cross.’ The turbary was the peat ground. Williams gave the stone no name, but Davies, in 1912, named the crossed stone of Cwmdauddwr as Carreg Bica and tied it to the same story.[[cite:" + _WS + "," + _DM + "," + _DC + "]]",
     "Ymhell cyn Davies, disgrifiodd Williams faen croesog yn y plwyf: ar ben y bryn, meddai, heb fod ymhell o’r fawnog, mae maen anferth wedi’i osod ar ei sefyll yn y ddaear, a llun croes arno. Y fawnog oedd y tir mawn. Ni roddodd Williams enw i’r maen, ond yn 1912 enwodd Davies faen croesog Cwmteuddwr yn Garreg Bica a’i gysylltu â’r un hanes.[[cite:" + _WS + "," + _DM + "," + _DC + "]]"),

    ("## What Do the Names Mean?",
     "## Beth Yw Ystyr yr Enwau?"),
    ("Maen Serth is plain Cymraeg (Welsh). Maen is a stone, and a maen hir a long stone, a stone standing on end. Serth, in the University of Wales Dictionary, means ‘steep, sloping, precipitous, high’, and also ‘straight, vertical, upright’. Both senses fit a thin slab standing on a high ridge.[[cite:" + _GMA + "," + _GS + "]]",
     "Cymraeg plaen yw Maen Serth. Carreg yw maen, a maen hir yw carreg ar ei sefyll. Ystyr serth, yng Ngeiriadur Prifysgol Cymru, yw ‘yn gogwyddo neu’n goleddfu’n fawr … uchel’, a hefyd ‘syth, fertigol, unionsyth, yn ei sefyll’. Mae’r ddau ystyr yn gweddu i slab tenau sy’n sefyll ar gefnen uchel.[[cite:" + _GMA + "," + _GS + "]]"),
    ("Its other names, Carn Bica in Cadw’s record and Carreg Bica in Davies, carry the word pica, ‘pointed, sharp’. The Dictionary gives it as a word of speech in Ceredigion, Pembrokeshire and the south, and gives the very phrase carreg bica, a pointed stone.[[cite:" + _MS + "," + _DM + "," + _GPI + "]]",
     "Mae ei enwau eraill, Carn Bica yng nghofnod Cadw a Carreg Bica yn Davies, yn cynnwys y gair pica, ‘pigog, llym’. Mae’r Geiriadur yn ei roi fel gair llafar yng Ngheredigion, Sir Benfro a’r De, ac yn rhoi’r union ymadrodd carreg bica.[[cite:" + _MS + "," + _DM + "," + _GPI + "]]"),
    ("The ridge on which it stands is Esgair Dderw. Davies listed esgair, ‘ridge’, among the Welsh terms by which the heights of Radnorshire are named, and derw, in the Dictionary, are ‘oaks, oak-trees’. Esgair Dderw is the ridge of the oaks.[[cite:" + _DH + "," + _GD + "," + _MS + "]]",
     "Esgair Dderw yw’r gefnen y saif arni. Rhestrodd Davies esgair, ‘crib’, ymhlith y termau Cymraeg a ddefnyddir i enwi bryniau Sir Faesyfed, a derw, yn y Geiriadur, yw ‘coed caled eu rhuddin a garw eu rhisgl … deri’. Esgair Dderw yw crib y deri.[[cite:" + _DH + "," + _GD + "," + _MS + "]]"),

    ("## Einion Clud, Lord of Elfael",
     "## Einion Clud, Arglwydd Elfael"),
    ("The story told at the stone belongs to the twelfth century, when the land between the Wye and the Severn was ruled by its own Welsh lords. Einion Clud was lord of Elfael, the cantref to the south-east of Rhayader, and his brother Cadwallon ap Madog was lord of Maelienydd. When the king met the Welsh princes at Gloucester on 29 June 1175, the Lord Rhys came at the head of the lesser princes of the South, and Einion Clud of Elfael was among them.[[cite:" + _LE + "," + _LL + "]]",
     "Perthyn yr hanes a adroddir wrth y maen i’r ddeuddegfed ganrif, pan reolid y tir rhwng Gwy a Hafren gan ei arglwyddi Cymreig ei hun. Einion Clud oedd arglwydd Elfael, y cantref i’r de-ddwyrain o Raeadr, a’i frawd Cadwallon ap Madog oedd arglwydd Maelienydd. Pan gyfarfu’r brenin â thywysogion Cymru yng Nghaerloyw ar 29 Mehefin 1175, daeth yr Arglwydd Rhys ar ben mân dywysogion y De, ac roedd Einion Clud o Elfael yn eu plith.[[cite:" + _LE + "," + _LL + "]]"),
    ("He was a friend of the church as well as a ruler. When the white monks were settled again at Cwm Hir on 1 August 1176, Einion Clud helped them with a gift of Carnaff in Lower Elfael. Abbey Cwmhir lies 6.9 miles east of Maen Serth.[[cite:" + _LE + "]]",
     "Roedd yn gyfaill i’r eglwys yn ogystal ag yn rheolwr. Pan ailsefydlwyd y mynaich gwynion yng Nghwm Hir ar 1 Awst 1176, cynorthwyodd Einion Clud hwy â rhodd o Garnaff yn Elfael Is Mynydd. Mae Abaty Cwm-hir 6.9 milltir i’r dwyrain o Faen Serth.[[cite:" + _LE + "]]"),
    ("The next year he was killed. Under 1177 the Chronicle of the Princes records it in a single line: ‘Einon Clud was slain’. Lloyd, the historian of Wales, noted that the death of Einion Clud ‘is recorded by the Welsh chronicles under this very year’, and that his son, Einion ab Einion Clud, followed him as lord of Elfael in 1177.[[cite:" + _BR + "," + _LL + "]]",
     "Y flwyddyn ganlynol fe’i lladdwyd. Dan 1177 mae Brut y Tywysogion yn ei gofnodi mewn un llinell: ‘lladdwyd Einion Clud’. Nododd Lloyd, hanesydd Cymru, fod marwolaeth Einion Clud wedi’i chofnodi gan gronicl Cymru dan yr union flwyddyn honno, a bod ei fab, Einion ab Einion Clud, wedi ei ddilyn yn arglwydd Elfael yn 1177.[[cite:" + _BR + "," + _LL + "]]"),
    ("Williams told how the people of Radnorshire remembered his death. The crossed stone on the hill, he wrote, ‘is supposed to be commemorative of the base assassination committed by the Flemings and Normans on Eineon Clyd’, lord of Elfael and brother of Cadwallon of Maelienydd, ‘on his return from Cardigan, where he had assisted in the celebration of the festivities and tournaments instituted by his father-in-law, Rhys, Prince of South Wales.’[[cite:" + _WS + "]]",
     "Adroddodd Williams sut y cofiai pobl Sir Faesyfed ei farwolaeth. Tybir, meddai, fod y maen croesog ar y bryn yn coffáu’r llofruddiaeth ysgeler a gyflawnodd y Fflemingiaid a’r Normaniaid ar Einion Clud, arglwydd Elfael a brawd Cadwallon o Faelienydd, wrth iddo ddychwelyd o Aberteifi, lle bu’n cynorthwyo i ddathlu’r gwleddoedd a’r twrnameintiau a sefydlodd ei dad-yng-nghyfraith, Rhys, Tywysog Deheubarth.[[cite:" + _WS + "]]"),
    ("Davies told it in 1912 in the same way. He wrote of ‘Einon Clyd, the Lord of Elvael, murdered by the Normans at Cwmdauddwr, whose assassination is commemorated by the crossed stone still standing in that parish.’ To Davies, Einion was also a builder: Boughrood Castle in the Wye valley, he wrote, ‘was one of the first mortared castles built by a Welsh prince, its construction being credited to Einon Clyd’. Cadw’s record keeps the same tradition, that the cross was associated with the murder of Einion Clud in 1177.[[cite:" + _DC + "," + _MS + "]]",
     "Adroddodd Davies yr hanes yn yr un modd yn 1912. Ysgrifennodd am Einion Clud, Arglwydd Elfael, a lofruddiwyd gan y Normaniaid yng Nghwmteuddwr, ac a goffeir gan y maen croesog sy’n dal i sefyll yn y plwyf hwnnw. I Davies, roedd Einion hefyd yn adeiladwr: roedd Castell Bochrwyd yn nyffryn Gwy, meddai, yn un o’r cestyll morter cyntaf a gododd tywysog Cymreig, a phriodolir ei godi i Einion Clud. Mae cofnod Cadw yn cadw’r un traddodiad, fod y groes yn gysylltiedig â llofruddio Einion Clud yn 1177.[[cite:" + _DC + "," + _MS + "]]"),
    ("The line of Elfael did not end with him. His son Einion took the cross at Radnor in 1188, when Archbishop Baldwin and Gerald of Wales came to preach the Crusade, and in 1215 Painscastle, Colwyn and Elfael were left to the Cymry under another son of Einion Clud, Gwallter. That longer story of the cantref is told on its own page.[[cite:" + _LE + "]]",
     "Ni ddaeth llinach Elfael i ben gydag ef. Cymerodd ei fab Einion y groes ym Maesyfed yn 1188, pan ddaeth yr Archesgob Baldwin a Gerallt Gymro i bregethu’r Groesgad, ac yn 1215 gadawyd Castell Paen, Colwyn ac Elfael i’r Cymry dan fab arall i Einion Clud, Gwallter. Adroddir hanes hwy y cantref ar ei dudalen ei hun.[[cite:" + _LE + "]]"),

    ("## Rhayader Castle and the Year 1177",
     "## Castell Rhaeadr a Blwyddyn 1177"),
    ("The same entry of the Chronicle that records the death of Einion Clud goes on: ‘And then the lord Rhys erected the castle of Rhaiadr Gwy’. The castle stood on a bluff above the Wye at Rhayader, 1.9 miles south-east of Maen Serth. In 1194, the Chronicle says, Rhys built it a second time. Davies gave the year as 1178 and wrote that it was raised ‘to guard the Wye Valley from depredations from the north’.[[cite:" + _BR + "," + _CW + "," + _DC + "]]",
     "Mae’r un cofnod yn y Brut sy’n cofnodi marwolaeth Einion Clud yn mynd ymlaen: ‘Ac yna cododd yr arglwydd Rhys gastell Rhaeadr Gwy’. Safai’r castell ar glogwyn uwchben Gwy yn Rhaeadr, 1.9 milltir i’r de-ddwyrain o Faen Serth. Yn 1194, medd y Brut, adeiladodd Rhys ef yr eilwaith. Rhoddodd Davies y flwyddyn fel 1178 ac ysgrifennodd iddo gael ei godi i warchod dyffryn Gwy rhag ymosodiadau o’r gogledd.[[cite:" + _BR + "," + _CW + "," + _DC + "]]"),
    ("Williams tied the hills of Cwmdeuddwr to the castle. Near Gwaith-y-mwynau, he wrote, ‘there is a considerable tumulus, or barrow’, and from it ‘may distinctly be seen the castle of Rhayader’; he took it for an outpost, to warn the castle’s garrison of an enemy coming from Cardiganshire.[[cite:" + _WS + "]]",
     "Cysylltodd Williams fryniau Cwmteuddwr â’r castell. Ger Gwaith-y-mwynau, meddai, mae tomen neu grug sylweddol, ac oddi yno gellir gweld castell Rhaeadr yn eglur; credai mai gwylfa ydoedd, i rybuddio gwarchodlu’r castell am elyn yn dod o Geredigion.[[cite:" + _WS + "]]"),
    ("The town below took its name from the river. Lewis wrote that the name ‘signifies a cataract’, and that the Welsh more commonly called it ‘Rhaiadr Gwy’, from the Wye, ‘the water of which, rushing with great violence over a ledge of rocks that obstructed its course, formed a cataract, of which the roaring might be heard at a considerable distance’, until a stone bridge was built in 1780 and a wider channel opened. Across the bridge, on the western bank, lay the suburb of Llansantfraid, the village of Cwmdeuddwr, where flannel and coarse grey cloth were made.[[cite:" + _LR + "]]",
     "Cafodd y dref islaw ei henw o’r afon. Ysgrifennodd Lewis mai ystyr yr enw yw rhaeadr, ac mai ‘Rhaeadr Gwy’ oedd yr enw arferol gan y Cymry, o afon Gwy, a’i dŵr yn rhuthro’n ffyrnig dros silff o greigiau ac yn ffurfio rhaeadr y clywid ei rhu o bell, nes codi pont garreg yn 1780 ac agor sianel ehangach. Dros y bont, ar y lan orllewinol, roedd y faestref, Llansanffraid, pentref Cwmteuddwr, lle gwneid gwlanen a brethyn llwyd bras.[[cite:" + _LR + "]]"),

    ("## The Old Road to Aberystwyth",
     "## Yr Hen Ffordd i Aberystwyth"),
    ("These hills were always on the road west. Williams placed Gwaith-y-mwynau, ‘the miners’ works’, ‘on the hills, about three miles west from the town of Rhayader, near the line of the old road that led to Aberystwyth’. There, he wrote, ‘great quantities of lead ore, impregnated with silver, were found in the reign of Charles I., which were melted and coined for the pay of the royal army’. In Lewis’s day ‘the high road from Rhaiadr to Aberystwith’ still passed through the parish.[[cite:" + _WM + "," + _LC + "]]",
     "Bu’r bryniau hyn erioed ar y ffordd tua’r gorllewin. Gosododd Williams Waith-y-mwynau ar y bryniau, tua thair milltir i’r gorllewin o dref Rhaeadr, ger llinell yr hen ffordd i Aberystwyth. Yno, meddai, cafwyd llawer iawn o fwyn plwm ac arian ynddo yn nheyrnasiad Siarl I, a’i doddi a’i fathu i dalu byddin y brenin. Yn nydd Lewis roedd y briffordd o Raeadr i Aberystwyth yn dal i groesi’r plwyf.[[cite:" + _WM + "," + _LC + "]]"),
    ("The monks used these hills too. Williams wrote of Capel Madoc, about three miles west along the Elan, whose ruins could ‘at this day distinctly’ be seen, and of how its people went at certain seasons to their brethren at Strata Florida, ‘marching over the hills in procession, and making the rocks re-echo their loud and chaunted hymns. Their road over the mountains may at this day be traced.’[[cite:" + _WA + "]]",
     "Defnyddiai’r mynaich y bryniau hyn hefyd. Ysgrifennodd Williams am Gapel Madog, tua thair milltir i’r gorllewin ar hyd Elan, y gellid gweld ei adfeilion yn eglur yn ei ddydd ef, a sut yr âi ei bobl ar dymhorau penodol at eu brodyr yn Ystrad Fflur, gan orymdeithio dros y bryniau a pheri i’r creigiau atseinio â’u hemynau uchel. Gellir olrhain eu ffordd dros y mynyddoedd, meddai, hyd heddiw.[[cite:" + _WA + "]]"),

    ("## Nant Gwynllyn and Nant y Llyn",
     "## Nant Gwynllyn a Nant y Llyn"),
    ("West of Maen Serth, the hills fall to two small streams. Nant Gwynllyn standing stone stands at the head of the valley, about 30 metres south of the stream. Cadw dates it probably to the Bronze Age. It is some 1.5 metres high, 2.0 metres wide and 0.4 metres thick, a broad stone wider than it is tall, with its longer axis running east to west.[[cite:" + _NG + "]]",
     "I’r gorllewin o Faen Serth, mae’r bryniau’n disgyn at ddwy nant fach. Saif maen hir Nant Gwynllyn ym mhen y cwm, tua 30 metr i’r de o’r nant. Mae Cadw yn ei ddyddio i’r Oes Efydd yn ôl pob tebyg. Mae tua 1.5 metr o uchder, 2.0 fetr o led a 0.4 metr o drwch, maen llydan sy’n lletach nag yw o uchder, a’i echel hwyaf yn rhedeg o’r dwyrain i’r gorllewin.[[cite:" + _NG + "]]"),
    ("Half a mile to the south is Nant y Llyn stone row. It stands on a prominent knoll overlooking the head of Pant Nant y Llyn, and it is made of three standing stones in a line some 5.7 metres long, running north-east to south-west. Cadw dates it, too, probably to the Bronze Age.[[cite:" + _NL + "]]",
     "Hanner milltir i’r de mae rhes gerrig Nant y Llyn. Saif ar fryncyn amlwg uwchlaw pen Pant Nant y Llyn, ac mae’n cynnwys tri maen hir mewn llinell tua 5.7 metr o hyd, yn rhedeg o’r gogledd-ddwyrain i’r de-orllewin. Mae Cadw yn ei dyddio hithau i’r Oes Efydd yn ôl pob tebyg.[[cite:" + _NL + "]]"),
    ("The row has a neighbour of its own. About 35 metres from it lies the Nant y Llyn cist, a small stone box for the dead, which is told with the chambered tomb of Beddau Folau on its own page. Beddau Folau itself is 2.7 miles south-south-west of Maen Serth.[[cite:" + _NL + "," + _CN + "," + _CB + "]]",
     "Mae gan y rhes gymydog ei hun. Tua 35 metr ohoni mae cist Nant y Llyn, blwch bach o gerrig i’r meirw, a adroddir gyda beddrod siambr Beddau Folau ar ei dudalen ei hun. Mae Beddau Folau ei hun 2.7 milltir i’r de-dde-orllewin o Faen Serth.[[cite:" + _NL + "," + _CN + "," + _CB + "]]"),
    ("The names of the two streams are as plain as the stones. Nant is a stream or small river, llyn is a lake, and gwyn is white. Nant y Llyn is the stream of the lake; Nant Gwynllyn joins gwyn and llyn, the stream of the white lake.[[cite:" + _GNA + "," + _GLL + "," + _GWY + "]]",
     "Mae enwau’r ddwy nant mor blaen â’r meini. Afon fach neu ffrwd yw nant, cronfa o ddŵr a amgylchynir gan dir yw llyn, a gwyn yw lliw’r eira. Nant y Llyn yw nant y llyn; mae Nant Gwynllyn yn uno gwyn a llyn, nant y llyn gwyn.[[cite:" + _GNA + "," + _GLL + "," + _GWY + "]]"),

    ("## Rhos y Gelynnen and Cefn Llanerchi",
     "## Rhos y Gelynnen a Chefn Llanerchi"),
    ("The southern pair lie 4 miles south-south-west of Nant y Llyn. On the summit of Rhos y Gelynnen is a stone row, probably of the Bronze Age, of five standing stones aligned east to west, three upright and two fallen, the whole row 9.1 metres long. Cadw writes that it forms ‘an important element in a wider prehistoric funerary and ritual landscape.’ A ring cairn lies with it on the same ground.[[cite:" + _RG + "," + _CL + "]]",
     "Mae’r pâr deheuol 4 milltir i’r de-dde-orllewin o Nant y Llyn. Ar gopa Rhos y Gelynnen mae rhes gerrig, o’r Oes Efydd yn ôl pob tebyg, o bum maen hir yn rhedeg o’r dwyrain i’r gorllewin, tri ar eu sefyll a dau wedi syrthio, a’r rhes gyfan yn 9.1 metr o hyd. Mae Cadw yn ysgrifennu ei bod yn elfen bwysig mewn tirwedd angladdol a defodol gynhanesyddol ehangach. Mae carnedd gylchog gyda hi ar yr un tir.[[cite:" + _RG + "," + _CL + "]]"),
    ("!! mon-rhos-y-gelynnen-row", "!! mon-rhos-y-gelynnen-row"),
    ("Half a mile west-north-west of the row, on Cefn Llanerchi, are two stones which once stood upright, and Cadw records them as associated with the Rhos y Gelynnen row and ring cairn to their south-east. The northern stone is about 0.6 metres by 0.3 metres at the base and 2.3 metres long, tapering to a wedge at its tip. The second has fallen and lies partly buried; it is some 3.70 metres long and 0.5 metres wide.[[cite:" + _CL + "]]",
     "Hanner milltir i’r gorllewin-ogledd-orllewin o’r rhes, ar Gefn Llanerchi, mae dau faen a safai unwaith ar eu traed, ac mae Cadw yn eu cofnodi fel rhai sy’n gysylltiedig â rhes a charnedd gylchog Rhos y Gelynnen i’r de-ddwyrain iddynt. Mae’r maen gogleddol tua 0.6 metr wrth 0.3 metr wrth y bôn a 2.3 metr o hyd, yn meinhau i letem ar ei frig. Mae’r ail wedi syrthio ac yn gorwedd yn rhannol dan y ddaear; mae tua 3.70 metr o hyd a 0.5 metr o led.[[cite:" + _CL + "]]"),
    ("Here too the names describe the ground. Davies listed rhos, ‘a swampy moor’, and cefn, ‘back’, among the Welsh words for the heights of the county. Celynnen is a single holly tree, celyn the hollies, with their prickly dark-green leaves and red berries. Rhos y Gelynnen is the moor of the holly tree.[[cite:" + _DH + "," + _GC + "]]",
     "Yma hefyd mae’r enwau’n disgrifio’r tir. Rhestrodd Davies rhos, ‘gwaun gorsiog’, a cefn ymhlith y geiriau Cymraeg am fryniau’r sir. Un goeden gelyn yw celynnen, a celyn yw’r coed, a’u dail pigog gwyrdd tywyll a’u haeron cochion. Rhos y Gelynnen yw rhos y goeden gelyn.[[cite:" + _DH + "," + _GC + "]]"),
    ("Rhos y Gelynnen is 2.1 miles south-south-west of Beddau Folau, and Beddau Folau 2.7 miles south-south-west of Maen Serth, so that the chambered tomb lies between the northern and southern groups of stones.[[cite:" + _RG + "," + _MS + "," + _CB + "]]",
     "Mae Rhos y Gelynnen 2.1 milltir i’r de-dde-orllewin o Feddau Folau, a Beddau Folau 2.7 milltir i’r de-dde-orllewin o Faen Serth, fel bod y beddrod siambr yn gorwedd rhwng grwpiau gogleddol a deheuol y meini.[[cite:" + _RG + "," + _MS + "," + _CB + "]]"),

    ("## The Three Rows",
     "## Y Tair Rhes"),
    ("Three of the five monuments are rows or pairs of stones set in a line, and each runs its own way. Rhos y Gelynnen runs east to west, with five stones in 9.1 metres. Nant y Llyn runs north-east to south-west, with three stones in 5.7 metres. Cefn Llanerchi has only two stones, which once stood upright. Maen Serth itself runs north to south, and the long axis of Nant Gwynllyn runs east to west. Cadw gives these lines as the way each stone or row runs, and nothing more is claimed for them here.[[cite:" + _ALL + "]]",
     "Mae tair o’r pum heneb yn rhesi neu’n barau o feini wedi’u gosod mewn llinell, ac mae pob un yn rhedeg ei ffordd ei hun. Mae Rhos y Gelynnen yn rhedeg o’r dwyrain i’r gorllewin, â phum maen mewn 9.1 metr. Mae Nant y Llyn yn rhedeg o’r gogledd-ddwyrain i’r de-orllewin, â thri maen mewn 5.7 metr. Dau faen yn unig sydd yng Nghefn Llanerchi, a fu unwaith yn sefyll. Mae Maen Serth ei hun yn rhedeg o’r gogledd i’r de, ac echel hwyaf Nant Gwynllyn o’r dwyrain i’r gorllewin. Mae Cadw yn rhoi’r llinellau hyn fel y ffordd y mae pob maen neu res yn rhedeg, ac ni honnir dim mwy amdanynt yma.[[cite:" + _ALL + "]]"),
    ("Rows of stones stand elsewhere in the hills of mid Wales too, such as the Bryntwppa stone row at Glascwm and the Bryn y Maen alignment by New Radnor, told on their own page, and the row of eight small stones at Saith Maen in Llanafanfawr; the pages are linked below.[[cite:" + _BT + "," + _BY + "," + _SM + "]]",
     "Mae rhesi o feini mewn mannau eraill ym mryniau canolbarth Cymru hefyd, megis rhes gerrig Bryntwppa yng Nglasgwm a rhes Bryn y Maen ger Maesyfed, a adroddir ar eu tudalen eu hunain, a rhes o wyth maen bach Saith Maen yn Llanafan Fawr; ceir dolenni i’r tudalennau isod.[[cite:" + _BT + "," + _BY + "," + _SM + "]]"),

    ("## The Stone of Abernant-y-beddau",
     "## Maen Aber-nant-y-beddau"),
    ("Williams recorded one more stone of the parish, far to the west, where Cwmdeuddwr met Cardiganshire. At ‘a place named Aber-nant-y-beddau’, he wrote, was ‘a huge stone set erect in the ground, and bearing upon it this inscription’, a verse in Cymraeg: ‘Mae tribedd tribedog / Ar Lannerch dirion feillionog, / Lle claddwyd y tri Chawr mawr / O Sir Frecheiniog / Owen, Milfyd, a Madog.’ The verse names three men of Breconshire, Owen, Milfyd and Madog.[[cite:" + _WA + "]]",
     "Cofnododd Williams un maen arall yn y plwyf, ymhell i’r gorllewin, lle cyfarfyddai Cwmteuddwr â Cheredigion. Mewn lle a elwir Aber-nant-y-beddau, meddai, roedd maen anferth ar ei sefyll yn y ddaear, a’r arysgrif hon arno, pennill Cymraeg: ‘Mae tribedd tribedog / Ar Lannerch dirion feillionog, / Lle claddwyd y tri Chawr mawr / O Sir Frecheiniog / Owen, Milfyd, a Madog.’ Mae’r pennill yn enwi tri gŵr o Sir Frycheiniog, Owen, Milfyd a Madog.[[cite:" + _WA + "]]"),
    ("Davies, too, listed Abernant-y-Beddau among the long stones of Radnorshire in 1912, beside the Carreg Bica of Cwmdauddwr. It is not one of the five scheduled monuments of this page, but it belongs to the same parish and the same hills.[[cite:" + _DM + "]]",
     "Rhestrodd Davies hefyd Aber-nant-y-beddau ymhlith meini hirion Sir Faesyfed yn 1912, wrth ochr Carreg Bica Cwmteuddwr. Nid yw’n un o bum heneb gofrestredig y dudalen hon, ond perthyn i’r un plwyf a’r un bryniau.[[cite:" + _DM + "]]"),

    ("## The Stones That Remain",
     "## Y Meini Sy’n Aros"),
    ("Five monuments make up this page: the tall slab of Maen Serth on Esgair Dderw, with its broken cross; the broad stone by Nant Gwynllyn; the three stones on the knoll above Nant y Llyn; the row of five on Rhos y Gelynnen; and the two great stones of Cefn Llanerchi that once stood upright. Cadw dates the four plain monuments probably to the Bronze Age; Maen Serth may be as old, and its cross is of early-medieval type.[[cite:" + _ALL + "]]",
     "Pum heneb sydd ar y dudalen hon: slab tal Maen Serth ar Esgair Dderw, a’i groes doredig; y maen llydan ger Nant Gwynllyn; y tri maen ar y bryncyn uwchlaw Nant y Llyn; y rhes o bump ar Ros y Gelynnen; a dau faen mawr Cefn Llanerchi a fu unwaith yn sefyll. Mae Cadw yn dyddio’r pedair heneb blaen i’r Oes Efydd yn ôl pob tebyg, a gall Maen Serth fod yr un mor hen, a’i groes o fath canoloesol cynnar.[[cite:" + _ALL + "]]"),
    ("Round them the history of Wales kept passing: the lords of Elfael and Maelienydd, the Lord Rhys raising his castle on the Wye in the year Einion Clud was killed, the white monks on their road to Strata Florida, the miners of Gwaith-y-mwynau and the high road to Aberystwyth. The country remembered Einion Clud at the cross on the ridge, and Maen Serth still stands on Esgair Dderw above the Wye and the Elan, among the hills of the Cymry (the Welsh) of Cwmdeuddwr.[[cite:" + _LE + "," + _BR + "," + _WA + "," + _WM + "," + _LC + "," + _WS + "," + _MS + "]]",
     "O’u cwmpas aeth hanes Cymru heibio dro ar ôl tro: arglwyddi Elfael a Maelienydd, yr Arglwydd Rhys yn codi ei gastell ar Wy yn y flwyddyn y lladdwyd Einion Clud, y mynaich gwynion ar eu ffordd i Ystrad Fflur, mwynwyr Gwaith-y-mwynau a’r briffordd i Aberystwyth. Cofiodd y wlad Einion Clud wrth y groes ar y gefnen, ac mae Maen Serth yn dal i sefyll ar Esgair Dderw uwchlaw Gwy ac Elan, ymysg bryniau Cymry Cwmteuddwr.[[cite:" + _LE + "," + _BR + "," + _WA + "," + _WM + "," + _LC + "," + _WS + "," + _MS + "]]"),

    ("-> town-rhayader.html | Rhayader",
     "-> town-rhayader.html | Rhaeadr Gwy"),
    ("-> place-standing-stones-of-llanwrthwl-llanelwedd-and-aberedw.html | The Standing Stones of Llanwrthwl, Llanelwedd and Aberedw",
     "-> place-standing-stones-of-llanwrthwl-llanelwedd-and-aberedw.html | Meini Hirion Llanwrthwl, Llanelwedd ac Aberedw"),
    ("-> place-rhayader-castle.html | Rhayader Castle",
     "-> place-rhayader-castle.html | Castell Rhaeadr Gwy"),
    ("-> place-cantref-elfael.html | The Cantref of Elfael",
     "-> place-cantref-elfael.html | Cantref Elfael"),
    ("-> person-yr-arglwydd-rhys.html | The Lord Rhys",
     "-> person-yr-arglwydd-rhys.html | Yr Arglwydd Rhys"),
    ("-> place-cwmhir.html | Abbey Cwmhir",
     "-> place-cwmhir.html | Abaty Cwm-hir"),
    ("-> place-strataflorida.html | Strata Florida Abbey",
     "-> place-strataflorida.html | Abaty Ystrad Fflur"),
    ("-> place-elan.html | The Elan Valley Dams",
     "-> place-elan.html | Argaeau Cwm Elan"),
    ("-> place-beddau-folau-clyro-and-the-cists-of-rhayader.html | Beddau Folau, Clyro and the Cists of Rhayader",
     "-> place-beddau-folau-clyro-and-the-cists-of-rhayader.html | Beddau Folau, Cleirwy a Chistiau Rhaeadr Gwy"),
    ("-> place-saith-maen-and-the-standing-stones-of-llanafanfawr.html | Saith Maen and the Standing Stones of Llanafanfawr",
     "-> place-saith-maen-and-the-standing-stones-of-llanafanfawr.html | Saith Maen a Meini Hirion Llanafan Fawr"),
    ("-> place-standing-stones-of-llandrindod-glascwm-and-radnor-forest.html | Standing Stones of Llandrindod, Glascwm and Radnor Forest",
     "-> place-standing-stones-of-llandrindod-glascwm-and-radnor-forest.html | Meini Hirion Llandrindod, Glasgwm a Fforest Clud"),
    ("-> place-stone-circles-of-radnor-and-builth.html | The Stone Circles of Radnorshire and Builth",
     "-> place-stone-circles-of-radnor-and-builth.html | Cylchoedd Cerrig Maesyfed a Buellt"),
    ("-> event-the-first-eisteddfod.html | The First Eisteddfod, Cardigan 1176",
     "-> event-the-first-eisteddfod.html | Yr Eisteddfod Gyntaf, Aberteifi 1176"),
    ("-> story-inscribed.html | The Early Inscribed Stones of Wales",
     "-> story-inscribed.html | Meini Arysgrifedig Cynnar Cymru"),
    ("-> story-stones.html | The Standing Stones of Wales",
     "-> story-stones.html | Meini Hirion Cymru"),
])

PLACES = [
    ("maen-serth-and-the-stone-rows-of-rhayader", "Maen Serth and the Stone Rows of Rhayader", "Maen Serth a Rhesi Meini Rhaeadr Gwy", "ancient", 52.31687, -3.55199,
     "Bronze Age", "stone", "",
     "Five scheduled monuments in the hills west of Rhayader: Maen Serth on Esgair Dderw, a tall slab with an incised cross tied by tradition to the killing of Einion Clud, lord of Elfael, in 1177, the Nant Gwynllyn stone, and the stone rows of Nant y Llyn, Rhos y Gelynnen and Cefn Llanerchi.",
     "Pum heneb gofrestredig yn y bryniau i’r gorllewin o Raeadr Gwy: Maen Serth ar Esgair Dderw, slab tal â chroes wedi’i naddu a gysylltir gan draddodiad â lladd Einion Clud, arglwydd Elfael, yn 1177, maen Nant Gwynllyn, a rhesi meini Nant y Llyn, Rhos y Gelynnen a Chefn Llanerchi."),
]

PHOTOS = {
 'maen-serth-and-the-stone-rows-of-rhayader': ('Maen-serth on Esgair Dderw - geograph.org.uk - 7562080.jpg', 'Maen Serth on Esgair Dderw, near Rhayader', 'Maen Serth ar Esgair Dderw, ger Rhaeadr Gwy', 'David Medcalf, CC BY-SA 2.0'),
}
