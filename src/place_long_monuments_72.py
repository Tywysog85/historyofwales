"""The fuller place pages, monuments of Wales, batch 33, part 72 (src/place_long.py explains the format; it takes every
file's LONG, whatever its era): ONE shared page for four scheduled standing-stone monuments of the lower Taf country
in Carmarthenshire: Delacorse Uchaf Standing Stone, Laugharne Township (CM310), Lower Court Standing Stone, St Clears
(CM146), Meini Llwydion Group of Standing Stones, Llangynog (CM054), and Trefenty Standing Stone, St Clears (CM145).
Page id "standing-stones-of-st-clears-laugharne-and-llangynog", pinned at Meini Llwydion.
Written from Cadw's scheduled-monument records (Cadw's text as reproduced by AncientMonuments.uk under the Open
Government Licence; taken from /tmp/mon/research/night33.md because Cadw, Coflein and AncientMonuments.uk are blocked
from the cloud) and Samuel Lewis, A Topographical Dictionary of Wales (London, 1834), read on the Internet Archive:
vol. 1, 'Clears, St. (St. Clare's)', and vol. 2, 'Laugharne, otherwise Talycharn', 'Llangunnock (Llan-Gynog)' and
'Llanvihangel Abercowin (Llan-Vihangel-Aber-Cywyn)'.
Reused keys: g03-brut-laugharne (Brut y Tywysogion, 1172 and 1215); cf-gwar-cadw-laugharne (Cadw, Laugharne Castle);
m01-cadw-twlc (Twlc y Filiast); m07-cadw-meini and m07-cadw-maenllwyd (Llansteffan and Llangain page); m06-cadw-llwydion
(Cerrig Llwydion, Cynwyl Elfed); m58-davies-intro (Ellis Davies on the name llwyd); m16-gpc-maen (Geiriadur Prifysgol
Cymru, maen).
Care taken: Cadw's "probably" stays for every date; no alignment, purpose, dig or find is claimed for any stone (none of
the four records carries Cadw's "religious or ceremonial" line). The Meini Llwydion of Llangynog are standing stones and
are NOT the Meini Llwydion burial chamber of Llangain (CM057), which is told on its own page. A stone pair at 'Gors,
Llangynog' seen only in a lending-library snippet (Burl) is not used. Lewis's account of the name of St Clears is left
out (it differs from the site's town page); only his Banc y Bailey mound is given, as his. Lewis's Laugharne entry
says Henry II was entertained in the castle; the Brut's own words ('on the road, at Talacharn') are used instead.
Lewis's distances (Llangunnock 7 miles from Carmarthen; Llanvihangel Abercowin 2½ miles from St Clears) are given as his.
Distances from lat/lon (Cadw: Delacorse Uchaf 51.77826,-4.45483; Lower Court 51.80663,-4.45583; Meini Llwydion 51.79878,
-4.44581; Trefenty 51.79577,-4.45987; site lists: St Clears 51.8180,-4.4990; Laugharne Castle 51.7688,-4.4628;
Twlc y Filiast 51.8188,-4.41243): Meini Llwydion to Lower Court 0.7 miles NW; to Trefenty 0.6 miles WSW; to Delacorse
Uchaf 1.5 miles SSW; to Twlc y Filiast 2.0 miles NE; to Laugharne Castle 2.2 miles SSW; Meini Llwydion 2.6 miles ESE of
St Clears; Lower Court 2.0 miles ESE of St Clears, 0.8 miles NNE of Trefenty, 2.0 miles N of Delacorse Uchaf, 2.0 miles
WSW of Twlc y Filiast; Trefenty 2.3 miles SE of St Clears, 1.2 miles N of Delacorse Uchaf, 1.9 miles N of Laugharne
Castle; Delacorse Uchaf 0.7 miles NNE of Laugharne Castle, 3.3 miles SE of St Clears.
House rules (EDITORIAL.md): Britons and Cymry; Cymraeg and the Cymry on English pages; miles, metres only for sizes
and heights; the site speaks as "I" and never says how "I" feels; no opening times or prices. New sources have the
prefix m72-. No Wikipedia.
Each page is written as (English, Cymraeg) pairs, so the two languages always pair up line by line.
"""
from person_long_common import src

LONG, CITES = {}, {}

_CADW = ("Cadw’s scheduled-monument record (Open Government Licence), as reproduced by AncientMonuments.uk",
         "Cofnod heneb gofrestredig Cadw (Trwydded Llywodraeth Agored), fel y’i hatgynhyrchir gan AncientMonuments.uk")
_IA = "https://archive.org/details/"
_AM = "https://ancientmonuments.uk/"
_LWBY = ("Samuel Lewis (scan on the Internet Archive)", "Samuel Lewis (sgan ar yr Internet Archive)")

_DC = "m72-cadw-delacorse"
_LC = "m72-cadw-lowercourt"
_ML = "m72-cadw-llwydion"
_TF = "m72-cadw-trefenty"
_LSC = "m72-lewis-stclears"
_LLA = "m72-lewis-laugharne"
_LLG = "m72-lewis-llangunnock"
_LAB = "m72-lewis-abercowin"
_BRUT = "g03-brut-laugharne"
_CLC = "cf-gwar-cadw-laugharne"
_TW = "m01-cadw-twlc"
_MLT = "m07-cadw-meini"
_MLL = "m07-cadw-maenllwyd"
_CLW = "m06-cadw-llwydion"
_DAV = "m58-davies-intro"
_MAEN = "m16-gpc-maen"
_ALL = _DC + "," + _LC + "," + _ML + "," + _TF


def _page(pairs):
    return dict(en=[a for a, b in pairs], cy=[b for a, b in pairs])


# ---------- the sources ----------
CITES[_DC] = src(
    "Cadw: CM310", "Cadw: CM310", "Delacorse Uchaf Standing Stone, Laugharne Township, scheduled monument CM310", *_CADW,
    "Cadw’s description: the remains of a standing stone, which probably dates to the Bronze Age (c. 2300–800 BC) and measures 1.2 m high, 1.6 m wide and 0.20 m thick, with the longer axis aligned north-west to south-east.",
    "Disgrifiad Cadw: gweddillion maen hir, o’r Oes Efydd yn ôl pob tebyg (tua 2300–800 CC), sy’n mesur 1.2 m o uchder, 1.6 m o led a 0.20 m o drwch, a’i echel hir yn rhedeg o’r gogledd-orllewin i’r de-ddwyrain.",
    url=_AM + "129342-delacorse-uchaf-standing-stone-laugharne-township")
CITES[_LC] = src(
    "Cadw: CM146", "Cadw: CM146", "Lower Court Standing Stone, St Clears, scheduled monument CM146", *_CADW,
    "Cadw’s description: the remains of a standing stone, which probably dates to the Bronze Age (c. 2300–800 BC). The stone is semi-recumbent, leaning to the west; it measures 2.5 m long, 2 m wide and 1.5 m deep and has an irregularly shaped cross section.",
    "Disgrifiad Cadw: gweddillion maen hir, o’r Oes Efydd yn ôl pob tebyg (tua 2300–800 CC). Mae’r maen yn lled-orweddog, yn pwyso tua’r gorllewin; mae’n mesur 2.5 m o hyd, 2 m o led ac 1.5 m o ddyfnder, ac mae ei drawstoriad o siâp afreolaidd.",
    url=_AM + "130387-lower-court-standing-stone-st-clears")
CITES[_ML] = src(
    "Cadw: CM054", "Cadw: CM054", "Meini Llwydion Group of Standing Stones, Llangynog, scheduled monument CM054", *_CADW,
    "Cadw’s description: the remains of a pair of standing stones, which probably date to the Bronze Age (c. 2300–800 BC). The north-eastern stone measures 1.7 m high, 1 m wide and 0.8 m deep and is triangular in cross section, rising to a pointed top; the south-western stone is an irregular boulder, now recumbent, measuring 2.5 m long with a cross section of c. 1.6 by 1.6 m.",
    "Disgrifiad Cadw: gweddillion pâr o feini hirion, o’r Oes Efydd yn ôl pob tebyg (tua 2300–800 CC). Mae’r maen gogledd-ddwyreiniol yn 1.7 m o uchder, 1 m o led a 0.8 m o ddyfnder, yn drionglog ei drawstoriad ac yn codi i frig pigfain; clogfaen afreolaidd yw’r maen de-orllewinol, yn gorwedd erbyn hyn, 2.5 m o hyd a’i drawstoriad tua 1.6 wrth 1.6 m.",
    url=_AM + "130477-meini-llwydion-group-of-standing-stones-llangynog")
