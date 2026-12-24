"""The fuller place pages, monuments of Wales, batch 35, part 78 (src/place_long.py explains the format; it takes every
file's LONG, whatever its era): ONE shared page for two scheduled standing stones of the Teifi country round Lampeter:
Hirfaen Standing Stone (CM028; Cadw's record names it under Llanfair Clydogau, the list under Llanycrwys) and Pant-Teg
Standing Stone, Llanybydder (CM196). Page id "hirfaen-and-the-standing-stones-of-the-teifi", pinned at Hirfaen.
Written from Cadw's scheduled-monument records (Cadw's text as reproduced by AncientMonuments.uk under the Open
Government Licence; taken from /tmp/mon/research/night35.md because Cadw, Coflein and AncientMonuments.uk are blocked
from the cloud; no Coflein record numbers were gathered, so no Coflein cite is given) and printed accounts read on the
Internet Archive: Samuel Rush Meyrick, The History and Antiquities of the County of Cardigan (London, 1808), pp. 6-7
(the three Clywedog streams), pp. 213-219 (Cellan: Hir vaen gwyddog, Byrvaen, Carreg tair croes, Maen y Prenvol, the
cistvaens he had opened), pp. 220-221 (Llanfair Clydogau) and Appendix No. 17, p. 553 (the boundaries of a manor,
with 'a great stone called Hîr-vaen'; page image read); Samuel Lewis, A Topographical Dictionary of Wales (London,
1834), vol. 1, 'Cardiganshire', 'Cellan' and 'Cayo', and vol. 2, 'Lampeter', 'Llanvair Clydogau', 'Llanybyther' and
'Llanycrwys'; Geiriadur Prifysgol Cymru for the names.
Reused keys: m35-gpc-hir, m16-gpc-maen, m17-gpc-pant, m40-gpc-croes (Geiriadur Prifysgol Cymru); pl-nt-dolaucothi
(the site's Dolaucothi page); m74-cadw-cefncnwc (file 74).
Care taken: Cadw's "probably" stays for both dates; Cadw gives Hirfaen in feet, so metres are given with Cadw's feet
beside them. Meyrick's 'conspicuous colossus' is his own rendering of the name; his and Lewis's victory are their
own suppositions; Meyrick's warriors' graves are his. Lewis's five-yard stone of Llanycrwys is told under Llanycrwys
in his words, and he gives it no name there. The manor of Meyrick's Appendix No. 17 is not named in the print, so it
is not named here. No road is said to pass a stone; Lewis's Roman road is told in his words and Colt Hoare's. Ossian,
quoted at length by Meyrick, is left out. Pant-teg is not tied to any stone Lewis saw.
Distances from lat/lon (Cadw: Hirfaen 52.09932,-4.00936; Pant-teg 52.04554,-4.11170; Cefn Cnwcheithinog 52.13129,
-3.81737; site places: Lampeter 52.1129,-4.0804; Llanybydder 52.0720,-4.1590; Tregaron 52.2195,-3.9329; Llandeilo
51.8846,-3.9915; Carmarthen 51.8555,-4.3053): Hirfaen to Pant-teg 5.7 SW; Hirfaen 3.2 ESE of Lampeter, 8.9 SSW of
Tregaron, 14.9 N of Llandeilo; Pant-teg 4.8 SSW of Lampeter, 2.7 SE of Llanybydder, 15.5 NNE of Carmarthen; Cefn
Cnwcheithinog 8.4 ENE of Hirfaen.
House rules (EDITORIAL.md): Britons and Cymry; Cymraeg and the Cymry on English pages; miles, metres only for sizes
and heights; the site speaks as "I" and never says how "I" feels; no opening times or prices. New sources have the
prefix m78-. No Wikipedia.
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
_GPCBY = ("Geiriadur Prifysgol Cymru, University of Wales", "Geiriadur Prifysgol Cymru, Prifysgol Cymru")
_GPCU = "https://geiriadur.ac.uk/gpc/servlet?func=entry&id="

_HF = "m78-cadw-hirfaen"
_PT = "m78-cadw-panteg"
_MCE = "m78-meyrick-cellan"
_MMA = "m78-meyrick-manor"
_MLF = "m78-meyrick-llanfair"
_MCL = "m78-meyrick-clywedog"
_LCE = "m78-lewis-cellan"
_LCR = "m78-lewis-llanycrwys"
_LBY = "m78-lewis-llanybyther"
_LLF = "m78-lewis-llanfair"
_LLA = "m78-lewis-lampeter"
_LCA = "m78-lewis-cayo"
_LCD = "m78-lewis-cardiganshire"
_GTE = "m78-gpc-teg"
_GBY = "m78-gpc-byr"
_HIR = "m35-gpc-hir"
_MAEN = "m16-gpc-maen"
_PANT = "m17-gpc-pant"
_CROES = "m40-gpc-croes"
_DOL = "pl-nt-dolaucothi"
_CC = "m74-cadw-cefncnwc"
_ALL = _HF + "," + _PT


def _page(pairs):
    return dict(en=[a for a, b in pairs], cy=[b for a, b in pairs])


# ---------- the sources ----------
CITES[_HF] = src(
    "Cadw: CM028", "Cadw: CM028", "Hirfaen Standing Stone, scheduled monument CM028 (Cadw’s record names it under Llanfair Clydogau; the list under Llanycrwys)", *_CADW,
    "Cadw’s description: the remains of a standing stone, which probably dates to the Bronze Age (c. 2300–800 BC); it stands to a height of 16 ft and measures 4 ft by 3 ft, square or rectangular in cross-section. The stone tapers in thickness toward the top, which is an uneven chisel shape.",
    "Disgrifiad Cadw: gweddillion maen hir, o’r Oes Efydd yn ôl pob tebyg (tua 2300–800 CC); mae’n sefyll 16 troedfedd o uchder ac yn mesur 4 troedfedd wrth 3 troedfedd, yn sgwâr neu’n betryal ei drawstoriad. Mae’r maen yn teneuo tua’r brig, sydd ar ffurf cŷn anwastad.",
    url=_AM + "129974-hirfaen-standing-stone-llanfair-clydogau")
CITES[_PT] = src(
    "Cadw: CM196", "Cadw: CM196", "Pant-Teg Standing Stone, Llanybydder, scheduled monument CM196", *_CADW,
    "Cadw’s description: the remains of a standing stone, which probably dates to the Bronze Age (c. 2300–800 BC). Pant-teg standing stone is a large tapering upright stone that measures 2 m by 0.8 m and stands to a height of over 3 m.",
    "Disgrifiad Cadw: gweddillion maen hir, o’r Oes Efydd yn ôl pob tebyg (tua 2300–800 CC). Maen unionsyth mawr sy’n meinhau tua’r brig yw maen hir Pant-teg; mae’n mesur 2 m wrth 0.8 m ac yn sefyll dros 3 m o uchder.",
    url=_AM + "130867-pant-teg-standing-stone-llanybydder")
CITES[_MCE] = src(
    "Meyrick, 1808, pp. 213–219", "Meyrick, 1808, tt. 213–219", _MEYT + ", pp. 213–219: Cellan", *_MEY,
    "Cellan: on the mountains of the parish are vestiges of the branch of the Roman road from Llanio into the parish of Caeo; Llech Cynon, ‘an immense stone, eleven yards in diameter’, on a moated circular tumulus, which he took to be the burial place of a man named Cynon, who also gave his name to the stream Frwd Cynon; two cistvaens north of the Frwd, called beddau, and two to the south, one called Bedd y vorwyn: ‘All these I had opened, and all appeared the same’, oblong, of four stones in a little tumulus, with gravel, then sand, then ‘burnt ashes, of bones and wood lying on a bed of clay which had been laid on the rock’, each about three feet deep and from two and a half to four feet long; many carnau, two very large ones on a very high mountain near the road from Llanfair to Llanycrwys, and Tair Carnau, which he took for the graves of heroes who fell there; Carreg tair croes on the confines of the parish, ‘placed there to mark the boundary of the parish, and for that purpose has three crosses cut on it’; p. 217: ‘Two very great curiosities are on the mountain south of the river Frwd. One, called “Byrvaen,” which has fallen down from its upright position, and now lies on the ground, fifteen feet in length, and four in width and thickness. The other, called “Hir vaen gwyddog,” or the conspicuous colossus, stands upright, and is sixteen feet in height above the ground, on three sides about three feet and a quarter, and on the other about two feet and a half. It is probable that these immense stones were erected to commemorate a victory’; Maen y Prenvol, or Maen Penvol gwallt gwyn, near the road from Llanfair to Llanycrwys, sixteen feet long, lying on its edge on a moated tumulus, with another stone eight feet high about two yards from it; three entrenchments, one called Gaer Morrice (page images read).",
    "Cellan: ar fynyddoedd y plwyf mae olion y gangen o’r ffordd Rufeinig o Lanio i blwyf Caeo; Llech Cynon, maen anferth un llath ar ddeg ar ei draws, ar dwmpath crwn â ffos o’i amgylch, a gymerai ef yn fan claddu gŵr o’r enw Cynon, a roddodd ei enw hefyd i’r nant Ffrwd Cynon; dwy gistfaen i’r gogledd o’r Ffrwd, a elwid yn feddau, a dwy i’r de, ac un ohonynt o’r enw Bedd y Forwyn: fe’u hagorwyd i gyd ar ei gais, ac roeddynt i gyd yr un fath, yn hirgul, o bedwar maen mewn twmpath bach, â graean, yna tywod, yna lludw llosg o esgyrn a choed yn gorwedd ar wely o glai a osodwyd ar y graig, pob un tua thair troedfedd o ddyfnder a rhwng dwy droedfedd a hanner a phedair troedfedd o hyd; llawer o garnau, dwy fawr iawn ar fynydd uchel iawn ger y ffordd o Lanfair i Lan-y-crwys, a Thair Carnau, a gymerai ef yn feddau arwyr a gwympodd yno; Carreg Tair Croes ar ffin y plwyf, wedi’i gosod yno i nodi terfyn y plwyf, a thair croes wedi’u torri arni i’r diben hwnnw; t. 217: dau ryfeddod mawr ar y mynydd i’r de o afon Ffrwd: y Byrfaen, a syrthiodd o’i safle unionsyth ac sy’n gorwedd ar y ddaear, pymtheg troedfedd o hyd a phedair o led a thrwch; a’r Hirfaen Gwyddog, ‘y cawr amlwg’ yn ei eiriau ef, sy’n sefyll yn unionsyth, un droedfedd ar bymtheg o uchder uwchben y ddaear, tua thair troedfedd a chwarter ar dair ochr a thua dwy droedfedd a hanner ar y llall; yn ei farn ef, codwyd y meini anferth hyn yn ôl pob tebyg i goffáu buddugoliaeth; Maen y Prenfol, neu Faen Penfol Gwallt Gwyn, ger y ffordd o Lanfair i Lan-y-crwys, un droedfedd ar bymtheg o hyd, yn gorwedd ar ei ymyl ar dwmpath â ffos o’i amgylch, a maen arall wyth troedfedd o uchder tua dwy lath oddi wrtho; tair gwersyllfa, ac un ohonynt o’r enw Gaer Morrice (darllenwyd delweddau’r tudalennau).",
    url=_MEYU)
CITES[_MMA] = src(
    "Meyrick, 1808, Appendix No. 17, p. 553", "Meyrick, 1808, Atodiad Rhif 17, t. 553", _MEYT + ", Appendix, No. 17, p. 553: ‘The Boundaries of this Manor are as follow’", *_MEY,
    "Eighteen bounds of a manor, beginning ‘From the river Teivy, at the beginning of the parish toward Lampeter’; the fifth is a heap of stones ‘south side of the road leading from Cwm Twrch to Lampeter’; ‘7th. Thence to a great stone called Hîr-vaen. 8th. Thence to Carreg-tair-croes.’; the tenth ‘Byrvaen esgair bervaidd’; the eleventh ‘Llo dan y vraichwen, where a very large stone lies flat on the ground’; the twelfth ‘near the top of Maen Penvol gwallt gwyn, near the road leading from Llanyerwas to Llanvair Clywedogeu’; the seventeenth ‘another large stone in sight of Clywedog river’; the eighteenth ‘straight to the river Teivy’ (page image read).",
    "Deunaw terfyn maenor, gan ddechrau o afon Teifi ar ddechrau’r plwyf tua Llanbedr Pont Steffan; y pumed yw carnedd o gerrig ar ochr ddeheuol y ffordd o Gwm Twrch i Lanbedr; y seithfed yw maen mawr o’r enw Hîr-vaen, a’r wythfed Carreg Tair Croes; y degfed yw Byrvaen esgair bervaidd; yr unfed ar ddeg yw Llo dan y Fraichwen, lle mae maen mawr iawn yn gorwedd yn wastad ar y ddaear; y deuddegfed ger copa Maen Penvol Gwallt Gwyn, ger y ffordd o Lan-y-crwys i Lanfair Clydogau; yr ail ar bymtheg yw maen mawr arall o fewn golwg afon Clywedog; a’r deunawfed yn syth i afon Teifi (darllenwyd delwedd y dudalen).",
    url=_MEYU)
CITES[_MLF] = src(
    "Meyrick, 1808, pp. 220–221", "Meyrick, 1808, tt. 220–221", _MEYT + ", pp. 220–221: Llanvair Clydogau", *_MEY,
    "Llanfair Clydogau, ‘So called from the three rivers Clywedogau, Clywedog ucha, Issa and Canol, which receive their names from their impetuosity, is situated on the banks of the Teivy, between the parishes of Cellan and Llanddwi Brevi. It is mostly celebrated for the mine-works it contains’.",
    "Llanfair Clydogau, a elwir felly ar ôl y tair afon Clywedogau, Clywedog Uchaf, Isaf a Chanol, sy’n cael eu henwau o’u ffyrnigrwydd; saif ar lannau Teifi, rhwng plwyfi Cellan a Llanddewi Brefi, ac mae’n fwyaf enwog am ei weithfeydd mwyn.",
    url=_MEYU)
CITES[_MCL] = src(
    "Meyrick, 1808, pp. 6–7", "Meyrick, 1808, tt. 6–7", _MEYT + ", pp. 6–7: the Teifi and its streams", *_MEY,
    "Below the Brefi the Teifi receives ‘the contents of three rivulets which flow in one channel into it’, all from the east and bearing the same name: ‘The northernmost is Clywedog issa, or lower Clywedog; the next is Clywedog ganol, or middle Clywedog; and the third Clywedog ucha, or upper Clywedog’; then the Frwd, and then the river between which and the Croyddyn Lampeter is situated.",
    "Islaw’r Brefi mae Teifi yn derbyn dŵr tair nant sy’n llifo iddi mewn un sianel, i gyd o’r dwyrain a’r un enw arnynt: y fwyaf gogleddol yw Clywedog Isaf, y nesaf Clywedog Ganol, a’r drydedd Clywedog Uchaf; yna’r Ffrwd, ac yna’r afon y saif Llanbedr Pont Steffan rhyngddi a’r Creuddyn.",
    url=_MEYU)
CITES[_LCE] = src(
    "Lewis, 1834, ‘Cellan’", "Lewis, 1834, ‘Cellan’", _LEWIS1 + ", ‘Cellan’", *_LEWIS,
    "A parish 3 miles east-north-east of Lampeter, 465 inhabitants, ‘situated in a mountainous district, on the banks of the river Teivy’; ‘This parish is remarkable for the number of intrenchments, kistvaens, carneddau, and monumental stones comprised within its limits’; the Roman road from Loventium, now Llanio, to the station at Llanvair ar y bryn ‘has been traced through it, from the banks of the Teivy to the mountains which form the line of boundary between that county and Cardiganshire’; Llech Cynon, Bedd y Vorwyn, the carneddau ‘supposed to be the graves of warriors’; Carreg tair croes, ‘not sepulchral, but a boundary mark’; ‘There are also two very large stones on the mountain to the south of the river Frwd, which are supposed to have been placed there in commemoration of some great victory: one, called Byrvaen, fifteen feet in length, and four in width and thickness, now lies prostrate on the ground: but the other, called Hir vaen Gwyddog, sixteen feet in height, is still standing.’ The Rev. Moses Williams, who took a share in Dr Wotton’s edition of the laws of Hywel Dda, ‘was a native of this place’.",
    "Plwyf 3 milltir i’r dwyrain-gogledd-ddwyrain o Lanbedr Pont Steffan, â 465 o drigolion, mewn ardal fynyddig ar lannau afon Teifi; mae’r plwyf yn nodedig am nifer y gwersyllfeydd, y cistfeini, y carneddau a’r meini coffa o fewn ei ffiniau; olrheiniwyd y ffordd Rufeinig o Loventium, sef Llanio, i’r orsaf yn Llanfair-ar-y-bryn drwyddo, o lannau Teifi i’r mynyddoedd sy’n ffurfio’r ffin rhwng y sir honno a sir Aberteifi; Llech Cynon, Bedd y Forwyn, a’r carneddau y tybir eu bod yn feddau rhyfelwyr; Carreg Tair Croes, nid maen bedd ond nod terfyn; dau faen mawr iawn ar y mynydd i’r de o afon Ffrwd, y tybir iddynt gael eu gosod yno i goffáu rhyw fuddugoliaeth fawr: y Byrfaen, pymtheg troedfedd o hyd a phedair o led a thrwch, sydd bellach yn gorwedd ar y ddaear, a’r Hirfaen Gwyddog, un droedfedd ar bymtheg o uchder, sy’n dal i sefyll. Roedd y Parch. Moses Williams, a gymerodd ran yn argraffiad Dr Wotton o gyfreithiau Hywel Dda, yn frodor o’r lle.",
    url=_LU1)
CITES[_LCR] = src(
    "Lewis, 1834, ‘Llanycrwys’", "Lewis, 1834, ‘Llan-y-crwys’", _LEWIS2 + ", ‘Llanycrwys (Llan y Crwys)’", *_LEWIS,
    "A parish 4 miles east-south-east of Lampeter, near the river Cothi, ‘separated from the adjacent parish of Cayo by the small river Twrch, which flows near the church’; the church is dedicated to St David; ‘The Roman road called Sarn Helen, leading from Loventium to the station at Llanvair ar y bryn, according to Sir R. Colt Hoare, passed through the parish, to the left of the church, and is discoverable at two places near the small river Twrch. At the upper end of the common is a large stone, about five yards high, fixed upright in the ground, with the inscription “T. Singer;” but whether originally placed there as a guide to shepherds traversing the common, or as a boundary, is not known; the latter is more probable, as it stands precisely on the spot where the parishes of Llanycrwys and Kellan unite, and where the counties of Carmarthen and Cardigan join.’",
    "Plwyf 4 milltir i’r dwyrain-de-ddwyrain o Lanbedr Pont Steffan, ger afon Cothi, wedi’i wahanu oddi wrth blwyf Caeo gan afon fach Twrch, sy’n llifo ger yr eglwys; mae’r eglwys wedi’i chyflwyno i Ddewi Sant; yn ôl Syr R. Colt Hoare, aeth y ffordd Rufeinig a elwir Sarn Helen, o Loventium i’r orsaf yn Llanfair-ar-y-bryn, drwy’r plwyf, i’r chwith o’r eglwys, ac mae i’w gweld mewn dau le ger afon fach Twrch. Ym mhen uchaf y comin mae maen mawr, tua phum llath o uchder, wedi’i osod yn unionsyth yn y ddaear, a’r arysgrif ‘T. Singer’ arno; nid yw’n hysbys a osodwyd ef yno’n wreiddiol fel arwydd i fugeiliaid a groesai’r comin neu fel terfyn; yr olaf sydd fwyaf tebygol, gan ei fod yn sefyll yn union ar y fan lle mae plwyfi Llan-y-crwys a Chellan yn cwrdd, a lle mae siroedd Caerfyrddin ac Aberteifi’n cyffwrdd.",
    url=_LU2)
CITES[_LBY] = src(
    "Lewis, 1834, ‘Llanybyther’", "Lewis, 1834, ‘Llanybydder’", _LEWIS2 + ", ‘Llanybyther (Llan-y-byddar)’", *_LEWIS,
    "A parish 5½ miles south-west of Lampeter, 1,062 inhabitants, ‘containing nearly ten thousand acres’ and ‘including a large portion of the country between the rivers Teivy and Cothi. There is a ridge of high ground crossing the parish in the centre from east to west, from which numerous streams descend towards the north into the Teivy, and southward into the Cothi’; ‘A road from Llansawyl to Llandyssul crosses this common, on which several carnau and monumental stones are visible.’ The village is on the Teifi, crossed here by a bridge; fairs on 21 June, 17 July, and 1 and 21 November; the church is dedicated to St Peter; a chapel at Abergorlech, near the junction of the Gorlech with the Cothi; about half a mile south-west of the church ‘is an encampment, crowning a conical hill of considerable elevation, supposed to be of Roman construction’.",
    "Plwyf 5½ milltir i’r de-orllewin o Lanbedr Pont Steffan, â 1,062 o drigolion, yn cynnwys bron i ddeng mil o erwau a rhan fawr o’r wlad rhwng afonydd Teifi a Chothi; mae cefnen o dir uchel yn croesi canol y plwyf o’r dwyrain i’r gorllewin, ac oddi arni mae nentydd lawer yn disgyn tua’r gogledd i Deifi a thua’r de i Gothi; mae ffordd o Lansawel i Landysul yn croesi’r comin hwn, lle gwelir sawl carn a maen coffa. Saif y pentref ar lan Teifi, a phont yn ei chroesi yma; cynhelir ffeiriau ar 21 Mehefin, 17 Gorffennaf, ac 1 a 21 Tachwedd; mae’r eglwys wedi’i chyflwyno i Bedr Sant; mae capel yn Abergorlech, ger cymer y Gorlech a Chothi; tua hanner milltir i’r de-orllewin o’r eglwys mae gwersyllfa ar ben bryn conigol go uchel, y tybir ei bod o waith Rhufeinig.",
    url=_LU2)
CITES[_LLF] = src(
    "Lewis, 1834, ‘Llanvair Clydogau’", "Lewis, 1834, ‘Llanfair Clydogau’", _LEWIS2 + ", ‘Llanvair Clydogau (Llan-vair-y-Clywedogau)’", *_LEWIS,
    "A parish 4 miles north-east by east of Lampeter, 385 inhabitants, ‘pleasantly situated in the upper part of the Vale of Teivy, and on the eastern bank of that river … bordering on the county of Carmarthen’; ‘A valuable mine of lead-ore, containing a considerable proportion of silver’ had been worked for twenty years, at a depth of two hundred and fifty feet, each ton of ore holding on average ‘from seventy-five to eighty ounces of pure silver’; the church, dedicated to St Mary, ‘is a small and very ancient structure’; ‘On the hills in some parts of the parish are the remains of ancient earthworks’.",
    "Plwyf 4 milltir i’r gogledd-ddwyrain wrth ddwyrain o Lanbedr Pont Steffan, â 385 o drigolion, mewn man dymunol yn rhan uchaf Dyffryn Teifi, ar lan ddwyreiniol yr afon, yn ffinio â sir Gaerfyrddin; roedd mwynglawdd gwerthfawr o fwyn plwm, ac ynddo gyfran sylweddol o arian, wedi’i weithio ers ugain mlynedd, ar ddyfnder o ddau gant a hanner o droedfeddi, a phob tunnell o fwyn yn dal ar gyfartaledd rhwng saith deg pump ac wyth deg owns o arian pur; mae’r eglwys, a gyflwynwyd i Fair, yn adeilad bach a hen iawn; ar y bryniau mewn rhai rhannau o’r plwyf mae olion hen wrthgloddiau.",
    url=_LU2)
CITES[_LLA] = src(
    "Lewis, 1834, ‘Lampeter’", "Lewis, 1834, ‘Llanbedr Pont Steffan’", _LEWIS2 + ", ‘Lampeter (Llan-bedr) Pont-Stephen’", *_LEWIS,
    "A borough, market town and parish; ‘The name signifies the church of St. Peter’; the town is ‘pleasantly situated in the beautiful Vale of Teivy, on the northern bank of that river, which here forms the boundary between the counties of Cardigan and Carmarthen’; ‘the men of Llan-Bedr’ are ‘repeatedly mentioned in terms of distinction in the Welsh Chronicle’; the College of St David was begun on 12 August 1822 and opened for students on 1 March 1827.",
    "Bwrdeistref, tref farchnad a phlwyf; ystyr yr enw yw eglwys Bedr Sant; saif y dref mewn man dymunol yn nyffryn hardd Teifi, ar lan ogleddol yr afon, sydd yma’n ffin rhwng siroedd Aberteifi a Chaerfyrddin; enwir ‘gwŷr Llanbedr’ dro ar ôl tro gyda chlod yng Nghronicl Cymru; dechreuwyd Coleg Dewi Sant ar 12 Awst 1822 ac fe’i hagorwyd i fyfyrwyr ar 1 Mawrth 1827.",
    url=_LU2)
CITES[_LCA] = src(
    "Lewis, 1834, ‘Cayo’", "Lewis, 1834, ‘Caeo’", _LEWIS1 + ", ‘Cayo, otherwise Cynwyl-Gaio’", *_LEWIS,
    "A parish 8 miles north-west by north of Llandovery, on the road from that town to Lampeter; ‘The rivers Cothy and Twrch unite in this parish’; there was anciently a chapel of ease at Pump Saint; ‘At Cwm Cothi there are some remains of ancient mines, now called Gogovau mines, supposed to have been worked by the Romans’.",
    "Plwyf 8 milltir i’r gogledd-orllewin wrth ogledd o Lanymddyfri, ar y ffordd o’r dref honno i Lanbedr Pont Steffan; mae afonydd Cothi a Thwrch yn uno yn y plwyf hwn; bu gynt gapel anwes ym Mhumsaint; yng Nghwm Cothi mae olion hen fwyngloddiau, a elwir yn awr yn fwyngloddiau Ogofau, y tybir iddynt gael eu gweithio gan y Rhufeiniaid.",
    url=_LU1)
CITES[_LCD] = src(
    "Lewis, 1834, ‘Cardiganshire’", "Lewis, 1834, ‘Sir Aberteifi’", _LEWIS1 + ", ‘Cardiganshire’", *_LEWIS,
    "A branch of the Roman road ‘may yet be traced in many places, crossing the Teivy at the village of Llanvair, above Lampeter, and ascending, immediately beyond it, the mountains in the parish of Kellan, which bound this county on the south, in its course to the station at Llanvair ar y bryn, in Carmarthenshire’; carneddau ‘on the mountains in the parish of Kellan’; ‘Besides the carneddau on these mountains, there are several single stones of great magnitude, only one or two of which, however, now retain their originally erect position.’",
    "Gellir olrhain cangen o’r ffordd Rufeinig mewn llawer man, yn croesi Teifi ym mhentref Llanfair, uwchben Llanbedr Pont Steffan, ac yn dringo’n syth wedyn fynyddoedd plwyf Cellan, sy’n ffinio’r sir ar y de, ar ei ffordd i’r orsaf yn Llanfair-ar-y-bryn yn sir Gaerfyrddin; carneddau ar fynyddoedd plwyf Cellan; heblaw’r carneddau ar y mynyddoedd hyn, mae sawl maen unigol o faint mawr, er mai dim ond un neu ddau ohonynt sy’n dal yn eu safle unionsyth gwreiddiol.",
    url=_LU1)
CITES[_GTE] = src(
    "Geiriadur Prifysgol Cymru: teg", "Geiriadur Prifysgol Cymru: teg",
    "Geiriadur Prifysgol Cymru (University of Wales Dictionary), ‘teg’", *_GPCBY,
    "teg, adjective: ‘fair, beautiful, pretty, handsome, fine, neat; agreeable, amiable, dear, pleasant; fine (of the weather)’. Recorded from the twelfth century.",
    "teg, ansoddair: prydferth, hardd, tlws, golygus, gwych, destlus; hyfryd, hawddgar, annwyl, dymunol; braf (am y tywydd). Wedi’i gofnodi o’r ddeuddegfed ganrif.",
    url=_GPCU + "98557")
CITES[_GBY] = src(
    "Geiriadur Prifysgol Cymru: byr", "Geiriadur Prifysgol Cymru: byr",
    "Geiriadur Prifysgol Cymru (University of Wales Dictionary), ‘byr’", *_GPCBY,
    "byr, adjective (feminine ber), plural byrion: ‘short, small, brief, concise’; not long in length, height, time or distance. Recorded from the thirteenth century.",
    "byr, ansoddair (benywaidd ber), lluosog byrion: cwta, bychan, cryno; heb fod yn hir o ran hyd, taldra, amser neu bellter. Wedi’i gofnodi o’r drydedd ganrif ar ddeg.",
    url=_GPCU + "18211")


# ---------- the page ----------
LONG["hirfaen-and-the-standing-stones-of-the-teifi"] = _page([
    ("In the Teifi country round Lampeter, two standing stones of the Bronze Age are protected by law, and this page tells them together. Hirfaen, sixteen feet tall, stands on the mountain south of the river Frwd, in the country where Cardiganshire meets Carmarthenshire. Pant-teg, a tall tapering stone of over 3 metres, stands to the south-west, in Carmarthenshire, south-east of Llanybydder.[[cite:" + _ALL + "]]",
     "Yng ngwlad Teifi o gwmpas Llanbedr Pont Steffan, mae dau faen hir o’r Oes Efydd wedi’u gwarchod gan y gyfraith, ac mae’r dudalen hon yn eu hadrodd gyda’i gilydd. Saif yr Hirfaen, un droedfedd ar bymtheg o uchder, ar y mynydd i’r de o afon Ffrwd, yn y wlad lle mae sir Aberteifi’n cwrdd â sir Gaerfyrddin. Saif Pant-teg, maen tal dros 3 metr sy’n meinhau tua’r brig, i’r de-orllewin, yn sir Gaerfyrddin, i’r de-ddwyrain o Lanybydder.[[cite:" + _ALL + "]]"),
    ("Cadw’s records of the two are short. Hirfaen, though, was written about long before it was scheduled. Samuel Rush Meyrick measured it for his history of Cardiganshire in 1808 and named it Hir vaen gwyddog; a list of manor boundaries printed in his book calls it ‘a great stone called Hîr-vaen’; and Samuel Lewis described it in 1834. I tell both stones here with the mountain round Hirfaen and the parishes of the Teifi as those writers found them.[[cite:" + _ALL + "," + _MCE + "," + _MMA + "," + _LCE + "]]",
     "Mae cofnodion Cadw am y ddau yn fyr. Ond ysgrifennwyd am yr Hirfaen ymhell cyn ei gofrestru. Mesurodd Samuel Rush Meyrick ef ar gyfer ei hanes am sir Aberteifi yn 1808 a’i enwi’n Hir vaen gwyddog; mae rhestr o derfynau maenor a argraffwyd yn ei lyfr yn ei alw’n ‘faen mawr o’r enw Hîr-vaen’; a disgrifiodd Samuel Lewis ef yn 1834. Rwy’n adrodd y ddau faen yma gyda’r mynydd o gwmpas yr Hirfaen a phlwyfi Teifi fel y cafodd yr awduron hynny hwy.[[cite:" + _ALL + "," + _MCE + "," + _MMA + "," + _LCE + "]]"),
    ("|| Kind | Two scheduled standing stones[[cite:" + _ALL + "]]",
     "|| Math | Dau faen hir cofrestredig[[cite:" + _ALL + "]]"),
    ("|| Monuments | Hirfaen Standing Stone (CM028); Pant-Teg Standing Stone, Llanybydder (CM196)[[cite:" + _ALL + "]]",
     "|| Henebion | Maen Hir yr Hirfaen (CM028); Maen Hir Pant-teg, Llanybydder (CM196)[[cite:" + _ALL + "]]"),
    ("|| Where | The hills of the Teifi round Lampeter: the high ground of Llanfair Clydogau and Llanycrwys, and the community of Llanybydder[[cite:" + _ALL + "]]",
     "|| Ble | Bryniau Teifi o gwmpas Llanbedr Pont Steffan: tir uchel Llanfair Clydogau a Llan-y-crwys, a chymuned Llanybydder[[cite:" + _ALL + "]]"),
    ("|| Date | Probably Bronze Age, c. 2300–800 BC (Cadw)[[cite:" + _ALL + "]]",
     "|| Dyddiad | O’r Oes Efydd yn ôl pob tebyg, tua 2300–800 CC (Cadw)[[cite:" + _ALL + "]]"),
    ("|| Tallest | Hirfaen, 16 feet (about 4.9 metres)[[cite:" + _HF + "]]",
     "|| Talaf | Yr Hirfaen, 16 troedfedd (tua 4.9 metr)[[cite:" + _HF + "]]"),
    ("|| Recorded | Samuel Rush Meyrick (1808); Samuel Lewis (1834); Cadw scheduled monument records[[cite:" + _MCE + "," + _LCE + "," + _ALL + "]]",
     "|| Cofnodwyd | Samuel Rush Meyrick (1808); Samuel Lewis (1834); cofnodion henebion cofrestredig Cadw[[cite:" + _MCE + "," + _LCE + "," + _ALL + "]]"),

    ("## Where Are Hirfaen and Pant-teg?",
     "## Ble Mae’r Hirfaen a Phant-teg?"),
    ("Hirfaen, the pin of this page, stands 3.2 miles east-south-east of Lampeter, 8.9 miles south-south-west of Tregaron and 14.9 miles north of Llandeilo. Cadw’s record names it under Llanfair Clydogau, the parish of the Clywedog streams on the east bank of the Teifi, and the list of monuments names it under Llanycrwys, the parish of St David beside the river Twrch. Meyrick and Lewis, as told below, described it under Cellan.[[cite:" + _HF + "," + _LLF + "," + _LCR + "]]",
     "Saif yr Hirfaen, pin y dudalen hon, 3.2 milltir i’r dwyrain-de-ddwyrain o Lanbedr Pont Steffan, 8.9 milltir i’r de-de-orllewin o Dregaron a 14.9 milltir i’r gogledd o Landeilo. Mae cofnod Cadw yn ei enwi dan Lanfair Clydogau, plwyf nentydd Clywedog ar lan ddwyreiniol Teifi, ac mae’r rhestr henebion yn ei enwi dan Lan-y-crwys, plwyf Dewi Sant ger afon Twrch. Disgrifiodd Meyrick a Lewis ef dan Gellan, fel yr adroddir isod.[[cite:" + _HF + "," + _LLF + "," + _LCR + "]]"),
    ("Pant-teg stands 5.7 miles to the south-west of Hirfaen. It is 4.8 miles south-south-west of Lampeter, 2.7 miles south-east of the village of Llanybydder, and 15.5 miles north-north-east of Carmarthen. Cadw names it under the community of Llanybydder.[[cite:" + _PT + "]]",
     "Saif Pant-teg 5.7 milltir i’r de-orllewin o’r Hirfaen. Mae 4.8 milltir i’r de-de-orllewin o Lanbedr Pont Steffan, 2.7 milltir i’r de-ddwyrain o bentref Llanybydder, a 15.5 milltir i’r gogledd-gogledd-ddwyrain o Gaerfyrddin. Mae Cadw yn ei enwi dan gymuned Llanybydder.[[cite:" + _PT + "]]"),
    ("Both stones stand south-east of the Teifi. At Lampeter, Samuel Lewis wrote, the river ‘here forms the boundary between the counties of Cardigan and Carmarthen’. Pant-teg stands in Llanybydder, a parish which took in, in Lewis’s words, ‘a large portion of the country between the rivers Teivy and Cothi’. Hirfaen stands up the valley, in the hills behind Llanfair Clydogau, a Cardiganshire parish ‘on the eastern bank’ of the Teifi ‘bordering on the county of Carmarthen’.[[cite:" + _LLA + "," + _LBY + "," + _LLF + "," + _ALL + "]]",
     "Saif y ddau faen i’r de-ddwyrain o Deifi. Yn Llanbedr Pont Steffan, ysgrifennodd Samuel Lewis, mae’r afon yn ffin rhwng siroedd Aberteifi a Chaerfyrddin. Saif Pant-teg yn Llanybydder, plwyf a oedd, yng ngeiriau Lewis, yn cynnwys rhan fawr o’r wlad rhwng afonydd Teifi a Chothi. Saif yr Hirfaen i fyny’r dyffryn, yn y bryniau y tu ôl i Lanfair Clydogau, plwyf yn sir Aberteifi ar lan ddwyreiniol Teifi sy’n ffinio â sir Gaerfyrddin.[[cite:" + _LLA + "," + _LBY + "," + _LLF + "," + _ALL + "]]"),

    ("## Hirfaen, the Long Stone",
     "## Yr Hirfaen, y Maen Hir"),
    ("Cadw records Hirfaen as the remains of a standing stone which probably dates to the Bronze Age, c. 2300–800 BC. It stands to a height of 16 feet, about 4.9 metres, and measures 4 feet by 3 feet, about 1.2 by 0.9 metres, square or rectangular in cross-section.[[cite:" + _HF + "]]",
     "Mae Cadw yn cofnodi’r Hirfaen fel gweddillion maen hir sydd, yn ôl pob tebyg, o’r Oes Efydd, tua 2300–800 CC. Mae’n sefyll 16 troedfedd o uchder, tua 4.9 metr, ac yn mesur 4 troedfedd wrth 3 troedfedd, tua 1.2 wrth 0.9 metr, yn sgwâr neu’n betryal ei drawstoriad.[[cite:" + _HF + "]]"),
    ("The stone grows thinner as it rises. In Cadw’s words it ‘tapers in thickness toward the top which is an uneven chisel shape’, so that the head of the stone ends in a rough blade rather than a point.[[cite:" + _HF + "]]",
     "Mae’r maen yn teneuo wrth godi. Yng ngeiriau Cadw mae’n meinhau o ran trwch tua’r brig, sydd ar ffurf cŷn anwastad, fel bod pen y maen yn gorffen mewn llafn garw yn hytrach nag mewn pigyn.[[cite:" + _HF + "]]"),
    ("The figures of 1808 and of today agree. Meyrick gave the stone as ‘sixteen feet in height above the ground’, the same height that Cadw records, and Lewis in 1834 gave it as ‘sixteen feet in height’ and ‘still standing’.[[cite:" + _MCE + "," + _LCE + "," + _HF + "]]",
     "Mae ffigurau 1808 a heddiw yn cytuno. Rhoddodd Meyrick y maen yn un droedfedd ar bymtheg o uchder uwchben y ddaear, yr un uchder ag a gofnodir gan Cadw, a rhoddodd Lewis yn 1834 ef yn un droedfedd ar bymtheg o uchder ac yn dal i sefyll.[[cite:" + _MCE + "," + _LCE + "," + _HF + "]]"),

    ("## What Does Hirfaen Gwyddog Mean?",
     "## Beth Yw Ystyr Hirfaen Gwyddog?"),
    ("The name is plain Cymraeg (Welsh). Hir means long or tall, ‘great in length, height, time or distance’, and maen is a stone; joined together, maen softens to faen, and the two words make Hirfaen, the tall stone.[[cite:" + _HIR + "," + _MAEN + "]]",
     "Cymraeg plaen yw’r enw. Ystyr hir yw mawr o ran hyd, taldra, amser neu bellter, a maen yw carreg; o’u huno, mae maen yn treiglo’n faen, ac mae’r ddau air yn gwneud Hirfaen, y maen tal.[[cite:" + _HIR + "," + _MAEN + "]]"),
    ("Meyrick wrote the full name as ‘Hir vaen gwyddog’, and Lewis as ‘Hir vaen Gwyddog’, in the old spelling where v stands for f. Meyrick gave his own English for the whole name: ‘the conspicuous colossus’.[[cite:" + _MCE + "," + _LCE + "]]",
     "Ysgrifennodd Meyrick yr enw llawn fel ‘Hir vaen gwyddog’, a Lewis fel ‘Hir vaen Gwyddog’, yn yr hen sillafu lle mae v yn sefyll am f. Rhoddodd Meyrick ei Saesneg ei hun am yr enw cyfan: ‘the conspicuous colossus’, sef y cawr amlwg.[[cite:" + _MCE + "," + _LCE + "]]"),
    ("The stone had a partner in the name as well as on the mountain. Its fallen neighbour was called Byrvaen, Byrfaen in today’s spelling: byr means short, so the two names set a short stone beside a tall one.[[cite:" + _MCE + "," + _GBY + "," + _HIR + "]]",
     "Roedd gan y maen gymar yn yr enw yn ogystal ag ar y mynydd. Byrvaen, neu Byrfaen yn y sillafu heddiw, oedd enw’i gymydog a syrthiodd: ystyr byr yw cwta, felly mae’r ddau enw’n gosod maen byr wrth ymyl un tal.[[cite:" + _MCE + "," + _GBY + "," + _HIR + "]]"),

    ("## Meyrick’s Two Great Curiosities",
     "## Dau Ryfeddod Mawr Meyrick"),
    ("Meyrick placed the stones in the parish of Cellan, on ‘the mountain south of the river Frwd’, and he wrote of them as ‘Two very great curiosities’. The first was Byrfaen, ‘which has fallen down from its upright position, and now lies on the ground, fifteen feet in length, and four in width and thickness’.[[cite:" + _MCE + "]]",
     "Gosododd Meyrick y meini ym mhlwyf Cellan, ar y mynydd i’r de o afon Ffrwd, ac ysgrifennodd amdanynt fel dau ryfeddod mawr iawn. Y cyntaf oedd y Byrfaen, a oedd wedi syrthio o’i safle unionsyth ac a orweddai ar y ddaear, pymtheg troedfedd o hyd a phedair troedfedd o led a thrwch.[[cite:" + _MCE + "]]"),
    ("The second was Hirfaen, which ‘stands upright, and is sixteen feet in height above the ground, on three sides about three feet and a quarter, and on the other about two feet and a half’. His four sides, three broad and one narrower, match the square or rectangular section that Cadw records.[[cite:" + _MCE + "," + _HF + "]]",
     "Yr ail oedd yr Hirfaen, a oedd yn sefyll yn unionsyth, un droedfedd ar bymtheg o uchder uwchben y ddaear, tua thair troedfedd a chwarter ar dair ochr a thua dwy droedfedd a hanner ar y llall. Mae ei bedair ochr, tair lydan ac un gulach, yn cyfateb i’r trawstoriad sgwâr neu betryal a gofnodir gan Cadw.[[cite:" + _MCE + "," + _HF + "]]"),
    ("Meyrick gave his own reason for the pair: ‘It is probable that these immense stones were erected to commemorate a victory’. Lewis wrote the same in 1834, that the two stones ‘are supposed to have been placed there in commemoration of some great victory’. Both readings are the writers’ own; Cadw dates the standing stone to the Bronze Age.[[cite:" + _MCE + "," + _LCE + "," + _HF + "]]",
     "Rhoddodd Meyrick ei reswm ei hun dros y pâr: yn ei farn ef, codwyd y meini anferth hyn yn ôl pob tebyg i goffáu buddugoliaeth. Ysgrifennodd Lewis yr un peth yn 1834, y tybir i’r ddau faen gael eu gosod yno i goffáu rhyw fuddugoliaeth fawr. Darlleniadau’r awduron eu hunain yw’r ddau; mae Cadw yn dyddio’r maen hir i’r Oes Efydd.[[cite:" + _MCE + "," + _LCE + "," + _HF + "]]"),

    ("## A Great Stone Called Hîr-vaen",
     "## Maen Mawr o’r Enw Hîr-vaen"),
    ("At the back of his book Meyrick printed a list headed ‘The Boundaries of this Manor are as follow’, eighteen marks from the Teifi round the hills and back to the Teifi. It begins ‘From the river Teivy, at the beginning of the parish toward Lampeter’, and passes heaps of stones on either side of ‘the road leading from Cwm Twrch to Lampeter’.[[cite:" + _MMA + "]]",
     "Yng nghefn ei lyfr argraffodd Meyrick restr o dan y pennawd ‘The Boundaries of this Manor are as follow’, sef terfynau’r faenor, deunaw nod o Deifi o gwmpas y bryniau ac yn ôl i Deifi. Mae’n dechrau o afon Teifi ar ddechrau’r plwyf tua Llanbedr Pont Steffan, ac yn mynd heibio i garneddau o gerrig ar y naill ochr a’r llall i’r ffordd o Gwm Twrch i Lanbedr.[[cite:" + _MMA + "]]"),
    ("The seventh mark is the stone itself: ‘Thence to a great stone called Hîr-vaen.’ The eighth is ‘Carreg-tair-croes’, the stone of the three crosses, and further on come ‘Byrvaen esgair bervaidd’ and ‘Maen Penvol gwallt gwyn, near the road leading from Llanyerwas to Llanvair Clywedogeu’. The names of the stones that Meyrick described in Cellan stand in the list as marks of the bounds.[[cite:" + _MMA + "," + _MCE + "]]",
     "Y seithfed nod yw’r maen ei hun: oddi yno at faen mawr o’r enw Hîr-vaen. Yr wythfed yw Carreg Tair Croes, a ymhellach ymlaen daw Byrvaen esgair bervaidd a Maen Penvol Gwallt Gwyn, ger y ffordd o Lan-y-crwys i Lanfair Clydogau. Mae enwau’r meini a ddisgrifiodd Meyrick yng Nghellan yn sefyll yn y rhestr fel nodau’r terfynau.[[cite:" + _MMA + "," + _MCE + "]]"),
    ("Carreg tair croes was cut for that work. Meyrick wrote that it was ‘placed there to mark the boundary of the parish, and for that purpose has three crosses cut on it’, and Lewis called it ‘not sepulchral, but a boundary mark’. A cross, croes, is the cross of Christ and also a cross set up as a monument.[[cite:" + _MCE + "," + _LCE + "," + _CROES + "]]",
     "Torrwyd Carreg Tair Croes ar gyfer y gwaith hwnnw. Ysgrifennodd Meyrick iddi gael ei gosod yno i nodi terfyn y plwyf, a bod tair croes wedi’u torri arni i’r diben hwnnw, a galwodd Lewis hi’n nod terfyn ac nid yn faen bedd. Croes yw croes Crist a hefyd groes a godwyd yn gofadail.[[cite:" + _MCE + "," + _LCE + "," + _CROES + "]]"),

    ("## The Stone Where Two Counties Join",
     "## Y Maen Lle Mae Dwy Sir yn Cwrdd"),
    ("Lewis wrote of a tall stone on this boundary in his account of the parish of Llanycrwys, which he gave no name there: ‘At the upper end of the common is a large stone, about five yards high, fixed upright in the ground, with the inscription “T. Singer”’.[[cite:" + _LCR + "]]",
     "Ysgrifennodd Lewis am faen tal ar y ffin hon yn ei hanes am blwyf Llan-y-crwys, heb roi enw iddo yno. Yn ei eiriau ef, ym mhen uchaf y comin mae maen mawr, tua phum llath o uchder, wedi’i osod yn unionsyth yn y ddaear, a’r arysgrif ‘T. Singer’ arno.[[cite:" + _LCR + "]]"),
    ("He weighed two uses for it, ‘as a guide to shepherds traversing the common, or as a boundary’, and chose the second, ‘as it stands precisely on the spot where the parishes of Llanycrwys and Kellan unite, and where the counties of Carmarthen and Cardigan join’.[[cite:" + _LCR + "]]",
     "Pwysodd ddau ddefnydd iddo, fel arwydd i fugeiliaid a groesai’r comin neu fel terfyn, a dewisodd yr ail, gan ei fod yn sefyll yn union ar y fan lle mae plwyfi Llan-y-crwys a Chellan yn cwrdd, a lle mae siroedd Caerfyrddin ac Aberteifi’n cyffwrdd.[[cite:" + _LCR + "]]"),
    ("Five yards is fifteen feet. Between Lewis’s account of Llanycrwys and Meyrick’s list of bounds, the tall stones of these hills marked the bounds of the land: the meeting of Cellan and Llanycrwys, the edge of the parish, and the line of a manor.[[cite:" + _LCR + "," + _LCE + "," + _MMA + "]]",
     "Pymtheg troedfedd yw pum llath. Rhwng hanes Lewis am Lan-y-crwys a rhestr derfynau Meyrick, roedd meini tal y bryniau hyn yn nodi terfynau’r tir: y man lle mae Cellan a Llan-y-crwys yn cwrdd, ymyl y plwyf, a llinell maenor.[[cite:" + _LCR + "," + _LCE + "," + _MMA + "]]"),

    ("## The Graves on the Mountain of the Frwd",
     "## Y Beddau ar Fynydd y Ffrwd"),
    ("Hirfaen does not stand alone in the old accounts. Lewis wrote that Cellan ‘is remarkable for the number of intrenchments, kistvaens, carneddau, and monumental stones comprised within its limits’, and in his account of Cardiganshire he added that on these mountains ‘there are several single stones of great magnitude, only one or two of which, however, now retain their originally erect position’.[[cite:" + _LCE + "," + _LCD + "]]",
     "Nid yw’r Hirfaen yn sefyll ar ei ben ei hun yn yr hen hanesion. Ysgrifennodd Lewis fod Cellan yn nodedig am nifer y gwersyllfeydd, y cistfeini, y carneddau a’r meini coffa o fewn ei ffiniau, ac yn ei hanes am sir Aberteifi ychwanegodd fod ar y mynyddoedd hyn sawl maen unigol o faint mawr, er mai dim ond un neu ddau ohonynt sy’n dal yn eu safle unionsyth gwreiddiol.[[cite:" + _LCE + "," + _LCD + "]]"),
    ("Meyrick looked inside some of the graves. On the mountain north of the Frwd were two cistvaens called beddau, graves, and on the mountain to the south two more, one of them called Bedd y vorwyn, the maiden’s grave. ‘All these I had opened, and all appeared the same,’ he wrote.[[cite:" + _MCE + "]]",
     "Edrychodd Meyrick y tu mewn i rai o’r beddau. Ar y mynydd i’r gogledd o’r Ffrwd roedd dwy gistfaen o’r enw beddau, ac ar y mynydd i’r de ddwy arall, ac un ohonynt o’r enw Bedd y Forwyn. Yn ei eiriau ef, fe’u hagorwyd i gyd ar ei gais, ac roeddynt i gyd yr un fath.[[cite:" + _MCE + "]]"),
    ("Each was oblong, of four stones set in the middle of a little mound of earth and stones. Under a layer of gravel and a thin layer of sand he found ‘burnt ashes, of bones and wood lying on a bed of clay which had been laid on the rock’. Each grave was about three feet deep, and from two and a half to four feet long.[[cite:" + _MCE + "]]",
     "Roedd pob un yn hirgul, o bedwar maen wedi’u gosod yng nghanol twmpath bach o bridd a cherrig. O dan haen o raean a haen denau o dywod cafodd ludw llosg o esgyrn a choed yn gorwedd ar wely o glai a osodwyd ar y graig. Roedd pob bedd tua thair troedfedd o ddyfnder, a rhwng dwy droedfedd a hanner a phedair troedfedd o hyd.[[cite:" + _MCE + "]]"),
    ("The mountain held greater monuments too. Meyrick described Llech Cynon, ‘an immense stone, eleven yards in diameter’, on a circular mound with a moat, which he took for the grave of a man named Cynon, who gave his name to the stream Frwd Cynon. He counted ‘A very great number of the carnau’, with two very large cairns on a high mountain near the road from Llanfair to Llanycrwys and another group called Tair Carnau; he took them for the graves of heroes who fell on the spot.[[cite:" + _MCE + "]]",
     "Roedd henebion mwy ar y mynydd hefyd. Disgrifiodd Meyrick Llech Cynon, maen anferth un llath ar ddeg ar ei draws, ar dwmpath crwn â ffos o’i amgylch, a gymerai ef yn fedd gŵr o’r enw Cynon, a roddodd ei enw i’r nant Ffrwd Cynon. Cyfrifodd nifer mawr iawn o garnau, gyda dwy garnedd fawr iawn ar fynydd uchel ger y ffordd o Lanfair i Lan-y-crwys a grŵp arall o’r enw Tair Carnau; fe’u cymerai’n feddau arwyr a gwympodd yn y fan.[[cite:" + _MCE + "]]"),
    ("Near the same road lay Maen y Prenvol, also called Maen Penvol gwallt gwyn, sixteen feet long, lying on its edge on a moated mound flattened at the top, with another stone ‘eight feet high above the ground’ standing about two yards from it.[[cite:" + _MCE + "]]",
     "Ger yr un ffordd gorweddai Maen y Prenfol, a elwid hefyd yn Faen Penfol Gwallt Gwyn, un droedfedd ar bymtheg o hyd, yn gorwedd ar ei ymyl ar dwmpath gwastad ei ben â ffos o’i amgylch, a maen arall wyth troedfedd o uchder uwchben y ddaear yn sefyll tua dwy lath oddi wrtho.[[cite:" + _MCE + "]]"),
    ("Lewis named three entrenchments in Cellan, one on a hill above the Frwd called Gaer Morrice, and he gave the parish a scholar of its own: the Rev. Moses Williams, who took a share in Dr Wotton’s edition of the laws of Hywel Dda, ‘was a native of this place’.[[cite:" + _LCE + "]]",
     "Enwodd Lewis dair gwersyllfa yng Nghellan, un ar fryn uwchben y Ffrwd o’r enw Gaer Morrice, a rhoddodd i’r plwyf ysgolhaig o’i eiddo’i hun: roedd y Parch. Moses Williams, a gymerodd ran yn argraffiad Dr Wotton o gyfreithiau Hywel Dda, yn frodor o’r lle.[[cite:" + _LCE + "]]"),

    ("## The Roman Road Over the Hills",
     "## Y Ffordd Rufeinig dros y Bryniau"),
    ("These hills were crossed in Roman times as well. Lewis wrote that a branch of the Roman road could ‘yet be traced in many places, crossing the Teivy at the village of Llanvair, above Lampeter, and ascending, immediately beyond it, the mountains in the parish of Kellan’, on its way to the station at Llanfair-ar-y-bryn in Carmarthenshire.[[cite:" + _LCD + "]]",
     "Croeswyd y bryniau hyn yn oes y Rhufeiniaid hefyd. Ysgrifennodd Lewis fod modd olrhain cangen o’r ffordd Rufeinig mewn llawer man, yn croesi Teifi ym mhentref Llanfair, uwchben Llanbedr Pont Steffan, ac yn dringo’n syth wedyn fynyddoedd plwyf Cellan, ar ei ffordd i’r orsaf yn Llanfair-ar-y-bryn yn sir Gaerfyrddin.[[cite:" + _LCD + "]]"),
    ("In Cellan, Lewis traced it ‘from the banks of the Teivy to the mountains which form the line of boundary’ between the two counties. In Llanycrwys he gave its name: ‘The Roman road called Sarn Helen’, which, according to Sir Richard Colt Hoare, passed through the parish to the left of the church and ‘is discoverable at two places near the small river Twrch’.[[cite:" + _LCE + "," + _LCR + "]]",
     "Yng Nghellan, olrheiniodd Lewis hi o lannau Teifi i’r mynyddoedd sy’n ffurfio’r ffin rhwng y ddwy sir. Yn Llan-y-crwys rhoddodd ei henw: y ffordd Rufeinig a elwir Sarn Helen, a aeth, yn ôl Syr Richard Colt Hoare, drwy’r plwyf i’r chwith o’r eglwys, ac sydd i’w gweld mewn dau le ger afon fach Twrch.[[cite:" + _LCE + "," + _LCR + "]]"),
    ("On the Cellan mountains Meyrick saw the vestiges of the branch of the Roman road that ran from Llanio into the parish of Caeo. Over the Twrch lies Caeo, where, Lewis wrote, ‘The rivers Cothy and Twrch unite’, and where the remains of the old Gogofau mines at Cwm Cothi were ‘supposed to have been worked by the Romans’. They are the Dolaucothi gold mines by Pumsaint, the only Roman gold mine known in Britain.[[cite:" + _MCE + "," + _LCA + "," + _DOL + "]]",
     "Ar fynyddoedd Cellan gwelodd Meyrick olion y gangen o’r ffordd Rufeinig a redai o Lanio i blwyf Caeo. Dros y Twrch mae Caeo, lle mae afonydd Cothi a Thwrch yn uno, yn ôl Lewis, a lle y tybid bod olion hen fwyngloddiau’r Ogofau yng Nghwm Cothi wedi’u gweithio gan y Rhufeiniaid. Mwyngloddiau aur Dolaucothi ger Pumsaint ydynt, yr unig gloddfa aur Rufeinig hysbys ym Mhrydain.[[cite:" + _MCE + "," + _LCA + "," + _DOL + "]]"),

    ("## Pant-teg Above Llanybydder",
     "## Pant-teg uwchben Llanybydder"),
    ("South-west of Hirfaen, Pant-teg is recorded by Cadw as the remains of a standing stone which probably dates to the Bronze Age, c. 2300–800 BC. It is ‘a large tapering upright stone that measures 2m by 0.8m and stands to a height of over 3m’.[[cite:" + _PT + "]]",
     "I’r de-orllewin o’r Hirfaen, mae Cadw yn cofnodi Pant-teg fel gweddillion maen hir sydd, yn ôl pob tebyg, o’r Oes Efydd, tua 2300–800 CC. Maen unionsyth mawr ydyw sy’n meinhau tua’r brig, yn mesur 2 fetr wrth 0.8 metr ac yn sefyll dros 3 metr o uchder.[[cite:" + _PT + "]]"),
    ("Like Hirfaen it narrows as it rises, and it is broad on one face and slim on the other: 2 metres across against 0.8 metres deep, a long blade of stone set on end.[[cite:" + _PT + "," + _HF + "]]",
     "Fel yr Hirfaen mae’n culhau wrth godi, ac mae’n llydan ar un wyneb ac yn fain ar y llall: 2 fetr ar draws yn erbyn 0.8 metr o ddyfnder, llafn hir o garreg wedi’i gosod ar ei phen.[[cite:" + _PT + "," + _HF + "]]"),
    ("Its name joins two Cymraeg words. Pant is a hollow or a valley, and teg means fair, beautiful or pleasant; Pant-teg is the fair hollow.[[cite:" + _PANT + "," + _GTE + "]]",
     "Mae ei enw’n uno dau air Cymraeg. Pant yw ceudod, pantle neu ddyffryn, ac ystyr teg yw prydferth, hardd neu ddymunol; Pant-teg yw’r pant hardd.[[cite:" + _PANT + "," + _GTE + "]]"),
    ("Lewis described the parish of Llanybydder as ‘an extensive parish, containing nearly ten thousand acres’, taking in ‘a large portion of the country between the rivers Teivy and Cothi’. A ridge of high ground crossed it from east to west, ‘from which numerous streams descend towards the north into the Teivy, and southward into the Cothi’.[[cite:" + _LBY + "]]",
     "Disgrifiodd Lewis blwyf Llanybydder fel plwyf eang yn cynnwys bron i ddeng mil o erwau, gan gynnwys rhan fawr o’r wlad rhwng afonydd Teifi a Chothi. Croesai cefnen o dir uchel ef o’r dwyrain i’r gorllewin, ac oddi arni disgynnai nentydd lawer tua’r gogledd i Deifi a thua’r de i Gothi.[[cite:" + _LBY + "]]"),
    ("On that high common the parish kept monuments of its own: ‘A road from Llansawyl to Llandyssul crosses this common, on which several carnau and monumental stones are visible.’ Lewis named none of them, and Pant-teg is the stone of the community that Cadw protects today.[[cite:" + _LBY + "," + _PT + "]]",
     "Ar y comin uchel hwnnw roedd gan y plwyf ei henebion ei hun: yn ôl Lewis, mae ffordd o Lansawel i Landysul yn croesi’r comin, lle gwelir sawl carn a maen coffa. Nid enwodd Lewis yr un ohonynt, a Phant-teg yw maen y gymuned y mae Cadw yn ei warchod heddiw.[[cite:" + _LBY + "," + _PT + "]]"),
    ("The village below stands on the Teifi, ‘which is here crossed by a bridge’, and in Lewis’s day it held fairs on 21 June, 17 July and on 1 and 21 November. Its church is dedicated to St Peter, and about half a mile south-west of it Lewis noted ‘an encampment, crowning a conical hill of considerable elevation’, which he gave as ‘supposed to be of Roman construction’.[[cite:" + _LBY + "]]",
     "Saif y pentref islaw ar lan Teifi, a phont yn ei chroesi yma, ac yn nyddiau Lewis cynhelid ffeiriau yno ar 21 Mehefin, 17 Gorffennaf ac ar 1 a 21 Tachwedd. Mae ei eglwys wedi’i chyflwyno i Bedr Sant, a thua hanner milltir i’r de-orllewin ohoni nododd Lewis wersyllfa ar ben bryn conigol go uchel, y tybid, meddai, ei bod o waith Rhufeinig.[[cite:" + _LBY + "]]"),

    ("## Lampeter and the Vale of the Teifi",
     "## Llanbedr Pont Steffan a Dyffryn Teifi"),
    ("Lampeter, Llanbedr Pont Steffan, is the town of this stretch of the valley, 3.2 miles from Hirfaen and 4.8 miles from Pant-teg. ‘The name signifies the church of St. Peter’, Lewis wrote, and ‘the men of Llan-Bedr’ were ‘repeatedly mentioned in terms of distinction in the Welsh Chronicle’. In his day the town had gained the College of St David, begun on 12 August 1822 and opened to students on 1 March 1827.[[cite:" + _LLA + "]]",
     "Llanbedr Pont Steffan yw tref y rhan hon o’r dyffryn, 3.2 milltir o’r Hirfaen a 4.8 milltir o Bant-teg. Ystyr yr enw yw eglwys Bedr Sant, ysgrifennodd Lewis, ac enwir gwŷr Llanbedr dro ar ôl tro gyda chlod yng Nghronicl Cymru. Yn ei ddydd ef roedd y dref wedi cael Coleg Dewi Sant, a ddechreuwyd ar 12 Awst 1822 ac a agorwyd i fyfyrwyr ar 1 Mawrth 1827.[[cite:" + _LLA + "]]"),
    ("Upstream of Lampeter lies Llanfair Clydogau. Meyrick wrote that the parish was named ‘from the three rivers Clywedogau, Clywedog ucha, Issa and Canol, which receive their names from their impetuosity’. In his account of the Teifi he set them out from north to south: ‘Clywedog issa, or lower Clywedog; the next is Clywedog ganol, or middle Clywedog; and the third Clywedog ucha, or upper Clywedog’, all flowing from the east.[[cite:" + _MLF + "," + _MCL + "]]",
     "I fyny’r afon o Lanbedr Pont Steffan mae Llanfair Clydogau. Ysgrifennodd Meyrick fod y plwyf wedi’i enwi ar ôl y tair afon Clywedogau, Clywedog Uchaf, Isaf a Chanol, sy’n cael eu henwau o’u ffyrnigrwydd. Yn ei hanes am Deifi gosododd hwy o’r gogledd i’r de: Clywedog Isaf, yna Clywedog Ganol, a’r drydedd Clywedog Uchaf, i gyd yn llifo o’r dwyrain.[[cite:" + _MLF + "," + _MCL + "]]"),
    ("The parish lay ‘in the upper part of the Vale of Teivy, and on the eastern bank of that river’, Lewis wrote, ‘bordering on the county of Carmarthen’. Its wealth lay under the hills: a lead mine ‘containing a considerable proportion of silver’, worked at a depth of two hundred and fifty feet, where each ton of ore yielded on average ‘from seventy-five to eighty ounces of pure silver’. On the hills of the parish, he added, ‘are the remains of ancient earthworks’.[[cite:" + _LLF + "]]",
     "Roedd y plwyf yn rhan uchaf Dyffryn Teifi, ar lan ddwyreiniol yr afon, ysgrifennodd Lewis, yn ffinio â sir Gaerfyrddin. Roedd ei gyfoeth o dan y bryniau: mwynglawdd plwm ac ynddo gyfran sylweddol o arian, wedi’i weithio ar ddyfnder o ddau gant a hanner o droedfeddi, lle rhoddai pob tunnell o fwyn ar gyfartaledd rhwng saith deg pump ac wyth deg owns o arian pur. Ar fryniau’r plwyf, ychwanegodd, mae olion hen wrthgloddiau.[[cite:" + _LLF + "]]"),

    ("## The Standing Stones of the Teifi Country",
     "## Meini Hirion Gwlad Teifi"),
    ("Hirfaen and Pant-teg belong to the great family of standing stones raised across Wales in the Bronze Age. Their nearest scheduled kin up the Teifi are the stones of the Ceredigion uplands: Cefn Cnwcheithinog, on its ridge above Llanddewi Brefi, stands 8.4 miles east-north-east of Hirfaen, and is told with three others on its own page.[[cite:" + _CC + "," + _ALL + "]]",
     "Mae’r Hirfaen a Phant-teg yn perthyn i deulu mawr y meini hirion a godwyd ar draws Cymru yn yr Oes Efydd. Eu perthnasau cofrestredig agosaf i fyny Teifi yw meini ucheldir Ceredigion: saif Cefn Cnwcheithinog, ar ei grib uwchben Llanddewi Brefi, 8.4 milltir i’r dwyrain-gogledd-ddwyrain o’r Hirfaen, ac fe’i hadroddir gyda thri arall ar ei dudalen ei hun.[[cite:" + _CC + "," + _ALL + "]]"),
    ("To the south, in the hills of Carmarthenshire, stand the stones of Cilycwm and Mynydd Mallaen, and to the west the cromlechs and standing stones of Cynwyl Elfed and Llangeler, each group told on its own page.[[cite:" + _ALL + "]]",
     "I’r de, ym mryniau sir Gaerfyrddin, saif meini Cil-y-cwm a Mynydd Mallaen, ac i’r gorllewin gromlechi a meini hirion Cynwyl Elfed a Llangeler, pob grŵp wedi’i adrodd ar ei dudalen ei hun.[[cite:" + _ALL + "]]"),
    ("Hirfaen is the tall stone of the boundary hills, sixteen feet high in Meyrick’s day and in Cadw’s, named in a manor’s bounds beside the stone of the three crosses, and set among the graves, cairns and fallen stones of the mountain south of the Frwd. Pant-teg rises to the south-west in Llanybydder, the parish between the Teifi and the Cothi. Raised by the people of the Bronze Age, both stones still stand in the Teifi country, where the Cymry farmed the hills, mined lead and silver under them, and kept their bounds by the stones.[[cite:" + _HF + "," + _PT + "," + _MCE + "," + _MMA + "," + _LCE + "," + _LBY + "]]",
     "Yr Hirfaen yw maen tal bryniau’r ffin, un droedfedd ar bymtheg o uchder yn nyddiau Meyrick ac yn nyddiau Cadw, wedi’i enwi yn nherfynau maenor wrth ymyl carreg y tair croes, ac wedi’i osod ymysg beddau, carneddau a meini syrthiedig y mynydd i’r de o’r Ffrwd. Cwyd Pant-teg i’r de-orllewin yn Llanybydder, y plwyf rhwng Teifi a Chothi. Fe’u codwyd gan bobl yr Oes Efydd, ac mae’r ddau faen yn dal i sefyll yng ngwlad Teifi, lle bu’r Cymry’n ffermio’r bryniau, yn cloddio plwm ac arian odanynt, ac yn cadw eu terfynau wrth y meini.[[cite:" + _HF + "," + _PT + "," + _MCE + "," + _MMA + "," + _LCE + "," + _LBY + "]]"),

    ("-> town-lampeter.html | The Town of Lampeter",
     "-> town-lampeter.html | Tref Llanbedr Pont Steffan"),
    ("-> town-llanybydder.html | Llanybydder",
     "-> town-llanybydder.html | Llanybydder (pentref)"),
    ("-> place-lampeter-castle.html | Lampeter Castle",
     "-> place-lampeter-castle.html | Castell Llanbedr Pont Steffan"),
    ("-> place-st-davids-college-lampeter.html | St David’s College, Lampeter",
     "-> place-st-davids-college-lampeter.html | Coleg Dewi Sant, Llanbedr Pont Steffan"),
    ("-> event-sarn-helen.html | Sarn Helen",
     "-> event-sarn-helen.html | Sarn Helen (y ffordd Rufeinig)"),
    ("-> place-dolaucothi.html | Dolaucothi Gold Mines",
     "-> place-dolaucothi.html | Mwyngloddiau Aur Dolaucothi"),
    ("-> town-pumsaint.html | Pumsaint",
     "-> town-pumsaint.html | Pumsaint (pentref)"),
    ("-> place-standing-stones-of-tregaron-and-the-ceredigion-uplands.html | The Standing Stones of Tregaron and the Ceredigion Uplands",
     "-> place-standing-stones-of-tregaron-and-the-ceredigion-uplands.html | Meini Hirion Tregaron a Bryniau Ceredigion"),
    ("-> place-standing-stones-of-cilycwm-and-mynydd-mallaen.html | The Standing Stones of Cilycwm and Mynydd Mallaen",
     "-> place-standing-stones-of-cilycwm-and-mynydd-mallaen.html | Meini Hirion Cil-y-cwm a Mynydd Mallaen"),
    ("-> place-stones-of-cynwyl-elfed-and-llangeler.html | The Cromlechs and Standing Stones of Cynwyl Elfed and Llangeler",
     "-> place-stones-of-cynwyl-elfed-and-llangeler.html | Cromlechi a Meini Hirion Cynwyl Elfed a Llangeler"),
    ("-> story-stones.html | The Standing Stones of Wales",
     "-> story-stones.html | Meini Hirion Cymru"),
])

PLACES = [
    ("hirfaen-and-the-standing-stones-of-the-teifi", "Hirfaen and the Standing Stones of the Teifi", "Hirfaen a Meini Hirion Dyffryn Teifi", "ancient", 52.09932, -4.00936,
     "Bronze Age", "stone", "",
     "Two Bronze Age standing stones of the Teifi country round Lampeter: Hirfaen, sixteen feet tall on the boundary hills above Llanfair Clydogau and Llanycrwys, and Pant-teg above Llanybydder.",
     "Dau faen hir o’r Oes Efydd yng ngwlad Teifi o gwmpas Llanbedr Pont Steffan: yr Hirfaen, un droedfedd ar bymtheg o uchder ar fryniau’r ffin uwchben Llanfair Clydogau a Llan-y-crwys, a Phant-teg uwchben Llanybydder."),
]

PHOTOS = {
 'hirfaen-and-the-standing-stones-of-the-teifi': ('Standing Stone - Carreg Hirfaen - Hirvaen Gwyddog - geograph.org.uk - 8227602.jpg', 'Hirfaen, the tall pillar in the far field, on the hill above the Teifi', 'Hirfaen, y piler tal yn y cae pellaf, ar y bryn uwchben Teifi', 'thejackrustles, CC BY-SA 2.0'),
}
