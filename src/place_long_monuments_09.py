"""The fuller place pages, monuments of Wales, night 5, part 09 (src/place_long.py explains the format; it takes every
file's LONG, whatever its era): ONE shared district page for five scheduled monuments of the upper Tywi valley in
Carmarthenshire, in the parishes of Llanfair-ar-y-bryn, Llangadog and Llanddeusant: the Gelli Burial Chamber (a
chambered round cairn, CM177), the Stone Circle 200 m SW of Cerrig Cynant (CM225), Waun Pwtlyn Long Barrow (CM012),
the Standing Stone S of Llwyn-Du Farm (CM180) and the Standing Stone and Round Cairns S of Tyle-Pengam (CM181). Page id
"monuments-of-llandovery-and-llangadog", pinned at Waun Pwtlyn.
Written from Cadw's scheduled-monument records (Cadw's text as reproduced by AncientMonuments.uk under the Open
Government Licence; taken from /tmp/mon/research/night5.md because Cadw, Coflein and AncientMonuments.uk are blocked
from the cloud, so no Coflein NPRN records could be cited) and old printed accounts read on archive.org: Samuel Lewis's
Topographical Dictionary of Wales (1834 edition, vol. 2) for Llandovery, Llanvair ar y Bryn, Llangadock and
Llanthoysaint (Llanddeusant); and the Ministry of Works list of monuments protected on 31 December 1960 (published
1961), which names four of the five (Gelli, Llwyn-du, Waun Pwtlyn, Tyle-pengam) but not the Cerrig Cynant circle.
New sources have the prefix m09-. Reused for context: d10s-cadw-duon (Cerrig Duon page), g40-cadw-tinkinswood and
g40-coflein-tinkinswood (Tinkinswood), g44-mj-myddfai, g30-james-myddfai and lg3-genuki-myddfai (Physicians of
Myddfai and Llyn y Fan Fach). No Wikipedia.
Care taken: Glyn Daniel (1950), Houlder's guide and Castleden's Neolithic Britain mention Waun Pwtlyn but are seen
only in search snippets (lending-library scans), so they are NOT used; Cadw's 30 m length is the one given. Burl's
stone-circle list is likewise not used. Lewis's Tri Chrûg cairns are given as his own words, not tied to any
monument here. No hamlet or farm is named as the site of a monument unless Cadw's record names it.
Distances from lat/lon (Cadw records and the site's place list; towns approximate; Llandovery to Llangadog 5.5 miles, Waun Pwtlyn to Llangadog 1.6 miles): Gelli to Llandovery Castle 7.1
miles (Gelli to the north), Gelli to the Cerrig Cynant circle 2.2 miles (ESE), the circle to Llandovery Castle 6.4
miles (circle to the NNE); Waun Pwtlyn to Llandovery Castle 6.4 miles (Waun Pwtlyn to the SSW), to Castell Meurig
0.95 mile (N), to Garn Goch 1.5 miles (SW), to the Llwyn-du stone 2.3 miles (WSW), to Tyle-pengam 4.1 miles (ESE);
Llwyn-du stone to Garn Goch 1.0 mile (E); Tyle-pengam to Llandovery Castle 7.4 miles (Tyle-pengam to the S), to Llyn
y Fan Fach about 2.2 miles (E), to Llanddeusant church about 1.3 miles (NNE), to Cerrig Duon 5.5 miles (E); Gelli to
the Llwyn-du stone 14.5 miles.
House rules (EDITORIAL.md): Britons and Cymry; Cymraeg and the Cymry on English pages; miles, metres only for sizes;
the site speaks as "I" and never says how "I" feels; no opening times or prices.
Each page is written as (English, Cymraeg) pairs, so the two languages always pair up line by line.
"""
from person_long_common import src

LONG, CITES = {}, {}

_CADW = ("Cadw’s scheduled-monument record (Open Government Licence), as reproduced by AncientMonuments.uk",
         "Cofnod heneb gofrestredig Cadw (Trwydded Llywodraeth Agored), fel y’i hatgynhyrchir gan AncientMonuments.uk")
_LEWIS = ("Samuel Lewis (scan on the Internet Archive)", "Samuel Lewis (sgan ar yr Internet Archive)")
_IA = "https://archive.org/details/"
_AM = "https://ancientmonuments.uk/"
_LEWIS2 = "Samuel Lewis, A Topographical Dictionary of Wales, vol. 2 (London, 1834)"


def _page(pairs):
    return dict(en=[a for a, b in pairs], cy=[b for a, b in pairs])


# ---------- the sources ----------
CITES["m09-cadw-gelli"] = src(
    "Cadw: CM177", "Cadw: CM177", "Gelli Burial Chamber, Llanfair-ar-y-bryn, scheduled monument CM177", *_CADW,
    "Cadw’s description: a chambered round cairn, Neolithic or Bronze Age (c. 4200–800 BC), on the edge of a scarp forming the edge of the flood plain of the Towy. A kidney-shaped stony mound 8 m north-south and 10 m east-west; the chamber lies north of centre, about 3 m east-west and 1.8 m wide; two sides and part of a third are defined by three orthostats still in place, protruding several centimetres; two capstones lie on the mound south of the chamber.",
    "Disgrifiad Cadw: carnedd gron siambr, Neolithig neu o Oes yr Efydd (c. 4200–800 CC), ar ymyl llethr serth sy’n ffurfio ymyl gorlifdir Tywi. Twmpath caregog siâp aren, 8 m o’r gogledd i’r de a 10 m o’r dwyrain i’r gorllewin; mae’r siambr i’r gogledd o’r canol, tua 3 m o’r dwyrain i’r gorllewin ac 1.8 m o led; diffinnir dwy ochr a rhan o drydedd gan dri maen unionsyth sy’n dal yn eu lle, yn codi ychydig gentimetrau; mae dau faen capan yn gorwedd ar y twmpath i’r de o’r siambr.",
    url=_AM + "129747-gelli-burial-chamber-llanfair-ar-y-bryn")
CITES["m09-cadw-cynant"] = src(
    "Cadw: CM225", "Cadw: CM225", "Stone Circle 200 m SW of Cerrig Cynant, Llanfair-ar-y-bryn, scheduled monument CM225", *_CADW,
    "Cadw’s description: a stone circle, probably Bronze Age (c. 2300–800 BC), about 20 m in diameter: eight stones in a semicircle, with two further stones to the north completing the circle; the northern half is presumably ruined; the stones are only about 20 cm high, and some in the northern sector could be buried beneath the turf.",
    "Disgrifiad Cadw: cylch cerrig, o Oes yr Efydd yn ôl pob tebyg (c. 2300–800 CC), tua 20 m ar draws: wyth maen mewn hanner cylch, a dau faen arall i’r gogledd yn cwblhau’r cylch; mae’n debyg bod yr hanner gogleddol wedi’i ddifetha; dim ond tua 20 cm o uchder yw’r meini, a gallai rhai yn y rhan ogleddol fod wedi’u claddu dan y dywarchen.",
    url=_AM + "131656-stone-circle-200m-south-west-of-cerrig-cynant-llanfair-ar-y-bryn")
CITES["m09-cadw-pwtlyn"] = src(
    "Cadw: CM012", "Cadw: CM012", "Waun Pwtlyn Long Barrow, Llangadog, scheduled monument CM012", *_CADW,
    "Cadw’s description: a long barrow of the Neolithic. Long barrows are rectangular or trapezoidal earthen mounds, usually with flanking or encircling ditches, normally associated with human remains. Waun Pwtlyn lies on a low rise among undulating ground on the west side of the Afon Sawdde (spelt ‘Swadde’ in the record): a mound of earth and stones about 30 m long, north-north-east to south-south-west, up to 20 m wide and about 1.6 m high.",
    "Disgrifiad Cadw: hirgrug o’r cyfnod Neolithig. Twmpathau pridd petryal neu drapesoid yw hirgrugiau, fel arfer â ffosydd o’u hamgylch neu ar eu hochrau, ac fel arfer yn gysylltiedig ag olion dynol. Saif Waun Pwtlyn ar godiad isel ymhlith tir tonnog ar ochr orllewinol afon Sawdde (‘Swadde’ yn y cofnod): twmpath o bridd a cherrig tua 30 m o hyd, o’r gogledd-gogledd-ddwyrain i’r de-de-orllewin, hyd at 20 m o led a thua 1.6 m o uchder.",
    url=_AM + "132074-waun-pwtlyn-long-barrow-llangadog")
CITES["m09-cadw-llwyndu"] = src(
    "Cadw: CM180", "Cadw: CM180", "Standing Stone S of Llwyn-Du Farm, Llangadog, scheduled monument CM180", *_CADW,
    "Cadw’s description: a standing stone, probably Bronze Age (c. 2300–800 BC), on a slope above the Towy Valley; 3.3 m high, 0.9 m wide and 0.5 m deep.",
    "Disgrifiad Cadw: maen hir, o Oes yr Efydd yn ôl pob tebyg (c. 2300–800 CC), ar lethr uwchben Dyffryn Tywi; 3.3 m o uchder, 0.9 m o led a 0.5 m o ddyfnder.",
    url=_AM + "131644-standing-stone-south-of-llwyn-du-farm-llangadog")
