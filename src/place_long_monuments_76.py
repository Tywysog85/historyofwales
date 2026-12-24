"""The fuller place pages, monuments of Wales, batch 34, part 76 (src/place_long.py explains the format; it takes every
file's LONG, whatever its era): ONE shared page for five scheduled standing-stone monuments of Meirionnydd: Llech Idris,
Trawsfynydd (ME072), Maen Llwyd Standing Stones, Trawsfynydd (ME115), Llyn Gafr Standing Stone, Dolgellau (ME219),
Dolddeuli Standing Stone, Llanuwchllyn (ME226) and Maen y Rhos Standing Stone, Llandderfel (ME228). Page id
"llech-idris-and-the-standing-stones-of-meirionnydd", pinned at Llech Idris.
Written from Cadw's scheduled-monument records (Cadw's text as reproduced by AncientMonuments.uk under the Open
Government Licence; taken from /tmp/mon/research/night34.md because Cadw, Coflein and AncientMonuments.uk are blocked
from the cloud) and printed accounts read on the Internet Archive: the Royal Commission's Inventory of the Ancient
Monuments in Wales and Monmouthshire, VI, County of Merioneth (London, 1921): Brithdir and Islaw'r Dre nos. 20 and 32
(pp. 9-11; page 11 checked on the page image), Llandderfel nos. 179-180 (pp. 67-70), Llanfor no. 366 (p. 117),
Trawsfynydd nos. 564-566 (p. 178, checked on the page image), 571-572 (pp. 180-181) and 581 (p. 182); Samuel Lewis,
A Topographical Dictionary of Wales (London, 1834), vol. 1 'Dolgelley' and vol. 2 'Llanddervel', 'Llanvachreth' and
'Trawsvynydd'; Emil Hübner, Inscriptiones Britanniae Christianae (Berlin and London, 1876), no. 131; John Rhys,
'Epigraphic Notes', Archaeologia Cambrensis, 5th series, vol. 14 (1897), pp. 136-137.
Reused keys: f16a-lewis-trawsfynydd (Lewis 1849), b3a-wcd-idris and b3a-lloyd-meirionydd (Bartrum; Lloyd), st-porius
(Amgueddfa Cymru), m13-gpc-llech, m16-gpc-maen, m18-gpc-llwyd, m38-gpc-rhos, m16-gpc-sarn (Geiriadur Prifysgol Cymru).
Care taken: the Ogam-like marks on Llech Idris are told only in Cadw's words (marks that appear artificial), never as an
inscription. The Porius stone is told as the site tells it elsewhere (src/stones.py, src/town_rich_north.py): its words
as Hübner and Amgueddfa Cymru give them. Cadw's "probably" stays for every date; the records for Llech Idris and Maen
Llwyd give no date, so none is given for them. Maen Llwyd: Cadw's record speaks of two stones; the Commission in 1914
recorded one 5 ft stone on the farm of Bryn y maenllwyd; both are told as each gave them. No size is given for Maen
Llwyd beyond the Commission's 5 ft. The disused railway at Dolddeuli is left unnamed: no source names it.
Distances from lat/lon (Cadw: Llech Idris 52.86222,-3.88624; Maen Llwyd 52.87863,-3.92259; Llyn Gafr 52.71026,-3.90524;
Dolddeuli 52.79717,-3.74260; Maen y Rhos 52.94773,-3.53929; site lists: Tomen y Mur 52.948,-3.930, Cymer Abbey
52.7583,-3.8962, file 67 pin 52.68626,-4.03429, file 70 pin 52.82190,-4.10381, file 66 pin 52.58280,-3.97520;
Inventory: axehead find 52 42 28, -3 54 45; Carreg y big 52 43 11, -3 55 40; Ffynnon Derfel 52 55 20, -3 31 13):
Llech Idris to Maen Llwyd 1.9 miles NW; to Tomen y Mur 6.2 miles NNW; to Cymer Abbey 7.2 miles S; to Dolddeuli 7.5
miles SE; to Llyn Gafr 10.5 miles S; to Maen y Rhos 15.6 miles ENE; to the Llanbedr page pin 9.5 miles WSW; Maen Llwyd
to Tomen y Mur 4.8 miles N; Llyn Gafr to Cymer Abbey 3.3 miles N; to the axehead find 0.3 miles WSW; to Carreg y big
1.1 miles NW; to the Arthog page pin 5.7 miles WSW; to the Tywyn page pin 9.3 miles SSW; Dolddeuli to Llyn Gafr 9.1
miles SW; to Cymer Abbey 7.0 miles WSW; to Maen y Rhos 13.4 miles NE; Maen y Rhos to Ffynnon Derfel 1.9 miles SSE.
House rules (EDITORIAL.md): Britons and Cymry; Cymraeg and the Cymry on English pages; miles, metres only for sizes
and heights; the site speaks as "I" and never says how "I" feels; no opening times or prices. New sources have the
prefix m76-. No Wikipedia.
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
_INVBY = ("Royal Commission on Ancient and Historical Monuments in Wales (scan on the Internet Archive)",
          "Comisiwn Brenhinol Henebion Cymru (sgan ar yr Internet Archive)")
_INVT = "An Inventory of the Ancient Monuments in Wales and Monmouthshire, VI, County of Merioneth (London, 1921)"
_INVU = _IA + "inventoryofanci06roya"

_LI = "m76-cadw-llech"
_ML = "m76-cadw-maenllwyd"
_LG = "m76-cadw-gafr"
_DD = "m76-cadw-dolddeuli"
_MR = "m76-cadw-rhos"
_ITR = "m76-inv-llech"
_ISA = "m76-inv-sarn"
_IDM = "m76-inv-dolmynach"
_IBR = "m76-inv-brithdir"
_ILD = "m76-inv-llandderfel"
_ILF = "m76-inv-llanfor"
_LTR = "m76-lewis-traws"
_LDO = "m76-lewis-dolgelley"
_LLD = "m76-lewis-llanddervel"
_LLV = "m76-lewis-llanvachreth"
_HUB = "m76-hubner"
_RHY = "m76-rhys1897"
_L49 = "f16a-lewis-trawsfynydd"
_WID = "b3a-wcd-idris"
_LMR = "b3a-lloyd-meirionydd"
_POR = "st-porius"
_GLE = "m13-gpc-llech"
_GMA = "m16-gpc-maen"
_GLW = "m18-gpc-llwyd"
_GRH = "m38-gpc-rhos"
_GSA = "m16-gpc-sarn"
_ALL = _LI + "," + _ML + "," + _LG + "," + _DD + "," + _MR


def _page(pairs):
    return dict(en=[a for a, b in pairs], cy=[b for a, b in pairs])


# ---------- the sources ----------
CITES[_LI] = src(
    "Cadw: ME072", "Cadw: ME072", "Llech Idris, Trawsfynydd, scheduled monument ME072", *_CADW,
    "Cadw’s description: ‘A very impressive standing stone remains as previously described. It is made from a slice of flat-bedded rock, with its broad sides on the south-west and north-east. It overlooks and dominates the stretch of the valley of the Afon Gain running up to the north-east of it. A number of interesting marks can be seen on the NE face. These are clearest towards the base of the face, where sheep rub means there is less vegetation growth, though there are also a number on the right-hand (north) side of the face, which appear similar to Ogam marks. These appear to be artificial, and do not look like random scratches.’",
    "Disgrifiad Cadw: mae maen hir trawiadol iawn yn aros fel y’i disgrifiwyd o’r blaen. Fe’i gwnaed o dafell o graig wastad ei gwely, a’i ochrau llydan ar y de-orllewin a’r gogledd-ddwyrain. Mae’n edrych dros ran o ddyffryn Afon Gain sy’n rhedeg i fyny i’r gogledd-ddwyrain ohono, ac yn ei meddiannu. Gwelir nifer o farciau diddorol ar yr wyneb gogledd-ddwyreiniol. Maent gliriaf tua gwaelod yr wyneb, lle mae rhwbio’r defaid yn golygu bod llai o dyfiant, ond mae nifer hefyd ar ochr dde (ogleddol) yr wyneb, sy’n ymddangos yn debyg i farciau Ogam. Ymddengys eu bod yn artiffisial, ac nid ydynt yn edrych fel crafiadau ar hap.",
    url=_AM + "130316-llech-idris-trawsfynydd")
CITES[_ML] = src(
    "Cadw: ME115", "Cadw: ME115", "Maen Llwyd Standing Stones, Trawsfynydd, scheduled monument ME115", *_CADW,
    "Cadw’s description: ‘The two stones stand in an area which is clearly often damp, with a drainage ditch immediately to the NW of the larger stone, and another c 1.5 m to its NE - rather further than this from the smaller stone.’",
    "Disgrifiad Cadw: saif y ddau faen mewn man sy’n amlwg yn aml yn wlyb, gyda ffos ddraenio yn union i’r gogledd-orllewin o’r maen mwyaf, ac un arall tua 1.5 m i’r gogledd-ddwyrain ohono, ychydig ymhellach na hynny o’r maen lleiaf.",
    url=_AM + "130416-maen-llwyd-standing-stones-trawsfynydd")
CITES[_LG] = src(
    "Cadw: ME219", "Cadw: ME219", "Llyn Gafr Standing Stone, Dolgellau, scheduled monument ME219", *_CADW,
    "Cadw’s description: ‘The monument comprises a large, impressive and well-preserved standing stone, which probably dates to the Early Bronze Age (c. 2000-1500 BC). It is some 2.5m high, 2m wide and 1m thick, with the longer axis aligned north to south. It is situated in a prominent position on the shoulder of a col or bwlch to the north-east of Llyn Gafr on the north face of Cadair Idris.’",
    "Disgrifiad Cadw: mae’r heneb yn cynnwys maen hir mawr, trawiadol a chyflawn, o’r Oes Efydd Gynnar yn ôl pob tebyg (tua 2000–1500 CC). Mae tua 2.5 m o uchder, 2 m o led ac 1 m o drwch, a’i echel hwyaf yn rhedeg o’r gogledd i’r de. Saif mewn man amlwg ar ysgwydd bwlch i’r gogledd-ddwyrain o Lyn Gafr ar wyneb gogleddol Cadair Idris.",
    url=_AM + "130356-llyn-gafr-standing-stone-dolgellau")
CITES[_DD] = src(
    "Cadw: ME226", "Cadw: ME226", "Dolddeuli Standing Stone, Llanuwchllyn, scheduled monument ME226", *_CADW,
    "Cadw’s description: ‘The monument comprises the remains of a large, impressive and well-preserved standing stone, which probably dates to the Early Bronze Age (c. 2000-1500 BC). It is some 1.44m high, 1.05m wide and 0.60m thick, with the longer axis aligned north-east to south-west. It is situated in a valley bottom position at the foot of a disused railway embankment.’",
    "Disgrifiad Cadw: mae’r heneb yn cynnwys gweddillion maen hir mawr, trawiadol a chyflawn, o’r Oes Efydd Gynnar yn ôl pob tebyg (tua 2000–1500 CC). Mae tua 1.44 m o uchder, 1.05 m o led a 0.60 m o drwch, a’i echel hwyaf yn rhedeg o’r gogledd-ddwyrain i’r de-orllewin. Saif ar waelod dyffryn wrth droed hen arglawdd rheilffordd nas defnyddir mwyach.",
    url=_AM + "129406-dolddeuli-standing-stone-llanuwchllyn")
CITES[_MR] = src(
    "Cadw: ME228", "Cadw: ME228", "Maen y Rhos Standing Stone, Llandderfel, scheduled monument ME228", *_CADW,
    "Cadw’s description: ‘The monument comprises the remains of a large, impressive and well-preserved standing stone, which probably dates to the Early Bronze Age (c. 2000-1500 BC). It is some 1.7m high, 0.75m wide and 0.45m thick, with the longer axis aligned north-east to south-west. It is situated in an upland valley at the head of Nant Lleidiog and is associated with burnt mounds.’",
    "Disgrifiad Cadw: mae’r heneb yn cynnwys gweddillion maen hir mawr, trawiadol a chyflawn, o’r Oes Efydd Gynnar yn ôl pob tebyg (tua 2000–1500 CC). Mae tua 1.7 m o uchder, 0.75 m o led a 0.45 m o drwch, a’i echel hwyaf yn rhedeg o’r gogledd-ddwyrain i’r de-orllewin. Saif mewn dyffryn ucheldir ym mhen Nant Lleidiog ac mae’n gysylltiedig â thwmpathau llosg.",
    url=_AM + "130425-maen-y-rhos-standing-stone-llandderfel")
CITES[_ITR] = src(
    "RCAHMW Merioneth Inventory, 1921, p. 178", "Rhestr Meirionnydd y Comisiwn, 1921, t. 178", _INVT + ", Trawsfynydd, nos. 564–566, p. 178", *_INVBY,
    "No. 564, Bedd Porius: ‘This famous stone … lies flat upon a low mound of small stones’; visited 3 September 1913. No. 565, Llech Idris, under ‘Meini hirion’: ‘This is a well-known monolith of 10 feet maximum height, standing about 300 yards south-west of the stone of Porius. Tithe Schedule, No. 2299.—Visited, 3rd September, 1913.’ (Fig. 147, a drawing of the stone.) No. 566, Maenllwyd: ‘A stone standing slightly out of the perpendicular on the farm of Bryn y maenllwyd; its extreme height is 5 ft.—Visited, 14th September, 1914.’",
    "Rhif 564, Bedd Porius: mae’r maen enwog hwn yn gorwedd yn wastad ar dwmpath isel o gerrig mân; ymwelwyd ag ef 3 Medi 1913. Rhif 565, Llech Idris, dan ‘Meini hirion’: monolith adnabyddus, 10 troedfedd ar ei uchaf, yn sefyll tua 300 llath i’r de-orllewin o garreg Porius; Rhestr y Degwm, rhif 2299; ymwelwyd ag ef 3 Medi 1913 (Ffig. 147, llun o’r maen). Rhif 566, Maenllwyd: maen yn sefyll ychydig allan o’r unionsyth ar fferm Bryn y maenllwyd; 5 troedfedd yw ei uchder eithaf; ymwelwyd ag ef 14 Medi 1914.",
    url=_INVU)
CITES[_ISA] = src(
    "RCAHMW Merioneth Inventory, 1921, pp. 180–181", "Rhestr Meirionnydd y Comisiwn, 1921, tt. 180–181", _INVT + ", Trawsfynydd, nos. 571–572, pp. 180–181", *_INVBY,
    "Sarn Elen: near the farm of Plas captain ‘the road is known as “Sarn Elen”’; for about 500 yards above and 500 yards below the farm of Pen y stryd ‘It is here a grassy track with a wide stone paving beneath the turf, the causeway itself slightly raised above the general level, with a ditch on one and sometimes on both sides, bordered at intervals with flat stones laid on edge. Further south it passes within 500 yards to the west of Llech Idris, and becomes identified with, and obscured by, the old Dolgelly-Trawsfynydd road’; traversed September 1914. Ffordd Elen: another road, running roughly west to east from Sarn Elen, ‘passes between Llech Idris and Bedd Porius’.",
    "Sarn Elen: ger fferm Plas captain gelwir y ffordd yn ‘Sarn Elen’; am tua 500 llath uwchlaw a 500 llath islaw fferm Pen y stryd mae’n llwybr glas â phalmant llydan o gerrig dan y dywarchen, y sarn ei hun ychydig yn uwch na’r tir o’i chwmpas, â ffos ar un ochr ac weithiau ar y ddwy, a cherrig gwastad ar eu hymyl yma ac acw ar ei hyd. Ymhellach i’r de mae’n mynd o fewn 500 llath i’r gorllewin o Lech Idris, ac yn uno â hen ffordd Dolgellau–Trawsfynydd ac yn mynd ar goll ynddi; tramwywyd hi ym Medi 1914. Ffordd Elen: mae ffordd arall, yn rhedeg yn fras o’r gorllewin i’r dwyrain o Sarn Elen, yn mynd rhwng Llech Idris a Bedd Porius.",
    url=_INVU)
CITES[_IDM] = src(
    "RCAHMW Merioneth Inventory, 1921, p. 182", "Rhestr Meirionnydd y Comisiwn, 1921, t. 182", _INVT + ", Trawsfynydd, no. 581, Dol mynach, p. 182", *_INVBY,
    "Dol mynach, a meadow: ‘The name cannot be explained otherwise than by the suggestion that it was part of the possessions of the Abbey of Cymmer in this parish. It may be added that in the meadow on the opposite bank of the river Cain is the inscribed slab of Porius, that at the bottom of Dol mynach the stream is crossed by Pont y mynach which leads into the field where stands the Llech Idris, and that Sarn Elen … is not more than 500 yards away. The monks of Cymmer Abbey at the dissolution of the monastery had property in the parish of Trawsfynydd to the value of £5 per annum … one tenement is called Bedd y keydon (or keydou), which may have reference to the grave of Porius.’",
    "Dol mynach, gweirglodd: ni ellir esbonio’r enw ond drwy awgrymu ei bod yn rhan o eiddo Abaty Cymer yn y plwyf hwn. Gellir ychwanegu bod slab arysgrifedig Porius yn y weirglodd ar lan arall afon Cain, bod Pont y mynach ar waelod Dol mynach yn croesi’r nant ac yn arwain i’r cae lle saif Llech Idris, a bod Sarn Elen heb fod yn fwy na 500 llath i ffwrdd. Adeg diddymu’r fynachlog roedd gan fynaich Abaty Cymer eiddo ym mhlwyf Trawsfynydd gwerth £5 y flwyddyn; gelwir un daliad yn Bedd y keydon (neu keydou), a allai gyfeirio at fedd Porius.",
    url=_INVU)
CITES[_IBR] = src(
    "RCAHMW Merioneth Inventory, 1921, pp. 9–11", "Rhestr Meirionnydd y Comisiwn, 1921, tt. 9–11", _INVT + ", Brithdir and Islaw’r Dre, nos. 20 and 32, pp. 9–11", *_INVBY,
    "No. 20, Carreg y big, ‘the peaked stone’: on a field called Cae Carreg y big on the farm of Penryn Gwyn ‘is a prostrate monolith which, owing to a projection from one of its sides, is called the “peaked” or “pointed” stone. It is said that there were formerly two stones which stood close together. About the year 1822 one was upset by treasure seekers, and a grave exposed which contained bones’ (Morris, Cantref Meirionydd, 1890, p. 90); visited 25 September 1913. No. 32, Bronze Axehead (p. 11): ‘In Morris’s Cantref Meirionydd (pp. 89, 312) it is stated that about the year 1878 a bronze axehead weighing about two pounds was found somewhere between the lakes “Llyn Gafr” and “Llyn y Gader,” and near lat. 52° 42′ 28″, long. 3° 54′ 45″. It passed into the possession of Mr. Llewelyn Pritchard, station-master, Dolgelly, who is said to have presented or disposed of it to a London museum.’",
    "Rhif 20, Carreg y big: ar gae o’r enw Cae Carreg y big ar fferm Penryn Gwyn mae monolith yn gorwedd ar ei hyd, a elwir y maen ‘pigog’ oherwydd bod darn yn ymwthio o un o’i ochrau. Dywedir bod dau faen yn sefyll yn agos at ei gilydd gynt. Tua 1822 dymchwelwyd un gan helwyr trysor, a dinoethwyd bedd ag esgyrn ynddo (Morris, Cantref Meirionydd, 1890, t. 90); ymwelwyd ag ef 25 Medi 1913. Rhif 32, Bwyell Efydd (t. 11): yn Cantref Meirionydd Morris (tt. 89, 312) dywedir i fwyell efydd tua dau bwys o bwysau gael ei chanfod tua 1878 rywle rhwng llynnoedd Llyn Gafr a Llyn y Gader, ger lledred 52° 42′ 28″, hydred 3° 54′ 45″. Daeth i feddiant Mr Llewelyn Pritchard, gorsaf-feistr Dolgellau, y dywedir iddo ei rhoi neu ei gwerthu i amgueddfa yn Llundain.",
    url=_INVU)
CITES[_ILD] = src(
    "RCAHMW Merioneth Inventory, 1921, pp. 67–70", "Rhestr Meirionnydd y Comisiwn, 1921, tt. 67–70", _INVT + ", Llandderfel, nos. 179–181, pp. 67–70", *_INVBY,
    "No. 179, the parish church, ‘Ded: St. Derfel “gadarn,” or “the valiant.”’ No. 180, Fynnon Derfel (lat. 52° 55′ 20″, long. 3° 31′ 13″): ‘there is merely a stone slab about 2 feet long, which, with some rude masonry, protects the spring and forms a small reservoir, about 4 feet wide’; visited 20 June 1913. No. 181, Sarn Elen: ‘This old trackway enters the northern part of Llandderfel parish from the parish of Llandrillo … and passes through the farm yards of Hengaer … ucha and issa, having a generally northern direction.’",
    "Rhif 179, eglwys y plwyf, wedi’i chysegru i Sant Derfel ‘gadarn’, neu ‘y dewr’. Rhif 180, Ffynnon Derfel (lledred 52° 55′ 20″, hydred 3° 31′ 13″): dim ond slab carreg tua 2 droedfedd o hyd, sydd, gyda pheth gwaith maen garw, yn gwarchod y tarddiad ac yn ffurfio cronfa fechan tua 4 troedfedd o led; ymwelwyd â hi 20 Mehefin 1913. Rhif 181, Sarn Elen: daw’r hen lwybr hwn i ran ogleddol plwyf Llandderfel o blwyf Llandrillo ac mae’n mynd drwy fuarthau ffermydd Hengaer Ucha ac Isa, tua’r gogledd ar y cyfan.",
    url=_INVU)
CITES[_ILF] = src(
    "RCAHMW Merioneth Inventory, 1921, p. 117", "Rhestr Meirionnydd y Comisiwn, 1921, t. 117", _INVT + ", Llanfor, no. 366, p. 117", *_INVBY,
    "The parish church of Llanfor, ‘Ded: St. Deiniol’; ‘rural deanery of Penllyn; townships of Ciltalgarth, Garn, Llan, Nant Lleidiog, Penmaen, Rhiwedog uwch and is afon, Ucheldre’.",
    "Eglwys plwyf Llanfor, wedi’i chysegru i Sant Deiniol; deoniaeth wledig Penllyn; trefgorddau Ciltalgarth, Garn, Llan, Nant Lleidiog, Penmaen, Rhiwedog uwch ac is afon, Ucheldre.",
    url=_INVU)
CITES[_LTR] = src(
    "Lewis, 1834, ‘Trawsvynydd’", "Lewis, 1834, ‘Trawsvynydd’", _LEWIS2 + ", ‘Trawsvynydd (Traws-Vynydd)’", *_LEWIS,
    "A parish in the hundred of Ardudwy, 12 miles north by west of Dolgellau, with 1,450 people; the village ‘is situated on an eminence in an exposed and open mountainous district, on the turnpike road from Tan y bwlch to Dolgelley’; the parish ‘is more than ten miles in length and eight in breadth’; the church is ‘dedicated to St. Madryn’; Castell Prysor, in ‘a pass between the hills on the left of the road from Trawsvynydd to Bala’, ‘built of stone without any cement’, with ‘part of a Roman road, now called “the Sarn Helen,” which is still visible at no great distance’; ‘On a farm in this parish, called Llech Idris, is Bedd Porus, or “the grave of Porus,” over which is a flat stone’; ‘Near this spot is an upright stone, called Llech Idris, from which the farm takes its name’, which tradition said took its name ‘from a giant named Idris’, ‘but it appears to be simply one of those monumental stones so frequently found in this country. Near the Sarn Helen are several tumuli, in one of which were found five urns’; Humphrey Lloyd, bishop of Bangor, was born in the parish about 1600, ‘and Sion and Rhys Cain, both eminent bards, were also natives of this parish’.",
    "Plwyf yn hwndrwd Ardudwy, 12 milltir i’r gogledd wrth orllewin o Ddolgellau, â 1,450 o bobl; saif y pentref ar godiad tir mewn ardal fynyddig agored, ar y ffordd dyrpeg o Dan-y-bwlch i Ddolgellau; mae’r plwyf dros ddeg milltir o hyd ac wyth o led; cysegrwyd yr eglwys i Sant Madryn; Castell Prysor, mewn bwlch rhwng y bryniau ar y chwith i’r ffordd o Drawsfynydd i’r Bala, wedi’i godi o gerrig heb forter, gyda rhan o ffordd Rufeinig, a elwir yn awr yn Sarn Helen, i’w gweld o hyd heb fod ymhell; ar fferm yn y plwyf o’r enw Llech Idris mae Bedd Porus, a charreg wastad drosto; gerllaw mae maen unionsyth, Llech Idris, a roes ei enw i’r fferm, ac yn ôl traddodiad cafodd ei enw gan gawr o’r enw Idris; ymddengys mai un o’r meini coffa a geir mor aml yn y wlad hon ydyw. Ger Sarn Helen mae sawl twmpath, ac mewn un ohonynt cafwyd pum wrn; ganwyd Humphrey Lloyd, esgob Bangor, yn y plwyf tua 1600, ac roedd Siôn a Rhys Cain, dau fardd amlwg, hefyd yn frodorion o’r plwyf.",
    url=_LU2)
CITES[_LDO] = src(
    "Lewis, 1834, ‘Dolgelley’", "Lewis, 1834, ‘Dolgelley’", _LEWIS1 + ", ‘Dolgelley (Dolgellau, or Dolgelleu)’", *_LEWIS,
    "The Roman road on its course ‘from Menapia (St. David’s) to Segontium (Carnarvon)’ passed by the town, ‘between which and Trawsvynydd, at a place called Pen y Stryd, or “the head of the street,” part of it may yet be traced’; a golden torque was found ‘on the 2nd of September, 1823, on the margin of Llyn Gwernan, near the northern cliffs of Cader Idris’; ‘Among the principal objects claiming notice is the towering Cader Idris, “the seat of Idris,” situated in this parish, the summit of which is two thousand eight hundred and fifty feet above the level of Dolgelley green’; about two miles north-east of the falls of the Mawddach, ‘in a deep, narrow, and thickly wooded valley, are the cascades of Pistyll Cain and Pistyll Mawddach’, where ‘the river Cayne rushes with noisy and impetuous rage’ over ‘a rugged ledge of rocks, about two hundred feet in height, nearly perpendicular’.",
    "Âi’r ffordd Rufeinig ar ei thaith o Menapia (Tyddewi) i Segontium (Caernarfon) heibio i’r dref, a rhwng y dref a Thrawsfynydd, mewn lle o’r enw Pen y Stryd, ‘pen y stryd’, gellir olrhain rhan ohoni o hyd; cafwyd torch aur ar 2 Medi 1823 ar lan Llyn Gwernan, ger clogwyni gogleddol Cadair Idris; ymhlith y prif bethau sy’n hawlio sylw mae Cadair Idris uchel, ‘cadair Idris’, yn y plwyf hwn, a’i chopa ddwy fil wyth cant a hanner cant o droedfeddi uwchlaw lawnt Dolgellau; tua dwy filltir i’r gogledd-ddwyrain, mewn dyffryn dwfn, cul a choediog, mae rhaeadrau Pistyll Cain a Phistyll Mawddach, lle rhuthra afon Cain yn swnllyd ac yn wyllt dros silff arw o greigiau tua dau gan troedfedd o uchder, bron yn unionsyth.",
    url=_LU1)
CITES[_LLD] = src(
    "Lewis, 1834, ‘Llanddervel’", "Lewis, 1834, ‘Llanddervel’", _LEWIS2 + ", ‘Llanddervel (Llan-Ddervel)’", *_LEWIS,
    "A parish chiefly in the hundred of Penllyn, 4 miles east-north-east of Bala, with 956 people; ‘The village is pleasantly situated on the south road from Bala to Corwen, near the river Dee’; from the higher grounds the prospect takes in ‘the ranges of the Arenig and Berwyn mountains, Cader Idris, the Arans … the vale of Penllyn, Bala lake’; the church is ‘dedicated to St. Dervel Gadarn, or Dervel the Strong, who lived at the close of the sixth century, and was one of the abbots of the monastery of Bardsey Island’; ‘Over the screen was anciently a figure of St. Dervel, carved in wood, which was removed to London in 1538, and used as part of the fuel which consumed Friar Forest’; ‘the carved figure of a red stag is still preserved as a relic of the image of the saint’.",
    "Plwyf yn hwndrwd Penllyn yn bennaf, 4 milltir i’r dwyrain-gogledd-ddwyrain o’r Bala, â 956 o bobl; saif y pentref yn braf ar y ffordd ddeheuol o’r Bala i Gorwen, ger afon Dyfrdwy; o’r tir uwch gwelir cadwyni’r Arenig a’r Berwyn, Cadair Idris, yr Aran, dyffryn Penllyn a Llyn Tegid; cysegrwyd yr eglwys i Sant Derfel Gadarn, a oedd yn byw ar ddiwedd y chweched ganrif ac a oedd yn un o abadau mynachlog Ynys Enlli; uwchben y sgrin gynt roedd delw o Sant Derfel, wedi’i cherfio mewn pren, a symudwyd i Lundain yn 1538 a’i defnyddio’n rhan o’r tanwydd a losgodd y Brawd Forest; cedwir o hyd ddelw gerfiedig o garw coch yn grair o ddelw’r sant.",
    url=_LU2)
CITES[_LLV] = src(
    "Lewis, 1834, ‘Llanvachreth’", "Lewis, 1834, ‘Llanvachreth’", _LEWIS2 + ", ‘Llanvachreth (Llan-Vachreth)’", *_LEWIS,
    "A parish 3½ miles north-north-east of Dolgellau, with 948 people: it ‘occupies a sequestered situation nearly in the centre of the county, and extends about nine miles in length and six in breadth. The surface is boldly varied, rising in some parts into rocky eminences and mountainous elevations, the latter affording pasturage for young cattle and sheep’.",
    "Plwyf 3½ milltir i’r gogledd-gogledd-ddwyrain o Ddolgellau, â 948 o bobl: mae mewn lle diarffordd bron yng nghanol y sir, ac yn ymestyn tua naw milltir o hyd a chwech o led. Mae’r tir yn amrywiol iawn, yn codi mewn mannau yn fryniau creigiog a mynyddoedd, sy’n rhoi porfa i wartheg ifanc a defaid.",
    url=_LU2)
CITES[_HUB] = src(
    "Hübner, 1876, no. 131", "Hübner, 1876, rhif 131", "Emil Hübner, Inscriptiones Britanniae Christianae (Berlin and London, 1876), no. 131", "Emil Hübner (scan on the Internet Archive)", "Emil Hübner (sgan ar yr Internet Archive)",
    "The Porius stone, with older notes: one, signed Llwyd, calls it ‘Bedh Porws or Porus’ grave’; John Rhys: ‘A stone on the farm of Llech Idris, about three miles beyond Trawsfynydd, not far from what is I believe the old road to Dolgelley’. Hübner’s reading: ‘Porius hic in tumulo iacit, homo christianus fuit’.",
    "Carreg Porius, gyda nodiadau hŷn: mae un, wedi’i llofnodi gan Llwyd, yn ei galw’n ‘Bedh Porws or Porus’ grave’, sef bedd Porws; John Rhys: carreg ar fferm Llech Idris, tua thair milltir y tu hwnt i Drawsfynydd, heb fod ymhell o’r hyn a gredai ef oedd yr hen ffordd i Ddolgellau. Darlleniad Hübner: ‘Porius hic in tumulo iacit, homo christianus fuit’.",
    url=_IA + "inscriptionesbr00hbgoog")
CITES[_RHY] = src(
    "Rhys, 1897, pp. 136–137", "Rhys, 1897, tt. 136–137", "John Rhys, ‘Epigraphic Notes’, Archaeologia Cambrensis, 5th series, vol. 14 (1897), pp. 136–137", "John Rhys (scan on the Internet Archive)", "John Rhys (sgan ar yr Internet Archive)",
    "Under the heading ‘Llech Idris, Trawsfynydd, Merionethshire’: ‘While on a visit at Glyn Malden last June, Mrs. Griffith and Miss Lucy Griffith accompanied me on a visit to the “Porius” Stone. I had seen it previously many years ago in drenching rain’; with a drawing, ‘Fig. 3.—Llech Idris, Trawsfynydd, Merionethshire.’",
    "Dan y pennawd ‘Llech Idris, Trawsfynydd, Merionethshire’: tra oedd ar ymweliad â Glyn Malden y Mehefin cynt, aeth Mrs Griffith a Miss Lucy Griffith gydag ef i weld carreg ‘Porius’; roedd wedi’i gweld o’r blaen flynyddoedd lawer ynghynt mewn glaw trwm; gyda llun, ‘Fig. 3.—Llech Idris, Trawsfynydd, Merionethshire.’",
    url=_IA + "sim_archaeologia-cambrensis_1897-04_14_54")


LONG["llech-idris-and-the-standing-stones-of-meirionnydd"] = _page([
    ("Across Meirionnydd, from the moorland above Trawsfynydd to the north face of Cadair Idris and the hills of Penllyn, five standing-stone monuments are protected by law, and this page tells them together. Llech Idris, a great slab of flat-bedded rock, stands over the valley of the Afon Gain near Trawsfynydd, with marks on its face that Cadw judges artificial. 1.9 miles away, the Maen Llwyd stones stand on damp ground. High on Cadair Idris, the Llyn Gafr stone rises on the shoulder of a bwlch; at Dolddeuli a stone stands on a valley floor; and at the head of Nant Lleidiog, by Llandderfel, Maen y Rhos stands, associated by Cadw with burnt mounds.[[cite:" + _ALL + "]]",
     "Ar draws Meirionnydd, o’r rhostir uwchben Trawsfynydd i wyneb gogleddol Cadair Idris a bryniau Penllyn, mae pum heneb o feini hirion wedi’u gwarchod gan y gyfraith, ac mae’r dudalen hon yn eu hadrodd gyda’i gilydd. Saif Llech Idris, tafell fawr o graig wastad ei gwely, uwchben dyffryn Afon Gain ger Trawsfynydd, a marciau ar ei wyneb y mae Cadw yn eu barnu’n artiffisial. 1.9 milltir i ffwrdd saif meini Maen Llwyd ar dir gwlyb. Yn uchel ar Gadair Idris cwyd maen Llyn Gafr ar ysgwydd bwlch; yn Nolddeuli saif maen ar lawr dyffryn; ac ym mhen Nant Lleidiog, ger Llandderfel, saif Maen y Rhos, y mae Cadw yn ei gysylltu â thwmpathau llosg.[[cite:" + _ALL + "]]"),
    ("Cadw’s records of the five are short, so their story is told here with the country round them: the Royal Commission’s survey of the county, whose visits to these places were made in 1913 and 1914 and printed in 1921; Samuel Lewis’s account of the parishes in 1834; the old notes on the stone of Porius that lies near Llech Idris; and the road called Sarn Elen that runs past it.[[cite:" + _ALL + "," + _ITR + "," + _LTR + "," + _HUB + "," + _ISA + "]]",
     "Mae cofnodion Cadw am y pump yn fyr, felly adroddir eu hanes yma gyda’r wlad o’u cwmpas: arolwg y Comisiwn Brenhinol o’r sir, y gwnaed ei ymweliadau â’r mannau hyn yn 1913 a 1914 ac a argraffwyd yn 1921; hanes Samuel Lewis am y plwyfi yn 1834; yr hen nodiadau ar garreg Porius sy’n gorwedd ger Llech Idris; a’r ffordd a elwir Sarn Elen sy’n rhedeg heibio iddi.[[cite:" + _ALL + "," + _ITR + "," + _LTR + "," + _HUB + "," + _ISA + "]]"),
    ("|| Kind | Five scheduled standing-stone monuments, one of them a pair of stones[[cite:" + _ALL + "]]",
     "|| Math | Pum heneb gofrestredig o feini hirion, ac un ohonynt yn bâr o feini[[cite:" + _ALL + "]]"),
    ("|| Monuments | Llech Idris, Trawsfynydd (ME072); Maen Llwyd Standing Stones, Trawsfynydd (ME115); Llyn Gafr Standing Stone, Dolgellau (ME219); Dolddeuli Standing Stone, Llanuwchllyn (ME226); Maen y Rhos Standing Stone, Llandderfel (ME228)[[cite:" + _ALL + "]]",
     "|| Henebion | Llech Idris, Trawsfynydd (ME072); Meini Hirion Maen Llwyd, Trawsfynydd (ME115); Maen Hir Llyn Gafr, Dolgellau (ME219); Maen Hir Dolddeuli, Llanuwchllyn (ME226); Maen Hir Maen y Rhos, Llandderfel (ME228)[[cite:" + _ALL + "]]"),
    ("|| Where | Meirionnydd: Llech Idris and Maen Llwyd by Trawsfynydd; Llyn Gafr on the north face of Cadair Idris; Dolddeuli on a valley floor; Maen y Rhos at the head of Nant Lleidiog[[cite:" + _ALL + "]]",
     "|| Ble | Meirionnydd: Llech Idris a Maen Llwyd ger Trawsfynydd; Llyn Gafr ar wyneb gogleddol Cadair Idris; Dolddeuli ar lawr dyffryn; Maen y Rhos ym mhen Nant Lleidiog[[cite:" + _ALL + "]]"),
    ("|| Date | Llyn Gafr, Dolddeuli and Maen y Rhos probably Early Bronze Age, c. 2000–1500 BC (Cadw)[[cite:" + _LG + "," + _DD + "," + _MR + "]]",
     "|| Dyddiad | Llyn Gafr, Dolddeuli a Maen y Rhos o’r Oes Efydd Gynnar yn ôl pob tebyg, tua 2000–1500 CC (Cadw)[[cite:" + _LG + "," + _DD + "," + _MR + "]]"),
    ("|| Tallest | Llech Idris, 10 feet at its highest (Royal Commission, 1913)[[cite:" + _ITR + "]]",
     "|| Talaf | Llech Idris, 10 troedfedd ar ei uchaf (y Comisiwn Brenhinol, 1913)[[cite:" + _ITR + "]]"),

    ("## Where Does Llech Idris Stand?",
     "## Ble Mae Llech Idris yn Sefyll?"),
    ("Llech Idris stands on the farm that takes its name, ‘about three miles beyond Trawsfynydd’ in the words of John Rhys. Cadw describes it as a very impressive standing stone, ‘made from a slice of flat-bedded rock, with its broad sides on the south-west and north-east’. It ‘overlooks and dominates the stretch of the valley of the Afon Gain running up to the north-east of it’.[[cite:" + _LI + "," + _HUB + "]]",
     "Saif Llech Idris ar y fferm sy’n dwyn ei enw, tua thair milltir y tu hwnt i Drawsfynydd yng ngeiriau John Rhys. Mae Cadw yn ei ddisgrifio’n faen hir trawiadol iawn, wedi’i wneud o dafell o graig wastad ei gwely, a’i ochrau llydan ar y de-orllewin a’r gogledd-ddwyrain. Mae’n edrych dros ran o ddyffryn Afon Gain sy’n rhedeg i fyny i’r gogledd-ddwyrain ohono, ac yn ei meddiannu.[[cite:" + _LI + "," + _HUB + "]]"),
    ("The Royal Commission came to it on 3 September 1913 and set it down under its Meini hirion: ‘a well-known monolith of 10 feet maximum height, standing about 300 yards south-west of the stone of Porius’. The Commission noted its field in the tithe schedule, number 2299, and printed a drawing of it, its figure 147.[[cite:" + _ITR + "]]",
     "Daeth y Comisiwn Brenhinol ato ar 3 Medi 1913 a’i gofnodi dan ei Feini hirion: monolith adnabyddus, 10 troedfedd ar ei uchaf, yn sefyll tua 300 llath i’r de-orllewin o garreg Porius. Nododd y Comisiwn ei gae yn rhestr y degwm, rhif 2299, ac argraffodd lun ohono, ei ffigur 147.[[cite:" + _ITR + "]]"),

    ("## What Are the Marks on Its Face?",
     "## Beth Yw’r Marciau ar Ei Wyneb?"),
    ("Cadw records ‘a number of interesting marks’ on the north-east face. They are clearest towards the foot of the stone, ‘where sheep rub means there is less vegetation growth’, and there are more on the right-hand, northern side of the face, ‘which appear similar to Ogam marks’. Cadw’s judgement is plain: ‘These appear to be artificial, and do not look like random scratches.’[[cite:" + _LI + "]]",
     "Mae Cadw yn cofnodi nifer o farciau diddorol ar yr wyneb gogledd-ddwyreiniol. Maent gliriaf tua throed y maen, lle mae rhwbio’r defaid yn golygu bod llai o dyfiant, ac mae rhagor ar ochr dde, ogleddol yr wyneb, sy’n ymddangos yn debyg i farciau Ogam. Mae barn Cadw yn eglur: ymddengys eu bod yn artiffisial, ac nid ydynt yn edrych fel crafiadau ar hap.[[cite:" + _LI + "]]"),
    ("So the sheep of Trawsfynydd, rubbing their fleeces on the stone, have kept the foot of its face clean enough for the marks to be read as marks. Cadw goes no further than that, and neither does this page: the marks are recorded, artificial in Cadw’s judgement, on the face of a stone that already carried a name and a story of its own.[[cite:" + _LI + "]]",
     "Felly mae defaid Trawsfynydd, wrth rwbio’u cnu ar y maen, wedi cadw troed ei wyneb yn ddigon glân i’r marciau gael eu darllen fel marciau. Nid yw Cadw yn mynd ymhellach na hynny, ac nid yw’r dudalen hon ychwaith: mae’r marciau wedi’u cofnodi, yn artiffisial ym marn Cadw, ar wyneb maen a oedd eisoes ag enw a hanes ei hun.[[cite:" + _LI + "]]"),

    ("## Why Is It Called Llech Idris?",
     "## Pam y’i Gelwir yn Llech Idris?"),
    ("A llech in Cymraeg (Welsh) is a slab of stone, a flagstone or gravestone, and also a great rock; the name fits a stone made from a slice of flat-bedded rock. Samuel Lewis, describing Trawsfynydd in 1834, wrote of ‘an upright stone, called Llech Idris, from which the farm takes its name’, and recorded the tradition that it took its name ‘from a giant named Idris’. Lewis counted it ‘one of those monumental stones so frequently found in this country’.[[cite:" + _GLE + "," + _LTR + "," + _L49 + "]]",
     "Ystyr llech yn Gymraeg yw slab o garreg, carreg lawr neu garreg fedd, a hefyd craig fawr; mae’r enw’n gweddu i faen a wnaed o dafell o graig wastad ei gwely. Wrth ddisgrifio Trawsfynydd yn 1834, ysgrifennodd Samuel Lewis am faen unionsyth o’r enw Llech Idris, a roes ei enw i’r fferm, a chofnododd y traddodiad mai gan gawr o’r enw Idris y cafodd ei enw. Cyfrifai Lewis ef yn un o’r meini coffa a geir mor aml yn y wlad hon.[[cite:" + _GLE + "," + _LTR + "," + _L49 + "]]"),
    ("The great mountain of Meirionnydd carries the name of Idris. Peter Bartrum gathers the record: Idris son of Gwyddno was ‘a prince of the line of Meirionydd’, whose death the Annales Cambriae enter under 632; one genealogy calls him Idris Arw or Gawr, ‘the Giant’; and an old note says that he ‘had a cell or an hermitage upon the top of Cader Idris, and per that means the hill beareth y’ name to this day’. A later manuscript tells of Gwely Idris, Idris’s Bed, on the highest crown of the mountain.[[cite:" + _WID + "]]",
     "Mae mynydd mawr Meirionnydd yn dwyn enw Idris. Mae Peter Bartrum yn casglu’r cofnod: roedd Idris fab Gwyddno yn dywysog o linach Meirionnydd, y mae Annales Cambriae yn cofnodi ei farw dan 632; mewn un ach fe’i gelwir yn Idris Arw neu Gawr; a dywed hen nodyn fod ganddo gell neu feudwyfa ar ben Cadair Idris, ac mai felly y cafodd y mynydd ei enw hyd heddiw. Mae llawysgrif ddiweddarach yn sôn am Wely Idris ar goron uchaf y mynydd.[[cite:" + _WID + "]]"),
    ("Meirionnydd itself, J. E. Lloyd writes, took its familiar name from Meirion, or Marianus, said to be a grandson of Cunedda, and ‘it appears to have been for many generations under the rule of its own dynasty’. So the stone above the Gain carries the name of a prince of that line, the same name that Lewis gave in its English form to ‘the towering Cader Idris, “the seat of Idris”’, whose north face, at Llyn Gafr, lies ten and a half miles to the south.[[cite:" + _LMR + "," + _LDO + "]]",
     "Cafodd Meirionnydd ei hun, medd J. E. Lloyd, ei enw cyfarwydd gan Feirion, neu Marianus, ŵyr i Gunedda yn ôl yr hanes, ac ymddengys iddo fod am genedlaethau lawer dan reolaeth ei linach ei hun. Felly mae’r maen uwchben y Gain yn dwyn enw tywysog o’r llinach honno, yr un enw ag a roddodd Lewis i Gadair Idris uchel, ‘cadair Idris’, y mae ei hwyneb gogleddol, wrth Lyn Gafr, ddeg milltir a hanner i’r de.[[cite:" + _LMR + "," + _LDO + "]]"),

    ("## The Grave of Porius",
     "## Bedd Porius"),
    ("Llech Idris has a neighbour. Lewis wrote that on the farm of Llech Idris ‘is Bedd Porus, or “the grave of Porus,” over which is a flat stone’. An older note, printed by Emil Hübner in 1876 and signed Llwyd, calls the stone ‘Bedh Porws or Porus’ grave’; John Rhys placed it ‘on the farm of Llech Idris, about three miles beyond Trawsfynydd, not far from what is I believe the old road to Dolgelley’. Hübner gave its words as ‘Porius hic in tumulo iacit, homo christianus fuit’: Porius lies here in this mound; he was a Christian man.[[cite:" + _LTR + "," + _HUB + "]]",
     "Mae gan Lech Idris gymydog. Ysgrifennodd Lewis fod Bedd Porus, bedd Porus, ar fferm Llech Idris, a charreg wastad drosto. Mae nodyn hŷn, a argraffwyd gan Emil Hübner yn 1876 ac a lofnodwyd gan Llwyd, yn galw’r garreg yn ‘Bedh Porws or Porus’ grave’, sef bedd Porws; gosododd John Rhys hi ar fferm Llech Idris, tua thair milltir y tu hwnt i Drawsfynydd, heb fod ymhell o’r hyn a gredai ef oedd yr hen ffordd i Ddolgellau. Rhoddodd Hübner ei geiriau fel ‘Porius hic in tumulo iacit, homo christianus fuit’: mae Porius yn gorwedd yma yn y twmpath hwn; Cristion ydoedd.[[cite:" + _LTR + "," + _HUB + "]]"),
    ("When the Commission came in 1913, the stone lay flat upon a low mound of small stones, about 300 yards north-east of Llech Idris. John Rhys printed his notes on it in Archaeologia Cambrensis in 1897 under the heading ‘Llech Idris, Trawsfynydd, Merionethshire’, with a drawing, so closely were the two stones tied together in the minds of those who studied them. Amgueddfa Cymru now keeps the Porius stone from Trawsfynydd in the national collection, its words read ‘PORIUS HIC IN TUMULO IACIT HOMO XPIANUS FUIT’.[[cite:" + _ITR + "," + _RHY + "," + _POR + "]]",
     "Pan ddaeth y Comisiwn yn 1913, gorweddai’r garreg yn wastad ar dwmpath isel o gerrig mân, tua 300 llath i’r gogledd-ddwyrain o Lech Idris. Argraffodd John Rhys ei nodiadau arni yn Archaeologia Cambrensis yn 1897 dan y pennawd ‘Llech Idris, Trawsfynydd, Merionethshire’, gyda llun, mor glos yr oedd y ddwy garreg wedi’u clymu ynghyd ym meddyliau’r rhai a’u hastudiai. Mae Amgueddfa Cymru bellach yn cadw carreg Porius o Drawsfynydd yn y casgliad cenedlaethol, a’i geiriau’n darllen ‘PORIUS HIC IN TUMULO IACIT HOMO XPIANUS FUIT’.[[cite:" + _ITR + "," + _RHY + "," + _POR + "]]"),
    ("So one farm above the Gain held two monuments of two ages: the tall slab of the standing stone, and the stone that names a Christian man of the Britons and the mound he lies in. Both were recorded by their place, and both kept the farm’s name alive in the books of the antiquaries.[[cite:" + _LTR + "," + _ITR + "," + _POR + "]]",
     "Felly roedd gan un fferm uwchben y Gain ddwy heneb o ddwy oes: slab tal y maen hir, a’r garreg sy’n enwi Cristion o blith y Brythoniaid a’r twmpath y gorwedd ynddo. Cofnodwyd y ddwy wrth eu lle, a chadwodd y ddwy enw’r fferm yn fyw yn llyfrau’r hynafiaethwyr.[[cite:" + _LTR + "," + _ITR + "," + _POR + "]]"),

    ("## Sarn Elen and the Monks’ Meadow",
     "## Sarn Elen a Dôl y Mynach"),
    ("A road runs past the stone. The Commission traversed Sarn Elen through Trawsfynydd in September 1914. By the farm of Pen y stryd it found ‘a grassy track with a wide stone paving beneath the turf, the causeway itself slightly raised above the general level, with a ditch on one and sometimes on both sides, bordered at intervals with flat stones laid on edge’. Further south, ‘it passes within 500 yards to the west of Llech Idris’ before it joins the old road from Dolgellau to Trawsfynydd.[[cite:" + _ISA + "," + _GSA + "]]",
     "Mae ffordd yn rhedeg heibio i’r maen. Tramwyodd y Comisiwn Sarn Elen drwy Drawsfynydd ym Medi 1914. Ger fferm Pen y stryd cafodd lwybr glas â phalmant llydan o gerrig dan y dywarchen, y sarn ei hun ychydig yn uwch na’r tir o’i chwmpas, â ffos ar un ochr ac weithiau ar y ddwy, a cherrig gwastad ar eu hymyl yma ac acw ar ei hyd. Ymhellach i’r de mae’n mynd o fewn 500 llath i’r gorllewin o Lech Idris cyn uno â’r hen ffordd o Ddolgellau i Drawsfynydd.[[cite:" + _ISA + "," + _GSA + "]]"),
    ("Lewis knew the same road in 1834 as the Roman way ‘from Menapia (St. David’s) to Segontium (Carnarvon)’, and wrote that between Dolgellau and Trawsfynydd, ‘at a place called Pen y Stryd, or “the head of the street,” part of it may yet be traced’. Another old road, Ffordd Elen, runs roughly west to east from it and, in the Commission’s words, ‘passes between Llech Idris and Bedd Porius’. North along the line lies the Roman fort of Tomen y Mur, 6.2 miles north-north-west of Llech Idris.[[cite:" + _LDO + "," + _ISA + "]]",
     "Roedd Lewis yn adnabod yr un ffordd yn 1834 fel y ffordd Rufeinig o Menapia (Tyddewi) i Segontium (Caernarfon), ac ysgrifennodd y gellir olrhain rhan ohoni o hyd rhwng Dolgellau a Thrawsfynydd, mewn lle o’r enw Pen y Stryd, ‘pen y stryd’. Mae hen ffordd arall, Ffordd Elen, yn rhedeg yn fras o’r gorllewin i’r dwyrain ohoni, ac yng ngeiriau’r Comisiwn mae’n mynd rhwng Llech Idris a Bedd Porius. I’r gogledd ar hyd y llinell mae caer Rufeinig Tomen y Mur, 6.2 milltir i’r gogledd-gogledd-orllewin o Lech Idris.[[cite:" + _LDO + "," + _ISA + "]]"),
    ("The fields round the stone remember the monks of Cymer. A meadow by the river is called Dol mynach, the monks’ meadow, and the Commission explained the name by the suggestion that it belonged to the Abbey of Cymer. It added that ‘in the meadow on the opposite bank of the river Cain is the inscribed slab of Porius’, and that ‘at the bottom of Dol mynach the stream is crossed by Pont y mynach which leads into the field where stands the Llech Idris’. At the dissolution the monks of Cymer held property in Trawsfynydd worth £5 a year, and one tenement was called Bedd y keydon, which the Commission thought ‘may have reference to the grave of Porius’. Cymer Abbey itself stands 7.2 miles south of Llech Idris.[[cite:" + _IDM + "]]",
     "Mae’r caeau o amgylch y maen yn cofio mynaich Cymer. Gelwir gweirglodd ger yr afon yn Dol mynach, dôl y mynach, ac esboniodd y Comisiwn yr enw drwy awgrymu ei bod yn eiddo i Abaty Cymer. Ychwanegodd fod slab arysgrifedig Porius yn y weirglodd ar lan arall afon Cain, a bod Pont y mynach ar waelod Dol mynach yn croesi’r nant ac yn arwain i’r cae lle saif Llech Idris. Adeg y diddymu roedd gan fynaich Cymer eiddo yn Nhrawsfynydd gwerth £5 y flwyddyn, a gelwid un daliad yn Bedd y keydon, a allai, ym marn y Comisiwn, gyfeirio at fedd Porius. Saif Abaty Cymer ei hun 7.2 milltir i’r de o Lech Idris.[[cite:" + _IDM + "]]"),

    ("## The Parish of Trawsfynydd",
     "## Plwyf Trawsfynydd"),
    ("Lewis described Trawsfynydd as a parish ‘more than ten miles in length and eight in breadth’, its village ‘situated on an eminence in an exposed and open mountainous district’. Its church was dedicated to St Madryn. Castell Prysor stood in a pass on the road to Bala, ‘built of stone without any cement’, and near Sarn Helen were ‘several tumuli, in one of which were found five urns’. Humphrey Lloyd, bishop of Bangor, was born in the parish about 1600, ‘and Sion and Rhys Cain, both eminent bards, were also natives of this parish’.[[cite:" + _LTR + "]]",
     "Disgrifiodd Lewis Drawsfynydd fel plwyf dros ddeg milltir o hyd ac wyth o led, a’i bentref ar godiad tir mewn ardal fynyddig agored. Cysegrwyd ei eglwys i Sant Madryn. Safai Castell Prysor mewn bwlch ar y ffordd i’r Bala, wedi’i godi o gerrig heb forter, a ger Sarn Helen roedd sawl twmpath, ac mewn un ohonynt cafwyd pum wrn. Ganwyd Humphrey Lloyd, esgob Bangor, yn y plwyf tua 1600, ac roedd Siôn a Rhys Cain, dau fardd amlwg, hefyd yn frodorion o’r plwyf.[[cite:" + _LTR + "]]"),
    ("The river below the stone is the Cain of the Commission and the Cayne of Lewis, the Afon Gain of Cadw. Downstream, where it meets the Mawddach, Lewis wrote of the cascades of Pistyll Cain and Pistyll Mawddach ‘in a deep, narrow, and thickly wooded valley’, where ‘the river Cayne rushes with noisy and impetuous rage’ over ‘a rugged ledge of rocks, about two hundred feet in height, nearly perpendicular’. Llech Idris looks up the same river towards its source.[[cite:" + _LDO + "," + _IDM + "," + _LI + "]]",
     "Yr afon islaw’r maen yw Cain y Comisiwn a Cayne Lewis, Afon Gain Cadw. I lawr yr afon, lle mae’n cwrdd â’r Fawddach, ysgrifennodd Lewis am raeadrau Pistyll Cain a Phistyll Mawddach mewn dyffryn dwfn, cul a choediog, lle rhuthra afon Cain yn swnllyd ac yn wyllt dros silff arw o greigiau tua dau gan troedfedd o uchder, bron yn unionsyth. Mae Llech Idris yn edrych i fyny’r un afon tua’i tharddiad.[[cite:" + _LDO + "," + _IDM + "," + _LI + "]]"),

    ("## Maen Llwyd, the Grey Stone",
     "## Maen Llwyd"),
    ("Maen Llwyd stands 1.9 miles north-west of Llech Idris and 4.8 miles south of Tomen y Mur. Its name joins maen, a stone, to llwyd, the grey of ash or lead. Cadw’s record speaks of two stones, one larger than the other, which ‘stand in an area which is clearly often damp’, with a drainage ditch just north-west of the larger stone and another about 1.5 metres to its north-east, rather further from the smaller.[[cite:" + _ML + "," + _GMA + "," + _GLW + "]]",
     "Saif Maen Llwyd 1.9 milltir i’r gogledd-orllewin o Lech Idris a 4.8 milltir i’r de o Domen y Mur. Mae ei enw’n uno maen â llwyd, lliw lludw neu blwm. Mae cofnod Cadw yn sôn am ddau faen, un yn fwy na’r llall, sy’n sefyll mewn man sy’n amlwg yn aml yn wlyb, gyda ffos ddraenio yn union i’r gogledd-orllewin o’r maen mwyaf ac un arall tua 1.5 metr i’r gogledd-ddwyrain ohono, ychydig ymhellach o’r lleiaf.[[cite:" + _ML + "," + _GMA + "," + _GLW + "]]"),
    ("The Commission came there on 14 September 1914 and recorded, at the same spot, ‘a stone standing slightly out of the perpendicular on the farm of Bryn y maenllwyd; its extreme height is 5 ft’. The farm carries the stone in its own name, Bryn y maenllwyd, the hill of the grey stone, just as Llech Idris gave its name to the farm below the Gain.[[cite:" + _ITR + "]]",
     "Daeth y Comisiwn yno ar 14 Medi 1914 a chofnodi, yn yr un man, faen yn sefyll ychydig allan o’r unionsyth ar fferm Bryn y maenllwyd; 5 troedfedd oedd ei uchder eithaf. Mae’r fferm yn cario’r maen yn ei henw ei hun, Bryn y maenllwyd, yn union fel y rhoddodd Llech Idris ei enw i’r fferm islaw’r Gain.[[cite:" + _ITR + "]]"),

    ("## The Stone by Llyn Gafr on Cadair Idris",
     "## Y Maen ger Llyn Gafr ar Gadair Idris"),
    ("Ten and a half miles south of Llech Idris, on the north face of Cadair Idris, Cadw records ‘a large, impressive and well-preserved standing stone, which probably dates to the Early Bronze Age (c. 2000-1500 BC)’. It is some 2.5 metres high, 2 metres wide and 1 metre thick, its longer axis running north to south, and it stands ‘in a prominent position on the shoulder of a col or bwlch to the north-east of Llyn Gafr’.[[cite:" + _LG + "]]",
     "Ddeg milltir a hanner i’r de o Lech Idris, ar wyneb gogleddol Cadair Idris, mae Cadw yn cofnodi maen hir mawr, trawiadol a chyflawn, o’r Oes Efydd Gynnar yn ôl pob tebyg (tua 2000–1500 CC). Mae tua 2.5 metr o uchder, 2 fetr o led ac 1 metr o drwch, a’i echel hwyaf yn rhedeg o’r gogledd i’r de, a saif mewn man amlwg ar ysgwydd bwlch i’r gogledd-ddwyrain o Lyn Gafr.[[cite:" + _LG + "]]"),
    ("Lewis set Cadair Idris in the parish of Dolgellau, its summit ‘two thousand eight hundred and fifty feet above the level of Dolgelley green’, and he recorded that a golden torque was found in 1823 ‘on the margin of Llyn Gwernan, near the northern cliffs of Cader Idris’. The Commission added a find from the lakes by the stone: ‘about the year 1878 a bronze axehead weighing about two pounds was found somewhere between the lakes “Llyn Gafr” and “Llyn y Gader”’. The place the Commission gave for it lies 0.3 miles west-south-west of the stone. The axehead passed to Llewelyn Pritchard, station-master at Dolgellau, who is said to have given or sold it to a London museum.[[cite:" + _LDO + "," + _IBR + "]]",
     "Gosododd Lewis Gadair Idris ym mhlwyf Dolgellau, a’i chopa ddwy fil wyth cant a hanner cant o droedfeddi uwchlaw lawnt Dolgellau, a chofnododd i dorch aur gael ei chanfod yn 1823 ar lan Llyn Gwernan, ger clogwyni gogleddol Cadair Idris. Ychwanegodd y Comisiwn ddarganfyddiad o’r llynnoedd ger y maen: tua 1878 cafwyd bwyell efydd tua dau bwys o bwysau rywle rhwng llynnoedd Llyn Gafr a Llyn y Gader. Mae’r man a roddodd y Comisiwn amdani 0.3 milltir i’r gorllewin-de-orllewin o’r maen. Daeth y fwyell i feddiant Llewelyn Pritchard, gorsaf-feistr Dolgellau, y dywedir iddo ei rhoi neu ei gwerthu i amgueddfa yn Llundain.[[cite:" + _LDO + "," + _IBR + "]]"),
    ("Lower down the same slopes, 1.1 miles north-west of the Llyn Gafr stone, the Commission recorded Carreg y big, ‘the peaked stone’, a prostrate monolith on the farm of Penryn Gwyn, named from a projection on one of its sides. From Morris’s Cantref Meirionydd (1890) it told that ‘there were formerly two stones which stood close together. About the year 1822 one was upset by treasure seekers, and a grave exposed which contained bones.’ Cymer Abbey lies 3.3 miles north of the Llyn Gafr stone, down in the vale of the Mawddach.[[cite:" + _IBR + "]]",
     "Yn is ar yr un llethrau, 1.1 milltir i’r gogledd-orllewin o faen Llyn Gafr, cofnododd y Comisiwn Garreg y big, monolith yn gorwedd ar ei hyd ar fferm Penryn Gwyn, a gafodd ei henw oherwydd darn sy’n ymwthio o un o’i hochrau. O Cantref Meirionydd Morris (1890) adroddodd fod dau faen yn sefyll yn agos at ei gilydd gynt, ac i un gael ei ddymchwel tua 1822 gan helwyr trysor, a bedd ag esgyrn ynddo gael ei ddinoethi. Mae Abaty Cymer 3.3 milltir i’r gogledd o faen Llyn Gafr, i lawr yn nyffryn y Fawddach.[[cite:" + _IBR + "]]"),

    ("## Dolddeuli in the Valley",
     "## Dolddeuli yn y Dyffryn"),
    ("Dolddeuli stands 7.5 miles south-east of Llech Idris, 9.1 miles north-east of the Llyn Gafr stone and 7.0 miles east-north-east of Cymer Abbey. Cadw’s record, which names it under Llanuwchllyn, describes ‘a large, impressive and well-preserved standing stone, which probably dates to the Early Bronze Age (c. 2000-1500 BC)’, some 1.44 metres high, 1.05 metres wide and 0.60 metres thick, its longer axis running north-east to south-west. Unlike the Llyn Gafr stone on its bwlch, it stands ‘in a valley bottom position at the foot of a disused railway embankment’.[[cite:" + _DD + "]]",
     "Saif Dolddeuli 7.5 milltir i’r de-ddwyrain o Lech Idris, 9.1 milltir i’r gogledd-ddwyrain o faen Llyn Gafr a 7.0 milltir i’r dwyrain-gogledd-ddwyrain o Abaty Cymer. Mae cofnod Cadw, sy’n ei enwi dan Lanuwchllyn, yn disgrifio maen hir mawr, trawiadol a chyflawn, o’r Oes Efydd Gynnar yn ôl pob tebyg (tua 2000–1500 CC), tua 1.44 metr o uchder, 1.05 metr o led a 0.60 metr o drwch, a’i echel hwyaf yn rhedeg o’r gogledd-ddwyrain i’r de-orllewin. Yn wahanol i faen Llyn Gafr ar ei fwlch, saif ar waelod dyffryn wrth droed hen arglawdd rheilffordd nas defnyddir mwyach.[[cite:" + _DD + "]]"),
    ("This is the hill country between Dolgellau and Penllyn. Lewis described the parish of Llanfachreth, in the same hills, as occupying ‘a sequestered situation nearly in the centre of the county’, nine miles long and six broad, its surface ‘rising in some parts into rocky eminences and mountainous elevations, the latter affording pasturage for young cattle and sheep’.[[cite:" + _LLV + "]]",
     "Dyma wlad y bryniau rhwng Dolgellau a Phenllyn. Disgrifiodd Lewis blwyf Llanfachreth, yn yr un bryniau, fel lle diarffordd bron yng nghanol y sir, naw milltir o hyd a chwech o led, a’i dir yn codi mewn mannau yn fryniau creigiog a mynyddoedd sy’n rhoi porfa i wartheg ifanc a defaid.[[cite:" + _LLV + "]]"),

    ("## Maen y Rhos at the Head of Nant Lleidiog",
     "## Maen y Rhos ym Mhen Nant Lleidiog"),
    ("The easternmost of the five stands 13.4 miles north-east of Dolddeuli and 15.6 miles east-north-east of Llech Idris. Cadw’s record names it under Llandderfel: ‘a large, impressive and well-preserved standing stone, which probably dates to the Early Bronze Age (c. 2000-1500 BC)’, some 1.7 metres high, 0.75 metres wide and 0.45 metres thick, its longer axis north-east to south-west. It stands ‘in an upland valley at the head of Nant Lleidiog and is associated with burnt mounds’. Its name is plain: the stone of the rhos, the open upland moor.[[cite:" + _MR + "," + _GRH + "]]",
     "Saif y mwyaf dwyreiniol o’r pump 13.4 milltir i’r gogledd-ddwyrain o Ddolddeuli a 15.6 milltir i’r dwyrain-gogledd-ddwyrain o Lech Idris. Mae cofnod Cadw yn ei enwi dan Landderfel: maen hir mawr, trawiadol a chyflawn, o’r Oes Efydd Gynnar yn ôl pob tebyg (tua 2000–1500 CC), tua 1.7 metr o uchder, 0.75 metr o led a 0.45 metr o drwch, a’i echel hwyaf o’r gogledd-ddwyrain i’r de-orllewin. Saif mewn dyffryn ucheldir ym mhen Nant Lleidiog ac mae’n gysylltiedig â thwmpathau llosg. Mae ei enw’n eglur: maen y rhos, y rhostir agored ar yr ucheldir.[[cite:" + _MR + "," + _GRH + "]]"),
    ("The Royal Commission listed Nant Lleidiog among the townships of the parish of Llanfor, whose church is dedicated to St Deiniol. Llandderfel lies over the hill by the Dee. Lewis wrote that from its higher grounds the view takes in ‘the ranges of the Arenig and Berwyn mountains, Cader Idris, the Arans’ and Bala lake, and that its church is ‘dedicated to St. Dervel Gadarn, or Dervel the Strong, who lived at the close of the sixth century, and was one of the abbots of the monastery of Bardsey Island’.[[cite:" + _ILF + "," + _LLD + "]]",
     "Rhestrodd y Comisiwn Brenhinol Nant Lleidiog ymysg trefgorddau plwyf Llanfor, y cysegrwyd ei eglwys i Sant Deiniol. Mae Llandderfel dros y bryn ger afon Dyfrdwy. Ysgrifennodd Lewis fod yr olygfa o’i dir uwch yn cynnwys cadwyni’r Arenig a’r Berwyn, Cadair Idris, yr Aran a Llyn Tegid, a bod ei eglwys wedi’i chysegru i Sant Derfel Gadarn, a oedd yn byw ar ddiwedd y chweched ganrif ac a oedd yn un o abadau mynachlog Ynys Enlli.[[cite:" + _ILF + "," + _LLD + "]]"),
    ("Derfel’s wooden image once stood over the screen of that church. Lewis recorded that it ‘was removed to London in 1538, and used as part of the fuel which consumed Friar Forest’, and that ‘the carved figure of a red stag is still preserved as a relic of the image of the saint’. The saint’s well, Ffynnon Derfel, lies 1.9 miles south-south-east of Maen y Rhos; the Commission found there in 1913 ‘a stone slab about 2 feet long, which, with some rude masonry, protects the spring and forms a small reservoir’. Sarn Elen, too, crosses the north of the parish, passing ‘through the farm yards of Hengaer … ucha and issa’.[[cite:" + _LLD + "," + _ILD + "]]",
     "Safai delw bren Derfel gynt uwchben sgrin yr eglwys honno. Cofnododd Lewis iddi gael ei symud i Lundain yn 1538 a’i defnyddio’n rhan o’r tanwydd a losgodd y Brawd Forest, a bod delw gerfiedig o garw coch yn cael ei chadw o hyd yn grair o ddelw’r sant. Mae ffynnon y sant, Ffynnon Derfel, 1.9 milltir i’r de-de-ddwyrain o Faen y Rhos; yn 1913 cafodd y Comisiwn yno slab carreg tua 2 droedfedd o hyd, sydd, gyda pheth gwaith maen garw, yn gwarchod y tarddiad ac yn ffurfio cronfa fechan. Mae Sarn Elen hefyd yn croesi gogledd y plwyf, gan fynd drwy fuarthau ffermydd Hengaer Ucha ac Isa.[[cite:" + _LLD + "," + _ILD + "]]"),

    ("## A Family of Stones in Meirionnydd",
     "## Teulu o Feini ym Meirionnydd"),
    ("These five are not alone in the old county of Meirionnydd. West of Cadair Idris, 5.7 miles west-south-west of the Llyn Gafr stone, stand the stone rows and standing stones of Arthog and Cregennen; 9.3 miles south-south-west lie the stones of Tywyn and Llanegryn round Eglwys Gwyddelod; and on the coast of Ardudwy, 9.5 miles west-south-west of Llech Idris, stand the stones of Llanbedr and Fonlief Hir. Each of those has its own page on this site.[[cite:" + _LG + "," + _LI + "]]",
     "Nid yw’r pump hyn ar eu pen eu hunain yn hen sir Meirionnydd. I’r gorllewin o Gadair Idris, 5.7 milltir i’r gorllewin-de-orllewin o faen Llyn Gafr, saif rhesi cerrig a meini hirion Arthog a Chregennan; 9.3 milltir i’r de-de-orllewin mae meini Tywyn a Llanegryn o amgylch Eglwys Gwyddelod; ac ar arfordir Ardudwy, 9.5 milltir i’r gorllewin-de-orllewin o Lech Idris, saif meini Llanbedr a Fonlief Hir. Mae gan bob un o’r rheini ei dudalen ei hun ar y wefan hon.[[cite:" + _LG + "," + _LI + "]]"),
    ("Across Meirionnydd the stones keep the same habits that Cadw records here: a slab set broadside to a valley at Llech Idris, a stone on the shoulder of a bwlch at Llyn Gafr, stones on damp ground at Maen Llwyd, on a valley floor at Dolddeuli and at the head of an upland valley at Maen y Rhos. Three of them Cadw gives probably to the Early Bronze Age, c. 2000–1500 BC, raised long before a prince of Meirionnydd gave his name to its great mountain.[[cite:" + _ALL + "]]",
     "Ar draws Meirionnydd mae’r meini’n cadw’r un arferion ag a gofnodir yma gan Cadw: slab wedi’i osod â’i ochr lydan at ddyffryn yn Llech Idris, maen ar ysgwydd bwlch yn Llyn Gafr, meini ar dir gwlyb ym Maen Llwyd, ar lawr dyffryn yn Nolddeuli ac ym mhen dyffryn ucheldir ym Maen y Rhos. Mae Cadw yn rhoi tri ohonynt i’r Oes Efydd Gynnar yn ôl pob tebyg, tua 2000–1500 CC, wedi’u codi ymhell cyn i dywysog o Feirionnydd roi ei enw i’w fynydd mawr.[[cite:" + _ALL + "]]"),

    ("## Five Stones of Meirionnydd",
     "## Pum Maen Meirionnydd"),
    ("From the Gain to Nant Lleidiog, the stones of this page hold the whole history of the country in their fields. Llech Idris carries the name of a prince of Meirionnydd and stands beside the grave of Porius, a Christian man of the Britons, with Sarn Elen and the monks’ meadow of Cymer within a few hundred yards. Maen Llwyd gave its name to the farm of Bryn y maenllwyd; the Llyn Gafr stone keeps its bwlch on the mountain called the seat of Idris; Dolddeuli stands at the foot of its railway embankment; and Maen y Rhos stands on its moor in the country of Derfel Gadarn. Today the law protects every one of them as a monument of Meirionnydd.[[cite:" + _ALL + "," + _ITR + "," + _IDM + "," + _LDO + "," + _LLD + "]]",
     "O’r Gain i Nant Lleidiog, mae meini’r dudalen hon yn dal holl hanes y wlad yn eu caeau. Mae Llech Idris yn dwyn enw tywysog o Feirionnydd ac yn sefyll wrth fedd Porius, Cristion o blith y Brythoniaid, gyda Sarn Elen a dôl mynaich Cymer o fewn ychydig gannoedd o lathenni. Rhoddodd Maen Llwyd ei enw i fferm Bryn y maenllwyd; mae maen Llyn Gafr yn cadw ei fwlch ar y mynydd a elwir yn gadair Idris; saif Dolddeuli wrth droed ei arglawdd rheilffordd; a saif Maen y Rhos ar ei rostir yng ngwlad Derfel Gadarn. Heddiw mae’r gyfraith yn gwarchod pob un ohonynt yn heneb o Feirionnydd.[[cite:" + _ALL + "," + _ITR + "," + _IDM + "," + _LDO + "," + _LLD + "]]"),

    ("-> town-trawsfynydd.html | Trawsfynydd",
     "-> town-trawsfynydd.html | Trawsfynydd"),
    ("-> place-tomenymur.html | Tomen y Mur",
     "-> place-tomenymur.html | Tomen y Mur"),
    ("-> event-sarn-helen.html | Sarn Helen",
     "-> event-sarn-helen.html | Sarn Helen"),
    ("-> place-cymer.html | Cymer Abbey",
     "-> place-cymer.html | Abaty Cymer"),
    ("-> legend-cadair.html | Cadair Idris, the Chair of Idris",
     "-> legend-cadair.html | Cadair Idris"),
    ("-> town-dolgellau.html | Dolgellau, the Town and Its History",
     "-> town-dolgellau.html | Dolgellau, y Dref a’i Hanes"),
    ("-> town-llanuwchllyn.html | Llanuwchllyn",
     "-> town-llanuwchllyn.html | Llanuwchllyn"),
    ("-> town-bala.html | Bala",
     "-> town-bala.html | Y Bala"),
    ("-> person-derfel.html | Derfel Gadarn",
     "-> person-derfel.html | Derfel Gadarn"),
    ("-> place-stone-rows-of-arthog-and-cregennen.html | The Stone Rows and Standing Stones of Arthog and Cregennen",
     "-> place-stone-rows-of-arthog-and-cregennen.html | Rhesi Cerrig a Meini Hirion Arthog a Chregennan"),
    ("-> place-eglwys-gwyddelod-and-the-stones-of-tywyn.html | Eglwys Gwyddelod and the Stones of Tywyn and Llanegryn",
     "-> place-eglwys-gwyddelod-and-the-stones-of-tywyn.html | Eglwys Gwyddelod a Meini Hirion Tywyn a Llanegryn"),
    ("-> place-standing-stones-of-llanbedr-and-fonlief-hir.html | The Standing Stones of Llanbedr and Fonlief Hir",
     "-> place-standing-stones-of-llanbedr-and-fonlief-hir.html | Meini Hirion Llanbedr a Fonlief Hir"),
    ("-> story-stones.html | The Standing Stones of Wales",
     "-> story-stones.html | Meini Hirion Cymru"),
])

PLACES = [
    ("llech-idris-and-the-standing-stones-of-meirionnydd", "Llech Idris and the Standing Stones of Meirionnydd", "Llech Idris a Meini Hirion Meirionnydd", "ancient", 52.86222, -3.88624,
     "Bronze Age", "stone", "",
     "Five standing-stone sites of Meirionnydd: Llech Idris and the Maen Llwyd stones by Trawsfynydd, the Llyn Gafr stone on Cadair Idris, Dolddeuli, and Maen y Rhos by Llandderfel.",
     "Pum safle meini hirion ym Meirionnydd: Llech Idris a meini Maen Llwyd ger Trawsfynydd, maen Llyn Gafr ar Gadair Idris, Dolddeuli, a Maen y Rhos ger Llandderfel."),
]

PHOTOS = {
 'llech-idris-and-the-standing-stones-of-meirionnydd': ('Standing Stone below Coed Bedo - geograph.org.uk - 342232.jpg', 'The Maen y Rhos standing stone at the head of Nant Lleidiog, Llandderfel', 'Maen hir Maen y Rhos ym mhen Nant Lleidiog, Llandderfel', 'Gwilym James, CC BY-SA 2.0'),
}