CITES[_TF] = src(
    "Cadw: CM145", "Cadw: CM145", "Trefenty Standing Stone, St Clears, scheduled monument CM145", *_CADW,
    "Cadw’s description: the remains of a standing stone, which probably dates to the Bronze Age (c. 2300–800 BC). The stone measures 1.3 m high, 1.4 m wide and 1 m deep and has an irregularly shaped cross section and a bluntly pointed top.",
    "Disgrifiad Cadw: gweddillion maen hir, o’r Oes Efydd yn ôl pob tebyg (tua 2300–800 CC). Mae’r maen yn 1.3 m o uchder, 1.4 m o led ac 1 m o ddyfnder, ac mae ei drawstoriad o siâp afreolaidd a’i frig yn bŵl ac yn bigfain.",
    url=_AM + "131839-trefenty-standing-stone-st-clears")
CITES[_LSC] = src(
    "Lewis, 1834: St Clears", "Lewis, 1834: Sanclêr",
    "Samuel Lewis, A Topographical Dictionary of Wales, vol. 1 (London, 1834), ‘Clears, St. (St. Clare’s)’", *_LWBY,
    "A parish in the higher division of the hundred of Derllys, on the road from Carmarthen to Haverfordwest, 9 miles west by south of Carmarthen, with 1083 inhabitants. ‘Soon after the Norman invasion of this portion of the principality, a castle was erected here by some of the conquerors, the ruins of which are noticed by Leland, who wrote in the time of Henry VIII., but have since entirely disappeared’; it ‘was taken and partially demolished by Llewelyn ab Iorwerth, Prince of North Wales, in the year 1215’; ‘A small Cluniac priory, for a prior and two monks, was founded here before 1291, as a cell to the monastery of St. Martin de Campis at Paris’. ‘The town is situated at the confluence of the Guinning with the Taf, which discharge their united waters into the bay of Carmarthen, at the small town of Laugharne, a few miles to the south’. ‘The surrounding district is highly productive of corn and butter’; ‘During the year 1830, four thousand five hundred quarters of grain, and about one hundred tons of butter, were shipped from this small port’. ‘The tumulus mentioned as being considered the place of meeting of the bards is now called Banc y Bailey, and is stated also to have been the site of the castle’.",
    "Plwyf yn rhaniad uchaf cantref Derllys, ar y ffordd o Gaerfyrddin i Hwlffordd, 9 milltir i’r gorllewin wrth y de o Gaerfyrddin, â 1083 o drigolion. Yn fuan wedi’r goresgyniad Normanaidd ar y rhan hon o’r dywysogaeth codwyd castell yma gan rai o’r goresgynwyr; nododd Leland, a ysgrifennai yn oes Harri VIII, ei adfeilion, ond maent wedi diflannu’n llwyr ers hynny; fe’i cipiwyd a’i chwalu’n rhannol gan Lywelyn ab Iorwerth, Tywysog Gogledd Cymru, yn 1215; sefydlwyd priordy Clwniacaidd bychan, i brior a dau fynach, yma cyn 1291, yn gell i fynachlog St Martin des Champs ym Mharis. Saif y dref lle mae Cynin yn cwrdd â Thaf, sy’n arllwys eu dyfroedd ynghyd i fae Caerfyrddin wrth dref fechan Talacharn, ychydig filltiroedd i’r de. Mae’r ardal o gwmpas yn cynhyrchu llawer o ŷd ac ymenyn; yn ystod 1830 cludwyd pedair mil a phum cant o chwarteri o rawn a thua chant tunnell o ymenyn o’r porthladd bychan hwn. Gelwir y twmpath a ystyrid yn fan cyfarfod y beirdd yn Banc y Beili erbyn hyn, a dywedir hefyd mai yno y safai’r castell.",
    url=_IA + "topographicaldic11lewi")
CITES[_LLA] = src(
    "Lewis, 1834: Laugharne", "Lewis, 1834: Talacharn",
    "Samuel Lewis, A Topographical Dictionary of Wales, vol. 2 (London, 1834), ‘Laugharne, otherwise Talycharn’", *_LWBY,
    "An incorporated sea-port and market town, and a parish, in the higher division of the hundred of Derllys, 12½ miles south-west of Carmarthen, with 2020 inhabitants, ‘of which number, 1423 are in the township of Laugharne, and the remainder in the rest of the parish’. ‘The ancient British name of this place, Talycharn, or Talycoran’ is ‘supposed to have originated in its situation above the mouth of the river Coran, which here falls into the Taf, near the influx of the latter river into Carmarthen bay, from which circumstance also it is not unfrequently called in the Welsh histories Abercoran’. ‘Henry II., on his return from a fruitless expedition into Ireland, in 1172, passed through this place, where he was met by Rhys ab Grufydd’. The castle was rebuilt by Sir Guido de Brian, who ‘procured for the town a charter of incorporation, with many valuable privileges, conferring on the burgesses an extensive grant of land, of which they still retain possession’. The port’s trade is ‘principally confined to the exportation of butter and corn, which it shares with St. Clear’s’. ‘The parish, which is divided into two portions, called respectively the Town hamlet and the Parish, each separately maintaining its own poor, comprises a large tract of arable and pasture land’. Miss Theodosia Laugharne left an annuity ‘afterwards to be assigned to the maintenance of a school in the parish of Llangunnock’.",
    "Porthladd corfforedig a thref farchnad, a phlwyf, yn rhaniad uchaf cantref Derllys, 12½ milltir i’r de-orllewin o Gaerfyrddin, â 2020 o drigolion, 1423 ohonynt yn nhrefgordd Talacharn a’r gweddill yng ngweddill y plwyf. Tybir bod yr hen enw Brythonig, Talycharn neu Talycoran, yn dod o’i safle uwchlaw aber afon Coran, sy’n llifo yma i Daf ger lle mae Taf yn llifo i fae Caerfyrddin, ac am hynny fe’i gelwir yn aml yn hanesion Cymru yn Abercoran. Yn 1172 aeth Harri II drwy’r lle ar ei ffordd yn ôl o ymgyrch ofer yn Iwerddon, a chyfarfu Rhys ap Gruffudd ag ef yno. Ailgodwyd y castell gan Syr Guido de Brian, a gafodd i’r dref siarter corffori, â llawer o freintiau gwerthfawr, gan roi i’r bwrdeisiaid diroedd helaeth sy’n dal yn eu meddiant. Mae masnach y porthladd yn gyfyngedig yn bennaf i allforio ymenyn ac ŷd, a rennir â Sanclêr. Mae’r plwyf wedi’i rannu’n ddwy ran, a elwir y Dref a’r Plwyf, pob un yn cynnal ei thlodion ei hun, ac mae’n cynnwys darn mawr o dir âr a phorfa. Gadawodd Miss Theodosia Laugharne flwydd-dâl a oedd i’w neilltuo wedyn i gynnal ysgol ym mhlwyf Llangynog.",
    url=_IA + "topographicaldic12lewi")