CITES["m09-cadw-tyle"] = src(
    "Cadw: CM181", "Cadw: CM181", "Standing Stone & Round Cairns S of Tyle-Pengam, Llanddeusant, scheduled monument CM181", *_CADW,
    "Cadw’s description: a complex of five round cairns and a standing stone, probably Bronze Age (c. 2300–800 BC), at the end of a low ridge at the foot of Tyle Ddu. The standing stone, at the eastern edge, is 2 m high, 1.3 m wide and 0.4 m deep. 15 m west-north-west of it is a cairn 15 m across and 1.5 m high, with an exposed cist in the centre and traces of a kerb on the south-west. 60 m further on the same line is a second cairn, 8 m across and 0.4 m high, with traces of a kerb on the east. Two more cairns lie 100 m south-west of this group and one 270 m north-west: the north-western outlier is 6 m across and 1 m high; of the two to the south-west, the northern is 11 m across and 0.4 m high, and the southern, 30 m south-west of it, is 11 m across and 0.4 m high.",
    "Disgrifiad Cadw: cyfadail o bum carnedd gron a maen hir, o Oes yr Efydd yn ôl pob tebyg (c. 2300–800 CC), ym mhen draw cefnen isel wrth droed Tyle Ddu. Mae’r maen hir, ar yr ymyl ddwyreiniol, yn 2 m o uchder, 1.3 m o led a 0.4 m o ddyfnder. 15 m i’r gorllewin-gogledd-orllewin ohono mae carnedd 15 m ar draws ac 1.5 m o uchder, â chist agored yn y canol ac olion cylchfur ar y de-orllewin. 60 m ymhellach ar yr un llinell mae ail garnedd, 8 m ar draws a 0.4 m o uchder, ag olion cylchfur ar y dwyrain. Mae dwy garnedd arall 100 m i’r de-orllewin o’r grŵp hwn ac un 270 m i’r gogledd-orllewin: mae’r un unig i’r gogledd-orllewin yn 6 m ar draws ac 1 m o uchder; o’r ddwy i’r de-orllewin, mae’r ogleddol yn 11 m ar draws a 0.4 m o uchder, a’r ddeheuol, 30 m i’r de-orllewin ohoni, yn 11 m ar draws a 0.4 m o uchder.",
    url=_AM + "131609-standing-stone-round-cairns-south-of-tyle-pengam-llanddeusant")
CITES["m09-lewis-llandovery"] = src(
    "Lewis, 1834, ‘Llandovery’", "Lewis, 1834, ‘Llandovery’",
    _LEWIS2 + ", ‘Llandovery’", *_LEWIS,
    "An incorporated market town in the parish of Llandingat, hundred of Perveth, 27 miles east-north-east of Carmarthen, with 1,766 inhabitants. The name is a corruption of ‘Llan ym Ddyvri, or Llan ym Ddyvroedd, signifying “the church among the waters,”’ from the situation of its church ‘on a level promontory between the river Towy and the stream formed by the union of the rivers Bran and Gwydderig’. Roman coins, bricks and pottery have been found near the town. In 1158 Rhys ab Grufydd ‘laid siege to the castle, of which he made himself master’. ‘The town is pleasantly situated in the upper part of the Vale of Towy, on the banks of the river Bran.’",
    "Tref farchnad gorfforedig ym mhlwyf Llandingad, cantref Perfedd, 27 milltir i’r dwyrain-gogledd-ddwyrain o Gaerfyrddin, ag 1,766 o drigolion. Mae’r enw’n llygriad o ‘Llan ym Ddyvri, or Llan ym Ddyvroedd, signifying “the church among the waters,”’ (yr eglwys ymhlith y dyfroedd), a hynny oherwydd safle ei heglwys ‘on a level promontory between the river Towy and the stream formed by the union of the rivers Bran and Gwydderig’. Cafwyd darnau arian, priddfeini a chrochenwaith Rhufeinig ger y dref. Yn 1158 gwarchaeodd Rhys ap Gruffudd ar y castell: ‘laid siege to the castle, of which he made himself master’. ‘The town is pleasantly situated in the upper part of the Vale of Towy, on the banks of the river Bran.’",
    url=_IA + "topographicaldic12lewi")
CITES["m09-lewis-llanfair"] = src(
    "Lewis, 1834, ‘Llanvair ar y Bryn’", "Lewis, 1834, ‘Llanvair ar y Bryn’",
    _LEWIS2 + ", ‘Llanvair ar y Bryn (Llan-Vair-ar-y-Bryn)’", *_LEWIS,
    "A parish in the higher division of the hundred of Perveth, near Llandovery, with the hamlets of Rhandir Abbot, Rhandir Canol, Rhandir Isav and Rhandir Uchav, and 1,485 inhabitants. The name signifies ‘“the church of St. Mary on the hill,”’ from the situation of its church on an eminence within the lines of a Roman station in the adjoining parish of Llandingat. Lead mines at Rhandir Abbot, near Pwll Pradog. ‘The surface of the parish is boldly undulated, and in some parts even mountainous.’ ‘The Roman road called the Sarn Helen may be distinctly traced in several parts of its course through this parish.’",
    "Plwyf yn rhan uchaf cantref Perfedd, ger Llanymddyfri, â threfgorddau Rhandir Abad, Rhandir Canol, Rhandir Isaf a Rhandir Uchaf, ac 1,485 o drigolion. Ystyr yr enw yw ‘“the church of St. Mary on the hill,”’ (eglwys Fair ar y bryn), o safle ei heglwys ar fryncyn o fewn llinellau gorsaf Rufeinig ym mhlwyf cyfagos Llandingad. Gweithfeydd plwm yn Rhandir Abad, ger Pwll Pradog. ‘The surface of the parish is boldly undulated, and in some parts even mountainous.’ ‘The Roman road called the Sarn Helen may be distinctly traced in several parts of its course through this parish.’",
    url=_IA + "topographicaldic12lewi")
CITES["m09-lewis-llangadock"] = src(
    "Lewis, 1834, ‘Llangadock’", "Lewis, 1834, ‘Llangadock’",
    _LEWIS2 + ", ‘Llangadock (Llan-Gadog)’", *_LEWIS,
    "A market town and parish, 21 miles east-north-east of Carmarthen, with 2,476 inhabitants. ‘This parish, which derives its name from the dedication of its church to St. Cadog, is of very remote antiquity.’ ‘The town is beautifully situated between the rivers Bran and Sawdde’, near the Bran’s meeting with the Towy, which bounds the parish on the west. ‘To the south-east of the parish is a hill, called Tri Chrûg, or the “Three Hillocks,” from three large carneddau, or heaps of stones, on its summit, which form conspicuous objects in the distant view of this place.’ ‘Near this eminence are some remains of an ancient British encampment, called Garn goch, enclosing a circular area of considerable extent, defended by a rude rampart of loose stones, in some places ten feet high.’",
    "Tref farchnad a phlwyf, 21 milltir i’r dwyrain-gogledd-ddwyrain o Gaerfyrddin, â 2,476 o drigolion. ‘This parish, which derives its name from the dedication of its church to St. Cadog, is of very remote antiquity.’ ‘The town is beautifully situated between the rivers Bran and Sawdde’, ger cymer y Brân a Thywi, sy’n ffinio’r plwyf ar y gorllewin. ‘To the south-east of the parish is a hill, called Tri Chrûg, or the “Three Hillocks,” from three large carneddau, or heaps of stones, on its summit, which form conspicuous objects in the distant view of this place.’ ‘Near this eminence are some remains of an ancient British encampment, called Garn goch, enclosing a circular area of considerable extent, defended by a rude rampart of loose stones, in some places ten feet high.’",
    url=_IA + "topographicaldic12lewi")
