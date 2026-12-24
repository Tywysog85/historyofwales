"""The fuller place pages, monuments of Wales, batch 34, part 74 (src/place_long.py explains the format; it takes every
file's LONG, whatever its era): ONE shared page for four scheduled standing-stone monuments of the uplands of
Ceredigion round Tregaron, Strata Florida, Ysbyty Ystwyth and Llanddewi Brefi: Nantymaen Standing Stone, Tregaron
(CD243), Bryn Eithinog Standing Stone, Ystrad Fflur (CD190), Cefn Cnwcheithinog Standing Stone (CD241), and the
Standing Stone c. 250 m NNE of Llethr, also known as Carreg Samson, Ysbyty Ystwyth (CD235). Page id
"standing-stones-of-tregaron-and-the-ceredigion-uplands", pinned at Nantymaen.
Written from Cadw's scheduled-monument records (Cadw's text as reproduced by AncientMonuments.uk under the Open
Government Licence; taken from /tmp/mon/research/night34.md because Cadw, Coflein and AncientMonuments.uk are blocked
from the cloud; no Coflein record numbers were gathered, so no Coflein cite is given) and printed accounts read on the
Internet Archive: Samuel Lewis, A Topographical Dictionary of Wales (London, 1834), vol. 1, 'Caron-uwch-Clawdd, or
Strata-Florida' and 'Kilycwm', and vol. 2, 'Tregaron' and 'Yspytty-Ystwith'; Samuel Rush Meyrick, The History and
Antiquities of the County of Cardigan (London, 1808), pp. 6-7 (the Teifi, the Marchnant, the Camddwr), pp. 26-27
(Leland's ride over the Marchnant), pp. 41-42 (the Camddwr of the Tywi), pp. 247-253 (Tregaron) and pp. 316-317
(Ysbyty Ystwyth); Geiriadur Prifysgol Cymru for the names.
Reused keys: m54-lewis-brefi, m54-meyrick-brefi, m54-cadw-gorlan (file 54, the stone circles of the Ceredigion hills);
m16-gpc-maen, m16-gpc-nant, m18-gpc-bryn, m09-gpc-carreg (Geiriadur Prifysgol Cymru); and the Geograph record of
Soar-y-Mynydd used by src/lr_soar_y_mynydd.py, given here under its own key m74-geo-soar.
Care taken: Cadw's "probably" stays for every date; packing stones only for Cefn Cnwcheithinog, whose record has them;
the stones at the foot of Nantymaen are "probably the result of later field clearance", as Cadw says; Nantymaen is
told as leaning when scheduled, with its upper part cracked off about 2014, never as "fallen"; no stone is said to be
aligned on anything, and Cadw's north-east to south-west setting is given only for the three records that have it.
Cadw's record names Cefn Cnwcheithinog under Cilycwm and the list under Llanddewi Brefi: both are given as they stand.
Lewis's date for the founding of Strata Florida is kept to him; Lewis's burial of the Lord Rhys at Strata Florida and
his battle of 1042 are left out (they clash with the site's own story). The Bannog oxen and the furrow are told in
Lewis's and Meyrick's words; Meyrick's road is his own reading. Twm Sion Cati is told as antiquary and poet. No river
is said to run past a stone beyond what Cadw says; Meyrick's several rivers called Camddwr are told as his.
Distances from lat/lon (Cadw: Nantymaen 52.20897,-3.81364; Bryn Eithinog 52.25553,-3.84384; Cefn Cnwcheithinog
52.13129,-3.81737; Carreg Samson 52.31710,-3.84772; site places: Tregaron 52.2195,-3.9329; Llanddewi Brefi 52.180,
-3.957; Pontrhydfendigaid 52.2826,-3.8630; Strata Florida 52.2750,-3.8390; Bryn y Gorlan 52.17636,-3.83044;
Cwmystwyth 52.357,-3.768; Aberystwyth Castle 52.4133,-4.0895): Carreg Samson to Bryn Eithinog 4.3 miles S; Bryn
Eithinog to Nantymaen 3.5 SSE; Nantymaen to Cefn Cnwcheithinog 5.4 S; Carreg Samson to Cefn Cnwcheithinog 12.9 S;
Nantymaen 5.1 E of Tregaron, 2.4 NNE of Bryn y Gorlan; Bryn Eithinog 1.4 S of Strata Florida, 2.0 SSE of
Pontrhydfendigaid, 4.5 ENE of Tregaron; Carreg Samson 2.9 N of Strata Florida, 2.5 NNE of Pontrhydfendigaid, 4.4 SW of
Cwmystwyth, 12.2 ESE of Aberystwyth Castle; Cefn Cnwcheithinog 6.8 ESE of Llanddewi Brefi, 7.8 SE of Tregaron, 3.2 S
of Bryn y Gorlan.
House rules (EDITORIAL.md): Britons and Cymry; Cymraeg and the Cymry on English pages; miles, metres only for sizes
and heights; the site speaks as "I" and never says how "I" feels; no opening times or prices. New sources have the
prefix m74-. No Wikipedia.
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
_LU1 = _IA + "topographicaldic11lewi"
_LU2 = _IA + "topographicaldic12lewi"
_MEY = ("Samuel Rush Meyrick (scan on the Internet Archive)", "Samuel Rush Meyrick (sgan ar yr Internet Archive)")
_MEYT = "Samuel Rush Meyrick, The History and Antiquities of the County of Cardigan (London, 1808)"
_MEYU = _IA + "b22008913"
_GPC = ("Geiriadur Prifysgol Cymru, the University of Wales Dictionary of the Welsh Language", "Geiriadur Prifysgol Cymru")
_GPCU = "https://geiriadur.ac.uk/gpc/servlet?func=entry&id="

_NM = "m74-cadw-nantymaen"
_BE = "m74-cadw-bryneithinog"
_CC = "m74-cadw-cefncnwc"
_CS = "m74-cadw-carregsamson"
_LTR = "m74-lewis-tregaron"
_LSF = "m74-lewis-strataflorida"
_LYY = "m74-lewis-ysbyty"
_LKC = "m74-lewis-kilycwm"
_MTR = "m74-meyrick-tregaron"
_MTE = "m74-meyrick-teifi"
_MLE = "m74-meyrick-leland"
_MTY = "m74-meyrick-tywi"
_MYY = "m74-meyrick-ysbyty"
_GCAM = "m74-gpc-cam"
_GDWR = "m74-gpc-dwr"
_GEI = "m74-gpc-eithinog"
_GCEF = "m74-gpc-cefn"
_GCNW = "m74-gpc-cnwc"
_GLL = "m74-gpc-llethr"
_LB = "m54-lewis-brefi"
_MB = "m54-meyrick-brefi"
_BG = "m54-cadw-gorlan"
_MAEN = "m16-gpc-maen"
_NANT = "m16-gpc-nant"
_BRYN = "m18-gpc-bryn"
_CARR = "m09-gpc-carreg"
_SOAR = "m74-geo-soar"
_ALL = _NM + "," + _BE + "," + _CC + "," + _CS


def _page(pairs):
    return dict(en=[a for a, b in pairs], cy=[b for a, b in pairs])


# ---------- the sources ----------
CITES[_NM] = src(
    "Cadw: CD243", "Cadw: CD243", "Nantymaen Standing Stone, Tregaron, scheduled monument CD243", *_CADW,
    "Cadw’s description: the remains of a large prehistoric standing stone, probably dating to the Bronze Age (c. 2300–800 BC), in the flat valley bottom of the Camddwr, just to the north of its confluence with the Nant y Maen. It lies earthfast in the middle of an enclosed field of improved pasture, roughly rectangular in cross-section and aligned north-east to south-west. At the time of scheduling it leant at about 45 degrees to the north-west, but the upper 1.5 m has since (c. 2014) cracked off along a line of geological weakness and now lies horizontally on the ground below. At scheduling the monolith measured 3 m in recumbent length and 1.26 m in actual height; the base measures c. 1.2 m wide and 1 m deep. The stones visible at the base are probably the result of later field clearance.",
    "Disgrifiad Cadw: gweddillion maen hir cynhanesyddol mawr, o’r Oes Efydd yn ôl pob tebyg (tua 2300–800 CC), ar waelod gwastad dyffryn y Camddwr, ychydig i’r gogledd o’r fan lle mae’n cwrdd â Nant y Maen. Mae’n gorwedd yn sownd yn y ddaear yng nghanol cae caeedig o borfa wedi’i gwella, yn fras yn betryal ei drawstoriad ac yn gorwedd o’r gogledd-ddwyrain i’r de-orllewin. Pan gafodd ei gofrestru roedd yn gwyro tua 45 gradd tua’r gogledd-orllewin, ond ers hynny (tua 2014) mae’r 1.5 m uchaf wedi cracio i ffwrdd ar hyd llinell o wendid daearegol ac mae bellach yn gorwedd yn wastad ar y ddaear islaw. Pan gofrestrwyd ef roedd y monolith yn 3 m o hyd ar ei orwedd ac 1.26 m o uchder go iawn; mae’r bôn tua 1.2 m o led ac 1 m o ddyfnder. Mae’r cerrig a welir wrth y bôn yn ganlyniad clirio caeau diweddarach yn ôl pob tebyg.",
    url=_AM + "130706-nantymaen-standing-stone-tregaron")
CITES[_BE] = src(
    "Cadw: CD190", "Cadw: CD190", "Bryn Eithinog Standing Stone, Ystrad Fflur, scheduled monument CD190", *_CADW,
    "Cadw’s description: the remains of a standing stone, which probably dates to the Bronze Age (c. 2300–800 BC). It is a large piece of white quartz which protrudes 0.6 m above the present ground surface, and it stands immediately north of a Bronze Age ring cairn with which it was probably contemporary.",
    "Disgrifiad Cadw: gweddillion maen hir, o’r Oes Efydd yn ôl pob tebyg (tua 2300–800 CC). Darn mawr o gwarts gwyn yw, yn codi 0.6 m uwchben wyneb presennol y tir, ac mae’n sefyll yn union i’r gogledd o garnedd gylch o’r Oes Efydd a oedd, yn ôl pob tebyg, o’r un cyfnod ag ef.",
    url=_AM + "128264-bryn-eithinog-standing-stone-ystrad-fflur")
CITES[_CC] = src(
    "Cadw: CD241", "Cadw: CD241", "Cefn Cnwcheithinog Standing Stone, scheduled monument CD241 (Cadw’s record names it under Cilycwm; the list under Llanddewi Brefi)", *_CADW,
    "Cadw’s description: the remains of an earthfast prehistoric standing stone, probably dating to the Bronze Age (c. 2300–800 BC), on the top of an undulating ridge in an area of upland rough pasture. It is roughly square in cross-section and its sides taper to a blunt point. It is aligned north-east to south-west and measures 1.6 m in height; the base measures c. 0.5 m wide and 0.47 m deep. Packing stones are visible at the base of the stone.",
    "Disgrifiad Cadw: gweddillion maen hir cynhanesyddol sy’n sownd yn y ddaear, o’r Oes Efydd yn ôl pob tebyg (tua 2300–800 CC), ar ben crib donnog mewn ardal o borfa arw ar yr ucheldir. Mae’n fras yn sgwâr ei drawstoriad ac mae ei ochrau’n meinhau i flaen pŵl. Mae’n gorwedd o’r gogledd-ddwyrain i’r de-orllewin ac yn 1.6 m o uchder; mae’r bôn tua 0.5 m o led a 0.47 m o ddyfnder. Mae cerrig cynnal i’w gweld wrth fôn y maen.",
    url=_AM + "128857-cefn-cnwcheithinog-standing-stone-cilycwm")
CITES[_CS] = src(
    "Cadw: CD235", "Cadw: CD235", "Standing Stone c. 250 m NNE of Llethr (Carreg Samson), Ysbyty Ystwyth, scheduled monument CD235", *_CADW,
    "Cadw’s description: the monument, also known as Carreg Samson, comprises a standing stone, probably dating to the Bronze Age (c. 2300–800 BC), on a ridge crest overlooking the Marchnant valley to the south-east. It measures 1.1 m in height, 1.2 m in length and 0.34 m in width, and is oriented north-east to south-west. The stone is slab-like in shape and rectangular in cross-section.",
    "Disgrifiad Cadw: mae’r heneb, a elwir hefyd yn Garreg Samson, yn faen hir, o’r Oes Efydd yn ôl pob tebyg (tua 2300–800 CC), ar frig crib sy’n edrych dros ddyffryn y Marchnant i’r de-ddwyrain. Mae’n 1.1 m o uchder, 1.2 m o hyd a 0.34 m o led, ac yn gorwedd o’r gogledd-ddwyrain i’r de-orllewin. Mae’r maen ar ffurf llech ac yn betryal ei drawstoriad.",
    url=_AM + "131627-standing-stone-c250m-nne-of-llethr-ysbyty-ystwyth")
CITES[_LTR] = src(
    "Lewis, 1834, ‘Tregaron’", "Lewis, 1834, ‘Tregaron’", _LEWIS2 + ", ‘Tregaron (Caron, or Trev-Garon)’", *_LEWIS,
    "‘This place is said to derive its name from being the burial-place of Caron, a Welsh king, who, from a low situation in life, raised himself, by his bravery and generous deportment, to the sovereignty, which he held for seven years: after his death, in the year 219, he was canonized, and became the tutelar saint of the church.’ The town is ‘on the small river Berwyn, within a short distance of its conflux with the Teivy’; two lakes nearby, Berwyn, and ‘Maes Llyn, “the Lake of the Field,” where tradition reports the town to have once stood’; the church of St Caron ‘agreeably situated on a rocky elevation in the middle of the town’; ‘the churchyard contains four ancient monumental stones, supposed to have been set up in the sixth century, two of which have inscriptions’; ‘In this parish also are several sepulchral heaps of stones, denominated carneddau; a curious bank of earth, extending several miles in length, called Cwys Ychain Banawg, or “the furrow of the Bannog oxen,” supposed by Dr. Meyrick to be the remains of an ancient British road’; Thomas Jones, ‘a Welsh antiquary and poet, who flourished about the commencement of the seventeenth century, was born at a house called Porth Fynnon, a little to the east of Tregaron’, and was later appointed sheriff of the county.",
    "‘Dywedir bod y lle hwn yn cael ei enw am mai yma y claddwyd Caron, brenin Cymreig a gododd o sefyllfa isel mewn bywyd, drwy ei wroldeb a’i ymarweddiad hael, i’r frenhiniaeth, a ddaliodd am saith mlynedd: wedi ei farw, yn y flwyddyn 219, fe’i canoneiddiwyd, a daeth yn nawddsant yr eglwys.’ Saif y dref ar afon fach Berwyn, heb fod ymhell o’r fan lle mae’n cwrdd â Theifi; dau lyn gerllaw, Berwyn, a ‘Maes Llyn, Llyn y Maes, lle dywed traddodiad y safai’r dref unwaith’; eglwys Sant Caron mewn safle dymunol ar godiad creigiog yng nghanol y dref; ‘mae yn y fynwent bedwar hen faen coffa, y tybir iddynt gael eu gosod yn y chweched ganrif, a dau ohonynt ag arysgrifau’; ‘Yn y plwyf hwn hefyd mae sawl twmpath claddu o gerrig, a elwir carneddau; clawdd hynod o bridd, sy’n ymestyn sawl milltir, a elwir Cwys Ychain Banawg, neu “gŵys yr ychen bannog”, y tybiai Dr Meyrick ei fod yn weddillion hen ffordd Frythonig’; ganed Thomas Jones, hynafiaethydd a bardd Cymreig a flodeuai tua dechrau’r ail ganrif ar bymtheg, mewn tŷ o’r enw Porth Ffynnon, ychydig i’r dwyrain o Dregaron, a phenodwyd ef wedyn yn siryf y sir.",
    url=_LU2)
CITES[_LSF] = src(
    "Lewis, 1834, ‘Caron-uwch-Clawdd’", "Lewis, 1834, ‘Caron-uwch-Clawdd’", _LEWIS1 + ", ‘Caron-uwch-Clawdd, or Strata-Florida’", *_LEWIS,
    "A chapelry of Tregaron, 6 miles north-east of Tregaron, 732 inhabitants; the site of ‘a celebrated abbey for Cistercian monks, founded here in 1164, by Rhys, son of Grufydd, the reigning prince of South Wales, under the name of Strata Florida, or, as it is called by the Welsh, Ystrad Flur’; Llywelyn ab Iorwerth called a gathering of the Welsh lords there, where they renewed their oaths and did homage to his son Dafydd; the abbey ‘was the place of interment of many of the Welsh sovereigns and nobility’ and ‘afforded an asylum for learned men during various succeeding ages’, among them Gutyn Owain; the Chronicle of Caradoc of Llancarfan was kept and continued there ‘until the year 1270’; near the summit of the hills between Cardigan and Brecknock ‘there is a cluster of lakes, six in number, the principal of which is Llyn Teivy, where the river Teivy has its source’; the buildings were ‘environed on three sides by a lofty chain of barren hills, and overlooking the vale of the Teivy’.",
    "Capeliaeth yn Nhregaron, 6 milltir i’r gogledd-ddwyrain o Dregaron, â 732 o drigolion; safle abaty enwog i fynaich Sistersaidd, a sefydlwyd yma yn 1164 gan Rys fab Gruffudd, tywysog teyrnasol y De, dan yr enw Strata Florida, neu, fel y’i gelwir gan y Cymry, Ystrad Fflur; galwodd Llywelyn ab Iorwerth arglwyddi Cymru ynghyd yno, lle adnewyddasant eu llwon a gwneud gwrogaeth i’w fab Dafydd; yr abaty oedd man claddu llawer o frenhinoedd a phendefigion Cymru, a bu’n noddfa i wŷr dysgedig am oesoedd lawer, yn eu plith Gutun Owain; cadwyd a pharhawyd Cronicl Caradog o Lancarfan yno hyd y flwyddyn 1270; ger copa’r bryniau rhwng sir Aberteifi a sir Frycheiniog mae clwstwr o chwe llyn, a’r pennaf ohonynt yw Llyn Teifi, lle mae afon Teifi yn tarddu; roedd yr adeiladau wedi’u hamgylchynu ar dair ochr gan gadwyn uchel o fryniau llwm, yn edrych dros ddyffryn Teifi.",
    url=_LU1)
CITES[_LYY] = src(
    "Lewis, 1834, ‘Yspytty-Ystwith’", "Lewis, 1834, ‘Yspytty-Ystwith’", _LEWIS2 + ", ‘Yspytty-Ystwith’", *_LEWIS,
    "A parish 13 miles south-east by east of Aberystwyth, 472 inhabitants; ‘The name is derived from an ancient hospitium formerly existing here, which is supposed to have belonged to the Knights Hospitallers, and its adjunct from its situation on the banks of the river Ystwith. The parish, which is also bounded on the east by the small rivers Marchnad and Meuric, comprises about four thousand acres, one-half of which is waste land.’ ‘Lead-ore is found in the parish, of which some mines have been worked with advantage, and are still carried on.’ The church, dedicated to St John the Baptist, ‘is situated on a rock commanding a fine view of Maen Arthur wood’.",
    "Plwyf 13 milltir i’r de-ddwyrain wrth ddwyrain o Aberystwyth, â 472 o drigolion; daw’r enw o hen hospitiwm a fu yma unwaith, y tybir iddo berthyn i Farchogion yr Ysbyty, a daw’r ail ran o’i safle ar lannau afon Ystwyth; mae’r plwyf hefyd yn ffinio ar y dwyrain ag afonydd bach Marchnant a Meurig, ac mae’n cynnwys tua phedair mil o erwau, a’u hanner yn dir diffaith. Ceir mwyn plwm yn y plwyf, a gweithiwyd rhai mwyngloddiau’n llwyddiannus ac maent yn dal i weithio. Mae’r eglwys, a gyflwynwyd i Sant Ioan Fedyddiwr, ar graig sy’n rhoi golygfa braf o goed Maen Arthur.",
    url=_LU2)
CITES[_LKC] = src(
    "Lewis, 1834, ‘Kilycwm’", "Lewis, 1834, ‘Cil-y-cwm’", _LEWIS1 + ", ‘Kilycwm (Cil y Cwm)’", *_LEWIS,
    "A parish in the hundred of Cayo, county of Carmarthen, 4 miles north-north-west of Llandovery, 1,637 inhabitants; ‘This parish, which is intersected by the river Towey, extends for nearly ten miles in length, and is in some parts five miles in breadth’; copper and lead ores ‘abound within its limits’; the church is dedicated to St Michael.",
    "Plwyf yng nghwmwd Caeo, sir Gaerfyrddin, 4 milltir i’r gogledd-gogledd-orllewin o Lanymddyfri, â 1,637 o drigolion; mae afon Tywi yn croesi’r plwyf, sy’n ymestyn bron i ddeng milltir o hyd ac mewn mannau bum milltir o led; mae mwyn copr a phlwm yn helaeth o fewn ei ffiniau; mae’r eglwys wedi’i chyflwyno i Sant Mihangel.",
    url=_LU1)
CITES[_MTR] = src(
    _MEYT + ", pp. 247–253: ‘Tregarron’", _MEYT + ", tt. 247–253: ‘Tregarron’", _MEYT + ", pp. 247–253: ‘Tregarron’", *_MEY,
    "The parish ‘is about nine miles long, and four broad’; Leland named Tregaron the chief town of the lordship of Penarth; the river Berwyn runs through the town and joins the Teifi; Fountain Gate, ‘called by the people, Plas Twm Sion Catty’, home of Thomas Jones, who ‘flourished from about A. D. 1590, to 1630’ and ‘was also esteemed as an eminent antiquary and poet’; at Nanteos an emblazoned pedigree of the Corbet family ‘written and painted by him’; the church on an elevated rocky spot near the river Brenig, dedicated to Caron, ‘a British Saint’: ‘He was a man born in a low situation in life, though his courage and generous deportment obtained him the sovereignty in Wales: he made war against the Romans, reigned seven years, and was buried at Tregarron’; four ancient monumental stones in the churchyard when the church was repaired in 1805, two inscribed; ‘On a hill in this parish, called Penrhiwflûr, are three heaps of stones, called carneddau’; a bank of raised earth ‘running in a straight line for several miles, in this as well as the parish of Gwnnws, or Llanwnnws’, called ‘Cwys uch bannog’, or ‘the furrow of Bannoy’s oxen’, ‘the same as were said to be employed in the building of the church of Llandewi Brefi. But it is probably the remains of an old British road.’",
    "Mae’r plwyf tua naw milltir o hyd a phedair o led; enwodd Leland Dregaron yn brif dref arglwyddiaeth Penarth; mae afon Berwyn yn rhedeg drwy’r dref ac yn ymuno â Theifi; Porth Ffynnon, a elwir gan y bobl yn Blas Twm Siôn Cati, cartref Thomas Jones, a flodeuai o tua 1590 i 1630 ac a gyfrifid hefyd yn hynafiaethydd a bardd o fri; yn Nanteos ach herodrol teulu Corbet a ysgrifennwyd ac a beintiwyd ganddo; yr eglwys ar lecyn creigiog uchel ger afon Brennig, wedi’i chyflwyno i Garon, sant Brythonig: gŵr a aned i sefyllfa isel mewn bywyd, ond a enillodd y frenhiniaeth yng Nghymru drwy ei wroldeb a’i ymarweddiad hael, a ryfelodd yn erbyn y Rhufeiniaid, a deyrnasodd am saith mlynedd ac a gladdwyd yn Nhregaron; pedwar hen faen coffa yn y fynwent pan atgyweiriwyd yr eglwys yn 1805, dau ag arysgrif; ar fryn yn y plwyf o’r enw Penrhiwflûr mae tri thwmpath o gerrig a elwir carneddau; clawdd o bridd yn rhedeg mewn llinell syth am sawl milltir, yn y plwyf hwn ac ym mhlwyf Gwnnws neu Lanwnnws, a elwir ‘Cwys uch bannog’, o’r un ychen ag y dywedid iddynt gael eu defnyddio i godi eglwys Llanddewi Brefi; ond yn ôl pob tebyg, meddai, gweddillion hen ffordd Frythonig ydyw.",
    url=_MEYU)
CITES[_MTE] = src(
    _MEYT + ", pp. 6–7: the Teifi and its streams", _MEYT + ", tt. 6–7: Teifi a’i nentydd", _MEYT + ", pp. 6–7: the Teifi and its streams", *_MEY,
    "Below Strata Florida the Teifi ‘is joined by the river Marchnant, which has its rise about three miles and a half off. The Meyrig rises about two miles to the north-east of this junction’; farther down, the Teifi ‘is there joined by the river Camddwr’, which ‘from its rise to its embouchaure is nearly seven miles in length’; the Teifi then receives at Pont Trecefel ‘the river Berwyn from the east. This river flows through Tregarron’.",
    "Islaw Ystrad Fflur mae afon Marchnant, sy’n tarddu tua thair milltir a hanner i ffwrdd, yn ymuno â Theifi, ac mae Meurig yn tarddu tua dwy filltir i’r gogledd-ddwyrain o’r cymer hwnnw; ymhellach i lawr mae afon Camddwr yn ymuno â Theifi, ac mae honno bron yn saith milltir o hyd o’i tharddiad i’w haber; wedyn ym Mhont Trecefel daw afon Berwyn i Deifi o’r dwyrain, yr afon sy’n llifo drwy Dregaron.",
    url=_MEYU)
CITES[_MLE] = src(
    _MEYT + ", pp. 26–27: Leland’s ride from Strata Florida", _MEYT + ", tt. 26–27: taith Leland o Ystrad Fflur", _MEYT + ", pp. 26–27: Leland’s ride from Strata Florida", *_MEY,
    "Leland, quoted by Meyrick, rode from Strata Florida ‘passing over Maknant a wild Brooke renning on Rokkes’; Meyrick: ‘Maknant, or as its proper name is, Marchnant, has already been described as falling into the Meyric river.’",
    "Marchogodd Leland, fel y dyfynna Meyrick, o Ystrad Fflur gan groesi’r ‘Maknant’, nant wyllt yn rhedeg ar greigiau; meddai Meyrick, Marchnant yw enw iawn y ‘Maknant’, ac mae eisoes wedi’i disgrifio fel nant sy’n llifo i afon Meurig.",
    url=_MEYU)
CITES[_MTY] = src(
    _MEYT + ", pp. 41–42: the Camddwr of the Tywi", _MEYT + ", tt. 41–42: Camddwr Tywi", _MEYT + ", pp. 41–42: the Camddwr of the Tywi", *_MEY,
    "Tracing the Tywi along the Cardiganshire border: ‘not quite three miles further it receives the Camddwr. This, however, must not be confounded with a river of the same name in the northern part of the county, and which falls into the Rheidol; as it is a distinct river from that, taking its rise about a mile to the south-east of Llyn Cregnant. It receives eleven small brooks into it, and flows in a direction towards the south-east, over an extent of upwards of nine miles.’",
    "Wrth ddilyn Tywi ar hyd ffin sir Aberteifi: ymhen ychydig llai na thair milltir daw’r Camddwr i mewn iddi; ni ddylid ei chymysgu, meddai, ag afon o’r un enw yng ngogledd y sir sy’n llifo i Rheidol, gan mai afon wahanol yw, yn tarddu tua milltir i’r de-ddwyrain o Lyn Cregnant; mae un ar ddeg o nentydd bach yn llifo iddi, ac mae’n rhedeg tua’r de-ddwyrain am fwy na naw milltir.",
    url=_MEYU)
CITES[_MYY] = src(
    _MEYT + ", pp. 316–317: ‘Yspytty Ystwyth’", _MEYT + ", tt. 316–317: ‘Yspytty Ystwyth’", _MEYT + ", pp. 316–317: ‘Yspytty Ystwyth’", *_MEY,
    "The hospitium on the Ystwyth ‘is on the road between Ystradmeirig and Havod’, and was another example of the generosity of the monks of Strata Florida; the church ‘stands on a rock, and commands a delightful prospect of Maen Arthur wood, the property of the Earl of Lisburne, on the top of which is Grogwynion, the residence of the incumbent of Llanavan, and from which is a fine fall of water’; the font is inscribed ‘D. C. 1747’.",
    "Mae’r hospitiwm ar Ystwyth ar y ffordd rhwng Ystrad Meurig a’r Hafod, ac roedd yn enghraifft arall o haelioni mynaich Ystrad Fflur; saif yr eglwys ar graig, ac mae golygfa hyfryd ohoni o goed Maen Arthur, eiddo Iarll Lisburne, ac ar ben y coed mae Grogwynion, cartref periglor Llanafan, a rhaeadr braf yn disgyn ohono; mae ar y bedyddfaen yr arysgrif ‘D. C. 1747’.",
    url=_MEYU)
CITES[_GCAM] = src(
    "GPC: cam (2)", "GPC: cam (2)", "Geiriadur Prifysgol Cymru, ‘cam’ (2)", *_GPC,
    "cam, adjective: ‘crooked, bent, hunch-backed, distorted, wry, bowed, curved, looped, winding’.",
    "cam, ansoddair: ‘Crwm, gŵyr, crwca, cefngrwm, gwyrgam, bwaog, bachog, dolennog, troellog’.",
    url=_GPCU + "19179", lang="cy")
CITES[_GDWR] = src(
    "GPC: dŵr", "GPC: dŵr", "Geiriadur Prifysgol Cymru, ‘dŵr, dwfr’", *_GPC,
    "dŵr, older dwfr, plural dyfroedd: water, the liquid that falls as rain and flows and gathers in rivers, streams, lakes and seas.",
    "dŵr, hŷn dwfr, lluosog dyfroedd: ‘Gwlybwr sy’n disgyn o’r cymylau yn law, gan lifo a chronni yn afonydd, nentydd, llynnoedd a moroedd’.",
    url=_GPCU + "39609", lang="cy")
CITES[_GEI] = src(
    "GPC: eithinog", "GPC: eithinog", "Geiriadur Prifysgol Cymru, ‘eithinog’", *_GPC,
    "eithinog, from eithin, gorse: ‘full of gorse, furzy, prickly’; as a noun, ‘gorse land’.",
    "eithinog, o eithin: ‘Llawn o eithin, wedi ei orchuddio gan eithin, pigog’; fel enw, ‘Tir a llawer o eithin yn tyfu arno’.",
    url=_GPCU + "42526", lang="cy")
CITES[_GCEF] = src(
    "GPC: cefn", "GPC: cefn", "Geiriadur Prifysgol Cymru, ‘cefn’", *_GPC,
    "cefn: back; and the ridge of a mountain or hill (‘very common in place names’): ‘ridge’.",
    "cefn: cefn y corff; ac ‘Esgair mynydd neu fryn, trum (yn dra chyff. mewn e. lleoedd)’.",
    url=_GPCU + "20751", lang="cy")
CITES[_GCNW] = src(
    "GPC: cnwc (2)", "GPC: cnwc (2)", "Geiriadur Prifysgol Cymru, ‘cnwc’ (2)", *_GPC,
    "cnwc, plural cnyciau: ‘hillock, knoll’; found in Ceredigion names such as Cnwcybarcut in Cwmystwyth and Cnwcylili near New Quay.",
    "cnwc, lluosog cnyciau: ‘Bryncyn, twyn, codiad tir, ponc, twmpath’; i’w gael mewn enwau yng Ngheredigion megis Cnwcybarcut yng Nghwmystwyth a Cnwcylili ger y Ceinewydd.",
    url=_GPCU + "23002", lang="cy")
CITES[_GLL] = src(
    "GPC: llethr", "GPC: llethr", "Geiriadur Prifysgol Cymru, ‘llethr’ (1)", *_GPC,
    "llethr: ‘slope, hillside, steep ascent or acclivity, sharp descent or incline, declivity’.",
    "llethr: ‘Goleddf, ochr bryn neu fynydd, llechwedd, allt, rhiw serth’.",
    url=_GPCU + "69629", lang="cy")

CITES[_SOAR] = src(
    "Geograph: Capel Soar-y-Mynydd", "Geograph: Capel Soar-y-Mynydd", "Capel Soar-y-Mynydd, Ceredigion (2407910)",
    "Roger D. Kidd, Geograph Britain and Ireland, 31 March 2011, quoting the Welsh Countryside Magazine",
    "Roger D. Kidd, Geograph Britain and Ireland, 31 Mawrth 2011, yn dyfynnu’r Welsh Countryside Magazine",
    "Calvinistic Methodist chapel in Cwm Camddwr, built in 1822 to serve the hill farmers.",
    "Capel Methodistiaid Calfinaidd yng Nghwm Camddwr, a godwyd yn 1822 i ffermwyr y mynydd.",
    url="https://www.geograph.org.uk/photo/2407910")


# ---------- the page ----------
LONG["standing-stones-of-tregaron-and-the-ceredigion-uplands"] = _page([
    ("In the high country of Ceredigion east of Tregaron, from the parish of Ysbyty Ystwyth to the hills above Llanddewi Brefi, four standing stones of the Bronze Age are protected by law, and this page tells them together. Carreg Samson stands on a ridge crest above the Marchnant in Ysbyty Ystwyth. Bryn Eithinog, a block of white quartz, stands beside a ring cairn south of Strata Florida. Nantymaen, the largest, lies in the flat bottom of the valley of the Camddwr east of Tregaron. And Cefn Cnwcheithinog rises on a ridge of rough upland pasture far to the south, above Llanddewi Brefi.[[cite:" + _ALL + "]]",
     "Yn y wlad uchel yng Ngheredigion i’r dwyrain o Dregaron, o blwyf Ysbyty Ystwyth hyd at y bryniau uwchben Llanddewi Brefi, mae pedwar maen hir o’r Oes Efydd wedi’u gwarchod gan y gyfraith, ac mae’r dudalen hon yn eu hadrodd gyda’i gilydd. Saif Carreg Samson ar frig crib uwchben y Marchnant yn Ysbyty Ystwyth. Saif Bryn Eithinog, bloc o gwarts gwyn, wrth ymyl carnedd gylch i’r de o Ystrad Fflur. Mae Nantymaen, y mwyaf, yn gorwedd ar waelod gwastad dyffryn y Camddwr i’r dwyrain o Dregaron. A chwyd Cefn Cnwcheithinog ar grib o borfa arw ar yr ucheldir ymhell i’r de, uwchben Llanddewi Brefi.[[cite:" + _ALL + "]]"),
    ("Cadw’s records of the four are short, so I tell them here with the country round them as the old writers described it: Tregaron, the town of Caron, with its carneddau and the furrow of the Bannog oxen; the abbey of Strata Florida in the vale of the Teifi; the hospice and the Maen Arthur wood of Ysbyty Ystwyth; and the parish of Dewi at Brefi, where an upright stone was known as David’s Staff. Samuel Lewis described these places in 1834, and Samuel Rush Meyrick in his history of the county in 1808.[[cite:" + _ALL + "," + _LTR + "," + _MTR + "," + _LYY + "," + _LB + "]]",
     "Mae cofnodion Cadw am y pedwar yn fyr, felly rwy’n eu hadrodd yma gyda’r wlad o’u cwmpas fel y disgrifiodd yr hen awduron hi: Tregaron, tref Caron, a’i charneddau a chŵys yr ychen bannog; abaty Ystrad Fflur yn nyffryn Teifi; hospis a choed Maen Arthur Ysbyty Ystwyth; a phlwyf Dewi ym Mrefi, lle’r adwaenid maen unionsyth fel Ffon Dewi. Disgrifiodd Samuel Lewis y lleoedd hyn yn 1834, a Samuel Rush Meyrick yn ei hanes am y sir yn 1808.[[cite:" + _ALL + "," + _LTR + "," + _MTR + "," + _LYY + "," + _LB + "]]"),
    ("|| Kind | Four scheduled standing-stone monuments, one beside a ring cairn[[cite:" + _ALL + "]]",
     "|| Math | Pedair heneb gofrestredig o feini hirion, ac un ohonynt wrth ymyl carnedd gylch[[cite:" + _ALL + "]]"),
    ("|| Monuments | Nantymaen Standing Stone, Tregaron (CD243); Bryn Eithinog Standing Stone, Ystrad Fflur (CD190); Cefn Cnwcheithinog Standing Stone (CD241); Standing Stone c. 250 m NNE of Llethr, or Carreg Samson, Ysbyty Ystwyth (CD235)[[cite:" + _ALL + "]]",
     "|| Henebion | Maen Hir Nantymaen, Tregaron (CD243); Maen Hir Bryn Eithinog, Ystrad Fflur (CD190); Maen Hir Cefn Cnwcheithinog (CD241); Maen Hir tua 250 m i’r gogledd-gogledd-ddwyrain o Lethr, neu Garreg Samson, Ysbyty Ystwyth (CD235)[[cite:" + _ALL + "]]"),
    ("|| Where | The uplands of Ceredigion east of Tregaron: Ysbyty Ystwyth, Strata Florida, the valley of the Camddwr, and the ridges above Llanddewi Brefi[[cite:" + _ALL + "]]",
     "|| Ble | Ucheldir Ceredigion i’r dwyrain o Dregaron: Ysbyty Ystwyth, Ystrad Fflur, dyffryn y Camddwr, a’r cribau uwchben Llanddewi Brefi[[cite:" + _ALL + "]]"),
    ("|| Date | Probably Bronze Age, c. 2300–800 BC (Cadw)[[cite:" + _ALL + "]]",
     "|| Dyddiad | O’r Oes Efydd yn ôl pob tebyg, tua 2300–800 CC (Cadw)[[cite:" + _ALL + "]]"),
    ("|| Largest | Nantymaen, 3 metres long as it lay when scheduled[[cite:" + _NM + "]]",
     "|| Mwyaf | Nantymaen, 3 metr o hyd fel y gorweddai pan gofrestrwyd ef[[cite:" + _NM + "]]"),
    ("|| Recorded | Cadw scheduled monument records; Samuel Rush Meyrick (1808); Samuel Lewis (1834)[[cite:" + _ALL + "," + _MTR + "," + _LTR + "]]",
     "|| Cofnodwyd | Cofnodion henebion cofrestredig Cadw; Samuel Rush Meyrick (1808); Samuel Lewis (1834)[[cite:" + _ALL + "," + _MTR + "," + _LTR + "]]"),

    ("## Where Are the Standing Stones of Tregaron and the Ceredigion Uplands?",
     "## Ble Mae Meini Hirion Tregaron a Bryniau Ceredigion?"),
    ("The four stones are spread from north to south across the hills, 12.9 miles from end to end. Carreg Samson is the most northerly, 12.2 miles east-south-east of Aberystwyth Castle, 4.4 miles south-west of Cwmystwyth and 2.5 miles north-north-east of Pontrhydfendigaid. Bryn Eithinog stands 4.3 miles to the south of it, only 1.4 miles south of the abbey of Strata Florida.[[cite:" + _ALL + "]]",
     "Mae’r pedwar maen wedi’u gwasgaru o’r gogledd i’r de ar draws y bryniau, 12.9 milltir o un pen i’r llall. Carreg Samson yw’r mwyaf gogleddol, 12.2 milltir i’r dwyrain-de-ddwyrain o Gastell Aberystwyth, 4.4 milltir i’r de-orllewin o Gwmystwyth a 2.5 milltir i’r gogledd-gogledd-ddwyrain o Bontrhydfendigaid. Saif Bryn Eithinog 4.3 milltir i’r de ohoni, ddim ond 1.4 milltir i’r de o abaty Ystrad Fflur.[[cite:" + _ALL + "]]"),
    ("Nantymaen, the pin of this page, lies 3.5 miles south-south-east of Bryn Eithinog and 5.1 miles east of Tregaron. Cefn Cnwcheithinog is the farthest south, 5.4 miles beyond Nantymaen, 7.8 miles south-east of Tregaron and 6.8 miles east-south-east of Llanddewi Brefi.[[cite:" + _ALL + "]]",
     "Mae Nantymaen, pin y dudalen hon, 3.5 milltir i’r de-de-ddwyrain o Fryn Eithinog a 5.1 milltir i’r dwyrain o Dregaron. Cefn Cnwcheithinog yw’r pellaf i’r de, 5.4 milltir y tu hwnt i Nantymaen, 7.8 milltir i’r de-ddwyrain o Dregaron a 6.8 milltir i’r dwyrain-de-ddwyrain o Landdewi Brefi.[[cite:" + _ALL + "]]"),
    ("Between the two southern stones lies another monument of the same age, the stone circle on Bryn y Gorlan, high on the plateau east of Llanddewi Brefi. It is 2.4 miles south-south-west of Nantymaen and 3.2 miles north of Cefn Cnwcheithinog, and it is told with the other circles of the county on its own page.[[cite:" + _BG + "," + _NM + "," + _CC + "]]",
     "Rhwng y ddau faen deheuol mae heneb arall o’r un oes, y cylch cerrig ar Fryn y Gorlan, yn uchel ar y llwyfandir i’r dwyrain o Landdewi Brefi. Mae 2.4 milltir i’r de-de-orllewin o Nantymaen a 3.2 milltir i’r gogledd o Gefn Cnwcheithinog, ac fe’i hadroddir gyda chylchoedd eraill y sir ar ei dudalen ei hun.[[cite:" + _BG + "," + _NM + "," + _CC + "]]"),

    ("## Nantymaen in the Valley of the Camddwr",
     "## Nantymaen yn Nyffryn y Camddwr"),
    ("Cadw records Nantymaen as the remains of ‘a large prehistoric standing stone’, probably of the Bronze Age, c. 2300–800 BC. It is located ‘in the flat valley bottom of the Camddwr, just to the N of its confluence with the Nant y Maen’, and it lies earthfast, its base still held in the ground, in the middle of an enclosed field of improved pasture.[[cite:" + _NM + "]]",
     "Mae Cadw yn cofnodi Nantymaen fel gweddillion maen hir cynhanesyddol mawr, o’r Oes Efydd yn ôl pob tebyg, tua 2300–800 CC. Mae ar waelod gwastad dyffryn y Camddwr, ychydig i’r gogledd o’r fan lle mae’n cwrdd â Nant y Maen, ac mae’n gorwedd yn sownd yn y ddaear, a’i fôn yn dal yn y tir, yng nghanol cae caeedig o borfa wedi’i gwella.[[cite:" + _NM + "]]"),
    ("The stone is roughly rectangular in cross-section and is set north-east to south-west. When it was scheduled it leant at an angle of about 45 degrees to the north-west. At that time it measured 3 metres in length as it lay, but stood only 1.26 metres in actual height, because of its lean. Its base measures about 1.2 metres wide and 1 metre deep.[[cite:" + _NM + "]]",
     "Mae’r maen yn fras yn betryal ei drawstoriad ac yn gorwedd o’r gogledd-ddwyrain i’r de-orllewin. Pan gafodd ei gofrestru roedd yn gwyro tua 45 gradd tua’r gogledd-orllewin. Bryd hynny roedd yn 3 metr o hyd fel y gorweddai, ond dim ond 1.26 metr o uchder go iawn, oherwydd ei wyro. Mae ei fôn tua 1.2 metr o led ac 1 metr o ddyfnder.[[cite:" + _NM + "]]"),
    ("The stone has changed within living memory. In about 2014 the upper 1.5 metres cracked off ‘along a line of geological weakness through its cross-section’, and that upper part now lies horizontally on the ground below. The base remains where it was set, earthfast in the field.[[cite:" + _NM + "]]",
     "Mae’r maen wedi newid o fewn cof. Tua 2014 craciodd yr 1.5 metr uchaf i ffwrdd ar hyd llinell o wendid daearegol drwy ei drawstoriad, ac mae’r rhan uchaf honno bellach yn gorwedd yn wastad ar y ddaear islaw. Mae’r bôn yn aros lle cafodd ei osod, yn sownd yn y cae.[[cite:" + _NM + "]]"),
    ("Some smaller stones lie round its foot. Cadw does not count them as part of the monument: ‘The stones visible at the base are probably the result of later field clearance’, gathered from the pasture by farmers long after the stone was raised.[[cite:" + _NM + "]]",
     "Mae rhai cerrig llai o gwmpas ei droed. Nid yw Cadw yn eu cyfrif yn rhan o’r heneb: yn ôl Cadw, mae’r cerrig a welir wrth y bôn yn ganlyniad clirio caeau diweddarach yn ôl pob tebyg, wedi’u casglu o’r borfa gan ffermwyr ymhell wedi codi’r maen.[[cite:" + _NM + "]]"),

    ("## What Do Nant y Maen and Camddwr Mean?",
     "## Beth Yw Ystyr Nant y Maen a Chamddwr?"),
    ("The names are plain Cymraeg (Welsh). Nant is a brook or stream, and in place names also a valley; maen is a stone, and a maen hir is a long stone, a standing stone. Nant y Maen is the brook of the stone, and the stone that Cadw names after it lies just north of the place where that brook meets the Camddwr.[[cite:" + _NANT + "," + _MAEN + "," + _NM + "]]",
     "Mae’r enwau’n Gymraeg plaen. Nant yw ffrwd neu afonig, ac mewn enwau lleoedd cwm hefyd; maen yw carreg, a maen hir yw carreg hir, carreg ar ei sefyll. Nant y Maen yw nant y garreg, ac mae’r maen y mae Cadw yn ei enwi ar ei hôl yn gorwedd ychydig i’r gogledd o’r fan lle mae’r nant honno’n cwrdd â’r Camddwr.[[cite:" + _NANT + "," + _MAEN + "," + _NM + "]]"),
    ("Camddwr joins two more words: cam, crooked, bent or winding, and dŵr, water. It is the crooked or winding water, a name that suits a river of the hills.[[cite:" + _GCAM + "," + _GDWR + "]]",
     "Mae Camddwr yn uno dau air arall: cam, sef crwm, gŵyr neu droellog, a dŵr. Y dŵr troellog yw, enw sy’n gweddu i afon y bryniau.[[cite:" + _GCAM + "," + _GDWR + "]]"),
    ("Meyrick found the name on more than one river of Cardiganshire. He traced a Camddwr into the Teifi below Strata Florida, ‘nearly seven miles in length’ from its rise to its mouth. He traced another into the Tywi on the border of the county, and warned that it ‘must not be confounded with a river of the same name in the northern part of the county, and which falls into the Rheidol’. That Camddwr of the Tywi, he wrote, rose about a mile south-east of Llyn Cregnant and ran south-eastwards for upwards of nine miles, gathering eleven small brooks.[[cite:" + _MTE + "," + _MTY + "]]",
     "Cafodd Meyrick yr enw ar fwy nag un o afonydd sir Aberteifi. Dilynodd un Camddwr i Deifi islaw Ystrad Fflur, bron yn saith milltir o hyd o’i tharddiad i’w haber. Dilynodd un arall i Dywi ar ffin y sir, a rhybuddiodd na ddylid ei chymysgu ag afon o’r un enw yng ngogledd y sir sy’n llifo i Rheidol. Yn ôl Meyrick, roedd y Camddwr hwnnw sy’n llifo i Dywi yn tarddu tua milltir i’r de-ddwyrain o Lyn Cregnant ac yn rhedeg tua’r de-ddwyrain am fwy na naw milltir, gan gasglu un ar ddeg o nentydd bach.[[cite:" + _MTE + "," + _MTY + "]]"),
    ("In the same hills, the little chapel of Soar-y-Mynydd stands in Cwm Camddwr, built in 1822 for the hill farmers. Its story is told in full on its own page.[[cite:" + _SOAR + "]]",
     "Yn yr un bryniau, saif capel bach Soar-y-Mynydd yng Nghwm Camddwr, a godwyd yn 1822 i ffermwyr y mynydd. Adroddir ei hanes yn llawn ar ei dudalen ei hun.[[cite:" + _SOAR + "]]"),

    ("## Tregaron, the Town of Caron",
     "## Tregaron, Tref Caron"),
    ("Nantymaen is named by Cadw as a monument of Tregaron, and the old parish was a large one. Meyrick gave it as ‘about nine miles long, and four broad’, and Lewis counted the chapelry of Strata Florida within it. Leland, in the sixteenth century, named Tregaron the chief town of the lordship of Penarth.[[cite:" + _NM + "," + _MTR + "," + _LTR + "]]",
     "Mae Cadw yn enwi Nantymaen yn heneb yn Nhregaron, ac roedd yr hen blwyf yn un mawr. Rhoddodd Meyrick ei hyd yn tua naw milltir a’i led yn bedair, a chyfrifai Lewis gapeliaeth Ystrad Fflur o’i fewn. Enwodd Leland, yn yr unfed ganrif ar bymtheg, Dregaron yn brif dref arglwyddiaeth Penarth.[[cite:" + _NM + "," + _MTR + "," + _LTR + "]]"),
    ("The town keeps the name of a king. Lewis wrote that the place ‘is said to derive its name from being the burial-place of Caron, a Welsh king, who, from a low situation in life, raised himself, by his bravery and generous deportment, to the sovereignty, which he held for seven years’. After his death, in the year 219 by Lewis’s reckoning, ‘he was canonized, and became the tutelar saint of the church’. Meyrick added that Caron ‘made war against the Romans, reigned seven years, and was buried at Tregarron’.[[cite:" + _LTR + "," + _MTR + "]]",
     "Mae’r dref yn cadw enw brenin. Ysgrifennodd Lewis y dywedir bod y lle yn cael ei enw am mai yma y claddwyd Caron, brenin Cymreig a gododd o sefyllfa isel mewn bywyd, drwy ei wroldeb a’i ymarweddiad hael, i’r frenhiniaeth, a ddaliodd am saith mlynedd. Wedi ei farw, yn y flwyddyn 219 yn ôl cyfrif Lewis, fe’i canoneiddiwyd a daeth yn nawddsant yr eglwys. Ychwanegodd Meyrick i Garon ryfela yn erbyn y Rhufeiniaid, teyrnasu am saith mlynedd a chael ei gladdu yn Nhregaron.[[cite:" + _LTR + "," + _MTR + "]]"),
    ("His church stands at the heart of the town. Lewis found it ‘agreeably situated on a rocky elevation in the middle of the town’, and Meyrick placed it on an elevated rocky spot beside the river Brenig. Its churchyard held older stones than the church: Lewis recorded ‘four ancient monumental stones, supposed to have been set up in the sixth century, two of which have inscriptions’, and Meyrick recorded them in the churchyard when the church was being repaired in 1805, and figured them in a plate.[[cite:" + _LTR + "," + _MTR + "]]",
     "Saif ei eglwys yng nghanol y dref. Yn ôl Lewis roedd mewn safle dymunol ar godiad creigiog yng nghanol y dref, a gosododd Meyrick hi ar lecyn creigiog uchel wrth ymyl afon Brennig. Roedd yn ei mynwent feini hŷn na’r eglwys: cofnododd Lewis bedwar hen faen coffa, y tybid iddynt gael eu gosod yn y chweched ganrif, a dau ohonynt ag arysgrifau, a chofnododd Meyrick hwy yn y fynwent pan oedd yr eglwys yn cael ei hatgyweirio yn 1805, a rhoi lluniau ohonynt mewn plât.[[cite:" + _LTR + "," + _MTR + "]]"),
    ("The parish kept the memory of a lost town too. Of the two small lakes near Tregaron, Lewis named Berwyn, and ‘Maes Llyn, “the Lake of the Field,” where tradition reports the town to have once stood’, about two miles to the east.[[cite:" + _LTR + "]]",
     "Cadwai’r plwyf gof am dref goll hefyd. O’r ddau lyn bach ger Tregaron, enwodd Lewis Berwyn, a Maes Llyn, Llyn y Maes, lle dywed traddodiad y safai’r dref unwaith, tua dwy filltir i’r dwyrain.[[cite:" + _LTR + "]]"),
    ("Tregaron also gave Wales one of its most remembered sons. Lewis recorded that Thomas Jones, ‘a Welsh antiquary and poet, who flourished about the commencement of the seventeenth century’, was born a little to the east of the town, and was later made sheriff of the county. Meyrick knew his home as Fountain Gate, ‘called by the people, Plas Twm Sion Catty’, esteemed Jones ‘as an eminent antiquary and poet’, and saw at Nanteos a pedigree of the Corbet family ‘written and painted by him’.[[cite:" + _LTR + "," + _MTR + "]]",
     "Rhoddodd Tregaron hefyd un o’i meibion mwyaf cofiadwy i Gymru. Cofnododd Lewis fod Thomas Jones, hynafiaethydd a bardd Cymreig a flodeuai tua dechrau’r ail ganrif ar bymtheg, wedi’i eni ychydig i’r dwyrain o’r dref, a’i fod wedyn wedi’i wneud yn siryf y sir. Adwaenai Meyrick ei gartref fel Porth Ffynnon, a elwid gan y bobl yn Blas Twm Siôn Cati; cyfrifai Jones yn hynafiaethydd a bardd o fri, a gwelodd yn Nanteos ach teulu Corbet a ysgrifennwyd ac a beintiwyd ganddo.[[cite:" + _LTR + "," + _MTR + "]]"),

    ("## Carneddau and the Furrow of the Bannog Oxen",
     "## Carneddau a Chŵys yr Ychen Bannog"),
    ("The hills of the parish held monuments of the dead. ‘In this parish also are several sepulchral heaps of stones, denominated carneddau’, Lewis wrote. Meyrick named one place: ‘On a hill in this parish, called Penrhiwflûr, are three heaps of stones, called carneddau.’[[cite:" + _LTR + "," + _MTR + "]]",
     "Roedd ym mryniau’r plwyf henebion i’r meirw. Yn ôl Lewis, roedd yn y plwyf hefyd sawl twmpath claddu o gerrig, a elwid carneddau. Enwodd Meyrick un lle: ar fryn yn y plwyf o’r enw Penrhiwflûr, meddai, mae tri thwmpath o gerrig a elwir carneddau.[[cite:" + _LTR + "," + _MTR + "]]"),
    ("Across the same parish ran a stranger work. Lewis described ‘a curious bank of earth, extending several miles in length, called Cwys Ychain Banawg, or “the furrow of the Bannog oxen”’. Meyrick said it ran in a straight line for several miles, in Tregaron and in the parish of Gwnnws, and he tied it to the great oxen of Llanddewi Brefi, ‘the same as were said to be employed in the building of the church of Llandewi Brefi’. For his own part Meyrick took the bank to be ‘the remains of an old British road’.[[cite:" + _LTR + "," + _MTR + "]]",
     "Ar draws yr un plwyf rhedai gwaith dieithrach. Disgrifiodd Lewis glawdd hynod o bridd, yn ymestyn sawl milltir, a elwid Cwys Ychain Banawg, neu gŵys yr ychen bannog. Dywedodd Meyrick ei fod yn rhedeg mewn llinell syth am sawl milltir, yn Nhregaron ac ym mhlwyf Gwnnws, a chysylltodd ef ag ychen mawr Llanddewi Brefi, yr un ychen ag y dywedid iddynt gael eu defnyddio i godi eglwys Llanddewi Brefi. O’i ran ei hun, credai Meyrick mai gweddillion hen ffordd Frythonig oedd y clawdd.[[cite:" + _LTR + "," + _MTR + "]]"),

    ("## Bryn Eithinog and its Ring Cairn",
     "## Bryn Eithinog a’i Garnedd Gylch"),
    ("North of Nantymaen, in the community of Ystrad Fflur, Cadw records the Bryn Eithinog stone. It is unlike the others on this page: ‘a large piece of white quartz which protrudes 0.6m above the present ground surface’. It probably dates to the Bronze Age, c. 2300–800 BC.[[cite:" + _BE + "]]",
     "I’r gogledd o Nantymaen, yng nghymuned Ystrad Fflur, mae Cadw yn cofnodi maen Bryn Eithinog. Mae’n wahanol i’r lleill ar y dudalen hon: darn mawr o gwarts gwyn sy’n codi 0.6 m uwchben wyneb presennol y tir. O’r Oes Efydd y mae’n dod yn ôl pob tebyg, tua 2300–800 CC.[[cite:" + _BE + "]]"),
    ("It does not stand alone. ‘The stone stands immediately north of a Bronze Age ring cairn with which it was probably contemporary’, Cadw writes: a ring of stones of the same age, with the white stone set just outside it to the north.[[cite:" + _BE + "]]",
     "Nid yw’n sefyll ar ei ben ei hun. Yn ôl Cadw, mae’r maen yn sefyll yn union i’r gogledd o garnedd gylch o’r Oes Efydd a oedd, yn ôl pob tebyg, o’r un cyfnod ag ef: cylch o gerrig o’r un oes, a’r maen gwyn wedi’i osod ychydig y tu allan iddo i’r gogledd.[[cite:" + _BE + "]]"),
    ("The name is Cymraeg. Bryn is a hill, a piece of land rising higher than the land around it, and eithinog means full of gorse, furzy; as a noun it is gorse land. Bryn Eithinog is the gorsy hill.[[cite:" + _BRYN + "," + _GEI + "]]",
     "Mae’r enw’n Gymraeg. Bryn yw darn o dir sy’n codi’n uwch na’r tir o’i gwmpas, ac ystyr eithinog yw llawn o eithin; fel enw, tir a llawer o eithin yn tyfu arno. Bryn Eithinog yw’r bryn llawn eithin.[[cite:" + _BRYN + "," + _GEI + "]]"),
    ("The stone stands 1.4 miles south of the abbey of Strata Florida, 2.0 miles south-south-east of Pontrhydfendigaid and 4.5 miles east-north-east of Tregaron.[[cite:" + _BE + "]]",
     "Saif y maen 1.4 milltir i’r de o abaty Ystrad Fflur, 2.0 milltir i’r de-de-ddwyrain o Bontrhydfendigaid a 4.5 milltir i’r dwyrain-gogledd-ddwyrain o Dregaron.[[cite:" + _BE + "]]"),

    ("## Strata Florida in the Vale of the Teifi",
     "## Ystrad Fflur yn Nyffryn Teifi"),
    ("The white stone was ancient long before the monks came to the valley below it. Lewis gave the abbey as ‘a celebrated abbey for Cistercian monks, founded here in 1164, by Rhys, son of Grufydd, the reigning prince of South Wales, under the name of Strata Florida, or, as it is called by the Welsh, Ystrad Flur’. The Lord Rhys and the abbey each have their own page.[[cite:" + _LSF + "]]",
     "Roedd y maen gwyn yn hen ymhell cyn i’r mynaich ddod i’r dyffryn islaw iddo. Yn ôl Lewis, roedd yn abaty enwog i fynaich Sistersaidd, a sefydlwyd yno yn 1164 gan Rys fab Gruffudd, tywysog teyrnasol y De, dan yr enw Strata Florida, neu, fel y’i gelwir gan y Cymry, Ystrad Fflur. Mae gan yr Arglwydd Rhys a’r abaty eu tudalennau eu hunain.[[cite:" + _LSF + "]]"),
    ("Lewis described the abbey as ‘the place of interment of many of the Welsh sovereigns and nobility’, a house that ‘afforded an asylum for learned men during various succeeding ages’, among them the poet and herald Gutun Owain. There, he wrote, the chronicle of the princes was kept and continued ‘until the year 1270’, and there Llywelyn ab Iorwerth called the lords of Wales together to do homage to his son Dafydd.[[cite:" + _LSF + "]]",
     "Disgrifiodd Lewis yr abaty fel man claddu llawer o frenhinoedd a phendefigion Cymru, tŷ a fu’n noddfa i wŷr dysgedig am oesoedd lawer, yn eu plith y bardd a’r herodr Gutun Owain. Yno, meddai, y cadwyd ac y parhawyd cronicl y tywysogion hyd y flwyddyn 1270, ac yno y galwodd Llywelyn ab Iorwerth arglwyddi Cymru ynghyd i wneud gwrogaeth i’w fab Dafydd.[[cite:" + _LSF + "]]"),
    ("The country round it is the same upland that holds the stones. The abbey buildings, Lewis wrote, were ‘environed on three sides by a lofty chain of barren hills, and overlooking the vale of the Teivy’, and up in those hills, near the summit of the ridge between Cardiganshire and Breconshire, lay ‘a cluster of lakes, six in number, the principal of which is Llyn Teivy, where the river Teivy has its source’.[[cite:" + _LSF + "]]",
     "Yr un ucheldir sy’n dal y meini yw’r wlad o’i gwmpas. Roedd adeiladau’r abaty, meddai Lewis, wedi’u hamgylchynu ar dair ochr gan gadwyn uchel o fryniau llwm, yn edrych dros ddyffryn Teifi, ac i fyny yn y bryniau hynny, ger copa’r grib rhwng sir Aberteifi a sir Frycheiniog, roedd clwstwr o chwe llyn, a’r pennaf ohonynt yw Llyn Teifi, lle mae afon Teifi yn tarddu.[[cite:" + _LSF + "]]"),

    ("## Carreg Samson Above the Marchnant",
     "## Carreg Samson Uwchben y Marchnant"),
    ("The most northerly of the four stands in Ysbyty Ystwyth. Cadw names it the standing stone about 250 metres north-north-east of Llethr, ‘also known as Carreg Samson’, and dates it probably to the Bronze Age, c. 2300–800 BC. It stands ‘on a ridge crest overlooking the Marchnant valley to the SE’.[[cite:" + _CS + "]]",
     "Saif y mwyaf gogleddol o’r pedwar yn Ysbyty Ystwyth. Mae Cadw yn ei enwi’n faen hir tua 250 metr i’r gogledd-gogledd-ddwyrain o Lethr, a elwir hefyd yn Garreg Samson, ac yn ei ddyddio i’r Oes Efydd yn ôl pob tebyg, tua 2300–800 CC. Saif ar frig crib sy’n edrych dros ddyffryn y Marchnant i’r de-ddwyrain.[[cite:" + _CS + "]]"),
    ("It is a slab of a stone, ‘slab-like in shape and rectangular in cross-section’, 1.1 metres high, 1.2 metres long and only 0.34 metres wide. Like Nantymaen, it is set north-east to south-west.[[cite:" + _CS + "," + _NM + "]]",
     "Maen ar ffurf llech yw, ac yn betryal ei drawstoriad, 1.1 metr o uchder, 1.2 metr o hyd a dim ond 0.34 metr o led. Fel Nantymaen, mae’n gorwedd o’r gogledd-ddwyrain i’r de-orllewin.[[cite:" + _CS + "," + _NM + "]]"),
    ("Both its names are Cymraeg. Llethr, the place it is measured from, is a slope or hillside. Carreg is a stone, so Carreg Samson is Samson’s stone. The same name is carried by other monuments in Wales, among them the great tomb above Abercastle in Pembrokeshire, which has its own page.[[cite:" + _GLL + "," + _CARR + "," + _CS + "]]",
     "Mae ei ddau enw’n Gymraeg. Llethr, y man y mesurir ohono, yw goleddf neu ochr bryn. Carreg yw maen, felly Carreg Samson yw maen Samson. Mae’r un enw ar henebion eraill yng Nghymru, yn eu plith y bedd mawr uwchben Abercastell yn Sir Benfro, sydd â’i dudalen ei hun.[[cite:" + _GLL + "," + _CARR + "," + _CS + "]]"),
    ("The Marchnant below it is a boundary stream. Lewis wrote that the parish of Ysbyty Ystwyth ‘is also bounded on the east by the small rivers Marchnad and Meuric’, and Meyrick wrote that the Marchnant joins the Teifi below Strata Florida, having its rise ‘about three miles and a half off’. Leland, riding out from Strata Florida in the sixteenth century, crossed it as ‘a wild Brooke renning on Rokkes’, and Meyrick gave its ‘proper name’ as Marchnant.[[cite:" + _LYY + "," + _MTE + "," + _MLE + "]]",
     "Nant derfyn yw’r Marchnant islaw iddo. Ysgrifennodd Lewis fod plwyf Ysbyty Ystwyth hefyd yn ffinio ar y dwyrain ag afonydd bach Marchnant a Meurig, ac ysgrifennodd Meyrick fod y Marchnant yn ymuno â Theifi islaw Ystrad Fflur, wedi tarddu tua thair milltir a hanner i ffwrdd. Croesodd Leland hi wrth farchogaeth o Ystrad Fflur yn yr unfed ganrif ar bymtheg, a’i disgrifio fel nant wyllt yn rhedeg ar greigiau, a rhoddodd Meyrick Marchnant fel ei henw iawn.[[cite:" + _LYY + "," + _MTE + "," + _MLE + "]]"),
    ("Carreg Samson is 2.9 miles north of the abbey of Strata Florida and 2.5 miles north-north-east of Pontrhydfendigaid; Bryn Eithinog lies 4.3 miles to the south.[[cite:" + _CS + "," + _BE + "]]",
     "Mae Carreg Samson 2.9 milltir i’r gogledd o abaty Ystrad Fflur a 2.5 milltir i’r gogledd-gogledd-ddwyrain o Bontrhydfendigaid; mae Bryn Eithinog 4.3 milltir i’r de.[[cite:" + _CS + "," + _BE + "]]"),

    ("## Ysbyty Ystwyth and the Maen Arthur Wood",
     "## Ysbyty Ystwyth a Choed Maen Arthur"),
    ("The parish takes its name from a house of shelter. Lewis wrote that ‘the name is derived from an ancient hospitium formerly existing here, which is supposed to have belonged to the Knights Hospitallers, and its adjunct from its situation on the banks of the river Ystwith’. Meyrick placed the hospice on the road between Ystrad Meurig and the Hafod, and counted it among the gifts of the monks of Strata Florida.[[cite:" + _LYY + "," + _MYY + "]]",
     "Mae’r plwyf yn cael ei enw o dŷ lloches. Ysgrifennodd Lewis fod yr enw’n dod o hen hospitiwm a fu yno unwaith, y tybid iddo berthyn i Farchogion yr Ysbyty, a’r ail ran o’i safle ar lannau afon Ystwyth. Gosododd Meyrick yr hospis ar y ffordd rhwng Ystrad Meurig a’r Hafod, a’i gyfrif ymhlith rhoddion mynaich Ystrad Fflur.[[cite:" + _LYY + "," + _MYY + "]]"),
    ("It was a parish of hill and moor: Lewis gave it about four thousand acres, ‘one-half of which is waste land’, and wrote that ‘lead-ore is found in the parish, of which some mines have been worked with advantage, and are still carried on’.[[cite:" + _LYY + "]]",
     "Plwyf o fryn a rhos oedd: rhoddodd Lewis iddo tua phedair mil o erwau, a’u hanner yn dir diffaith, ac ysgrifennodd fod mwyn plwm i’w gael yn y plwyf, a bod rhai mwyngloddiau wedi’u gweithio’n llwyddiannus ac yn dal i weithio.[[cite:" + _LYY + "]]"),
    ("And the parish keeps a name that remembers Arthur. The church of St John the Baptist, Lewis wrote, ‘is situated on a rock commanding a fine view of Maen Arthur wood’: maen is a stone, so the wood bears the name of Arthur’s stone. Meyrick described the same view, ‘a delightful prospect of Maen Arthur wood’, with Grogwynion on the top of it and a fine fall of water.[[cite:" + _LYY + "," + _MAEN + "," + _MYY + "]]",
     "Ac mae’r plwyf yn cadw enw sy’n cofio Arthur. Saif eglwys Sant Ioan Fedyddiwr, meddai Lewis, ar graig sy’n rhoi golygfa braf o goed Maen Arthur: maen yw carreg, felly mae’r coed yn dwyn enw maen Arthur. Disgrifiodd Meyrick yr un olygfa, golygfa hyfryd o goed Maen Arthur, a Grogwynion ar ei phen a rhaeadr braf.[[cite:" + _LYY + "," + _MAEN + "," + _MYY + "]]"),

    ("## Cefn Cnwcheithinog on the Southern Ridge",
     "## Cefn Cnwcheithinog ar y Grib Ddeheuol"),
    ("Far to the south, Cadw records the stone of Cefn Cnwcheithinog: ‘an earthfast prehistoric standing stone’, probably of the Bronze Age, c. 2300–800 BC, ‘located on the top of an undulating ridge in an area of upland rough pasture’.[[cite:" + _CC + "]]",
     "Ymhell i’r de, mae Cadw yn cofnodi maen Cefn Cnwcheithinog: maen hir cynhanesyddol sy’n sownd yn y ddaear, o’r Oes Efydd yn ôl pob tebyg, tua 2300–800 CC, ar ben crib donnog mewn ardal o borfa arw ar yr ucheldir.[[cite:" + _CC + "]]"),
    ("Of the four it stands tallest today, 1.6 metres high. It is ‘roughly square in cross-section and its sides taper to a blunt point’, and it is set north-east to south-west. Its base measures about 0.5 metres wide and 0.47 metres deep, and ‘packing stones are visible at the base of the stone’, the small stones set round its foot to hold it upright.[[cite:" + _CC + "]]",
     "O’r pedwar, hwn sy’n sefyll dalaf heddiw, 1.6 metr o uchder. Mae’n fras yn sgwâr ei drawstoriad ac mae ei ochrau’n meinhau i flaen pŵl, ac mae’n gorwedd o’r gogledd-ddwyrain i’r de-orllewin. Mae ei fôn tua 0.5 metr o led a 0.47 metr o ddyfnder, ac mae cerrig cynnal i’w gweld wrth fôn y maen, y cerrig bach a osodwyd o gwmpas ei droed i’w ddal ar ei sefyll.[[cite:" + _CC + "]]"),
    ("Its name describes its place. Cefn is a back, and in place names the ridge of a mountain or hill; cnwc is a hillock or knoll, a word found in other names of Ceredigion such as Cnwcybarcut in Cwmystwyth; and eithinog, as at Bryn Eithinog, is gorsy. Cefn Cnwcheithinog is the ridge of the gorsy knoll, and Cadw finds the stone on the top of a ridge.[[cite:" + _GCEF + "," + _GCNW + "," + _GEI + "," + _CC + "]]",
     "Mae ei enw’n disgrifio’i le. Cefn yw cefn y corff, ac mewn enwau lleoedd esgair mynydd neu fryn; cnwc yw bryncyn neu dwyn, gair sydd mewn enwau eraill yng Ngheredigion megis Cnwcybarcut yng Nghwmystwyth; ac ystyr eithinog, fel ym Mryn Eithinog, yw llawn o eithin. Cefn Cnwcheithinog yw esgair y cnwc eithinog, ac mae Cadw yn cael y maen ar ben crib.[[cite:" + _GCEF + "," + _GCNW + "," + _GEI + "," + _CC + "]]"),
    ("The records place the stone in two ways. Cadw’s record names it under Cilycwm, the Carmarthenshire parish that Lewis found ‘intersected by the river Towey’ and stretching ‘for nearly ten miles in length’, while the scheduled list gives it under Llanddewi Brefi and numbers it with the monuments of Ceredigion, as CD241.[[cite:" + _CC + "," + _LKC + "]]",
     "Mae’r cofnodion yn gosod y maen mewn dwy ffordd. Mae cofnod Cadw yn ei enwi dan Gil-y-cwm, y plwyf yn Sir Gaerfyrddin y cafodd Lewis afon Tywi yn ei groesi, ac yn ymestyn bron i ddeng milltir o hyd, tra bo’r rhestr gofrestredig yn ei roi dan Landdewi Brefi ac yn ei rifo gyda henebion Ceredigion, fel CD241.[[cite:" + _CC + "," + _LKC + "]]"),

    ("## Llanddewi Brefi, Dewi and the Oxen",
     "## Llanddewi Brefi, Dewi a’r Ychen"),
    ("Llanddewi Brefi lies 6.8 miles west-north-west of Cefn Cnwcheithinog. Lewis wrote that on the north and east the parish ‘is environed by hills of bleak and desolate appearance’, and those are the hills of the southern stone. Its fame is Dewi: Lewis recorded the synod held there in 519, at which ‘St. David presided’, and the church ‘erected on an eminence said to be the spot on which that saint stood, while preaching’.[[cite:" + _CC + "," + _LB + "]]",
     "Mae Llanddewi Brefi 6.8 milltir i’r gorllewin-gogledd-orllewin o Gefn Cnwcheithinog. Ysgrifennodd Lewis fod bryniau llwm ac anial o gwmpas y plwyf i’r gogledd a’r dwyrain, a dyna fryniau’r maen deheuol. Dewi yw ei enwogrwydd: cofnododd Lewis y synod a gynhaliwyd yno yn 519, a Dewi Sant yn llywyddu, a’r eglwys a godwyd ar godiad tir y dywedir mai yno y safai’r sant wrth bregethu.[[cite:" + _CC + "," + _LB + "]]"),
    ("The parish had its own upright stone with a name. Near the west end of the church, Lewis wrote, stood ‘a curious old monument, called by the natives of the place “David’s Staff,” on which he is said to have leaned whilst preaching in the synod. It is an upright stone, seven feet high, and about ten inches broad.’[[cite:" + _LB + "]]",
     "Roedd gan y plwyf ei faen unionsyth ei hun ag enw iddo. Ger pen gorllewinol yr eglwys, meddai Lewis, safai hen heneb hynod a elwid gan drigolion y lle yn Ffon Dewi, y dywedir iddo bwyso arni wrth bregethu yn y synod: maen unionsyth, saith troedfedd o uchder, a thua deng modfedd o led.[[cite:" + _LB + "]]"),
    ("The people of Brefi told how the stone for their church was drawn by two oxen. Meyrick gave their story: one ox died under the load, ‘Upon this the other bellowed nine times, when the hill that before presented itself as an obstacle, divided’. The triplet kept it: ‘Llanddewi Brévi braith / Lle brevodd yr ych naw gwaith’, speckled Llanddewi Brefi, where the ox bellowed nine times. Lewis added the great horn kept in the church, ‘called by the inhabitants of the place “Mat-Korn ych Davydd”’. These are the oxen whose furrow, by Meyrick’s account, ran across the parish of Tregaron.[[cite:" + _MB + "," + _LB + "," + _MTR + "]]",
     "Adroddai pobl Brefi sut y llusgwyd y maen at eu heglwys gan ddau ych. Rhoddodd Meyrick eu hanes: bu farw un ych dan y llwyth, ac wedyn brefodd y llall naw gwaith, nes i’r bryn a safai yn y ffordd hollti. Cadwodd y triban y cof: ‘Llanddewi Brévi braith / Lle brevodd yr ych naw gwaith’. Ychwanegodd Lewis y corn mawr a gedwid yn yr eglwys, a elwid gan y trigolion yn ‘Mat-Korn ych Davydd’. Dyma’r ychen y rhedai eu cwys, yn ôl Meyrick, ar draws plwyf Tregaron.[[cite:" + _MB + "," + _LB + "," + _MTR + "]]"),

    ("## The Bronze Age in the Ceredigion Uplands",
     "## Yr Oes Efydd ym Mryniau Ceredigion"),
    ("Cadw dates all four stones probably to the Bronze Age, c. 2300–800 BC, and none of their records names a dig or a find. What the records give is their shapes and their settings: one in a valley bottom, one beside a ring cairn, two on ridges.[[cite:" + _ALL + "]]",
     "Mae Cadw yn dyddio’r pedwar maen i’r Oes Efydd yn ôl pob tebyg, tua 2300–800 CC, ac nid yw’r un o’u cofnodion yn enwi cloddio na darganfyddiad. Yr hyn a rydd y cofnodion yw eu ffurfiau a’u lleoliadau: un ar waelod dyffryn, un wrth ymyl carnedd gylch, dau ar gribau.[[cite:" + _ALL + "]]"),
    ("They differ greatly. Nantymaen, the largest, measured 3 metres as it lay when it was scheduled. Cefn Cnwcheithinog stands 1.6 metres, a tapering pillar with its packing stones. Carreg Samson is a thin slab 1.1 metres high, and Bryn Eithinog a block of white quartz showing only 0.6 metres above the ground. Three of them, Nantymaen, Cefn Cnwcheithinog and Carreg Samson, are recorded as set north-east to south-west.[[cite:" + _ALL + "]]",
     "Maent yn wahanol iawn i’w gilydd. Roedd Nantymaen, y mwyaf, yn 3 metr fel y gorweddai pan gofrestrwyd ef. Saif Cefn Cnwcheithinog yn 1.6 metr, colofn sy’n meinhau a’i cherrig cynnal gyda hi. Llech denau 1.1 metr o uchder yw Carreg Samson, a Bryn Eithinog yn floc o gwarts gwyn sy’n dangos dim ond 0.6 metr uwchben y ddaear. Cofnodir tri ohonynt, Nantymaen, Cefn Cnwcheithinog a Charreg Samson, fel rhai sy’n gorwedd o’r gogledd-ddwyrain i’r de-orllewin.[[cite:" + _ALL + "]]"),
    ("The same hills hold more of their age. On Bryn y Gorlan, between Nantymaen and Cefn Cnwcheithinog, Cadw records a stone circle, a fallen standing stone, a small mound and a stone setting, all probably of the Bronze Age. The ring cairn beside Bryn Eithinog belongs to the same age, and the carneddau that Lewis and Meyrick found on the hills of Tregaron were, in their words, heaps of stones raised over the dead.[[cite:" + _BG + "," + _BE + "," + _LTR + "," + _MTR + "]]",
     "Mae’r un bryniau’n dal rhagor o’u hoes. Ar Fryn y Gorlan, rhwng Nantymaen a Chefn Cnwcheithinog, mae Cadw yn cofnodi cylch cerrig, maen hir wedi syrthio, twmpath bach a threfniant o gerrig, i gyd o’r Oes Efydd yn ôl pob tebyg. Mae’r garnedd gylch wrth ymyl Bryn Eithinog o’r un oes, ac roedd y carneddau a gafodd Lewis a Meyrick ar fryniau Tregaron, yn eu geiriau hwy, yn dwmpathau o gerrig a godwyd dros y meirw.[[cite:" + _BG + "," + _BE + "," + _LTR + "," + _MTR + "]]"),
    ("Taken together, they show that the people of the Bronze Age raised their monuments right across this upland, from the ridge above the Marchnant to the ridge above Brefi, in the high country between the Ystwyth and the hills of Brefi.[[cite:" + _ALL + "," + _BG + "]]",
     "Gyda’i gilydd, dangosant fod pobl yr Oes Efydd wedi codi eu henebion ar draws yr ucheldir hwn i gyd, o’r grib uwchben y Marchnant i’r grib uwchben Brefi, yn y wlad uchel rhwng Ystwyth a bryniau Brefi.[[cite:" + _ALL + "," + _BG + "]]"),

    ("## Four Stones Across the Uplands",
     "## Pedwar Maen Ar Draws yr Ucheldir"),
    ("From Carreg Samson above the Marchnant to Cefn Cnwcheithinog on its southern ridge, the four stones of this page cross 12.9 miles of the uplands of Ceredigion. Carreg Samson keeps the name of Samson on its ridge crest; Bryn Eithinog stands, a white block of quartz, beside its ring cairn under the abbey of Strata Florida; Nantymaen, the largest, lies broken in the valley of the Camddwr, its base still held in the ground; and Cefn Cnwcheithinog stands on its packing stones high above Llanddewi Brefi.[[cite:" + _ALL + "]]",
     "O Garreg Samson uwchben y Marchnant i Gefn Cnwcheithinog ar ei grib ddeheuol, mae pedwar maen y dudalen hon yn croesi 12.9 milltir o ucheldir Ceredigion. Mae Carreg Samson yn cadw enw Samson ar frig ei chrib; saif Bryn Eithinog, bloc gwyn o gwarts, wrth ymyl ei garnedd gylch islaw abaty Ystrad Fflur; mae Nantymaen, y mwyaf, yn gorwedd wedi torri yn nyffryn y Camddwr, a’i fôn yn dal yn y tir; a saif Cefn Cnwcheithinog ar ei gerrig cynnal yn uchel uwchben Llanddewi Brefi.[[cite:" + _ALL + "]]"),
    ("Round them the hills have kept the marks of every age since: the carneddau of Penrhiwflûr and the furrow of the Bannog oxen, Caron’s church on its rock in Tregaron, the abbey of the Lord Rhys in the vale of the Teifi, the hospice and the Maen Arthur wood of Ysbyty Ystwyth, and Dewi’s church at Brefi with the upright stone called his staff. The four stones were raised first, and they still stand among the names and stories of the Cymry who have farmed these hills ever since.[[cite:" + _LTR + "," + _MTR + "," + _LSF + "," + _LYY + "," + _LB + "," + _ALL + "]]",
     "O’u cwmpas mae’r bryniau wedi cadw olion pob oes wedyn: carneddau Penrhiwflûr a chŵys yr ychen bannog, eglwys Caron ar ei chraig yn Nhregaron, abaty’r Arglwydd Rhys yn nyffryn Teifi, hospis a choed Maen Arthur Ysbyty Ystwyth, ac eglwys Dewi ym Mrefi a’r maen unionsyth a elwid yn ffon iddo. Codwyd y pedwar maen yn gyntaf, ac maent yn dal i sefyll ymysg enwau a hanesion y Cymry sydd wedi ffermio’r bryniau hyn byth oddi ar hynny.[[cite:" + _LTR + "," + _MTR + "," + _LSF + "," + _LYY + "," + _LB + "," + _ALL + "]]"),

    ("-> town-tregaron.html | The Town of Tregaron",
     "-> town-tregaron.html | Tref Tregaron"),
    ("-> place-hirfaen-and-the-standing-stones-of-the-teifi.html | Hirfaen and the Standing Stones of the Teifi",
     "-> place-hirfaen-and-the-standing-stones-of-the-teifi.html | Hirfaen a Meini Hirion Dyffryn Teifi"),
    ("-> place-llech-gron-and-the-standing-stones-of-the-ceredigion-coast.html | Llech Gron and the Standing Stones of the Ceredigion Coast",
     "-> place-llech-gron-and-the-standing-stones-of-the-ceredigion-coast.html | Llech Gron a Meini Hirion Arfordir Ceredigion"),
    ("-> place-strataflorida.html | Strata Florida Abbey",
     "-> place-strataflorida.html | Abaty Ystrad Fflur"),
    ("-> person-yr-arglwydd-rhys.html | The Lord Rhys",
     "-> person-yr-arglwydd-rhys.html | Yr Arglwydd Rhys"),
    ("-> town-pontrhydfendigaid.html | Pontrhydfendigaid",
     "-> town-pontrhydfendigaid.html | Pontrhydfendigaid (pentref)"),
    ("-> town-llanddewi-brefi.html | Llanddewi Brefi (village)",
     "-> town-llanddewi-brefi.html | Llanddewi Brefi (pentref)"),
    ("-> place-llanddewibrefi.html | Llanddewi Brefi Church",
     "-> place-llanddewibrefi.html | Eglwys Llanddewi Brefi"),
    ("-> event-the-synod-at-llanddewi-brefi.html | The Synod at Llanddewi Brefi",
     "-> event-the-synod-at-llanddewi-brefi.html | Y Synod yn Llanddewi Brefi"),
    ("-> person-twm-sion-cati.html | Twm Siôn Cati",
     "-> person-twm-sion-cati.html | Twm Siôn Cati (Thomas Jones)"),
    ("-> story-soar-y-mynydd.html | Soar-y-Mynydd, the Chapel in the Hills",
     "-> story-soar-y-mynydd.html | Soar-y-Mynydd, y Capel yn y Bryniau"),
    ("-> place-stone-circles-of-the-ceredigion-hills.html | The Stone Circles of the Ceredigion Hills",
     "-> place-stone-circles-of-the-ceredigion-hills.html | Cylchoedd Cerrig Bryniau Ceredigion"),
    ("-> place-buwch-ar-llo-and-the-standing-stones-of-north-ceredigion.html | Buwch a’r Llo and the Standing Stones of North Ceredigion",
     "-> place-buwch-ar-llo-and-the-standing-stones-of-north-ceredigion.html | Buwch a’r Llo a Meini Hirion Gogledd Ceredigion"),
    ("-> place-carregsamson.html | Carreg Samson, Abercastle",
     "-> place-carregsamson.html | Carreg Samson, Abercastell"),
    ("-> place-cwmystwyth.html | Cwmystwyth and Copa Hill",
     "-> place-cwmystwyth.html | Cwmystwyth a Bryn Copa"),
    ("-> story-stones.html | The Standing Stones of Wales",
     "-> story-stones.html | Meini Hirion Cymru"),
])

PLACES = [
    ("standing-stones-of-tregaron-and-the-ceredigion-uplands", "The Standing Stones of Tregaron and the Ceredigion Uplands", "Meini Hirion Tregaron a Bryniau Ceredigion", "ancient", 52.20897, -3.81364,
     "Bronze Age", "stone", "",
     "Four Bronze Age standing stones of the Ceredigion uplands: Carreg Samson above the Marchnant, the white quartz stone of Bryn Eithinog by Strata Florida, Nantymaen in the valley of the Camddwr, and Cefn Cnwcheithinog above Llanddewi Brefi.",
     "Pedwar maen hir o’r Oes Efydd ar ucheldir Ceredigion: Carreg Samson uwchben y Marchnant, maen cwarts gwyn Bryn Eithinog ger Ystrad Fflur, Nantymaen yn nyffryn y Camddwr, a Chefn Cnwcheithinog uwchben Llanddewi Brefi."),
]

PHOTOS = {
 'standing-stones-of-tregaron-and-the-ceredigion-uplands': ('Maenhir Cefn Cnwcheithinog - Cefn Cnwcheithinog Standing Stone - geograph.org.uk - 7492246.jpg', 'The Cefn Cnwcheithinog standing stone on its upland ridge', 'Maen hir Cefn Cnwcheithinog ar ei gefnen yn yr ucheldir', 'Alan Richards, CC BY-SA 2.0'),
}