CITES[_LLG] = src(
    "Lewis, 1834: Llangunnock", "Lewis, 1834: Llangynog",
    "Samuel Lewis, A Topographical Dictionary of Wales, vol. 2 (London, 1834), ‘Llangunnock (Llan-Gynog)’", *_LWBY,
    "A parish in the higher division of the hundred of Derllys, 7 miles south-west by south of Carmarthen, with 859 inhabitants. ‘This parish, which is of considerable extent, has been greatly improved since the year 1806, when an act of parliament was obtained, under the provisions of which more than five thousand acres of land within its limits have been allotted and enclosed, the greater part of it being now in a good state of cultivation.’ ‘The manor of Penryn is co-extensive with the parish’. ‘The church, dedicated to St. Cynog, is not distinguished by any peculiar architectural feature.’ The parochial school, ‘called the New Well Charity, is traditionally said to have originated from a cure performed on Judge Vaughan by the water of a spring called the New Well, near the site of the present school-house, over the entrance to which is a stone with the following inscription: “This is a charity school for ever, built at the recommendation of the Archbishop of Canterbury, by the lord, freeholders, and inhabitants of this manor of Penrin, A. D. 1705.”’ The dividends of £214. 2. 6. bequeathed by Miss Theodosia Laugharne, of the town of Laugharne, are distributed among the aged and infirm poor of the parish.",
    "Plwyf yn rhaniad uchaf cantref Derllys, 7 milltir i’r de-orllewin wrth y de o Gaerfyrddin, â 859 o drigolion. Mae’r plwyf, sy’n eang, wedi’i wella’n fawr er 1806, pan gafwyd deddf seneddol y rhannwyd ac y caewyd dan ei darpariaethau dros bum mil o erwau o dir o’i fewn, a’r rhan fwyaf ohono bellach mewn cyflwr da o amaethu. Mae maenor Penrhyn yn cyd-ymestyn â’r plwyf. Nid yw’r eglwys, a gysegrwyd i Gynog Sant, yn nodedig am unrhyw nodwedd bensaernïol arbennig. Dywed traddodiad fod ysgol y plwyf, a elwir Elusen y Ffynnon Newydd, wedi tarddu o wellhad a gafodd y Barnwr Vaughan drwy ddŵr ffynnon o’r enw y Ffynnon Newydd, ger safle’r ysgoldy, ac uwchben ei mynedfa mae maen ag arysgrif yn dweud mai ysgol elusennol am byth yw hi, a godwyd ar argymhelliad Archesgob Caergaint gan arglwydd, rhydd-ddeiliaid a thrigolion maenor Penrhyn, 1705 OC. Rhennir llog £214. 2. 6. a adawodd Miss Theodosia Laugharne, o dref Talacharn, rhwng tlodion hen a methedig y plwyf.",
    url=_IA + "topographicaldic12lewi")
CITES[_LAB] = src(
    "Lewis, 1834: Llanvihangel Abercowin", "Lewis, 1834: Llanfihangel Abercywyn",
    "Samuel Lewis, A Topographical Dictionary of Wales, vol. 2 (London, 1834), ‘Llanvihangel Abercowin (Llan-Vihangel-Aber-Cywyn)’", *_LWBY,
    "A parish in the higher division of the hundred of Derllys, 9 miles south-west by west of Carmarthen, with 864 inhabitants. ‘This parish, which derives its distinguishing appellation from its situation on the river Cowin, near its confluence with the Taf, both of which rivers partly bound it on the east and west, is intersected by the turnpike road from Carmarthen to St. Clear’s, from which last it is distant about two miles and a half to the south-east.’ ‘Fairs are held here annually on the 12th of May and the 10th of October.’ ‘The church, dedicated to St. Michael, stands very near the confluence of the rivers’. ‘Some very imperfect vestiges of an encampment are visible on a farm near Treventy, in this parish.’",
    "Plwyf yn rhaniad uchaf cantref Derllys, 9 milltir i’r de-orllewin wrth y gorllewin o Gaerfyrddin, â 864 o drigolion. Mae’r plwyf yn cael ei enw o’i safle ar afon Cywyn, ger ei chymer â Thaf, a’r ddwy afon yn rhannol yn ffin iddo i’r dwyrain ac i’r gorllewin; mae’r ffordd dyrpeg o Gaerfyrddin i Sanclêr yn ei groesi, ac mae tua dwy filltir a hanner i’r de-ddwyrain o Sanclêr. Cynhelir ffeiriau yma bob blwyddyn ar 12 Mai a 10 Hydref. Saif yr eglwys, a gysegrwyd i Sant Mihangel, yn agos iawn at gymer yr afonydd. Mae olion amherffaith iawn o wersyll i’w gweld ar fferm ger Trefenty, yn y plwyf hwn.",
    url=_IA + "topographicaldic12lewi")