CITES["m09-lewis-llanddeusant"] = src(
    "Lewis, 1834, ‘Llanthoysaint’", "Lewis, 1834, ‘Llanthoysaint’",
    _LEWIS2 + ", ‘Llanthoysaint (Llan y Ddeusant)’", *_LEWIS,
    "A parish in the lower division of the hundred of Perveth, 6 miles from Llangadock, with the hamlets of Blaen-Sawdde with Maes y Fynnon, and Quarter Mawr with Gwydre, and 1,006 inhabitants; on the confines of Brecknockshire, separated from it by ‘the chain of hills called the Black Mountain’. ‘That part of the Black Mountain which is within the parish forms the loftiest elevation in the county; and near the base of its highest summit, called the Van, or “Beacon,” is a fine lake of beautifully clear and transparent water’, nearly a mile long. ‘The river Sawdde has its source in this lake, and, after traversing the parish, falls into the river Towy, near Llangadock.’ The church is dedicated to St Simon and St Jude.",
    "Plwyf yn rhan isaf cantref Perfedd, 6 milltir o Langadog, â threfgorddau Blaensawdde gyda Maes y Ffynnon, a Chwarter Mawr gyda Gwydre, ac 1,006 o drigolion; ar ffin Sir Frycheiniog, wedi’i wahanu oddi wrthi gan ‘the chain of hills called the Black Mountain’, sef y Mynydd Du. ‘That part of the Black Mountain which is within the parish forms the loftiest elevation in the county; and near the base of its highest summit, called the Van, or “Beacon,” is a fine lake of beautifully clear and transparent water’, bron filltir o hyd. ‘The river Sawdde has its source in this lake, and, after traversing the parish, falls into the river Towy, near Llangadock.’ Mae’r eglwys wedi’i chysegru i Sant Simon a Sant Jwdas.",
    url=_IA + "topographicaldic12lewi")
CITES["m09-mow1961"] = src(
    "Ministry of Works, 1961", "Y Weinyddiaeth Gwaith, 1961",
    "Ministry of Works, List of Ancient Monuments in England and Wales (London, 1961), monuments protected on 31 December 1960: Carmarthenshire, burial mounds and megalithic monuments",
    "Ministry of Works (scan on the Internet Archive)", "Y Weinyddiaeth Gwaith (sgan ar yr Internet Archive)",
    "The list ‘includes all monuments in England and Wales listed and remaining under the protection of the Acts on 31st December 1960’. Under Carmarthenshire, burial mounds and megalithic monuments, it names ‘Llanddeusant, standing stone and round cairns S. of Tyle-pengam’, ‘Llanfair-ar-y-Bryn, Gelli burial chamber’, ‘Llangadock, standing stone S. of Llwyn-du farm’ and ‘Llangadock, Waun Pwtlyn long barrow’. Among the camps it names ‘Llangadock, Carn Goch camps’ and ‘Llangadock, Llwyn Du camp’. The stone circle near Cerrig Cynant is not in the list.",
    "Mae’r rhestr yn ‘includes all monuments in England and Wales listed and remaining under the protection of the Acts on 31st December 1960’. O dan Sir Gaerfyrddin, twmpathau claddu a henebion megalithig, mae’n enwi ‘Llanddeusant, standing stone and round cairns S. of Tyle-pengam’, ‘Llanfair-ar-y-Bryn, Gelli burial chamber’, ‘Llangadock, standing stone S. of Llwyn-du farm’ a ‘Llangadock, Waun Pwtlyn long barrow’. Ymhlith y gwersylloedd mae’n enwi ‘Llangadock, Carn Goch camps’ a ‘Llangadock, Llwyn Du camp’. Nid yw’r cylch cerrig ger Cerrig Cynant yn y rhestr.",
    url=_IA + "in.ernet.dli.2015.129542")

_GPC = ("Geiriadur Prifysgol Cymru, the University of Wales Dictionary of the Welsh Language", "Geiriadur Prifysgol Cymru")
_GPCU = "https://geiriadur.ac.uk/gpc/servlet?func=entry&id="
CITES["m09-gpc-celli"] = src(
    "GPC: celli", "GPC: celli", "Geiriadur Prifysgol Cymru, ‘celli’", *_GPC,
    "celli, feminine noun: ‘Llwyn o goed, coedwig, coedlan: grove, copse, woodland’.",
    "celli, enw benywaidd: ‘Llwyn o goed, coedwig, coedlan: grove, copse, woodland’.",
    url=_GPCU + "21158", lang="cy")
CITES["m09-gpc-gwaun"] = src(
    "GPC: gwaun", "GPC: gwaun", "Geiriadur Prifysgol Cymru, ‘gwaun’", *_GPC,
    "gwaun, feminine noun: ‘high and wet level ground, moorland, heath; low-lying marshy ground, meadow’.",
    "gwaun, enw benywaidd: ‘Gwastatir uchel gwlyb a brwynog, ucheldir neu fynydd-dir agored, gweundir, rhos, tir grugog; tir isel gwlyb, doldir, clun, gweirglodd’.",
    url=_GPCU + "53905", lang="cy")
CITES["m09-gpc-tyle"] = src(
    "GPC: tyle", "GPC: tyle", "Geiriadur Prifysgol Cymru, ‘tyle¹’", *_GPC,
    "tyle, noun: ‘steep (upward) road or path, (steep) gradient or slope, hill(ock)’.",
    "tyle, enw: ‘Heol neu lwybr serth (ar i fyny), llethr serth, allt, rhiw, bryn(cyn)’.",
    url=_GPCU + "103189", lang="cy")
CITES["m09-gpc-llwyn"] = src(
    "GPC: llwyn", "GPC: llwyn", "Geiriadur Prifysgol Cymru, ‘llwyn¹’", *_GPC,
    "llwyn, masculine noun: ‘bush, shrub, brake, thicket; copse, grove’.",
    "llwyn, enw gwrywaidd: prysglwyn, perth; ‘bush, shrub, brake, thicket; copse, grove’.",
    url=_GPCU + "71428", lang="cy")
CITES["m09-gpc-du"] = src(
    "GPC: du", "GPC: du", "Geiriadur Prifysgol Cymru, ‘du’", *_GPC,
    "du, adjective: ‘black, sable, dark’.",
    "du, ansoddair: ‘O’r lliw tywyllaf posibl, o liw’r glo neu’r muchudd, tywyll: black, sable, dark’.",
    url=_GPCU + "39338", lang="cy")
CITES["m09-gpc-carreg"] = src(
    "GPC: carreg", "GPC: carreg", "Geiriadur Prifysgol Cymru, ‘carreg’", *_GPC,
    "carreg, noun, plural cerrig: ‘stone’.",
    "carreg, enw, lluosog cerrig: ‘maen; craig, llech, clogwyn: stone’.",
    url=_GPCU + "20290", lang="cy")

_ALL5 = "m09-cadw-gelli,m09-cadw-cynant,m09-cadw-pwtlyn,m09-cadw-llwyndu,m09-cadw-tyle"

LONG["monuments-of-llandovery-and-llangadog"] = _page([
    ("On a low rise west of the river Sawdde, under two miles from Llangadog, a long mound of earth and stones lies across the fields. It is about 30 metres long and up to 20 metres wide. This is Waun Pwtlyn Long Barrow, raised by the first farmers of the Tywi valley in the New Stone Age, and Cadw counts it among the long barrows, the earthen mounds that are normally found with the remains of the dead.[[cite:m09-cadw-pwtlyn]]",
     "Ar godiad isel i’r gorllewin o afon Sawdde, lai na dwy filltir o Langadog, mae twmpath hir o bridd a cherrig yn gorwedd ar draws y caeau. Mae tua 30 metr o hyd a hyd at 20 metr o led. Dyma Hirgrug Waun Pwtlyn, a godwyd gan ffermwyr cyntaf Dyffryn Tywi yn Oes Newydd y Cerrig, ac mae Cadw yn ei gyfrif ymhlith yr hirgrugiau, y twmpathau pridd a geir fel arfer gydag olion y meirw.[[cite:m09-cadw-pwtlyn]]"),
    ("Waun Pwtlyn is one of five protected monuments along the upper Tywi, in the country of Llandovery and Llangadog. Up the valley, north of Llandovery, are the Gelli Burial Chamber on the edge of the Tywi’s flood plain and a stone circle near Cerrig Cynant. Down the valley, near Llangadog, are Waun Pwtlyn itself and a tall standing stone south of Llwyn Du farm. Under the Black Mountain, in the parish of Llanddeusant, a standing stone keeps company with five round cairns south of Tyle-Pengam.[[cite:" + _ALL5 + "]] This page tells them together, from the north of the valley to the south.",
     "Mae Waun Pwtlyn yn un o bum heneb warchodedig ar hyd Tywi uchaf, yng ngwlad Llanymddyfri a Llangadog. I fyny’r dyffryn, i’r gogledd o Lanymddyfri, mae Siambr Gladdu’r Gelli ar ymyl gorlifdir Tywi a chylch cerrig ger Cerrig Cynant. I lawr y dyffryn, ger Llangadog, mae Waun Pwtlyn ei hun a maen hir tal i’r de o fferm Llwyn Du. Dan y Mynydd Du, ym mhlwyf Llanddeusant, mae maen hir yn cadw cwmni i bum carnedd gron i’r de o Dyle Pen-gam.[[cite:" + _ALL5 + "]] Mae’r dudalen hon yn eu hadrodd gyda’i gilydd, o ogledd y dyffryn i’r de."),
    ("|| Kind | A chambered round cairn, a long barrow, a stone circle, two standing stones and a group of five round cairns[[cite:" + _ALL5 + "]]",
     "|| Math | Carnedd gron siambr, hirgrug, cylch cerrig, dau faen hir a grŵp o bum carnedd gron[[cite:" + _ALL5 + "]]"),
    ("|| Monuments | Gelli Burial Chamber (CM177); Stone Circle 200 m SW of Cerrig Cynant (CM225); Waun Pwtlyn Long Barrow (CM012); Standing Stone S of Llwyn-Du Farm (CM180); Standing Stone and Round Cairns S of Tyle-Pengam (CM181)[[cite:" + _ALL5 + "]]",
     "|| Henebion | Siambr Gladdu’r Gelli (CM177); Cylch Cerrig 200 m i’r De-orllewin o Gerrig Cynant (CM225); Hirgrug Waun Pwtlyn (CM012); Maen Hir i’r De o Fferm Llwyn Du (CM180); Maen Hir a Charneddau Crwn i’r De o Dyle Pen-gam (CM181)[[cite:" + _ALL5 + "]]"),
    ("|| Where | The parishes of Llanfair-ar-y-bryn, Llangadog and Llanddeusant, upper Tywi valley, Carmarthenshire[[cite:" + _ALL5 + "]]",
     "|| Ble | Plwyfi Llanfair-ar-y-bryn, Llangadog a Llanddeusant, Dyffryn Tywi uchaf, Sir Gaerfyrddin[[cite:" + _ALL5 + "]]"),
    ("|| Date | Waun Pwtlyn Neolithic; Gelli Neolithic or Bronze Age, about 4,200–800 BC; the circle, the stones and the cairns probably Bronze Age, about 2,300–800 BC[[cite:" + _ALL5 + "]]",
     "|| Dyddiad | Waun Pwtlyn yn Neolithig; y Gelli yn Neolithig neu o Oes yr Efydd, tua 4,200–800 CC; y cylch, y meini a’r carneddau o Oes yr Efydd yn ôl pob tebyg, tua 2,300–800 CC[[cite:" + _ALL5 + "]]"),
    ("|| Protected | Four of the five were already in the national list of protected monuments by the end of 1960[[cite:m09-mow1961]]",
     "|| Gwarchodaeth | Roedd pedair o’r pump eisoes yn rhestr genedlaethol yr henebion gwarchodedig erbyn diwedd 1960[[cite:m09-mow1961]]"),
    ("## The Church Among the Waters",
     "## Yr Eglwys Ymhlith y Dyfroedd"),
    ("The five monuments lie along about fifteen miles of the Tywi and its side valleys, from the Gelli Burial Chamber in the north to the stone south of Llwyn Du at the south-west end of the group.[[cite:" + _ALL5 + "]] At their centre is Llandovery, Llanymddyfri in Cymraeg (Welsh). Samuel Lewis, in his Topographical Dictionary of Wales of 1834, explained the old name as ‘Llan ym Ddyvri, or Llan ym Ddyvroedd, signifying “the church among the waters,”’ because the church stands ‘on a level promontory between the river Towy and the stream formed by the union of the rivers Bran and Gwydderig’.[[cite:m09-lewis-llandovery]]",
     "Mae’r pum heneb yn gorwedd ar hyd tua phymtheg milltir o Dywi a’i chymoedd ochr, o Siambr Gladdu’r Gelli yn y gogledd hyd at y maen i’r de o Lwyn Du ym mhen de-orllewinol y grŵp.[[cite:" + _ALL5 + "]] Yn eu canol mae Llanymddyfri. Esboniodd Samuel Lewis, yn ei Topographical Dictionary of Wales yn 1834, yr hen enw fel ‘Llan ym Ddyvri, or Llan ym Ddyvroedd, signifying “the church among the waters,”’, sef yr eglwys ymhlith y dyfroedd, am fod yr eglwys yn sefyll ‘on a level promontory between the river Towy and the stream formed by the union of the rivers Bran and Gwydderig’.[[cite:m09-lewis-llandovery]]"),
    ("Lewis found the town ‘pleasantly situated in the upper part of the Vale of Towy, on the banks of the river Bran’. Roman coins, bricks and pieces of pottery had been found close by, and its castle was fought over by the princes of Deheubarth: in 1158 Rhys ap Gruffudd ‘laid siege to the castle, of which he made himself master’.[[cite:m09-lewis-llandovery]] Long before the Romans and the castle builders, the people of the stones had already left their mark on the hills around.",
     "Cafodd Lewis fod y dref ‘pleasantly situated in the upper part of the Vale of Towy, on the banks of the river Bran’. Cafwyd darnau arian, priddfeini a darnau o grochenwaith Rhufeinig gerllaw, a bu tywysogion Deheubarth yn ymladd am ei chastell: yn 1158 gwarchaeodd Rhys ap Gruffudd ar y castell, ac yng ngeiriau Lewis, ‘laid siege to the castle, of which he made himself master’.[[cite:m09-lewis-llandovery]] Ymhell cyn y Rhufeiniaid ac adeiladwyr y cestyll, roedd pobl y meini eisoes wedi gadael eu hôl ar y bryniau o gwmpas."),
    ("North of the town lies the parish of Llanfair-ar-y-bryn. Lewis gave its name as ‘“the church of St. Mary on the hill,”’ because the church stands on a rise within the lines of a Roman fort beside Llandovery. He found its surface ‘boldly undulated, and in some parts even mountainous’, with lead mines at Rhandir Abbot, and he wrote that ‘The Roman road called the Sarn Helen may be distinctly traced in several parts of its course through this parish.’[[cite:m09-lewis-llanfair]] The Gelli Burial Chamber and the Cerrig Cynant circle are in this parish.[[cite:m09-cadw-gelli,m09-cadw-cynant]]",
     "I’r gogledd o’r dref mae plwyf Llanfair-ar-y-bryn. Rhoddodd Lewis ystyr ei enw fel ‘“the church of St. Mary on the hill,”’, eglwys Fair ar y bryn, am fod yr eglwys yn sefyll ar godiad tir o fewn llinellau caer Rufeinig ger Llanymddyfri. Cafodd ei dir yn ‘boldly undulated, and in some parts even mountainous’, â gweithfeydd plwm yn Rhandir Abad, ac ysgrifennodd fod ‘The Roman road called the Sarn Helen may be distinctly traced in several parts of its course through this parish.’[[cite:m09-lewis-llanfair]] Yn y plwyf hwn mae Siambr Gladdu’r Gelli a chylch Cerrig Cynant.[[cite:m09-cadw-gelli,m09-cadw-cynant]]"),
    ("South-west of Llandovery, about five and a half miles down the valley, is Llangadog. Lewis wrote that the parish ‘derives its name from the dedication of its church to St. Cadog, is of very remote antiquity’, and that ‘The town is beautifully situated between the rivers Bran and Sawdde’, near the meeting of the Bran with the Tywi.[[cite:m09-lewis-llangadock]] Cadog’s name is on the church and the town. Waun Pwtlyn and the stone at Llwyn Du are in this parish.[[cite:m09-cadw-pwtlyn,m09-cadw-llwyndu]]",
     "I’r de-orllewin o Lanymddyfri, tua phum milltir a hanner i lawr y dyffryn, mae Llangadog. Ysgrifennodd Lewis fod y plwyf ‘derives its name from the dedication of its church to St. Cadog, is of very remote antiquity’, a bod ‘The town is beautifully situated between the rivers Bran and Sawdde’, ger cymer y Brân a Thywi.[[cite:m09-lewis-llangadock]] Mae enw Cadog ar yr eglwys a’r dref. Yn y plwyf hwn mae Waun Pwtlyn a’r maen yn Llwyn Du.[[cite:m09-cadw-pwtlyn,m09-cadw-llwyndu]]"),
    ("South-east again, towards the mountain, is Llanddeusant. Lewis wrote the name as ‘Llan y Ddeusant’, the church of the two saints, and its church is dedicated to St Simon and St Jude. The parish runs up to ‘the chain of hills called the Black Mountain’, Mynydd Du, which divides Carmarthenshire from Brecknockshire.[[cite:m09-lewis-llanddeusant]] The stone and cairns of Tyle-Pengam stand in this parish.[[cite:m09-cadw-tyle]]",
     "I’r de-ddwyrain eto, tua’r mynydd, mae Llanddeusant, ‘Llan y Ddeusant’ yng ngeiriau Lewis, eglwys y ddau sant, ac mae’r eglwys wedi’i chysegru i Sant Simon a Sant Jwdas. Mae’r plwyf yn ymestyn i fyny at ‘the chain of hills called the Black Mountain’, y Mynydd Du, sy’n gwahanu Sir Gaerfyrddin oddi wrth Sir Frycheiniog.[[cite:m09-lewis-llanddeusant]] Yn y plwyf hwn mae maen a charneddau Tyle Pen-gam.[[cite:m09-cadw-tyle]]"),
    ("## The Gelli Burial Chamber",
     "## Siambr Gladdu’r Gelli"),
    ("About seven miles north of Llandovery, the Gelli Burial Chamber stands on the edge of a scarp that forms the edge of the flood plain of the Tywi.[[cite:m09-cadw-gelli]] Below it lies the flat floor of the valley, and Lewis found the parish around it ‘boldly undulated, and in some parts even mountainous’.[[cite:m09-lewis-llanfair]]",
     "Tua saith milltir i’r gogledd o Lanymddyfri, saif Siambr Gladdu’r Gelli ar ymyl llethr serth sy’n ffurfio ymyl gorlifdir Tywi.[[cite:m09-cadw-gelli]] Islaw iddi mae llawr gwastad y dyffryn, a chafodd Lewis y plwyf o’i chwmpas yn ‘boldly undulated, and in some parts even mountainous’.[[cite:m09-lewis-llanfair]]"),
    ("Cadw records it as a chambered round cairn. It is a stony mound shaped like a kidney, 8 metres from north to south and 10 metres from east to west. The chamber lies a little north of the centre of the mound. It is about 3 metres long from east to west and 1.8 metres wide.[[cite:m09-cadw-gelli]]",
     "Mae Cadw yn ei chofnodi fel carnedd gron siambr. Twmpath caregog siâp aren yw hi, 8 metr o’r gogledd i’r de a 10 metr o’r dwyrain i’r gorllewin. Mae’r siambr ychydig i’r gogledd o ganol y twmpath. Mae tua 3 metr o hyd o’r dwyrain i’r gorllewin ac 1.8 metr o led.[[cite:m09-cadw-gelli]]"),
    ("Three upright slabs, the orthostats, still stand in their places. They mark two sides of the chamber and part of a third, though only a few centimetres of each show above the ground. Two capstones, the great slabs that once roofed the chamber, now lie on the mound to the south of it.[[cite:m09-cadw-gelli]] The builders set the chamber inside a mound of stones, and the mound has kept its shape around it.",
     "Mae tri slab unionsyth, yr orthostatau, yn dal yn eu lle. Maent yn nodi dwy ochr y siambr a rhan o drydedd, er mai dim ond ychydig gentimetrau o bob un sydd i’w gweld uwchben y ddaear. Mae dau faen capan, y slabiau mawr a fu unwaith yn do i’r siambr, bellach yn gorwedd ar y twmpath i’r de ohoni.[[cite:m09-cadw-gelli]] Gosododd yr adeiladwyr y siambr y tu mewn i dwmpath o gerrig, ac mae’r twmpath wedi cadw ei siâp o’i chwmpas."),
    ("Cadw dates the Gelli chamber to the Neolithic or the Bronze Age, somewhere between about 4,200 and 800 BC.[[cite:m09-cadw-gelli]] That span covers the age of the first farmers, who cleared the valley floors and raised great stone tombs for their dead, and the long age of bronze that followed.",
     "Mae Cadw yn dyddio siambr y Gelli i’r cyfnod Neolithig neu i Oes yr Efydd, rywbryd rhwng tua 4,200 ac 800 CC.[[cite:m09-cadw-gelli]] Mae’r cyfnod hwnnw’n cynnwys oes y ffermwyr cyntaf, a gliriodd lawr y dyffrynnoedd a chodi beddau mawr o gerrig i’w meirw, ac oes hir yr efydd a’i dilynodd."),
    ("The name is plain Cymraeg: gelli is the softened form of celli, a grove or copse.[[cite:m09-gpc-celli]] By the end of 1960 the tomb was already under the protection of the law, entered in the Ministry of Works list as ‘Llanfair-ar-y-Bryn, Gelli burial chamber’.[[cite:m09-mow1961]]",
     "Mae’r enw’n Gymraeg plaen: gelli, ffurf dreigledig celli, llwyn o goed neu goedlan.[[cite:m09-gpc-celli]] Erbyn diwedd 1960 roedd y bedd eisoes dan warchodaeth y gyfraith, wedi’i gofnodi yn rhestr y Weinyddiaeth Gwaith fel ‘Llanfair-ar-y-Bryn, Gelli burial chamber’.[[cite:m09-mow1961]]"),
    ("## The Stone Circle Near Cerrig Cynant",
     "## Y Cylch Cerrig Ger Cerrig Cynant"),
    ("About two miles east-south-east of the Gelli chamber, and some six miles north-north-east of Llandovery, a ring of small stones lies about 200 metres south-west of Cerrig Cynant. Cadw records it as a stone circle, probably of the Bronze Age, from about 2,300 to 800 BC.[[cite:m09-cadw-cynant]]",
     "Tua dwy filltir i’r dwyrain-de-ddwyrain o siambr y Gelli, a rhyw chwe milltir i’r gogledd-gogledd-ddwyrain o Lanymddyfri, mae cylch o feini bach yn gorwedd tua 200 metr i’r de-orllewin o Gerrig Cynant. Mae Cadw yn ei gofnodi fel cylch cerrig, o Oes yr Efydd yn ôl pob tebyg, o tua 2,300 i 800 CC.[[cite:m09-cadw-cynant]]"),
    ("The circle is about 20 metres across. Eight stones stand in a half circle, and two more stones to the north complete the ring. The northern half is presumably ruined. The stones are only about 20 centimetres high, and some in the northern part may lie buried beneath the turf.[[cite:m09-cadw-cynant]] It is a circle to be found on foot, low in the grass, rather than seen from afar.",
     "Mae’r cylch tua 20 metr ar draws. Mae wyth maen yn sefyll mewn hanner cylch, ac mae dau faen arall i’r gogledd yn cwblhau’r cylch. Mae’n debyg bod yr hanner gogleddol wedi’i ddifetha. Dim ond tua 20 centimetr o uchder yw’r meini, a gallai rhai yn y rhan ogleddol fod wedi’u claddu dan y dywarchen.[[cite:m09-cadw-cynant]] Cylch i’w ganfod ar droed, yn isel yn y glaswellt, yw hwn, nid un i’w weld o bell."),
    ("Low stones of this kind belong to a family of Bronze Age circles in the hills of south Wales. The Cerrig Duon circle in the upper Tawe valley, across the Black Mountain, is roughly 18 metres across with 20 stones, and none of them stands more than 0.6 metres above the ground.[[cite:d10s-cadw-duon,m09-cadw-cynant]] The Cerrig Cynant circle is of the same modest size and build.",
     "Mae meini isel o’r math hwn yn perthyn i deulu o gylchoedd Oes yr Efydd ym mryniau de Cymru. Mae cylch Cerrig Duon yn nyffryn Tawe uchaf, yr ochr draw i’r Mynydd Du, tua 18 metr ar draws ag 20 maen, a does yr un ohonynt yn codi mwy na 0.6 metr uwchben y ddaear.[[cite:d10s-cadw-duon,m09-cadw-cynant]] Mae cylch Cerrig Cynant o’r un maint a gwneuthuriad cymedrol."),
    ("The name Cerrig Cynant is Cymraeg too: cerrig means stones.[[cite:m09-gpc-carreg]] The circle is not in the list of monuments protected by the end of 1960; Cadw now protects it as scheduled monument CM225.[[cite:m09-mow1961,m09-cadw-cynant]]",
     "Mae’r enw Cerrig Cynant yn Gymraeg hefyd: cerrig, lluosog carreg.[[cite:m09-gpc-carreg]] Nid yw’r cylch yn rhestr yr henebion a warchodwyd erbyn diwedd 1960; mae Cadw bellach yn ei warchod fel heneb gofrestredig CM225.[[cite:m09-mow1961,m09-cadw-cynant]]"),
    ("## Waun Pwtlyn, the Long Barrow",
     "## Waun Pwtlyn, yr Hirgrug"),
    ("Down the valley, some six miles south-south-west of Llandovery, Waun Pwtlyn lies on a low rise among rolling ground on the west side of the Afon Sawdde, the river that runs down from the Black Mountain to the Tywi.[[cite:m09-cadw-pwtlyn,m09-lewis-llanddeusant]] It is a mound of earth and stones, about 30 metres long from north-north-east to south-south-west, up to 20 metres wide and about 1.6 metres high.[[cite:m09-cadw-pwtlyn]]",
     "I lawr y dyffryn, rhyw chwe milltir i’r de-de-orllewin o Lanymddyfri, mae Waun Pwtlyn yn gorwedd ar godiad isel ymhlith tir tonnog ar ochr orllewinol afon Sawdde, yr afon sy’n rhedeg i lawr o’r Mynydd Du i Dywi.[[cite:m09-cadw-pwtlyn,m09-lewis-llanddeusant]] Twmpath o bridd a cherrig ydyw, tua 30 metr o hyd o’r gogledd-gogledd-ddwyrain i’r de-de-orllewin, hyd at 20 metr o led a thua 1.6 metr o uchder.[[cite:m09-cadw-pwtlyn]]"),
    ("Cadw describes long barrows as rectangular or trapezoidal mounds of earth, usually with ditches along their sides or all round them, and normally found with human remains. They belong to the Neolithic, the age of the first farmers.[[cite:m09-cadw-pwtlyn]] Waun Pwtlyn is the one long barrow among the five monuments of this page.",
     "Mae Cadw yn disgrifio hirgrugiau fel twmpathau pridd petryal neu drapesoid, fel arfer â ffosydd ar eu hochrau neu o’u hamgylch, ac fel arfer yn gysylltiedig ag olion dynol. Maent yn perthyn i’r cyfnod Neolithig, oes y ffermwyr cyntaf.[[cite:m09-cadw-pwtlyn]] Waun Pwtlyn yw’r unig hirgrug ymhlith pum heneb y dudalen hon."),
    ("Its cousins in the south of Wales are the long cairns of the first farmers. At Tinkinswood in the Vale of Glamorgan, the chambered long cairn is about 40 metres long, with a great stone chamber opening onto a funnel-shaped forecourt, and the bones of at least 50 people were found inside when it was dug in 1914.[[cite:g40-coflein-tinkinswood,g40-cadw-tinkinswood]] Cadw’s record of Waun Pwtlyn gives the mound as it stands today, long and low beside the Sawdde.",
     "Ei berthnasau yn ne Cymru yw carneddau hir y ffermwyr cyntaf. Yn Tinkinswood ym Mro Morgannwg, mae’r garnedd hir siambr tua 40 metr o hyd, â siambr fawr o gerrig yn agor ar flaengwrt siâp twndis, a chafwyd esgyrn o leiaf 50 o bobl y tu mewn pan gloddiwyd hi yn 1914.[[cite:g40-coflein-tinkinswood,g40-cadw-tinkinswood]] Mae cofnod Cadw o Waun Pwtlyn yn rhoi’r twmpath fel y mae heddiw, yn hir ac yn isel wrth ymyl Sawdde."),
    ("The name is Cymraeg: waun is the softened form of gwaun, a moor or meadow.[[cite:m09-gpc-gwaun]] The barrow was in the national list of protected monuments by the end of 1960, as ‘Llangadock, Waun Pwtlyn long barrow’.[[cite:m09-mow1961]]",
     "Mae’r enw’n Gymraeg: waun, ffurf dreigledig gwaun, rhostir neu weirglodd.[[cite:m09-gpc-gwaun]] Roedd yr hirgrug yn rhestr genedlaethol yr henebion gwarchodedig erbyn diwedd 1960, fel ‘Llangadock, Waun Pwtlyn long barrow’.[[cite:m09-mow1961]]"),
    ("### The Castle and the Hillfort Nearby",
     "### Y Castell a’r Fryngaer Gerllaw"),
    ("Under a mile north of the barrow is Castell Meurig, the castle mound of Llangadog. About a mile and a half to the south-west rises Garn Goch. Lewis described it as ‘an ancient British encampment, called Garn goch, enclosing a circular area of considerable extent, defended by a rude rampart of loose stones, in some places ten feet high’.[[cite:m09-lewis-llangadock]] In 1960 the Ministry of Works listed ‘Carn Goch camps’ among the protected camps of the parish.[[cite:m09-mow1961]] So within two miles of Waun Pwtlyn stand a tomb of the first farmers, a hillfort of the Britons and a castle of the princes.",
     "Lai na milltir i’r gogledd o’r hirgrug mae Castell Meurig, mwnt castell Llangadog. Tua milltir a hanner i’r de-orllewin mae Garn Goch yn codi. Disgrifiodd Lewis hi fel ‘an ancient British encampment, called Garn goch, enclosing a circular area of considerable extent, defended by a rude rampart of loose stones, in some places ten feet high’.[[cite:m09-lewis-llangadock]] Yn 1960 rhestrodd y Weinyddiaeth Gwaith ‘Carn Goch camps’ ymhlith gwersylloedd gwarchodedig y plwyf.[[cite:m09-mow1961]] Felly o fewn dwy filltir i Waun Pwtlyn saif bedd y ffermwyr cyntaf, bryngaer y Brythoniaid a chastell y tywysogion."),
    ("## The Tall Stone South of Llwyn Du",
     "## Y Maen Tal i’r De o Lwyn Du"),
    ("About two and a quarter miles west-south-west of Waun Pwtlyn, a single stone stands on a slope above the Tywi valley, south of Llwyn Du farm. It is 3.3 metres high, 0.9 metres wide and 0.5 metres deep, a tall, narrow blade of rock. Cadw dates it probably to the Bronze Age, about 2,300 to 800 BC.[[cite:m09-cadw-llwyndu]] At more than three metres it stands well above head height.",
     "Tua dwy filltir a chwarter i’r gorllewin-de-orllewin o Waun Pwtlyn, mae maen unigol yn sefyll ar lethr uwchben Dyffryn Tywi, i’r de o fferm Llwyn Du. Mae’n 3.3 metr o uchder, 0.9 metr o led a 0.5 metr o ddyfnder, llafn tal, cul o graig. Mae Cadw yn ei ddyddio i Oes yr Efydd yn ôl pob tebyg, tua 2,300 i 800 CC.[[cite:m09-cadw-llwyndu]] Ar fwy na thri metr mae’n codi ymhell uwchben pen dyn."),
    ("Llwyn Du is Cymraeg for the black grove.[[cite:m09-gpc-llwyn,m09-gpc-du]] The name belongs to more than one monument here: the Ministry of Works list of 1960 names both ‘Llangadock, standing stone S. of Llwyn-du farm’ among the stones and ‘Llangadock, Llwyn Du camp’ among the camps.[[cite:m09-mow1961]] The camp and the standing stone are two separate monuments that share the farm’s name.",
     "Ystyr Llwyn Du yw’r llwyn du.[[cite:m09-gpc-llwyn,m09-gpc-du]] Mae’r enw’n perthyn i fwy nag un heneb yma: mae rhestr y Weinyddiaeth Gwaith yn 1960 yn enwi ‘Llangadock, standing stone S. of Llwyn-du farm’ ymhlith y meini a ‘Llangadock, Llwyn Du camp’ ymhlith y gwersylloedd.[[cite:m09-mow1961]] Dwy heneb ar wahân yw’r gwersyll a’r maen hir, sy’n rhannu enw’r fferm."),
    ("The stone stands about a mile west of Garn Goch, on the same side of the valley.[[cite:m09-cadw-llwyndu,m09-lewis-llangadock]] Lewis also noticed, south-east of Llangadog, a hill ‘called Tri Chrûg, or the “Three Hillocks,” from three large carneddau, or heaps of stones, on its summit, which form conspicuous objects in the distant view of this place’.[[cite:m09-lewis-llangadock]] Cairns, camps and standing stones fill the hills on this side of the Tywi.",
     "Saif y maen tua milltir i’r gorllewin o Garn Goch, ar yr un ochr i’r dyffryn.[[cite:m09-cadw-llwyndu,m09-lewis-llangadock]] Sylwodd Lewis hefyd, i’r de-ddwyrain o Langadog, ar fryn ‘called Tri Chrûg, or the “Three Hillocks,” from three large carneddau, or heaps of stones, on its summit, which form conspicuous objects in the distant view of this place’.[[cite:m09-lewis-llangadock]] Mae carneddau, gwersylloedd a meini hirion yn llenwi’r bryniau ar yr ochr hon i Dywi."),
    ("## Tyle-Pengam: a Stone and Five Cairns",
     "## Tyle Pen-gam: Maen a Phum Carnedd"),
    ("About four miles east-south-east of Waun Pwtlyn, in the parish of Llanddeusant, a low ridge ends at the foot of Tyle Ddu. Here Cadw records a whole group of Bronze Age monuments: a standing stone and five round cairns, probably from about 2,300 to 800 BC.[[cite:m09-cadw-tyle]] Tyle is the Cymraeg word for a hill or slope, and Tyle Ddu is the black hill.[[cite:m09-gpc-tyle,m09-gpc-du]]",
     "Tua phedair milltir i’r dwyrain-de-ddwyrain o Waun Pwtlyn, ym mhlwyf Llanddeusant, mae cefnen isel yn dod i ben wrth droed Tyle Ddu. Yma mae Cadw yn cofnodi grŵp cyfan o henebion Oes yr Efydd: maen hir a phum carnedd gron, o tua 2,300 i 800 CC yn ôl pob tebyg.[[cite:m09-cadw-tyle]] Gair Cymraeg am fryn neu lethr yw tyle, a Thyle Ddu yw’r bryn du.[[cite:m09-gpc-tyle,m09-gpc-du]]"),
    ("The standing stone marks the eastern edge of the group. It is 2 metres high, 1.3 metres wide and only 0.4 metres deep, a broad, thin slab.[[cite:m09-cadw-tyle]]",
     "Mae’r maen hir yn nodi ymyl ddwyreiniol y grŵp. Mae’n 2 fetr o uchder, 1.3 metr o led a dim ond 0.4 metr o ddyfnder, slab llydan, tenau.[[cite:m09-cadw-tyle]]"),
    ("Fifteen metres west-north-west of the stone lies the largest cairn, 15 metres across and 1.5 metres high. In its centre is an exposed cist, a box of stone slabs made for a burial, and on the south-west side are traces of a kerb, the ring of stones that edged the cairn. Sixty metres further along the same line is a second cairn, 8 metres across and 0.4 metres high, with traces of its kerb on the east.[[cite:m09-cadw-tyle]]",
     "Pymtheg metr i’r gorllewin-gogledd-orllewin o’r maen mae’r garnedd fwyaf, 15 metr ar draws ac 1.5 metr o uchder. Yn ei chanol mae cist agored, blwch o slabiau carreg a wnaed ar gyfer claddedigaeth, ac ar yr ochr dde-orllewinol mae olion cylchfur, y cylch o gerrig a oedd yn ymylu’r garnedd. Trigain metr ymhellach ar hyd yr un llinell mae ail garnedd, 8 metr ar draws a 0.4 metr o uchder, ag olion ei chylchfur ar y dwyrain.[[cite:m09-cadw-tyle]]"),
    ("So the stone and the first two cairns stand in a line. Three more cairns lie around them. About 100 metres south-west of the group are two cairns, each 11 metres across and 0.4 metres high, the southern one 30 metres south-west of the northern. About 270 metres north-west is the last, an outlier 6 metres across and a metre high.[[cite:m09-cadw-tyle]] Count them together and there are five cairns and one stone, a small cemetery of the Bronze Age at the foot of the mountain.",
     "Felly mae’r maen a’r ddwy garnedd gyntaf yn sefyll mewn llinell. Mae tair carnedd arall o’u cwmpas. Tua 100 metr i’r de-orllewin o’r grŵp mae dwy garnedd, pob un yn 11 metr ar draws a 0.4 metr o uchder, a’r ddeheuol 30 metr i’r de-orllewin o’r ogleddol. Tua 270 metr i’r gogledd-orllewin mae’r olaf, carnedd unig 6 metr ar draws a metr o uchder.[[cite:m09-cadw-tyle]] O’u cyfrif gyda’i gilydd mae pum carnedd ac un maen, mynwent fach o Oes yr Efydd wrth droed y mynydd."),
    ("The group was already protected by the end of 1960, when the Ministry of Works entered it as ‘Llanddeusant, standing stone and round cairns S. of Tyle-pengam’.[[cite:m09-mow1961]]",
     "Roedd y grŵp eisoes dan warchodaeth erbyn diwedd 1960, pan gofnododd y Weinyddiaeth Gwaith ef fel ‘Llanddeusant, standing stone and round cairns S. of Tyle-pengam’.[[cite:m09-mow1961]]"),
    ("### The Lake Under the Van",
     "### Y Llyn Dan y Fan"),
    ("About two and a quarter miles east of Tyle-Pengam lies Llyn y Fan Fach. Lewis wrote that near the foot of the highest summit of the Black Mountain, ‘called the Van, or “Beacon,” is a fine lake of beautifully clear and transparent water’, nearly a mile long, and that ‘The river Sawdde has its source in this lake, and, after traversing the parish, falls into the river Towy, near Llangadock.’[[cite:m09-lewis-llanddeusant]] So the Sawdde joins the monuments together: it rises under the Van, runs through Llanddeusant, passes Waun Pwtlyn and meets the Tywi near Llangadog.[[cite:m09-lewis-llanddeusant,m09-cadw-pwtlyn]]",
     "Tua dwy filltir a chwarter i’r dwyrain o Dyle Pen-gam mae Llyn y Fan Fach. Ysgrifennodd Lewis fod ger troed copa uchaf y Mynydd Du, ‘called the Van, or “Beacon,” … a fine lake of beautifully clear and transparent water’, bron filltir o hyd, a bod ‘The river Sawdde has its source in this lake, and, after traversing the parish, falls into the river Towy, near Llangadock.’[[cite:m09-lewis-llanddeusant]] Felly mae Sawdde yn clymu’r henebion ynghyd: mae’n codi dan y Fan, yn rhedeg trwy Landdeusant, yn mynd heibio i Waun Pwtlyn ac yn cwrdd â Thywi ger Llangadog.[[cite:m09-lewis-llanddeusant,m09-cadw-pwtlyn]]"),
    ("The lake has its own story. The lady of Llyn y Fan Fach married a young man of Blaensawdde near Llanddeusant, and after the third causeless blow she went back into the lake. She met her eldest son, Rhiwallon, at Llidiad y Meddygon and gave him a bag of medical prescriptions, saying that he and his family would be the most skilful physicians in the country for many generations.[[cite:g44-mj-myddfai]] Blaensawdde was a hamlet of Llanddeusant in Lewis’s day.[[cite:m09-lewis-llanddeusant]]",
     "Mae gan y llyn ei stori ei hun. Priododd arglwyddes Llyn y Fan Fach ŵr ifanc o Flaensawdde ger Llanddeusant, ac wedi’r drydedd ergyd ddiachos aeth yn ôl i’r llyn. Cyfarfu â’i mab hynaf, Rhiwallon, yn Llidiad y Meddygon a rhoi iddo gwdyn o gyfarwyddiadau meddygol, gan ddweud mai ef a’i deulu fyddai meddygon medrusaf y wlad am genedlaethau lawer.[[cite:g44-mj-myddfai]] Roedd Blaensawdde yn drefgordd yn Llanddeusant yn nyddiau Lewis.[[cite:m09-lewis-llanddeusant]]"),
    ("Richard Fenton noted the story in his diary when he visited Myddfai in 1809, and its fullest version was taken down in 1841 by William Rees of Tonn, Llandovery, from three elderly people of the parish, and printed in Meddygon Myddvai at Llandovery in 1861.[[cite:g30-james-myddfai]] Cairns stand on the hills of Myddfai too: of the nine or ten cairns on Mynydd Bach, the two largest are called Tomen y Rhos and Carn Pant Meddygon.[[cite:lg3-genuki-myddfai]] The old stones and the old stories of this valley share the same hills.",
     "Nododd Richard Fenton y stori yn ei ddyddiadur pan ymwelodd â Myddfai yn 1809, a chodwyd y fersiwn lawnaf yn 1841 gan William Rees o’r Tonn, Llanymddyfri, gan dri hen berson o’r plwyf, a’i hargraffu yn Meddygon Myddvai yn Llanymddyfri yn 1861.[[cite:g30-james-myddfai]] Mae carneddau ar fryniau Myddfai hefyd: o’r naw neu ddeg carnedd ar Fynydd Bach, gelwir y ddwy fwyaf yn Domen y Rhos a Charn Pant Meddygon.[[cite:lg3-genuki-myddfai]] Mae hen feini a hen storïau’r dyffryn hwn yn rhannu’r un bryniau."),
    ("## The Builders of the Upper Tywi",
     "## Adeiladwyr Tywi Uchaf"),
    ("Taken together, the five monuments cover thousands of years. Waun Pwtlyn belongs to the Neolithic, when the first farmers raised long mounds for their dead.[[cite:m09-cadw-pwtlyn]] The Gelli chamber may be of that age or later, for Cadw places it anywhere from about 4,200 to 800 BC.[[cite:m09-cadw-gelli]] The circle near Cerrig Cynant, the tall stone at Llwyn Du and the stone and cairns of Tyle-Pengam are probably of the Bronze Age, from about 2,300 to 800 BC.[[cite:m09-cadw-cynant,m09-cadw-llwyndu,m09-cadw-tyle]]",
     "O’u cymryd gyda’i gilydd, mae’r pum heneb yn rhychwantu miloedd o flynyddoedd. Mae Waun Pwtlyn yn perthyn i’r cyfnod Neolithig, pan gododd y ffermwyr cyntaf dwmpathau hir i’w meirw.[[cite:m09-cadw-pwtlyn]] Gallai siambr y Gelli fod o’r oes honno neu’n ddiweddarach, oherwydd mae Cadw yn ei gosod unrhyw bryd o tua 4,200 i 800 CC.[[cite:m09-cadw-gelli]] Mae’r cylch ger Cerrig Cynant, y maen tal yn Llwyn Du a maen a charneddau Tyle Pen-gam o Oes yr Efydd yn ôl pob tebyg, o tua 2,300 i 800 CC.[[cite:m09-cadw-cynant,m09-cadw-llwyndu,m09-cadw-tyle]]"),
    ("Each is built in its own way. The long barrow at Waun Pwtlyn is a long mound of earth and stones, of a kind normally found with human remains. The chambered cairn at Gelli is a round mound of stones with a chamber of upright slabs inside it. At Tyle-Pengam the cairns are round heaps with kerbs and a stone cist, beside a standing stone. Near Cerrig Cynant the stones are set in a ring about 20 metres across.[[cite:" + _ALL5 + "]]",
     "Mae pob un wedi’i adeiladu yn ei ffordd ei hun. Twmpath hir o bridd a cherrig yw’r hirgrug yn Waun Pwtlyn, o fath a geir fel arfer gydag olion dynol. Twmpath crwn o gerrig yw’r garnedd siambr yn y Gelli, â siambr o slabiau unionsyth y tu mewn iddo. Yn Nhyle Pen-gam mae’r carneddau’n bentyrrau crwn â chylchfuriau a chist garreg, wrth ymyl maen hir. Ger Cerrig Cynant mae’r meini wedi’u gosod mewn cylch tua 20 metr ar draws.[[cite:" + _ALL5 + "]]"),
    ("Four of the five were in the national list of protected monuments by the end of 1960: the Gelli chamber, Waun Pwtlyn, the Llwyn Du stone and the Tyle-Pengam group.[[cite:m09-mow1961]] The circle near Cerrig Cynant has since joined them, and Cadw now protects all five as scheduled monuments.[[cite:m09-cadw-cynant]]",
     "Roedd pedair o’r pump yn rhestr genedlaethol yr henebion gwarchodedig erbyn diwedd 1960: siambr y Gelli, Waun Pwtlyn, maen Llwyn Du a grŵp Tyle Pen-gam.[[cite:m09-mow1961]] Mae’r cylch ger Cerrig Cynant wedi ymuno â nhw ers hynny, ac mae Cadw bellach yn gwarchod y pump fel henebion cofrestredig.[[cite:m09-cadw-cynant]]"),
    ("## A Valley of Stones and Saints",
     "## Dyffryn y Meini a’r Saint"),
    ("The upper Tywi is the land of Llandovery, the church among the waters, of Llanfair on its hill, of Cadog’s town and of the church of the two saints under the Black Mountain.[[cite:m09-lewis-llandovery,m09-lewis-llanfair,m09-lewis-llangadock,m09-lewis-llanddeusant]] Long before any of those churches, the first farmers raised the long mound of Waun Pwtlyn beside the Sawdde, and the builders of the Gelli chamber set it on the edge of the flood plain. In the Bronze Age they set a ring of low stones near Cerrig Cynant, raised a tall stone above the valley at Llwyn Du, and laid their dead under cairns at the foot of Tyle Ddu.[[cite:" + _ALL5 + "]] The five monuments of this page still stand along the river, from the hills north of Llandovery to the slopes under the Van, and they carry the story of the valley back thousands of years before the saints and princes who gave its towns their names.",
     "Tywi uchaf yw gwlad Llanymddyfri, yr eglwys ymhlith y dyfroedd, gwlad Llanfair ar ei bryn, tref Cadog ac eglwys y ddau sant dan y Mynydd Du.[[cite:m09-lewis-llandovery,m09-lewis-llanfair,m09-lewis-llangadock,m09-lewis-llanddeusant]] Ymhell cyn yr un o’r eglwysi hynny, cododd y ffermwyr cyntaf dwmpath hir Waun Pwtlyn wrth ymyl Sawdde, a gosododd adeiladwyr siambr y Gelli hi ar ymyl y gorlifdir. Yn Oes yr Efydd gosodasant gylch o feini isel ger Cerrig Cynant, codi maen tal uwchben y dyffryn yn Llwyn Du, a rhoi eu meirw i orwedd dan garneddau wrth droed Tyle Ddu.[[cite:" + _ALL5 + "]] Mae pum heneb y dudalen hon yn dal i sefyll ar hyd yr afon, o’r bryniau i’r gogledd o Lanymddyfri hyd at y llethrau dan y Fan, ac maent yn cario stori’r dyffryn yn ôl filoedd o flynyddoedd cyn y saint a’r tywysogion a roddodd eu henwau i’w threfi."),
    ("-> town-llandovery.html | Llandovery",
     "-> town-llandovery.html | Llanymddyfri"),
    ("-> place-standing-stones-of-cilycwm-and-mynydd-mallaen.html | The Standing Stones of Cilycwm and Mynydd Mallaen",
     "-> place-standing-stones-of-cilycwm-and-mynydd-mallaen.html | Meini Hirion Cil-y-cwm a Mynydd Mallaen"),
    ("-> place-standing-stones-of-myddfai-dyffryn-cennen-and-caeo.html | The Standing Stones of Myddfai, Dyffryn Cennen and Caeo",
     "-> place-standing-stones-of-myddfai-dyffryn-cennen-and-caeo.html | Meini Hirion Myddfai, Dyffryn Cennen a Chaeo"),
    ("-> place-llanymddyfri.html | Llandovery Castle",
     "-> place-llanymddyfri.html | Castell Llanymddyfri"),
    ("-> place-castell-meurig.html | Castell Meurig, Llangadog",
     "-> place-castell-meurig.html | Castell Meurig, Llangadog"),
    ("-> place-garn-goch.html | Garn Goch Hillforts",
     "-> place-garn-goch.html | Bryngaerau Garn Goch"),
    ("-> place-dinefwr.html | Dinefwr",
     "-> place-dinefwr.html | Dinefwr"),
    ("-> person-cadog.html | Saint Cadog",
     "-> person-cadog.html | Sant Cadog"),
    ("-> legend-llynyfan.html | The Lady of Llyn y Fan Fach",
     "-> legend-llynyfan.html | Arglwyddes Llyn y Fan Fach"),
    ("-> person-meddygon-myddfai.html | The Physicians of Myddfai",
     "-> person-meddygon-myddfai.html | Meddygon Myddfai"),
    ("-> place-cerrig-duon-stone-circle.html | Cerrig Duon Stone Circle",
     "-> place-cerrig-duon-stone-circle.html | Cylch Cerrig Duon"),
    ("-> place-maen-llia-standing-stone.html | Maen Llia Standing Stone",
     "-> place-maen-llia-standing-stone.html | Maen Hir Maen Llia"),
    ("-> place-tinkinswood.html | Tinkinswood",
     "-> place-tinkinswood.html | Tinkinswood"),
    ("-> place-stones-of-llansteffan-and-llangain.html | The Cromlechs and Standing Stones of Llansteffan and Llangain",
     "-> place-stones-of-llansteffan-and-llangain.html | Cromlechi a Meini Hirion Llansteffan a Llan-gain"),
    ("-> place-stones-of-efailwen-and-the-taf.html | The Cromlechs and Standing Stones of Efailwen and the Taf",
     "-> place-stones-of-efailwen-and-the-taf.html | Cromlechi a Meini Hirion Efail-wen a’r Taf"),
    ("-> place-twlc-y-filiast-llangynog.html | Twlc y Filiast",
     "-> place-twlc-y-filiast-llangynog.html | Twlc y Filiast"),
    ("-> place-pentreifan.html | Pentre Ifan",
     "-> place-pentreifan.html | Pentre Ifan"),
    ("-> story-great-stone-tombs-of-wales.html | The Great Stone Tombs of Wales",
     "-> story-great-stone-tombs-of-wales.html | Beddau Mawr Carreg Cymru"),
    ("-> place-stones-of-abermarlais-cilgwyn-and-garn-fawr.html | Standing Stones of Abermarlais, Cilgwyn and Garn Fawr",
     "-> place-stones-of-abermarlais-cilgwyn-and-garn-fawr.html | Meini Hirion Abermarlais, Cilgwyn a Garn Fawr"),
])