LONG["standing-stones-of-st-clears-laugharne-and-llangynog"] = _page([
    ("Between St Clears and Laugharne, where the Taf runs down to the sea, four standing-stone monuments of the Bronze Age are protected by law, and this page tells them together. At Llangynog the Meini Llwydion, the grey stones, are a pair: one still upright and pointed, the other a great boulder now lying on the ground. Close by, in the community of St Clears, stand the Lower Court stone, leaning to the west, and the Trefenty stone with its blunt point. Furthest south, north of Laugharne, stands the thin slab of Delacorse Uchaf.[[cite:" + _ALL + "]]",
     "Rhwng Sanclêr a Thalacharn, lle mae Taf yn rhedeg i lawr i’r môr, mae pedair heneb o feini hirion o’r Oes Efydd wedi’u gwarchod gan y gyfraith, ac mae’r dudalen hon yn eu hadrodd gyda’i gilydd. Yn Llangynog mae’r Meini Llwydion yn bâr: un yn dal i sefyll yn bigfain, a’r llall yn glogfaen mawr sydd bellach yn gorwedd ar y ddaear. Gerllaw, yng nghymuned Sanclêr, saif maen Lower Court, yn pwyso tua’r gorllewin, a maen Trefenty â’i frig pŵl. Bellaf i’r de, i’r gogledd o Dalacharn, saif slab tenau Delacorse Uchaf.[[cite:" + _ALL + "]]"),
    ("Cadw’s records of the four are short, so their story is told here with the country round them: the parishes of St Clears, Laugharne, Llangynog and Llanfihangel Abercywyn as Samuel Lewis described them in 1834, the castles of St Clears and Laugharne that the princes of Wales took in 1215, and the tomb of Twlc y Filiast in the hills of Llangynog.[[cite:" + _ALL + "," + _LSC + "," + _LLA + "," + _LLG + "," + _LAB + "," + _BRUT + "]]",
     "Mae cofnodion Cadw am y pedwar yn fyr, felly adroddir eu hanes yma gyda’r wlad o’u cwmpas: plwyfi Sanclêr, Talacharn, Llangynog a Llanfihangel Abercywyn fel y disgrifiodd Samuel Lewis hwy yn 1834, cestyll Sanclêr a Thalacharn a gipiodd tywysogion Cymru yn 1215, a beddrod Twlc y Filiast ym mryniau Llangynog.[[cite:" + _ALL + "," + _LSC + "," + _LLA + "," + _LLG + "," + _LAB + "," + _BRUT + "]]"),
    ("|| Kind | Four scheduled standing-stone monuments, one of them a pair of stones[[cite:" + _ALL + "]]",
     "|| Math | Pedair heneb gofrestredig o feini hirion, ac un ohonynt yn bâr o feini[[cite:" + _ALL + "]]"),
    ("|| Monuments | Delacorse Uchaf Standing Stone, Laugharne Township (CM310); Lower Court Standing Stone, St Clears (CM146); Meini Llwydion Group of Standing Stones, Llangynog (CM054); Trefenty Standing Stone, St Clears (CM145)[[cite:" + _ALL + "]]",
     "|| Henebion | Maen Hir Delacorse Uchaf, Trefgordd Talacharn (CM310); Maen Hir Lower Court, Sanclêr (CM146); Grŵp Meini Hirion Meini Llwydion, Llangynog (CM054); Maen Hir Trefenty, Sanclêr (CM145)[[cite:" + _ALL + "]]"),
    ("|| Where | Carmarthenshire, between St Clears and Laugharne: the communities of Llangynog, St Clears and Laugharne Township[[cite:" + _ALL + "]]",
     "|| Ble | Sir Gaerfyrddin, rhwng Sanclêr a Thalacharn: cymunedau Llangynog, Sanclêr a Threfgordd Talacharn[[cite:" + _ALL + "]]"),
    ("|| Date | Probably Bronze Age, c. 2300–800 BC (Cadw)[[cite:" + _ALL + "]]",
     "|| Dyddiad | O’r Oes Efydd yn ôl pob tebyg, tua 2300–800 CC (Cadw)[[cite:" + _ALL + "]]"),
    ("|| Stones | Five: the pair of the Meini Llwydion and one stone at each of the other three sites[[cite:" + _ALL + "]]",
     "|| Meini | Pump: pâr y Meini Llwydion ac un maen ym mhob un o’r tri safle arall[[cite:" + _ALL + "]]"),
    ("|| Recorded | Cadw scheduled monument records; Samuel Lewis (1834) for the parishes[[cite:" + _ALL + "," + _LSC + "," + _LLG + "]]",
     "|| Cofnodwyd | Cofnodion henebion cofrestredig Cadw; Samuel Lewis (1834) am y plwyfi[[cite:" + _ALL + "," + _LSC + "," + _LLG + "]]"),

    ("## Where Are the Standing Stones of St Clears, Laugharne and Llangynog?",
     "## Ble Mae Meini Hirion Sanclêr, Talacharn a Llangynog?"),
    ("The four sites lie close together, in a band about two miles long from north to south. The Meini Llwydion, the pin of this page, are 2.6 miles east-south-east of St Clears and 2.2 miles north-north-east of Laugharne Castle. The Lower Court stone is 0.7 miles to the north-west of them, and the Trefenty stone 0.6 miles to the west-south-west. Delacorse Uchaf is 1.5 miles to the south-south-west, and from Lower Court in the north to Delacorse Uchaf in the south is 2.0 miles.[[cite:" + _ALL + "]]",
     "Mae’r pedwar safle’n agos at ei gilydd, mewn llain tua dwy filltir o hyd o’r gogledd i’r de. Mae’r Meini Llwydion, pin y dudalen hon, 2.6 milltir i’r dwyrain-de-ddwyrain o Sanclêr a 2.2 milltir i’r gogledd-gogledd-ddwyrain o Gastell Talacharn. Mae maen Lower Court 0.7 milltir i’r gogledd-orllewin ohonynt, a maen Trefenty 0.6 milltir i’r gorllewin-de-orllewin. Mae Delacorse Uchaf 1.5 milltir i’r de-de-orllewin, ac o Lower Court yn y gogledd i Delacorse Uchaf yn y de mae 2.0 milltir.[[cite:" + _ALL + "]]"),
    ("The towns stand at either end. St Clears, in Lewis’s words, ‘is situated at the confluence of the Guinning with the Taf, which discharge their united waters into the bay of Carmarthen, at the small town of Laugharne, a few miles to the south’. The Lower Court stone is 2.0 miles east-south-east of St Clears and the Trefenty stone 2.3 miles to the south-east of the town. At the other end, Delacorse Uchaf stands 0.7 miles north-north-east of Laugharne Castle, and the Trefenty stone is 1.9 miles north of the castle. The burial chamber of Twlc y Filiast, in the parish of Llangynog, is 2.0 miles north-east of the Meini Llwydion.[[cite:" + _LSC + "," + _ALL + "," + _TW + "]]",
     "Mae’r trefi ar y naill ben a’r llall. Saif Sanclêr, yng ngeiriau Lewis, lle mae Cynin yn cwrdd â Thaf, sy’n arllwys eu dyfroedd ynghyd i fae Caerfyrddin wrth dref fechan Talacharn, ychydig filltiroedd i’r de. Mae maen Lower Court 2.0 milltir i’r dwyrain-de-ddwyrain o Sanclêr a maen Trefenty 2.3 milltir i’r de-ddwyrain o’r dref. Ar y pen arall, saif Delacorse Uchaf 0.7 milltir i’r gogledd-gogledd-ddwyrain o Gastell Talacharn, ac mae maen Trefenty 1.9 milltir i’r gogledd o’r castell. Mae siambr gladdu Twlc y Filiast, ym mhlwyf Llangynog, 2.0 milltir i’r gogledd-ddwyrain o’r Meini Llwydion.[[cite:" + _LSC + "," + _ALL + "," + _TW + "]]"),

    ("## The Meini Llwydion at Llangynog",
     "## Y Meini Llwydion yn Llangynog"),
    ("Cadw records the Meini Llwydion as the remains of a pair of standing stones. The north-eastern stone is 1.7 metres high, 1 metre wide and 0.8 metres deep. It is triangular in cross section and rises to a pointed top.[[cite:" + _ML + "]]",
     "Mae Cadw yn cofnodi’r Meini Llwydion fel gweddillion pâr o feini hirion. Mae’r maen gogledd-ddwyreiniol yn 1.7 metr o uchder, 1 metr o led a 0.8 metr o ddyfnder. Mae’n drionglog ei drawstoriad ac yn codi i frig pigfain.[[cite:" + _ML + "]]"),
    ("The south-western stone is of another kind: an irregular boulder, now recumbent, 2.5 metres long, with a cross section of about 1.6 by 1.6 metres. Lying on the ground, it is as long as the Lower Court stone, the two longest stones on this page.[[cite:" + _ML + "," + _LC + "]]",
     "Mae’r maen de-orllewinol o fath arall: clogfaen afreolaidd, yn gorwedd erbyn hyn, 2.5 metr o hyd, a’i drawstoriad tua 1.6 wrth 1.6 metr. Er ei fod yn gorwedd ar y ddaear, mae cyhyd â maen Lower Court, y ddau faen hwyaf ar y dudalen hon.[[cite:" + _ML + "," + _LC + "]]"),
    ("Cadw counts the two as one scheduled monument, the only pair among the four sites, and keeps their Cymraeg (Welsh) name in its title: the Meini Llwydion Group of Standing Stones, in the community of Llangynog. Cadw lists them too among the scheduled neighbours of Twlc y Filiast, the tomb in the same community.[[cite:" + _ML + "," + _TW + "]]",
     "Mae Cadw yn cyfrif y ddau yn un heneb gofrestredig, yr unig bâr ymhlith y pedwar safle, ac yn cadw eu henw Cymraeg yn ei deitl: Grŵp Meini Hirion Meini Llwydion, yng nghymuned Llangynog. Mae Cadw hefyd yn eu rhestru ymhlith cymdogion cofrestredig Twlc y Filiast, y beddrod yn yr un gymuned.[[cite:" + _ML + "," + _TW + "]]"),

    ("## What Does Meini Llwydion Mean?",
     "## Beth Yw Ystyr Meini Llwydion?"),
    ("Maen is the Cymraeg word for a stone, with the plural meini, and the University of Wales dictionary gives maen hir, the long stone, as the Cymraeg name for a standing stone. Llwydion is the plural of llwyd, grey. Ellis Davies, writing of the stones called Meini and Cerrig Llwydion in 1929, said of them: ‘These are common all over Wales’, and he wrote that the word ‘simply describes their colour—“grey.”’ So the Meini Llwydion of Llangynog are the grey stones, named in the plain speech of the people who farmed round them.[[cite:" + _MAEN + "," + _DAV + "]]",
     "Maen yw’r gair Cymraeg am garreg, a’i luosog yw meini, ac mae Geiriadur Prifysgol Cymru yn rhoi maen hir fel yr enw Cymraeg ar garreg ar ei sefyll. Lluosog llwyd yw llwydion. Wrth ysgrifennu yn 1929 am y meini a elwir yn Feini a Cherrig Llwydion, dywedodd Ellis Davies eu bod yn gyffredin drwy Gymru, ac mai disgrifio eu lliw yn unig y mae’r gair, ‘llwyd’. Felly meini llwyd yw Meini Llwydion Llangynog, wedi’u henwi yn iaith blaen y bobl a ffermiai o’u cwmpas.[[cite:" + _MAEN + "," + _DAV + "]]"),
    ("The same name is found again close by. In the parish of Llangain, east of Llangynog, the Meini Llwydion Burial Chamber is a tomb of the first farmers, with three tilted uprights in a sloping field; it is a different monument, told on the page for Llansteffan and Llangain. Not far from it, above the Tywi estuary, stands the Maen Llwyd, the grey stone, of Llansteffan, and in the hills of Cynwyl Elfed lies the broken tomb of Cerrig Llwydion. The grey stones of Llangynog belong to a family of names that runs right across Carmarthenshire.[[cite:" + _MLT + "," + _MLL + "," + _CLW + "]]",
     "Ceir yr un enw eto gerllaw. Ym mhlwyf Llan-gain, i’r dwyrain o Langynog, beddrod o oes y ffermwyr cyntaf yw Siambr Gladdu Meini Llwydion, â thri maen unionsyth gogwyddol mewn cae ar lethr; heneb wahanol yw honno, a adroddir ar dudalen Llansteffan a Llan-gain. Heb fod ymhell ohoni, uwchben aber Tywi, saif Maen Llwyd Llansteffan, ac ym mryniau Cynwyl Elfed gorwedd beddrod drylliedig Cerrig Llwydion. Mae meini llwyd Llangynog yn perthyn i deulu o enwau sy’n rhedeg ar draws Sir Gaerfyrddin gyfan.[[cite:" + _MLT + "," + _MLL + "," + _CLW + "]]"),

    ("## The Parish of Llangynog",
     "## Plwyf Llangynog"),
    ("Lewis wrote the name as Llangunnock, with the Cymraeg form Llan-Gynog beside it, and placed the parish in the higher division of the hundred of Derllys, 7 miles south-west by south of Carmarthen, with 859 people in 1834. Its church, he wrote, was ‘dedicated to St. Cynog’, the saint whose name the parish carries.[[cite:" + _LLG + "]]",
     "Ysgrifennodd Lewis yr enw fel Llangunnock, â’r ffurf Gymraeg Llan-Gynog wrth ei ochr, a gosododd y plwyf yn rhaniad uchaf cantref Derllys, 7 milltir i’r de-orllewin wrth y de o Gaerfyrddin, â 859 o bobl yn 1834. Roedd ei eglwys, meddai, wedi’i chysegru i Gynog Sant, y sant y mae’r plwyf yn dwyn ei enw.[[cite:" + _LLG + "]]"),
    ("He described a parish that had changed within living memory. It ‘has been greatly improved since the year 1806, when an act of parliament was obtained, under the provisions of which more than five thousand acres of land within its limits have been allotted and enclosed, the greater part of it being now in a good state of cultivation.’ ‘The manor of Penryn,’ he added, ‘is co-extensive with the parish’.[[cite:" + _LLG + "]]",
     "Disgrifiodd blwyf a oedd wedi newid o fewn cof. Roedd wedi’i wella’n fawr er 1806, meddai, pan gafwyd deddf seneddol y rhannwyd ac y caewyd dan ei darpariaethau dros bum mil o erwau o dir o fewn ei derfynau, a’r rhan fwyaf ohono bellach mewn cyflwr da o amaethu. Ychwanegodd fod maenor Penrhyn yn cyd-ymestyn â’r plwyf.[[cite:" + _LLG + "]]"),
    ("The parish school had its own story. Lewis wrote that the New Well Charity ‘is traditionally said to have originated from a cure performed on Judge Vaughan by the water of a spring called the New Well, near the site of the present school-house’, and over its door a stone read: ‘This is a charity school for ever, built at the recommendation of the Archbishop of Canterbury, by the lord, freeholders, and inhabitants of this manor of Penrin, A. D. 1705.’[[cite:" + _LLG + "]]",
     "Roedd gan ysgol y plwyf ei stori ei hun. Ysgrifennodd Lewis fod traddodiad yn dweud bod Elusen y Ffynnon Newydd wedi tarddu o wellhad a gafodd y Barnwr Vaughan drwy ddŵr ffynnon o’r enw y Ffynnon Newydd, ger safle’r ysgoldy, ac uwchben ei drws roedd maen ag arysgrif: ysgol elusennol am byth yw hon, a godwyd ar argymhelliad Archesgob Caergaint gan arglwydd, rhydd-ddeiliaid a thrigolion maenor Penrhyn, 1705 OC.[[cite:" + _LLG + "]]"),
    ("The parish was bound to Laugharne by more than the road. Miss Theodosia Laugharne, of the town of Laugharne, left money whose dividends, Lewis wrote, were shared among ‘the aged and infirm poor’ of Llangynog, and in his Laugharne entry he recorded that part of her bequest was ‘afterwards to be assigned to the maintenance of a school in the parish of Llangunnock’.[[cite:" + _LLG + "," + _LLA + "]]",
     "Roedd mwy na’r ffordd yn clymu’r plwyf wrth Dalacharn. Gadawodd Miss Theodosia Laugharne, o dref Talacharn, arian y rhennid ei log, meddai Lewis, rhwng tlodion hen a methedig Llangynog, ac yn ei gofnod am Dalacharn nododd fod rhan o’i chymynrodd i’w neilltuo wedyn i gynnal ysgol ym mhlwyf Llangynog.[[cite:" + _LLG + "," + _LLA + "]]"),
    ("The parish also holds a monument of an older age than these stones. Twlc y Filiast, the kennel of the greyhound bitch, is a burial chamber of the first farmers in the community of Llangynog, its capstone slipped from its supports, and it was excavated in 1953. Its story is told on its own page.[[cite:" + _TW + "," + _MLT + "]]",
     "Mae’r plwyf hefyd yn dal heneb o oes hŷn na’r meini hyn. Siambr gladdu o oes y ffermwyr cyntaf yng nghymuned Llangynog yw Twlc y Filiast, a’i maen capan wedi llithro oddi ar ei gynheiliaid, ac fe’i cloddiwyd yn 1953. Adroddir ei hanes ar ei thudalen ei hun.[[cite:" + _TW + "," + _MLT + "]]"),

    ("## The Trefenty Standing Stone",
     "## Maen Hir Trefenty"),
    ("The Trefenty stone stands 0.6 miles west-south-west of the Meini Llwydion. Cadw records it as 1.3 metres high, 1.4 metres wide and 1 metre deep, with an irregularly shaped cross section and a bluntly pointed top. It is a broad, low stone, a little wider than it is tall.[[cite:" + _TF + "," + _ML + "]]",
     "Saif maen Trefenty 0.6 milltir i’r gorllewin-de-orllewin o’r Meini Llwydion. Mae Cadw yn ei gofnodi’n 1.3 metr o uchder, 1.4 metr o led ac 1 metr o ddyfnder, â thrawstoriad o siâp afreolaidd a brig pŵl a phigfain. Maen llydan, isel ydyw, ychydig yn lletach nag ydyw o uchder.[[cite:" + _TF + "," + _ML + "]]"),
    ("Cadw places it in the community of St Clears, but in Lewis’s day Trefenty lay in the old parish of Llanfihangel Abercywyn. Lewis wrote that the parish took its name ‘from its situation on the river Cowin, near its confluence with the Taf, both of which rivers partly bound it on the east and west’, and that it was ‘intersected by the turnpike road from Carmarthen to St. Clear’s, from which last it is distant about two miles and a half to the south-east’.[[cite:" + _TF + "," + _LAB + "]]",
     "Mae Cadw yn ei osod yng nghymuned Sanclêr, ond yn nyddiau Lewis roedd Trefenty yn hen blwyf Llanfihangel Abercywyn. Ysgrifennodd Lewis fod y plwyf yn cael ei enw o’i safle ar afon Cywyn, ger ei chymer â Thaf, a’r ddwy afon yn rhannol yn ffin iddo i’r dwyrain ac i’r gorllewin, a bod y ffordd dyrpeg o Gaerfyrddin i Sanclêr yn ei groesi, tua dwy filltir a hanner i’r de-ddwyrain o Sanclêr.[[cite:" + _TF + "," + _LAB + "]]"),
    ("The church of the parish, dedicated to St Michael, ‘stands very near the confluence of the rivers’, and fairs were held there every year on 12 May and 10 October. Lewis also named Trefenty itself: ‘Some very imperfect vestiges of an encampment are visible on a farm near Treventy, in this parish.’ He did not mention the standing stone, and the camp he describes is a separate site; but his words show that the land round Trefenty was already known in 1834 for the marks of an older people.[[cite:" + _LAB + "]]",
     "Saif eglwys y plwyf, a gysegrwyd i Sant Mihangel, yn agos iawn at gymer yr afonydd, a chynhelid ffeiriau yno bob blwyddyn ar 12 Mai a 10 Hydref. Enwodd Lewis Drefenty ei hun hefyd: roedd olion amherffaith iawn o wersyll, meddai, i’w gweld ar fferm ger Trefenty, yn y plwyf hwn. Ni soniodd am y maen hir, ac mae’r gwersyll a ddisgrifia yn safle ar wahân; ond mae ei eiriau’n dangos bod y tir o gwmpas Trefenty eisoes yn hysbys yn 1834 am olion pobl hŷn.[[cite:" + _LAB + "]]"),

    ("## The Lower Court Standing Stone",
     "## Maen Hir Lower Court"),
    ("The Lower Court stone is the northernmost of the four, 0.7 miles north-west of the Meini Llwydion and 0.8 miles north-north-east of the Trefenty stone. Cadw describes it as semi-recumbent, leaning to the west. It measures 2.5 metres long, 2 metres wide and 1.5 metres deep, and has an irregularly shaped cross section.[[cite:" + _LC + "," + _ML + "," + _TF + "]]",
     "Maen Lower Court yw’r mwyaf gogleddol o’r pedwar, 0.7 milltir i’r gogledd-orllewin o’r Meini Llwydion a 0.8 milltir i’r gogledd-gogledd-ddwyrain o faen Trefenty. Mae Cadw yn ei ddisgrifio’n lled-orweddog, yn pwyso tua’r gorllewin. Mae’n mesur 2.5 metr o hyd, 2 fetr o led ac 1.5 metr o ddyfnder, ac mae ei drawstoriad o siâp afreolaidd.[[cite:" + _LC + "," + _ML + "," + _TF + "]]"),
    ("Because it leans, Cadw gives its length rather than its height. By Cadw’s figures it and the recumbent stone of the Meini Llwydion are the two longest stones on this page, both 2.5 metres long, and the Lower Court stone is the wider of the two, 2 metres across.[[cite:" + _LC + "," + _ML + "]]",
     "Am ei fod yn pwyso, mae Cadw yn rhoi ei hyd yn hytrach na’i uchder. Yn ôl ffigurau Cadw, ef a maen gorweddog y Meini Llwydion yw’r ddau faen hwyaf ar y dudalen hon, y ddau’n 2.5 metr o hyd, a maen Lower Court yw’r lletaf o’r ddau, 2 fetr ar draws.[[cite:" + _LC + "," + _ML + "]]"),
    ("Lower Court lies 2.0 miles east-south-east of St Clears and 2.0 miles west-south-west of Twlc y Filiast. Cadw names the Lower Court stone among the scheduled neighbours of that tomb, together with the Meini Llwydion, the Maen Llwyd and Maen Melyn of Llansteffan, and the forts and enclosures of Bwlch Seiri, Castell-y-Gaer and Castle Cogan.[[cite:" + _LC + "," + _TW + "]]",
     "Mae Lower Court 2.0 milltir i’r dwyrain-de-ddwyrain o Sanclêr a 2.0 milltir i’r gorllewin-de-orllewin o Dwlc y Filiast. Mae Cadw yn enwi maen Lower Court ymhlith cymdogion cofrestredig y beddrod hwnnw, ynghyd â’r Meini Llwydion, Maen Llwyd a Maen Melyn Llansteffan, a chaerau a llociau Bwlch Seiri, Castell-y-gaer a Chastell Cogan.[[cite:" + _LC + "," + _TW + "]]"),

    ("## St Clears, Where the Cynin Meets the Taf",
     "## Sanclêr, lle Mae Cynin yn Cwrdd â Thaf"),
    ("St Clears is the nearest town to the northern stones. Lewis placed it in the higher division of the hundred of Derllys, ‘on the road from Carmarthen to Haverfordwest, 9 miles (W. by S.) from Carmarthen’, with 1083 inhabitants in 1834.[[cite:" + _LSC + "]]",
     "Sanclêr yw’r dref agosaf at y meini gogleddol. Gosododd Lewis hi yn rhaniad uchaf cantref Derllys, ar y ffordd o Gaerfyrddin i Hwlffordd, 9 milltir i’r gorllewin wrth y de o Gaerfyrddin, â 1083 o drigolion yn 1834.[[cite:" + _LSC + "]]"),
    ("Its castle was raised ‘soon after the Norman invasion of this portion of the principality’, and Lewis wrote that its ruins were ‘noticed by Leland, who wrote in the time of Henry VIII., but have since entirely disappeared’. In 1215 it ‘was taken and partially demolished by Llewelyn ab Iorwerth, Prince of North Wales’. The chronicle of the princes, Brut y Tywysogion, tells the same year in its own words: after Llywelyn and the Welsh princes took Carmarthen, ‘they demolished the castles of Llanstephan and Talacharn and St. Clare’.[[cite:" + _LSC + "," + _BRUT + "]]",
     "Codwyd ei chastell yn fuan wedi’r goresgyniad Normanaidd ar y rhan hon o’r dywysogaeth, ac ysgrifennodd Lewis fod Leland, a ysgrifennai yn oes Harri VIII, wedi nodi ei adfeilion, ond eu bod wedi diflannu’n llwyr ers hynny. Yn 1215 fe’i cipiwyd a’i chwalu’n rhannol gan Lywelyn ab Iorwerth, Tywysog Gogledd Cymru. Mae cronicl y tywysogion, Brut y Tywysogion, yn adrodd yr un flwyddyn yn ei eiriau ei hun: wedi i Lywelyn a thywysogion Cymru gipio Caerfyrddin, dymchwelasant gestyll Llansteffan, Talacharn a Sanclêr.[[cite:" + _LSC + "," + _BRUT + "]]"),
    ("Lewis also recorded a mound in the town: ‘The tumulus mentioned as being considered the place of meeting of the bards is now called Banc y Bailey, and is stated also to have been the site of the castle’. Beside the castle stood ‘a small Cluniac priory, for a prior and two monks’, founded before 1291 as a cell of St Martin des Champs in Paris.[[cite:" + _LSC + "]]",
     "Cofnododd Lewis dwmpath yn y dref hefyd: gelwir y twmpath a ystyrid yn fan cyfarfod y beirdd yn Banc y Beili erbyn hyn, meddai, a dywedir hefyd mai yno y safai’r castell. Ger y castell safai priordy Clwniacaidd bychan, i brior a dau fynach, a sefydlwyd cyn 1291 yn gell i St Martin des Champs ym Mharis.[[cite:" + _LSC + "]]"),
    ("The land round the stones fed the town’s trade. ‘The surrounding district is highly productive of corn and butter,’ Lewis wrote, and ‘During the year 1830, four thousand five hundred quarters of grain, and about one hundred tons of butter, were shipped from this small port’. Lower Court, Trefenty and the Meini Llwydion lie between 2.0 and 2.6 miles from the town, in that district of corn and butter.[[cite:" + _LSC + "," + _LC + "," + _TF + "," + _ML + "]]",
     "Roedd y tir o gwmpas y meini yn bwydo masnach y dref. Mae’r ardal o gwmpas yn cynhyrchu llawer o ŷd ac ymenyn, meddai Lewis, ac yn ystod 1830 cludwyd pedair mil a phum cant o chwarteri o rawn a thua chant tunnell o ymenyn o’r porthladd bychan hwn. Mae Lower Court, Trefenty a’r Meini Llwydion rhwng 2.0 a 2.6 milltir o’r dref, yn yr ardal honno o ŷd ac ymenyn.[[cite:" + _LSC + "," + _LC + "," + _TF + "," + _ML + "]]"),

    ("## The Delacorse Uchaf Standing Stone",
     "## Maen Hir Delacorse Uchaf"),
    ("Delacorse Uchaf is the southernmost of the four, 1.2 miles south of the Trefenty stone and 2.0 miles south of Lower Court. Cadw records it as 1.2 metres high, 1.6 metres wide and only 0.20 metres thick, with its longer axis aligned north-west to south-east. It is a true slab, wider than it is high and thinner than any other stone on this page.[[cite:" + _DC + "," + _TF + "," + _LC + "]]",
     "Delacorse Uchaf yw’r mwyaf deheuol o’r pedwar, 1.2 milltir i’r de o faen Trefenty a 2.0 milltir i’r de o Lower Court. Mae Cadw yn ei gofnodi’n 1.2 metr o uchder, 1.6 metr o led a dim ond 0.20 metr o drwch, a’i echel hir yn rhedeg o’r gogledd-orllewin i’r de-ddwyrain. Slab go iawn ydyw, yn lletach nag ydyw o uchder ac yn deneuach na’r un maen arall ar y dudalen hon.[[cite:" + _DC + "," + _TF + "," + _LC + "]]"),
    ("Cadw places it in the community of Laugharne Township. In 1834 Lewis described the parish of Laugharne as ‘divided into two portions, called respectively the Town hamlet and the Parish, each separately maintaining its own poor’, and wrote that of its 2020 people, ‘1423 are in the township of Laugharne, and the remainder in the rest of the parish’. The stone stands 0.7 miles north-north-east of Laugharne Castle.[[cite:" + _DC + "," + _LLA + "]]",
     "Mae Cadw yn ei osod yng nghymuned Trefgordd Talacharn. Yn 1834 disgrifiodd Lewis blwyf Talacharn fel un wedi’i rannu’n ddwy ran, a elwir y Dref a’r Plwyf, pob un yn cynnal ei thlodion ei hun, ac ysgrifennodd fod 1423 o’i 2020 o bobl yn nhrefgordd Talacharn a’r gweddill yng ngweddill y plwyf. Saif y maen 0.7 milltir i’r gogledd-gogledd-ddwyrain o Gastell Talacharn.[[cite:" + _DC + "," + _LLA + "]]"),

    ("## Laugharne, Talacharn",
     "## Talacharn"),
    ("Lewis began with the town’s old names: ‘The ancient British name of this place, Talycharn, or Talycoran’, he wrote, was ‘supposed to have originated in its situation above the mouth of the river Coran, which here falls into the Taf, near the influx of the latter river into Carmarthen bay, from which circumstance also it is not unfrequently called in the Welsh histories Abercoran’.[[cite:" + _LLA + "]]",
     "Dechreuodd Lewis ag hen enwau’r dref: tybid, meddai, fod yr hen enw Brythonig, Talycharn neu Talycoran, yn dod o’i safle uwchlaw aber afon Coran, sy’n llifo yma i Daf ger lle mae Taf yn llifo i fae Caerfyrddin, ac am hynny fe’i gelwir yn aml yn hanesion Cymru yn Abercoran.[[cite:" + _LLA + "]]"),
    ("The town stands in the story of the princes. Brut y Tywysogion records that in 1172, on his way home from Ireland, King Henry II ‘on Easter Monday … had an interview with Rhys, on the road, at Talacharn’: Lewis names him as Rhys ab Grufydd, the Lord Rhys of Deheubarth. In 1215 the castle of Talacharn was among those that Llywelyn ab Iorwerth and the princes brought down.[[cite:" + _BRUT + "," + _LLA + "]]",
     "Mae’r dref yn rhan o hanes y tywysogion. Mae Brut y Tywysogion yn cofnodi bod y Brenin Harri II yn 1172, ar ei ffordd adref o Iwerddon, wedi cyfarfod â Rhys ar Ddydd Llun y Pasg ar y ffordd yn Nhalacharn: mae Lewis yn ei enwi fel Rhys ap Gruffudd, yr Arglwydd Rhys o Ddeheubarth. Yn 1215 roedd castell Talacharn ymhlith y rhai a dynnodd Llywelyn ab Iorwerth a’r tywysogion i lawr.[[cite:" + _BRUT + "," + _LLA + "]]"),
    ("The castle was rebuilt by Sir Guido de Brian, who, Lewis wrote, ‘procured for the town a charter of incorporation, with many valuable privileges, conferring on the burgesses an extensive grant of land, of which they still retain possession’. Cadw today describes Laugharne Castle as a ‘mighty medieval castle, Tudor mansion and poet’s hideout’: two great medieval towers stand over the remains of a Tudor mansion, and Dylan Thomas, the town’s most famous resident, wrote Portrait of the Artist as a Young Dog in its summerhouse above the Taf estuary.[[cite:" + _LLA + "," + _CLC + "]]",
     "Ailgodwyd y castell gan Syr Guido de Brian, a gafodd i’r dref, meddai Lewis, siarter corffori â llawer o freintiau gwerthfawr, gan roi i’r bwrdeisiaid diroedd helaeth sy’n dal yn eu meddiant. Heddiw mae Cadw yn disgrifio Castell Talacharn fel castell canoloesol nerthol, plasty Tuduraidd a chuddfan bardd: saif dau dŵr canoloesol mawr uwchben olion plasty Tuduraidd, ac ysgrifennodd Dylan Thomas, preswylydd enwocaf y dref, Portrait of the Artist as a Young Dog yn nhŷ haf y castell uwchben aber Taf.[[cite:" + _LLA + "," + _CLC + "]]"),
    ("Laugharne and St Clears were bound together by the same trade. Lewis wrote that the trade of Laugharne’s port was ‘principally confined to the exportation of butter and corn, which it shares with St. Clear’s’. The four stones stand in the country between the two ports, the district that Lewis called ‘highly productive of corn and butter’.[[cite:" + _LLA + "," + _LSC + "," + _ALL + "]]",
     "Roedd Talacharn a Sanclêr wedi’u clymu ynghyd gan yr un fasnach. Ysgrifennodd Lewis fod masnach porthladd Talacharn yn gyfyngedig yn bennaf i allforio ymenyn ac ŷd, a rennir â Sanclêr. Saif y pedwar maen yn y wlad rhwng y ddau borthladd, yr ardal a oedd, yn ôl Lewis, yn cynhyrchu llawer o ŷd ac ymenyn.[[cite:" + _LLA + "," + _LSC + "," + _ALL + "]]"),

    ("## How Old Are the Stones?",
     "## Pa mor Hen Yw’r Meini?"),
    ("Cadw dates all four monuments in the same words: each probably dates to the Bronze Age, c. 2300–800 BC. Cadw records no dig and no finds at any of them, so the date rests on the kind of monument they are. The Bronze Age followed the age of the first farmers who built the chambered tombs.[[cite:" + _MLT + "]][[cite:" + _ALL + "]]",
     "Mae Cadw yn dyddio’r pedair heneb yn yr un geiriau: pob un o’r Oes Efydd yn ôl pob tebyg, tua 2300–800 CC. Nid yw Cadw yn cofnodi cloddio na darganfyddiadau yn yr un ohonynt, felly mae’r dyddiad yn dibynnu ar y math o heneb ydynt. Daeth yr Oes Efydd ar ôl oes y ffermwyr cyntaf a gododd y beddrodau siambr.[[cite:" + _MLT + "]][[cite:" + _ALL + "]]"),
    ("The tomb of Twlc y Filiast, in the same parish of Llangynog, belongs to the age before them. Cadw counts chambered tombs of its kind as Neolithic, c. 4400–2900 BC, so the people who raised the Meini Llwydion lived in a country where the tombs of the first farmers already stood.[[cite:" + _TW + "," + _MLT + "," + _ML + "]]",
     "Mae beddrod Twlc y Filiast, yn yr un plwyf, Llangynog, yn perthyn i’r oes o’u blaen. Mae Cadw yn cyfrif beddrodau siambr o’i fath yn Neolithig, tua 4400–2900 CC, felly roedd y bobl a gododd y Meini Llwydion yn byw mewn gwlad lle safai beddrodau’r ffermwyr cyntaf eisoes.[[cite:" + _TW + "," + _MLT + "," + _ML + "]]"),
    ("The five stones are not alike. By Cadw’s figures the upright stone of the Meini Llwydion is the tallest still standing straight, at 1.7 metres, rising to a pointed top; the Trefenty stone is low and broad with a bluntly pointed top; the Lower Court stone leans heavily to the west; the second Meini Llwydion stone lies on the ground; and Delacorse Uchaf is a thin slab only 0.20 metres thick. Each is a different stone, and Cadw dates every one of them to the same age.[[cite:" + _ALL + "]]",
     "Nid yw’r pum maen yn debyg i’w gilydd. Yn ôl ffigurau Cadw, maen unionsyth y Meini Llwydion yw’r talaf sy’n dal i sefyll yn syth, 1.7 metr, yn codi i frig pigfain; mae maen Trefenty yn isel ac yn llydan â brig pŵl a phigfain; mae maen Lower Court yn pwyso’n drwm tua’r gorllewin; mae ail faen y Meini Llwydion yn gorwedd ar y ddaear; ac mae Delacorse Uchaf yn slab tenau, dim ond 0.20 metr o drwch. Mae pob un yn faen gwahanol, ac mae Cadw yn dyddio pob un ohonynt i’r un oes.[[cite:" + _ALL + "]]"),

    ("## The Standing Stones of Carmarthenshire",
     "## Meini Hirion Sir Gaerfyrddin"),
    ("These four are part of a larger company of standing stones in Carmarthenshire. To the east, at Llansteffan, the Maen Llwyd stands just beneath the summit of a local hill with the Tywi estuary in view, about 2.15 metres tall, and Cadw notes that it is ‘one of a number in the local area’. Up the Taf, round Efailwen, stand the burial chamber near Cross Hands and the pair of standing stones called Yr Allor, and in the hills of Cynwyl Elfed and Llangeler stand the white stones of Carreg Wen and Garreg Wen, both of quartzite. Both groups are told on their own pages, the stones of Efailwen and the Taf and the stones of Cynwyl Elfed and Llangeler.[[cite:" + _MLL + ",m06-cadw-crosshands,m06-cadw-allor,m06-cadw-carregwen,m06-cadw-garregwen]]",
     "Mae’r pedwar hyn yn rhan o gwmni mwy o feini hirion yn Sir Gaerfyrddin. I’r dwyrain, yn Llansteffan, saif Maen Llwyd ychydig islaw copa bryn lleol ag aber Tywi i’w gweld, tua 2.15 metr o uchder, ac mae Cadw yn nodi ei fod yn un o nifer yn yr ardal leol. I fyny Taf, o gwmpas Efail-wen, saif y siambr gladdu ger Cross Hands a’r pâr o feini hirion a elwir yr Allor, ac ym mryniau Cynwyl Elfed a Llangeler saif meini gwynion Carreg Wen a Garreg Wen, y ddau o gwartsit. Adroddir y ddau grŵp ar eu tudalennau eu hunain, meini Efail-wen a Thaf a meini Cynwyl Elfed a Llangeler.[[cite:" + _MLL + ",m06-cadw-crosshands,m06-cadw-allor,m06-cadw-carregwen,m06-cadw-garregwen]]"),
    ("The names that the Cymry gave these stones tell what they saw in them: a long stone, a white stone, a grey stone. At Llangynog the name is the plainest of all, the Meini Llwydion, the grey stones, and it is the name Cadw still uses for the monument.[[cite:" + _MAEN + "," + _DAV + "," + _ML + "]]",
     "Mae’r enwau a roddodd y Cymry ar y meini hyn yn dweud beth a welsant ynddynt: maen hir, maen gwyn, maen llwyd. Yn Llangynog mae’r enw’n blaenaf oll, y Meini Llwydion, y meini llwyd, a dyma’r enw y mae Cadw yn dal i’w ddefnyddio ar gyfer yr heneb.[[cite:" + _MAEN + "," + _DAV + "," + _ML + "]]"),

    ("## How Are the Stones Protected?",
     "## Sut y Gwarchodir y Meini?"),
    ("All four are scheduled monuments, protected by law: Delacorse Uchaf as CM310, Lower Court as CM146, the Meini Llwydion as CM054 and Trefenty as CM145. Every stone, upright, leaning or lying, is part of the record of this country. None should ever be climbed, moved or damaged.[[cite:" + _ALL + "]]",
     "Mae’r pedair yn henebion cofrestredig, wedi’u gwarchod gan y gyfraith: Delacorse Uchaf fel CM310, Lower Court fel CM146, y Meini Llwydion fel CM054 a Threfenty fel CM145. Mae pob maen, boed yn sefyll, yn pwyso neu’n gorwedd, yn rhan o gofnod y wlad hon. Ni ddylid byth eu dringo, eu symud na’u difrodi.[[cite:" + _ALL + "]]"),

    ("## The Stones of St Clears, Laugharne and Llangynog Today",
     "## Meini Sanclêr, Talacharn a Llangynog Heddiw"),
    ("From Lower Court in the north to Delacorse Uchaf near Laugharne, these four monuments mark the country of the lower Taf. Their builders raised a pointed stone and a great boulder at Llangynog, a broad low stone at Trefenty, a heavy stone at Lower Court and a thin slab at Delacorse. Long after them the princes of Wales took the castles of St Clears and Laugharne in 1215, the Lord Rhys met a king on the road at Talacharn, the land of Llangynog was allotted and enclosed and a charity school stood by the New Well, and the corn and butter of this district were shipped from St Clears and Laugharne. The Cymry named the pair at Llangynog in their own tongue, the Meini Llwydion, the grey stones, and all five stones remain, each in its own place between the two towns.[[cite:" + _ALL + "," + _BRUT + "," + _LLG + "," + _LSC + "," + _LLA + "," + _DAV + "]]",
     "O Lower Court yn y gogledd i Delacorse Uchaf ger Talacharn, mae’r pedair heneb hyn yn nodi gwlad Taf isaf. Cododd eu hadeiladwyr faen pigfain a chlogfaen mawr yn Llangynog, maen llydan isel yn Nhrefenty, maen trwm yn Lower Court a slab tenau yn Delacorse. Ymhell ar eu hôl cipiodd tywysogion Cymru gestyll Sanclêr a Thalacharn yn 1215, cyfarfu’r Arglwydd Rhys â brenin ar y ffordd yn Nhalacharn, rhannwyd a chaewyd tir Llangynog a safai ysgol elusennol wrth y Ffynnon Newydd, a chludwyd ŷd ac ymenyn yr ardal hon o Sanclêr a Thalacharn. Enwodd y Cymry’r pâr yn Llangynog yn eu hiaith eu hunain, y Meini Llwydion, y meini llwyd, ac mae’r pum maen yn aros, pob un yn ei le ei hun rhwng y ddwy dref.[[cite:" + _ALL + "," + _BRUT + "," + _LLG + "," + _LSC + "," + _LLA + "," + _DAV + "]]"),

    ("-> place-twlc-y-filiast-llangynog.html | Twlc y Filiast, Llangynog",
     "-> place-twlc-y-filiast-llangynog.html | Twlc y Filiast, Llangynog"),
    ("-> place-stones-of-llansteffan-and-llangain.html | The Cromlechs and Standing Stones of Llansteffan and Llangain",
     "-> place-stones-of-llansteffan-and-llangain.html | Cromlechi a Meini Hirion Llansteffan a Llan-gain"),
    ("-> place-stones-of-efailwen-and-the-taf.html | The Stones of Efailwen and the Taf",
     "-> place-stones-of-efailwen-and-the-taf.html | Meini Efail-wen a Thaf"),
    ("-> place-stones-of-cynwyl-elfed-and-llangeler.html | The Cromlechs and Standing Stones of Cynwyl Elfed and Llangeler",
     "-> place-stones-of-cynwyl-elfed-and-llangeler.html | Cromlechi a Meini Hirion Cynwyl Elfed a Llangeler"),
    ("-> town-st-clears.html | St Clears (town)",
     "-> town-st-clears.html | Sanclêr (tref)"),
    ("-> town-laugharne.html | Laugharne (town)",
     "-> town-laugharne.html | Talacharn (tref)"),
    ("-> place-laugharne-castle.html | Laugharne Castle",
     "-> place-laugharne-castle.html | Castell Talacharn"),
    ("-> place-llansteffan-castle.html | Llansteffan Castle",
     "-> place-llansteffan-castle.html | Castell Llansteffan"),
    ("-> town-carmarthen.html | Carmarthen",
     "-> town-carmarthen.html | Caerfyrddin"),
    ("-> person-yr-arglwydd-rhys.html | The Lord Rhys",
     "-> person-yr-arglwydd-rhys.html | Yr Arglwydd Rhys"),
    ("-> person-llywelyn-fawr.html | Llywelyn ab Iorwerth",
     "-> person-llywelyn-fawr.html | Llywelyn ab Iorwerth"),
    ("-> person-cynog.html | Saint Cynog",
     "-> person-cynog.html | Cynog Sant"),
    ("-> person-dylan-thomas.html | Dylan Thomas",
     "-> person-dylan-thomas.html | Dylan Thomas"),
    ("-> story-stones.html | The Standing Stones of Wales",
     "-> story-stones.html | Meini Hirion Cymru"),
    ("-> place-stones-of-pentre-ynys-bancycapel-and-vaynor-henge.html | Standing Stones of Pentre Ynys, Bancycapel and the Vaynor Henge",
     "-> place-stones-of-pentre-ynys-bancycapel-and-vaynor-henge.html | Meini Hirion Pentre Ynys a Banc-y-capel a Hengor Vaynor"),
])

PLACES = [
    ("standing-stones-of-st-clears-laugharne-and-llangynog", "The Standing Stones of St Clears, Laugharne and Llangynog", "Meini Hirion Sanclêr, Talacharn a Llangynog", "ancient", 51.79878, -4.44581,
     "Bronze Age", "stone", "",
     "Four Bronze Age standing-stone sites between St Clears and Laugharne: the Meini Llwydion pair at Llangynog, the Lower Court and Trefenty stones by St Clears, and the slab of Delacorse Uchaf near Laugharne.",
     "Pedwar safle meini hirion o’r Oes Efydd rhwng Sanclêr a Thalacharn: pâr y Meini Llwydion yn Llangynog, meini Lower Court a Threfenty ger Sanclêr, a slab Delacorse Uchaf ger Talacharn."),
]

PHOTOS = {
 'standing-stones-of-st-clears-laugharne-and-llangynog': ('Meini Elwydion - geograph.org.uk - 917745.jpg', 'The Meini Llwydion standing stones at Llangynog', 'Meini Llwydion yn Llangynog', 'Kevin Trahar, CC BY-SA 2.0'),
}