PLACES = [
    ("monuments-of-llandovery-and-llangadog", "The Ancient Monuments of Llandovery and Llangadog",
     "Henebion Hynafol Llanymddyfri a Llangadog", "ancient", 51.91763, -3.87876, "Neolithic", "dolmen", "",
     "Five protected monuments of the upper Tywi: the Gelli Burial Chamber, the stone circle near Cerrig Cynant, Waun Pwtlyn Long Barrow, the tall stone south of Llwyn Du and the stone and five cairns of Tyle-Pengam.",
     "Pum heneb warchodedig ar Dywi uchaf: Siambr Gladdu’r Gelli, y cylch cerrig ger Cerrig Cynant, Hirgrug Waun Pwtlyn, y maen tal i’r de o Lwyn Du a maen a phum carnedd Tyle Pen-gam."),
]

PHOTOS = {
 "monuments-of-llandovery-and-llangadog": ("Maenhir ger Tyle-pengam - Standing stone near Tyle-pengam - geograph.org.uk - 7467607.jpg", "The standing stone near Tyle-pengam in Llanddeusant, at the eastern edge of a group of Bronze Age cairns", "Y maen hir ger Tyle-pengam yn Llanddeusant, ar ymyl ddwyreiniol grŵp o garneddau o’r Oes Efydd", "Alan Richards, CC BY-SA 2.0"),
}
