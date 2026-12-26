"""The fuller place pages, monuments of Wales, batch 38, part 88 (src/place_long.py explains the format; it takes every
file's LONG, whatever its era): ONE shared page for five scheduled standing stones round Brecon, between Mynydd Epynt
and Mynydd Illtud: Battle Standing Stone, Yscir (BR138), Fennifach Standing Stone, Yscir (BR189), Maen Richard
Standing Stone, Trallong (BR270), Standing Stone on Mynydd Illtud, Glyn Tarell (BR228) and Standing Stone near Traeth
Bach, Maescar (BR226). Page id "battle-stone-maen-richard-and-the-stones-of-brecon", pinned at Battle.
Written from Cadw's scheduled-monument records (Cadw's text as reproduced by AncientMonuments.uk under the Open
Government Licence; taken from /tmp/mon/research/night38.md because Cadw and Coflein are blocked from the cloud; no
Coflein record numbers were gathered for these five, so no Coflein cite is given for them) and printed accounts read
on the Internet Archive: Samuel Lewis, A Topographical Dictionary of Wales (London, 1834), vol. 1, 'Battle' and
'Glyn', and vol. 2, 'Merthyr-Cynog', 'Llanvihangel-Nant-Bran' and 'Maescar'; Theophilus Jones, A History of the County
of Brecknock (Glanusk edition, Brecknock, 1909), vol. 1, pp. 37 and 59-60, and vol. 2, pp. 191 and 197-198; Emil
Huebner, Inscriptiones Britanniae Christianae (Berlin and London, 1876), p. 18, no. 48a (John Rhys's note on Maen
Richard; page image checked); Christopher J. Evans, Breconshire (Cambridge County Geographies, Cambridge, 1912), pp.
13, 18-19, 80, 152 and 159.
Reused keys: m60-lewis-trallong, m60-jones-trallong (file 60); cb22-tj-aberyscir, cb22-lewis-aberyscir
(src/place_long_castle_b22.py).
Care taken: Cadw's "probably" stays for every date; no rock is named for Battle or Fennifach, as Cadw names none; the
small stones at Battle and the packers at Traeth Bach keep Cadw's words, and the outlying boulder on Mynydd Illtud
"may be an associated feature", as Cadw says; the Battle tradition is told as Jones and Lewis recorded it and kept to
them, and the story of the battle itself is linked to its own long read (story-bleddyn-ap-maenarch), not retold; the
two accounts of the name Battle are each kept to their writers; Jones's and Lewis's maen hir "south of the church" is
given in their words and not tied by me to a grid point; Rhys's walk to Maen Richard is told only as he told it; Bedd
Gwyl Illtyd is told as Lewis gives it, and not placed beside either Mynydd Illtud stone; no stone is said to be
aligned on anything or to mark any route or grave.
Distances from lat/lon (Cadw: Battle 51.96529,-3.44776; Fennifach 51.96140,-3.43172; Maen Richard 52.00090,-3.50548;
Mynydd Illtud 51.92765,-3.49062; Traeth Bach 51.91728,-3.50798; site places: Y Gaer 51.95647,-3.45170; Ty Illtyd
51.92855,-3.31263; towns_geo: Brecon 51.9461,-3.3889): Battle to Fennifach 0.7 miles ESE (111); Battle to Brecon 2.8
ESE (118), so Battle is 2.8 miles WNW of Brecon; Fennifach to Brecon 2.1 ESE (120); Battle to Y Gaer 0.6 SSW (195);
Fennifach to Y Gaer 0.9 WSW (248); Battle to Maen Richard 3.5 NW (315); Maen Richard to Brecon 6.2 SE (127); Battle to
Mynydd Illtud 3.2 SW (215); Mynydd Illtud to Traeth Bach 1.0 SW (226); Mynydd Illtud to Brecon 4.5 ENE (74); Traeth
Bach to Brecon 5.5 ENE (69); Maen Richard to Mynydd Illtud 5.1 S (173); Mynydd Illtud to Ty Illtyd 7.6 E (89).
House rules (EDITORIAL.md): Britons and Cymry; Cymraeg and the Cymry on English pages; miles, metres only for sizes
and heights; the site speaks as "I" and never says how "I" feels; no opening times or prices. New sources have the
prefix m88-. No Wikipedia.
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
_JB = ("Theophilus Jones (scan on the Internet Archive)", "Theophilus Jones (sgan ar yr Internet Archive)")
_J1 = ("Theophilus Jones, A History of the County of Brecknock, enlarged by Sir Joseph Russell Bailey, first Baron "
       "Glanusk, vol. 1 (Brecknock: Blissett, Davies & Co., 1909)")
_J2 = ("Theophilus Jones, A History of the County of Brecknock, enlarged by Sir Joseph Russell Bailey, first Baron "
       "Glanusk, vol. 2 (Brecknock: Blissett, Davies & Co., 1909)")
_EVB = ("Christopher J. Evans (scan on the Internet Archive)", "Christopher J. Evans (sgan ar yr Internet Archive)")
_EV = "Christopher J. Evans, Breconshire, Cambridge County Geographies (Cambridge: Cambridge University Press, 1912)"

_BA = "m88-cadw-battle"
_FE = "m88-cadw-fennifach"
_MR = "m88-cadw-maenrichard"
_MI = "m88-cadw-mynyddilltud"
_TB = "m88-cadw-traethbach"
_LBA = "m88-lewis-battle"
_LGL = "m88-lewis-glyn"
_LMC = "m88-lewis-merthyrcynog"
_LNB = "m88-lewis-nantbran"
_LMS = "m88-lewis-maescar"
_JBT = "m88-jones-battletradition"
_JBP = "m88-jones-battleparish"
_JMC = "m88-jones-merthyrcynog"
_JRS = "m88-jones-romanstone"
_HU = "m88-huebner1876"
_EVE = "m88-evans-epynt"
_EVR = "m88-evans-rivers"
_EVH = "m88-evans-history"
_EVP = "m88-evans-parishes"
_LTR = "m60-lewis-trallong"
_JTR = "m60-jones-trallong"
_TJA = "cb22-tj-aberyscir"
_LAB = "cb22-lewis-aberyscir"
_YS = _BA + "," + _FE
_IL = _MI + "," + _TB
_ALL = _YS + "," + _MR + "," + _IL


def _page(pairs):
    return dict(en=[a for a, b in pairs], cy=[b for a, b in pairs])


# ---------- the sources ----------
CITES[_BA] = src(
    "Cadw: BR138", "Cadw: BR138", "Battle Standing Stone, Yscir, scheduled monument BR138", *_CADW,
    "Cadw’s description: the remains of a standing stone, which probably dates to the Bronze Age (c. 2300–800 BC). The stone is 4 m high, 1.2 m wide and 1 m broad and leans slightly to the east. It stands on a long mound which measures 10 m long by 5 m wide and 1.2 m high at the north end, sloping down to 0.25 m high at the south end. Small stones are visible around the base of the stone and along the mound.",
    "Disgrifiad Cadw: gweddillion maen hir, o’r Oes Efydd yn ôl pob tebyg (tua 2300–800 CC). Mae’r maen yn 4 m o uchder, 1.2 m o led ac 1 m o drwch, ac yn gwyro ychydig tua’r dwyrain. Saif ar dwmpath hir sy’n mesur 10 m o hyd a 5 m o led ac 1.2 m o uchder yn y pen gogleddol, gan oleddfu i lawr i 0.25 m o uchder yn y pen deheuol. Mae cerrig bach i’w gweld o gwmpas bôn y maen ac ar hyd y twmpath.",
    url=_AM + "128111-battle-standing-stone-yscir")
CITES[_FE] = src(
    "Cadw: BR189", "Cadw: BR189", "Fennifach Standing Stone, Yscir, scheduled monument BR189", *_CADW,
    "Cadw’s description: a standing stone, which probably dates to the Bronze Age (c. 2300–800 BC). The stone is 2 m high, 1.5 m broad and 0.3–0.4 m wide and roughly trapezoidal in shape. It stands in an area of overgrown scrub between an old roadway and a railway embankment.",
    "Disgrifiad Cadw: maen hir, o’r Oes Efydd yn ôl pob tebyg (tua 2300–800 CC). Mae’r maen yn 2 m o uchder, 1.5 m o drwch a 0.3–0.4 m o led, ac yn fras ar siâp trapesiwm. Saif mewn llecyn o brysgwydd wedi tyfu’n wyllt rhwng hen ffordd ac arglawdd rheilffordd.",
    url=_AM + "129570-fennifach-standing-stone-yscir")
CITES[_MR] = src(
    "Cadw: BR270", "Cadw: BR270", "Maen Richard Prehistoric Standing Stone, Merthyr Cynog, scheduled monument BR270", *_CADW,
    "Cadw’s description: the remains of a standing stone, which probably dates to the Bronze Age (c. 2300–800 BC), located between the parishes of Llanfihangel Nant Bran and Merthyr Cynog on the Middle Eppynt Common. The stone is a volcanic agglomerate measuring 0.81 m by 0.45 m and stands to a height of 1.52 m. (Cadw lists it in the community of Trallong.)",
    "Disgrifiad Cadw: gweddillion maen hir, o’r Oes Efydd yn ôl pob tebyg (tua 2300–800 CC), rhwng plwyfi Llanfihangel Nant Brân a Merthyr Cynog ar Gomin Canol Epynt. Mae’r maen o grynswth folcanig, yn mesur 0.81 m wrth 0.45 m, ac yn sefyll 1.52 m o uchder. (Mae Cadw yn ei restru yng nghymuned Trallwng.)",
    url=_AM + "130421-maen-richard-prehistoric-standing-stone-merthyr-cynog")
CITES[_MI] = src(
    "Cadw: BR228", "Cadw: BR228", "Standing Stone on Mynydd Illtyd, Glyn Tarell, scheduled monument BR228", *_CADW,
    "Cadw’s description: the remains of a standing stone, which probably dates to the Bronze Age (c. 2300–800 BC). The stone stands 1 m high and is square in section and is made of local red sandstone. It has been worn by sheep rubbing and there is an erosion hollow around the base. An outlying boulder on one side may be an associated feature. The stones are situated on flattish ground in unimproved moorland.",
    "Disgrifiad Cadw: gweddillion maen hir, o’r Oes Efydd yn ôl pob tebyg (tua 2300–800 CC). Mae’r maen yn 1 m o uchder, yn sgwâr ei drawstoriad, ac wedi’i wneud o dywodfaen coch lleol. Mae defaid wedi’i dreulio wrth rwbio yn ei erbyn, ac mae pant erydu o gwmpas y bôn. Gall clogfaen ar wahân ar un ochr fod yn perthyn iddo. Mae’r meini ar dir go wastad mewn rhostir heb ei wella.",
    url=_AM + "131641-standing-stone-on-mynydd-illtyd-glyn-tarell")
CITES[_TB] = src(
    "Cadw: BR226", "Cadw: BR226", "Standing Stone near Traeth Bach, Glyn Tarell, scheduled monument BR226", *_CADW,
    "Cadw’s description: the remains of a standing stone, which probably dates to the Bronze Age (c. 2300–800 BC). The stone is 1 m high and measures 70 cm by 70 cm at its base. It is made from old red sandstone but has no signs of tooling on the worn sides. The top is irregular and may have been damaged and the base has a worn area all around it, caused by sheep poaching and weathering. There are a number of stone packers around the base. It is situated in open unimproved moorland. (Cadw lists it in the community of Maescar.)",
    "Disgrifiad Cadw: gweddillion maen hir, o’r Oes Efydd yn ôl pob tebyg (tua 2300–800 CC). Mae’r maen yn 1 m o uchder ac yn mesur 70 cm wrth 70 cm wrth ei fôn. Mae o hen dywodfaen coch, ond nid oes ôl naddu ar ei ochrau treuliedig. Mae’r brig yn afreolaidd ac efallai wedi’i ddifrodi, ac mae llecyn wedi treulio o gwmpas y bôn i gyd, gan sathru defaid a’r tywydd. Mae nifer o gerrig cynnal o gwmpas y bôn. Saif mewn rhostir agored heb ei wella. (Mae Cadw yn ei restru yng nghymuned Maes-car.)",
    url=_AM + "131635-standing-stone-near-traeth-bach-glyn-tarell")
CITES[_LBA] = src(
    "Lewis, 1834, ‘Battle’", "Lewis, 1834, ‘Battle’", _LEWIS1 + ", ‘Battle’", *_LEWIS,
    "‘BATTLE, a parish in the hundred of Merthyr-Cynog, county of Brecknock, South Wales, 2¾ miles (N.W. by W.) from Brecknock, containing 192 inhabitants. This place, though traditionally said to have derived its name from a battle, in which the last of the Brechinian princes, Bleddyn ab Maenyrch, was defeated and slain by Bernard de Newmarch, is, with greater probability, supposed to have been so called in honour of the monastery of Battle, in the county of Sussex, to which abbey the priory of Brecknock was made a cell by its founder Bernard de Newmarch’. ‘The village is situated near the river Yscir, which falls into the Usk at Aberyscir’. From Pennoyre, ‘nearly opposite to the house is the knoll of Venny-Vach, luxuriantly clothed with wood, beyond which the precipitous and majestic summits of the Beacons lift their aspiring heads.’ The church, ‘dedicated to St. Cynog’, is ‘a small unadorned edifice, situated on an eminence above the Yscir, commanding a fine view of one reach of the Usk, with the wood of Venny-Vach in front’. ‘In the neighbourhood are several objects, the names of which are supposed to allude to the battle before mentioned: these are Heol y Cymry, “the Welshmen’s lane;” Cwm gwyr y gad, “the wood of the vale of battle;” and Fynon Pen Rhys, or “the well of Rhys’ head,”’ ‘there is also a maen hir, or long upright stone, situated to the south of the church’.",
    "‘BATTLE’, plwyf yng nghantref Merthyr Cynog, Sir Frycheiniog, 2¾ milltir i’r gogledd-orllewin o Aberhonddu, â 192 o drigolion. Dywedir yn ôl traddodiad i’r lle gael ei enw o frwydr lle trechwyd a lladdwyd yr olaf o dywysogion Brycheiniog, Bleddyn ap Maenarch, gan Bernard de Newmarch; tybir hefyd iddo gael ei enwi er anrhydedd i fynachlog Battle yn Sussex, y gwnaed priordy Aberhonddu yn gell iddi gan ei sylfaenydd, Bernard de Newmarch. Mae’r pentref ger afon Ysgir, sy’n llifo i Wysg yn Aberysgir. O Pennoyre, bron gyferbyn â’r tŷ mae bryncyn Fenni-fach, wedi’i wisgo’n doreithiog â choed, a thu hwnt iddo mae copaon serth a mawreddog y Bannau yn codi eu pennau. Mae’r eglwys, a gysegrwyd i Sant Cynog, yn adeilad bach diaddurn ar fryncyn uwchlaw Ysgir, â golygfa braf dros un darn o Wysg a choed Fenni-fach o’i blaen. Yn y gymdogaeth mae nifer o bethau y tybir bod eu henwau’n cyfeirio at y frwydr: Heol y Cymry; Cwm gwŷr y gad, ‘coed cwm y frwydr’; a Ffynnon Pen Rhys; ac mae hefyd faen hir, i’r de o’r eglwys.",
    url=_IA + "topographicaldic11lewi")
CITES[_LGL] = src(
    "Lewis, 1834, ‘Glyn’", "Lewis, 1834, ‘Glyn’", _LEWIS1 + ", ‘Glyn’ (Devynock)", *_LEWIS,
    "‘GLYN, a chapelry in the parish and hundred of Devynock, county of Brecknock, South Wales, 4 miles (W. by S.) from Brecknock, containing 351 inhabitants. It is situated on the western declivity of elevated ground, to the south of Pen Pont Park, near the source of the Camlas brook, and on the left bank of the river Tarrell.’ ‘The chapel is dedicated to St. Illtyd, and sometimes gives the name of Llan Illtyd to this division of the parish. On an adjoining eminence, near a pool, are two large stones, placed six feet asunder, at each end of a small tumulus, which is called Bedd Gwyl Illtyd, or “The Grave of St. Illtyd’s Eve,” from the ancient custom of watching there on the eve of the festival of that saint, who was supposed to have been buried here.’",
    "‘GLYN’, capeliaeth ym mhlwyf a chantref Defynnog, Sir Frycheiniog, 4 milltir i’r gorllewin o Aberhonddu, â 351 o drigolion; ar lethr gorllewinol tir uchel, i’r de o Barc Pen-pont, ger tarddiad nant Camlais, ac ar lan chwith afon Tarell. Mae’r capel wedi’i gysegru i Sant Illtud, ac weithiau mae’n rhoi’r enw Llanilltud i’r rhan hon o’r plwyf. Ar fryncyn gerllaw, ger pwll, mae dau faen mawr, chwe throedfedd oddi wrth ei gilydd, un ym mhob pen i dwmpath bach a elwir Bedd Gŵyl Illtud, o’r hen arfer o wylio yno ar noswyl gŵyl y sant, y tybid ei fod wedi’i gladdu yno.",
    url=_IA + "topographicaldic11lewi")
CITES[_LMC] = src(
    "Lewis, 1834, ‘Merthyr-Cynog’", "Lewis, 1834, ‘Merthyr Cynog’", _LEWIS2 + ", ‘Merthyr-Cynog’", *_LEWIS,
    "A parish ‘comprising the hamlets of Upper Dyfryn Honddu, Lower Dyfryn Honddu, Yscir-Vawr, and Yscir-Vechan’, 8 miles north-north-west of Brecknock, with 833 inhabitants. ‘The name, signifying “Cynog the Martyr,” is derived from the erection of a church to the honour of Cynog, son of Brychan Brycheiniog’. ‘The parish is situated principally between the rivers Yscir and Honddu’. ‘At the extremity of the dell called Cwm llogin commences a range of mountains, which constitute more than one-half of the parish, extending on one side to the boundary of the hundred of Talgarth, and on the north to the hundred of Builth. Along this whole tract there is scarcely a house, except at the head of the river Honddu’. ‘The right of common forms a very important object to the occupiers of small farms on the hills, who, raising little more corn than what is sufficient for the supply of their families, depend greatly on the rearing of their flocks.’ The village is ‘watered by two branches of the river Yscir, over which there is a neat bridge of one arch, called Pontvaen.’",
    "Plwyf yn cynnwys trefgorddau Dyffryn Honddu Uchaf, Dyffryn Honddu Isaf, Ysgyr Fawr ac Ysgyr Fechan, 8 milltir i’r gogledd-gogledd-orllewin o Aberhonddu, â 833 o drigolion. Ystyr yr enw yw ‘Cynog y Merthyr’, o godi eglwys er anrhydedd i Gynog, mab Brychan Brycheiniog. Mae’r plwyf yn bennaf rhwng afonydd Ysgir a Honddu. Ym mhen draw’r cwm a elwir Cwm Llogin mae cadwyn o fynyddoedd yn dechrau, sy’n fwy na hanner y plwyf, gan ymestyn ar un ochr at ffin cantref Talgarth ac ar y gogledd at gantref Buellt; ar hyd y llain gyfan prin fod tŷ, ac eithrio ym mlaen afon Honddu. Mae hawl comin yn bwysig iawn i ddeiliaid ffermydd bach y bryniau, sy’n codi fawr mwy o ŷd nag sy’n ddigon i’w teuluoedd, ac yn dibynnu’n fawr ar fagu eu diadelloedd. Mae dwy gangen o afon Ysgir yn dyfrhau’r pentref, a phont fach dwt o un bwa drostynt, o’r enw Pont-faen.",
    url=_IA + "topographicaldic12lewi")
CITES[_LNB] = src(
    "Lewis, 1834, ‘Llanvihangel-Nant-Bran’", "Lewis, 1834, ‘Llanfihangel Nant Brân’", _LEWIS2 + ", ‘Llanvihangel-Nant-Bran’", *_LEWIS,
    "A parish in the hundred of Merthyr-Cynog, 9 miles north-west of Brecknock, with 528 inhabitants. ‘This place derives its name from the dedication of its church to St. Michael, and its distinguishing adjunct from the small rivulet Bran, which intersects the narrow vale in which it is situated. The vale extends for about four miles in a direction from north-west to south-east; and along the summits of the hills by which it is enclosed are extensive sheepwalks, affording good pasturage for numerous flocks, upon the rearing of which the farmer depends more than upon tillage.’ ‘The church was formerly a chapel of ease to Merthyr-Cynog’.",
    "Plwyf yng nghantref Merthyr Cynog, 9 milltir i’r gogledd-orllewin o Aberhonddu, â 528 o drigolion. Daw’r enw o gysegru’r eglwys i Sant Mihangel, a’r ychwanegiad o nant fach Brân, sy’n rhedeg drwy’r cwm cul lle mae’r lle. Mae’r cwm yn ymestyn am tua phedair milltir o’r gogledd-orllewin i’r de-ddwyrain, ac ar hyd copaon y bryniau o’i gwmpas mae rhosydd defaid eang, â phorfa dda i ddiadelloedd niferus, y mae’r ffermwr yn dibynnu ar eu magu yn fwy nag ar drin y tir. Capel anwes i Ferthyr Cynog fu’r eglwys gynt.",
    url=_IA + "topographicaldic12lewi")
CITES[_LMS] = src(
    "Lewis, 1834, ‘Maescar’", "Lewis, 1834, ‘Maes-car’", _LEWIS2 + ", ‘Maescar’", *_LEWIS,
    "‘MAESCAR, a hamlet in the parish and hundred of Devynock, county of Brecknock’, ‘7 miles (W. by S.) from Brecknock, containing 712 inhabitants. It forms the north-eastern portion of the parish, and is bounded on the north by the river Usk, into which the Camlais brook here flows, and over which there is a bridge. The inhabitants of a portion of the hamlet resort to the parish church, while those of the upper part of Cwm Camlais frequent the chapel of Llanilltyd.’",
    "‘MAESCAR’, trefgordd ym mhlwyf a chantref Defynnog, Sir Frycheiniog, 7 milltir i’r gorllewin o Aberhonddu, â 712 o drigolion. Hi yw rhan ogledd-ddwyreiniol y plwyf, ac afon Wysg yn ffin iddi ar y gogledd; mae nant Camlais yn llifo i Wysg yno, a phont drosti. Mae trigolion rhan o’r drefgordd yn mynd i eglwys y plwyf, a rhai rhan uchaf Cwm Camlais yn mynychu capel Llanilltud.",
    url=_IA + "topographicaldic12lewi")
CITES[_JBT] = src(
    "Jones, Brecknock (1909 ed.), vol. 1, pp. 59–60", "Jones, Brycheiniog (arg. 1909), cyf. 1, tt. 59–60", _J1 + ", pp. 59–60", *_JB,
    "‘The tradition of Brecknockshire to which Hugh Thomas gives credit, informs us that the engagement between Bleddin ap Maenarch and Rhys on the one side, and the Normans under Bernard Newmarch on the other, took place within two or three miles of the present town of Brecknock, where, Thomas says, the village and range of hills adjoining the action are still, in remembrance of this said event, called Battle, a well within the hamlet, Pen Sir Rhys, or the well of Sir Rhys’s head, and the lane from Brecon to Battle, Heol y Cymry, or the Welshmen’s lane. All this is perfectly correct, as far as it relates to the well and the lane; yet the chapel there, was not so called from this or any other battle, but being dependent upon, and a hamlet of the parish of Saint John the Evangelist in Brecon, which church and monastery was a cell to Battle in Surrey, this chapel received that name in compliment to the religious house to which the mother church appertained.’ P. 60: the Britons, on the eastern side of the river Escir, ‘proceeded, watching the motions of the enemy’ along Heol y Cymri; Bernard’s men ‘attempted to cross the Escir through a wood, from this event called Cwmgwern y gad, now corruptly Cwmgwingad, or the wood of the vale of the battle’; ‘tradition informs us Rhys lost his head near a well on the common just mentioned, called Ffynnon Pen Rhys, or Ffynnon Sir Rhys.’",
    "Mae traddodiad Sir Frycheiniog, y mae Hugh Thomas yn ei gredu, yn dweud wrthym i’r frwydr rhwng Bleddyn ap Maenarch a Rhys ar y naill ochr, a’r Normaniaid dan Bernard Newmarch ar y llall, ddigwydd o fewn dwy neu dair milltir i dref Aberhonddu heddiw, lle, meddai Thomas, gelwir y pentref a’r gadwyn o fryniau wrth faes y frwydr yn Battle o hyd er cof am y digwyddiad; ffynnon yn y drefgordd yw Pen Syr Rhys, neu ffynnon pen Syr Rhys, a’r lôn o Aberhonddu i Battle yw Heol y Cymry. Mae hyn oll yn hollol gywir, meddai Jones, cyn belled ag y mae’n ymwneud â’r ffynnon a’r lôn; ond ni chafodd y capel yno ei enw o’r frwydr hon nac unrhyw frwydr arall: a hwnnw’n dibynnu ar blwyf Sant Ioan yr Efengylydd yn Aberhonddu, yn drefgordd ohono, a’r eglwys a’r fynachlog honno’n gell i Battle, rhoddwyd yr enw i’r capel er anrhydedd i’r tŷ crefyddol yr oedd y fam-eglwys yn perthyn iddo. T. 60: aeth y Brythoniaid, ar ochr ddwyreiniol afon Ysgir, ar hyd Heol y Cymry gan wylio symudiadau’r gelyn; ceisiodd gwŷr Bernard groesi Ysgir drwy goedwig a elwir o’r digwyddiad hwnnw yn Gwm-gwern-y-gad, neu Gwm-gwyn-gad ar lafar, sef coed cwm y frwydr; ac yn ôl y traddodiad collodd Rhys ei ben ger ffynnon ar y comin, a elwir Ffynnon Pen Rhys, neu Ffynnon Syr Rhys.",
    url=_IA + "historyofcountyo01jone")
CITES[_JBP] = src(
    "Jones, Brecknock (1909 ed.), vol. 2, pp. 197–198", "Jones, Brycheiniog (arg. 1909), cyf. 2, tt. 197–198", _J2 + ", pp. 197–198 (Battle)", *_JB,
    "The district ‘now called the parish of Battle, anciently formed part of, and was a hamlet of Saint John the Evangelist’s in Brecon, in which church the inhabitants of the former precinct have a chapel called by their name’. ‘The building is situated upon an eminence three miles from Brecon, in the road to Merthyr Cynog, to which parish it adjoins.’ P. 198: ‘History as well as tradition has fixed this as the scene of action where the fate of Breconshire was decided, upon its attack by Bernard Newmarch, but except the well called Ffynon Pen Rhys, the lane called Heol y Cymri, and a Maen hir, or long upright stone, below the church on the south side, no vestige remains to recall this event to recollection’. ‘The freehold in the greatest part, if not the whole, of the lands in this parish, formerly belonged to the monastery of Brecon; upon the dissolution, Sir John Price added them to his other possessions.’",
    "Roedd yr ardal a elwir yn awr yn blwyf Battle gynt yn rhan o blwyf Sant Ioan yr Efengylydd yn Aberhonddu, ac yn drefgordd ohono, ac yn yr eglwys honno mae gan drigolion yr hen gylch gapel a elwir ar eu henw. Saif yr adeilad ar fryncyn dair milltir o Aberhonddu, ar y ffordd i Ferthyr Cynog, sy’n ffinio ag ef. T. 198: mae hanes yn ogystal â thraddodiad wedi gosod y lle hwn yn faes y frwydr lle penderfynwyd tynged Brycheiniog, pan ymosododd Bernard Newmarch arni; ond ac eithrio’r ffynnon a elwir Ffynnon Pen Rhys, y lôn a elwir Heol y Cymry, a maen hir, neu faen unionsyth hir, islaw’r eglwys ar yr ochr ddeheuol, nid oes dim ôl ar ôl i alw’r digwyddiad i gof. Roedd rhydd-ddaliad y rhan fwyaf, os nad y cyfan, o diroedd y plwyf hwn gynt yn eiddo i fynachlog Aberhonddu; adeg y diddymu, ychwanegodd Syr John Price hwy at ei diroedd eraill.",
    url=_IA + "historyofcountyo02jone")
CITES[_JMC] = src(
    "Jones, Brecknock (1909 ed.), vol. 2, p. 191", "Jones, Brycheiniog (arg. 1909), cyf. 2, t. 191", _J2 + ", p. 191 (Merthyr Cynog)", *_JB,
    "‘MERTHYR CYNOG, or SAINT CYNOG the Martyr, BEARS within itself its own explanation and unequivocally imports to whom the parish is dedicated.’ Cynog, ‘the eldest’ son of Brychan Brycheiniog, ‘was slain or murdered’ ‘on the summit of the hill in this parish, nearly opposite Castlemadoc, called Vanoleu’. The church ‘is situated upon a lofty ridge or eminence, between the two vales of Escir fawr and Escir fechan, in nearly the centre of the parish.’",
    "Mae Merthyr Cynog, neu Sant Cynog y Merthyr, yn cynnwys ei esboniad ei hun ac yn dangos yn ddiamwys i bwy y cysegrwyd y plwyf. Lladdwyd Cynog, mab hynaf Brychan Brycheiniog, ar gopa’r bryn yn y plwyf hwn, bron gyferbyn â Chastell Madog, a elwir y Fan Olau. Saif yr eglwys ar grib neu fryncyn uchel rhwng dau gwm Ysgir Fawr ac Ysgir Fechan, bron yng nghanol y plwyf.",
    url=_IA + "historyofcountyo02jone")
CITES[_JRS] = src(
    "Jones, Brecknock (1909 ed.), vol. 1, p. 37", "Jones, Brycheiniog (arg. 1909), cyf. 1, t. 37", _J1 + ", p. 37 (the 1909 editors’ ‘Roman Stone at Battle’)", *_JB,
    "‘One of the finest Roman stones found in this country was ploughed up in a field at Battle in 1877. It is two feet high; broken length 22 inches.’ Professor Hübner and the Rev. J. Wordsworth read it as a tombstone of a young horseman, son of ‘Tancinus’, of the ‘ala Hispanorum Vettonum’, aged twenty, of three years’ service. ‘The date is suggested as the end of the first or beginning of the 2nd century. The place where the stone was found was about a mile from the Roman camp at Bannium. It was in 1902 preserved at Pennoyre mansion.’",
    "Codwyd un o’r meini Rhufeinig gorau a gafwyd yn y wlad hon gan yr aradr mewn cae yn Battle yn 1877; mae’n ddwy droedfedd o uchder, a’i hyd toredig yn 22 modfedd. Darllenodd yr Athro Hübner a’r Parch. J. Wordsworth ef fel carreg fedd marchog ifanc, mab ‘Tancinus’, o’r ‘ala Hispanorum Vettonum’, yn ugain oed ac wedi tair blynedd o wasanaeth. Awgrymir ei ddyddio i ddiwedd y ganrif gyntaf neu ddechrau’r ail. Roedd y man y cafwyd y maen tua milltir o’r gwersyll Rhufeinig yn Bannium; yn 1902 fe’i cedwid ym mhlasty Pennoyre.",
    url=_IA + "historyofcountyo01jone")
CITES[_HU] = src(
    "Hübner, 1876, p. 18, no. 48a", "Hübner, 1876, t. 18, rhif 48a",
    "Emil Hübner, Inscriptiones Britanniae Christianae (Berlin: G. Reimer; London: Williams and Norgate, 1876), p. 18, no. 48a, from I. [John] Rhys, inscribed stones of Wales, p. 10",
    "Emil Hübner (scan on the Internet Archive)", "Emil Hübner (sgan ar yr Internet Archive)",
    "No. 48a, printed in John Rhys’s own words: ‘From Trallong, Brecknockshire, I walked many miles to the top of a mountain to see a stone called Maen Richard, which the natives mentioned to me, and which I thought might possibly have an inscription on it. Such I found, however, not to be the case.’",
    "Rhif 48a, yng ngeiriau John Rhys ei hun: o Drallwng, Sir Frycheiniog, cerddodd lawer o filltiroedd i ben mynydd i weld maen a elwid Maen Richard, y soniodd y brodorion wrtho amdano, ac y tybiai y gallai fod arysgrif arno; ond cafodd nad felly yr oedd.",
    url=_IA + "inscriptionesbri00h")
CITES[_EVE] = src(
    "Evans, Breconshire (1912), pp. 13–14", "Evans, Breconshire (1912), tt. 13–14", _EV + ", pp. 13–14", *_EVB,
    "‘Mynydd Eppynt, separating the valley of the Usk from that of the Wye, is most appropriately named, for the range slopes in a long trend in a south-westerly direction from the neighbourhood of Builth.’ ‘Though not so high as the Beacons — the highest peaks are Moelfre (1450 feet) and Panne (1290 feet) — these hills present a considerable boldness of outline and amongst them lies some of the loveliest scenery of the county.’",
    "Mae Mynydd Epynt, sy’n gwahanu dyffryn Wysg oddi wrth ddyffryn Gwy, wedi’i enwi’n addas iawn, gan fod y gadwyn yn goleddfu mewn llinell hir tua’r de-orllewin o gyffiniau Llanfair-ym-Muallt. Er nad ydynt mor uchel â’r Bannau (y copaon uchaf yw Moelfre, 1450 troedfedd, a Phanne, 1290 troedfedd), mae gan y bryniau hyn amlinell go feiddgar, ac yn eu plith mae peth o olygfeydd harddaf y sir.",
    url=_IA + "breconshire00evanuoft")
CITES[_EVR] = src(
    "Evans, Breconshire (1912), pp. 18–19", "Evans, Breconshire (1912), tt. 18–19", _EV + ", pp. 18–19", *_EVB,
    "‘Near Aberbran station the Usk is joined by the Nant Bran from Mynydd Eppynt. Mynydd Eppynt also is the source of Yr Yscir Fechan and Yr Yscir Fawr, two rushing, tumultuous, mountain torrents that join their waters at Pontfaen to flow as Yr Yscir into the Usk at Aberyscir. On the left bank of the river, on the wedge of land formed by the confluence of the Yscir with the Usk, is the site of Bannium, the military station of the Romans.’ P. 19: ‘At the county town the Usk receives two considerable tributaries, the Tarrel and the Honddu.’ ‘The Honddu flows from Mynydd Eppynt and its junction with the Usk gives to Brecon its Welsh name of Aberhonddu.’",
    "Ger gorsaf Aberbrân mae Nant Brân o Fynydd Epynt yn ymuno ag Wysg. Mynydd Epynt hefyd yw tarddiad Ysgir Fechan ac Ysgir Fawr, dau genllif mynydd gwyllt, rhuthrog sy’n uno ym Mhont-faen i lifo fel Ysgir i Wysg yn Aberysgir. Ar lan chwith yr afon, ar y darn o dir rhwng Ysgir ac Wysg lle maent yn cwrdd, mae safle Bannium, gorsaf filwrol y Rhufeiniaid. T. 19: wrth dref y sir mae Wysg yn derbyn dwy isafon sylweddol, y Tarell a’r Honddu; mae’r Honddu yn llifo o Fynydd Epynt, a’i chymer ag Wysg sy’n rhoi i Aberhonddu ei henw Cymraeg.",
    url=_IA + "breconshire00evanuoft")
CITES[_EVH] = src(
    "Evans, Breconshire (1912), p. 80", "Evans, Breconshire (1912), t. 80", _EV + ", p. 80", *_EVB,
    "‘Dryfin’s descendant, Bleddyn ap Maenarch, was the last native prince or lord of Brecheiniog. He was overthrown at the battle of Cwmgwernygad by a Norman host under Bernard Newmarch about the year 1091. Bleddyn was killed and his territories fell by right of conquest into the hands of Newmarch’.",
    "Disgynnydd Dryfin, Bleddyn ap Maenarch, oedd tywysog neu arglwydd brodorol olaf Brycheiniog. Fe’i trechwyd ym mrwydr Cwm-gwern-y-gad gan lu Normanaidd dan Bernard Newmarch tua’r flwyddyn 1091; lladdwyd Bleddyn, a syrthiodd ei diroedd drwy hawl concwest i ddwylo Newmarch.",
    url=_IA + "breconshire00evanuoft")
CITES[_EVP] = src(
    "Evans, Breconshire (1912), pp. 152, 159", "Evans, Breconshire (1912), tt. 152, 159", _EV + ", pp. 152 and 159", *_EVB,
    "P. 152: ‘Battle (113) is a parish and village named after the great Abbey of Battle in Sussex’. P. 159: ‘Libanus, Llanelltyd, or Glyn (206), a hamlet and ecclesiastical parish which comprises the township of Glyn, is on the river Tarrel four miles south-west of Brecon. A Roman road ran through the parish and the reputed site of St Illtyd’s grave is on the side of Illtyd Mountain.’",
    "T. 152: mae Battle (113) yn blwyf ac yn bentref a enwyd ar ôl Abaty mawr Battle yn Sussex. T. 159: mae Libanus, Llanilltud, neu Glyn (206), trefgordd a phlwyf eglwysig sy’n cynnwys trefgordd Glyn, ar afon Tarell bedair milltir i’r de-orllewin o Aberhonddu; roedd ffordd Rufeinig yn rhedeg drwy’r plwyf, ac mae safle bedd Sant Illtud, yn ôl yr hanes, ar ochr Mynydd Illtud.",
    url=_IA + "breconshire00evanuoft")


# ---------- the page ----------
LONG["battle-stone-maen-richard-and-the-stones-of-brecon"] = _page([
    ("Round Brecon, between the long ridge of Mynydd Epynt and the moor of Mynydd Illtud, five standing stones of the Bronze Age are protected by law, and this page tells them together. Two stand in the community of Yscir, near the Yscir and the Usk: the Battle stone, the tallest of the five, on its long mound, and the stone of Fennifach. One, Maen Richard, stands high on Mynydd Epynt. Two stand on the moorland of Mynydd Illtud, south of the Usk.[[cite:" + _ALL + "]]",
     "O gwmpas Aberhonddu, rhwng cefn hir Mynydd Epynt a rhos Mynydd Illtud, mae pum maen hir o’r Oes Efydd wedi’u gwarchod gan y gyfraith, ac mae’r dudalen hon yn eu hadrodd gyda’i gilydd. Mae dau yng nghymuned Ysgyr, ger afonydd Ysgir ac Wysg: maen Battle, y talaf o’r pump, ar ei dwmpath hir, a maen Fenni-fach. Mae un, Maen Richard, yn uchel ar Fynydd Epynt. Mae dau ar rostir Mynydd Illtud, i’r de o Wysg.[[cite:" + _ALL + "]]"),
    ("Cadw’s records of the five are short, so I tell them here with the country round them as the old writers saw it: Samuel Lewis, whose Topographical Dictionary of Wales went through the parishes of Battle, Merthyr Cynog and Devynock in 1834; Theophilus Jones, the historian of Brecknock, in the enlarged edition of 1909; the scholar John Rhys, whose walk to Maen Richard Emil Hübner printed in 1876; and Christopher J. Evans, who wrote the Cambridge account of Breconshire in 1912.[[cite:" + _ALL + "," + _LBA + "," + _JBP + "," + _HU + "," + _EVP + "]]",
     "Mae cofnodion Cadw am y pump yn fyr, felly rwy’n eu hadrodd yma gyda’r wlad o’u cwmpas fel y gwelodd yr hen awduron hi: Samuel Lewis, a aeth drwy blwyfi Battle, Merthyr Cynog a Defynnog yn ei Topographical Dictionary of Wales yn 1834; Theophilus Jones, hanesydd Brycheiniog, yn argraffiad helaethach 1909; yr ysgolhaig John Rhys, y cyhoeddodd Emil Hübner hanes ei daith at Faen Richard yn 1876; a Christopher J. Evans, a ysgrifennodd gyfrol Caergrawnt ar Sir Frycheiniog yn 1912.[[cite:" + _ALL + "," + _LBA + "," + _JBP + "," + _HU + "," + _EVP + "]]"),
    ("|| Kind | Five scheduled standing stones, one on a long mound[[cite:" + _ALL + "]]",
     "|| Math | Pum maen hir cofrestredig, un ar dwmpath hir[[cite:" + _ALL + "]]"),
    ("|| Monuments | Battle Standing Stone (BR138); Fennifach Standing Stone (BR189); Maen Richard Standing Stone (BR270); Standing Stone on Mynydd Illtud (BR228); Standing Stone near Traeth Bach (BR226)[[cite:" + _ALL + "]]",
     "|| Henebion | Maen hir Battle (BR138); Maen hir Fenni-fach (BR189); Maen hir Maen Richard (BR270); Maen hir ar Fynydd Illtud (BR228); Maen hir ger Traeth Bach (BR226)[[cite:" + _ALL + "]]"),
    ("|| Where | Yscir, Trallong, Glyn Tarell and Maescar, round Brecon; Battle is 2.8 miles west-north-west of Brecon[[cite:" + _ALL + "]]",
     "|| Ble | Ysgyr, Trallwng, Glyn Tarell a Maes-car, o gwmpas Aberhonddu; mae Battle 2.8 milltir i’r gorllewin-gogledd-orllewin o Aberhonddu[[cite:" + _ALL + "]]"),
    ("|| Date | Probably Bronze Age, c. 2300–800 BC (Cadw)[[cite:" + _ALL + "]]",
     "|| Dyddiad | O’r Oes Efydd yn ôl pob tebyg, tua 2300–800 CC (Cadw)[[cite:" + _ALL + "]]"),
    ("|| Heights | 4 m (Battle); 2 m (Fennifach); 1.52 m (Maen Richard); 1 m (Mynydd Illtud); 1 m (Traeth Bach)[[cite:" + _ALL + "]]",
     "|| Uchder | 4 m (Battle); 2 m (Fenni-fach); 1.52 m (Maen Richard); 1 m (Mynydd Illtud); 1 m (Traeth Bach)[[cite:" + _ALL + "]]"),
    ("|| Rock | Volcanic agglomerate (Maen Richard); red sandstone (Mynydd Illtud, Traeth Bach)[[cite:" + _MR + "," + _IL + "]]",
     "|| Craig | Crynswth folcanig (Maen Richard); tywodfaen coch (Mynydd Illtud, Traeth Bach)[[cite:" + _MR + "," + _IL + "]]"),

    ("## Where Are the Battle Stone and Maen Richard?",
     "## Ble Mae Maen Battle a Maen Richard?"),
    ("The Battle stone, the pin of this page, is 2.8 miles west-north-west of Brecon. Fennifach stands 0.7 miles east-south-east of it, 2.1 miles from the town. Maen Richard is 3.5 miles north-west of Battle, up on the Epynt, and 6.2 miles from Brecon. South of the Usk, the stone on Mynydd Illtud is 3.2 miles south-west of Battle and 4.5 miles west-south-west of Brecon, and the stone near Traeth Bach is 1.0 mile south-west of it again.[[cite:" + _ALL + "]]",
     "Mae maen Battle, pin y dudalen hon, 2.8 milltir i’r gorllewin-gogledd-orllewin o Aberhonddu. Saif Fenni-fach 0.7 milltir i’r dwyrain-de-ddwyrain ohono, 2.1 milltir o’r dref. Mae Maen Richard 3.5 milltir i’r gogledd-orllewin o Battle, i fyny ar yr Epynt, a 6.2 milltir o Aberhonddu. I’r de o Wysg, mae’r maen ar Fynydd Illtud 3.2 milltir i’r de-orllewin o Battle a 4.5 milltir i’r gorllewin-de-orllewin o Aberhonddu, ac mae’r maen ger Traeth Bach 1.0 milltir ymhellach i’r de-orllewin.[[cite:" + _ALL + "]]"),
    ("They stand in the country of the rivers that meet the Usk at Brecon and above it. Evans wrote that Mynydd Epynt ‘is the source of Yr Yscir Fechan and Yr Yscir Fawr, two rushing, tumultuous, mountain torrents that join their waters at Pontfaen to flow as Yr Yscir into the Usk at Aberyscir.’ The Honddu, he wrote, ‘flows from Mynydd Eppynt and its junction with the Usk gives to Brecon its Welsh name of Aberhonddu.’ From the south the Tarrel comes down to meet the Usk at the town.[[cite:" + _EVR + "]]",
     "Maent yng ngwlad yr afonydd sy’n cwrdd ag Wysg yn Aberhonddu ac uwchlaw iddi. Ysgrifennodd Evans mai Mynydd Epynt yw tarddiad Ysgir Fechan ac Ysgir Fawr, dau genllif mynydd gwyllt, rhuthrog sy’n uno ym Mhont-faen i lifo fel Ysgir i Wysg yn Aberysgir. Mae’r Honddu, meddai, yn llifo o Fynydd Epynt, a’i chymer ag Wysg sy’n rhoi i Aberhonddu ei henw Cymraeg. O’r de mae’r Tarell yn disgyn i gwrdd ag Wysg wrth y dref.[[cite:" + _EVR + "]]"),
    ("Mynydd Epynt, in Evans’s words, separates ‘the valley of the Usk from that of the Wye’, sloping ‘in a long trend in a south-westerly direction from the neighbourhood of Builth.’ Its highest tops, he wrote, are Moelfre at 1,450 feet and Panne at 1,290 feet, lower than the Beacons, but ‘these hills present a considerable boldness of outline and amongst them lies some of the loveliest scenery of the county.’[[cite:" + _EVE + "]]",
     "Mae Mynydd Epynt, yng ngeiriau Evans, yn gwahanu dyffryn Wysg oddi wrth ddyffryn Gwy, gan oleddfu mewn llinell hir tua’r de-orllewin o gyffiniau Llanfair-ym-Muallt. Ei gopaon uchaf, meddai, yw Moelfre, 1,450 troedfedd, a Phanne, 1,290 troedfedd, yn is na’r Bannau, ond mae gan y bryniau hyn amlinell go feiddgar, ac yn eu plith mae peth o olygfeydd harddaf y sir.[[cite:" + _EVE + "]]"),

    ("## The Battle Stone on Its Mound",
     "## Maen Battle ar Ei Dwmpath"),
    ("The Battle stone is the tallest of the five. Cadw records it as 4 metres high, 1.2 metres wide and 1 metre broad, leaning slightly to the east, and dates it probably to the Bronze Age, c. 2300–800 BC.[[cite:" + _BA + "]]",
     "Maen Battle yw’r talaf o’r pump. Mae Cadw yn ei gofnodi’n 4 metr o uchder, 1.2 metr o led ac 1 metr o drwch, yn gwyro ychydig tua’r dwyrain, ac yn ei ddyddio i’r Oes Efydd yn ôl pob tebyg, tua 2300–800 CC.[[cite:" + _BA + "]]"),
    ("It does not stand on level ground. Cadw describes a long mound beneath it, 10 metres long and 5 metres wide, 1.2 metres high at its north end and sloping down to 0.25 metres at the south end. ‘Small stones are visible around the base of the stone and along the mound.’[[cite:" + _BA + "]]",
     "Nid ar dir gwastad y saif. Mae Cadw yn disgrifio twmpath hir oddi tano, 10 metr o hyd a 5 metr o led, 1.2 metr o uchder yn ei ben gogleddol ac yn goleddfu i lawr i 0.25 metr yn y pen deheuol. Mae cerrig bach i’w gweld, meddai, o gwmpas bôn y maen ac ar hyd y twmpath.[[cite:" + _BA + "]]"),

    ("## Battle and the Fall of Brycheiniog",
     "## Battle a Chwymp Brycheiniog"),
    ("The parish of Battle holds one of the great memories of Brycheiniog. Jones wrote of it: ‘History as well as tradition has fixed this as the scene of action where the fate of Breconshire was decided, upon its attack by Bernard Newmarch’. Evans named the fight the battle of Cwmgwernygad, where Bleddyn ap Maenarch, ‘the last native prince or lord of Brecheiniog’, was overthrown and killed.[[cite:" + _JBP + "," + _EVH + "]]",
     "Mae plwyf Battle yn dal un o atgofion mawr Brycheiniog. Ysgrifennodd Jones amdano fod hanes yn ogystal â thraddodiad wedi gosod y lle hwn yn faes y frwydr lle penderfynwyd tynged Brycheiniog, pan ymosododd Bernard Newmarch arni. Galwodd Evans yr ymladd yn frwydr Cwm-gwern-y-gad, lle trechwyd a lladdwyd Bleddyn ap Maenarch, tywysog neu arglwydd brodorol olaf Brycheiniog.[[cite:" + _JBP + "," + _EVH + "]]"),
    ("Jones set down the tradition of the county as Hugh Thomas gave it: the battle between Bleddyn ap Maenarch and Rhys ap Tewdwr on the one side and the Normans under Bernard on the other ‘took place within two or three miles of the present town of Brecknock’. The names on the ground kept the day: a well in the hamlet, Ffynnon Pen Rhys, the well of Rhys’s head, and ‘the lane from Brecon to Battle, Heol y Cymry, or the Welshmen’s lane.’ Of the well and the lane, Jones wrote, ‘All this is perfectly correct’.[[cite:" + _JBT + "]]",
     "Cofnododd Jones draddodiad y sir fel y rhoddodd Hugh Thomas ef: digwyddodd y frwydr rhwng Bleddyn ap Maenarch a Rhys ap Tewdwr ar y naill ochr a’r Normaniaid dan Bernard ar y llall o fewn dwy neu dair milltir i dref Aberhonddu heddiw. Cadwodd yr enwau ar y tir gof am y dydd: ffynnon yn y drefgordd, Ffynnon Pen Rhys, a’r lôn o Aberhonddu i Battle, Heol y Cymry. Am y ffynnon a’r lôn, ysgrifennodd Jones fod hyn oll yn hollol gywir.[[cite:" + _JBT + "]]"),
    ("In his telling, the Britons on the eastern side of the Escir followed Heol y Cymri, ‘watching the motions of the enemy’, while Bernard’s men ‘attempted to cross the Escir through a wood, from this event called Cwmgwern y gad, now corruptly Cwmgwingad, or the wood of the vale of the battle’. In the retreat, ‘tradition informs us Rhys lost his head near a well on the common just mentioned, called Ffynnon Pen Rhys, or Ffynnon Sir Rhys.’ The full story of the battle and of Bleddyn is told in its own long read.[[cite:" + _JBT + "]]",
     "Yn ei hanes ef, dilynodd y Brythoniaid ar ochr ddwyreiniol Ysgir Heol y Cymry gan wylio symudiadau’r gelyn, tra ceisiodd gwŷr Bernard groesi Ysgir drwy goedwig a elwir o’r digwyddiad hwnnw yn Gwm-gwern-y-gad, neu Gwm-gwyn-gad ar lafar, sef coed cwm y frwydr. Yn yr enciliad, yn ôl y traddodiad, collodd Rhys ei ben ger ffynnon ar y comin, a elwir Ffynnon Pen Rhys, neu Ffynnon Syr Rhys. Mae hanes llawn y frwydr a Bleddyn yn cael ei adrodd yn ei erthygl hir ei hun.[[cite:" + _JBT + "]]"),
    ("Both Jones and Lewis named a standing stone among the things at Battle that recall the battle. Jones listed three: ‘the well called Ffynon Pen Rhys, the lane called Heol y Cymri, and a Maen hir, or long upright stone, below the church on the south side’. Lewis gave the Cymraeg (Welsh) names of ‘several objects, the names of which are supposed to allude to the battle’, Heol y Cymry, Cwm gwyr y gad and Fynon Pen Rhys, and added: ‘there is also a maen hir, or long upright stone, situated to the south of the church’.[[cite:" + _JBP + "," + _LBA + "]]",
     "Enwodd Jones a Lewis ill dau faen hir ymhlith y pethau yn Battle sy’n galw’r frwydr i gof. Rhestrodd Jones dri: y ffynnon a elwir Ffynnon Pen Rhys, y lôn a elwir Heol y Cymry, a maen hir, neu faen unionsyth hir, islaw’r eglwys ar yr ochr ddeheuol. Rhoddodd Lewis enwau Cymraeg nifer o bethau y tybir bod eu henwau’n cyfeirio at y frwydr, Heol y Cymry, Cwm gwŷr y gad a Ffynnon Pen Rhys, ac ychwanegodd fod yno hefyd faen hir, i’r de o’r eglwys.[[cite:" + _JBP + "," + _LBA + "]]"),

    ("## The Name of Battle and Its Church",
     "## Enw Battle a’i Heglwys"),
    ("Lewis gave two accounts of the name. The place, he wrote, was ‘traditionally said to have derived its name from a battle, in which the last of the Brechinian princes, Bleddyn ab Maenyrch, was defeated and slain by Bernard de Newmarch’; it was also held to have been named ‘in honour of the monastery of Battle, in the county of Sussex, to which abbey the priory of Brecknock was made a cell by its founder Bernard de Newmarch’. Jones and Evans gave the name to the abbey.[[cite:" + _LBA + "," + _JBT + "," + _EVP + "]]",
     "Rhoddodd Lewis ddau esboniad ar yr enw. Dywedid yn ôl traddodiad, meddai, i’r lle gael ei enw o frwydr lle trechwyd a lladdwyd yr olaf o dywysogion Brycheiniog, Bleddyn ap Maenarch, gan Bernard de Newmarch; tybid hefyd iddo gael ei enwi er anrhydedd i fynachlog Battle yn Sussex, y gwnaed priordy Aberhonddu yn gell iddi gan ei sylfaenydd, Bernard de Newmarch. Rhoddodd Jones ac Evans yr enw i’r abaty.[[cite:" + _LBA + "," + _JBT + "," + _EVP + "]]"),
    ("Battle was once a hamlet of the parish of St John the Evangelist in Brecon. Jones wrote that its people ‘have a chapel called by their name’ in that church, and that the freehold of most of the parish ‘formerly belonged to the monastery of Brecon; upon the dissolution, Sir John Price added them to his other possessions.’ The church of Battle, he wrote, stands ‘upon an eminence three miles from Brecon, in the road to Merthyr Cynog’.[[cite:" + _JBP + "]]",
     "Roedd Battle gynt yn drefgordd ym mhlwyf Sant Ioan yr Efengylydd yn Aberhonddu. Ysgrifennodd Jones fod gan ei phobl gapel yn yr eglwys honno a elwir ar eu henw, a bod rhydd-ddaliad y rhan fwyaf o’r plwyf gynt yn eiddo i fynachlog Aberhonddu, ac i Syr John Price, adeg y diddymu, eu hychwanegu at ei diroedd eraill. Saif eglwys Battle, meddai, ar fryncyn dair milltir o Aberhonddu, ar y ffordd i Ferthyr Cynog.[[cite:" + _JBP + "]]"),
    ("Lewis described that church, ‘dedicated to St. Cynog’, as ‘a small unadorned edifice, situated on an eminence above the Yscir, commanding a fine view of one reach of the Usk, with the wood of Venny-Vach in front’. The village, he wrote, ‘is situated near the river Yscir, which falls into the Usk at Aberyscir’, and in 1834 the parish had 192 people.[[cite:" + _LBA + "]]",
     "Disgrifiodd Lewis yr eglwys honno, a gysegrwyd i Sant Cynog, fel adeilad bach diaddurn ar fryncyn uwchlaw Ysgir, â golygfa braf dros un darn o Wysg a choed Fenni-fach o’i blaen. Mae’r pentref, meddai, ger afon Ysgir, sy’n llifo i Wysg yn Aberysgir, ac yn 1834 roedd 192 o bobl yn y plwyf.[[cite:" + _LBA + "]]"),

    ("## The Roman Stone of Battle and Y Gaer",
     "## Maen Rhufeinig Battle a’r Gaer"),
    ("Battle stands 0.6 miles north-north-east of Y Gaer, the Roman fort that Evans placed ‘on the wedge of land formed by the confluence of the Yscir with the Usk’, the site of Bannium. Lewis called it ‘the Roman station called the Gaer, or Caer Bannau’, nearly opposite the church of Aberyscir.[[cite:" + _EVR + "," + _LAB + "," + _BA + "]]",
     "Saif Battle 0.6 milltir i’r gogledd-gogledd-ddwyrain o’r Gaer, y gaer Rufeinig a osododd Evans ar y darn o dir rhwng Ysgir ac Wysg lle maent yn cwrdd, safle Bannium. Galwodd Lewis hi yr orsaf Rufeinig a elwir y Gaer, neu Gaer Bannau, bron gyferbyn ag eglwys Aberysgir.[[cite:" + _EVR + "," + _LAB + "," + _BA + "]]"),
    ("The fields of Battle gave up a stone of the Roman age as well. The 1909 editors of Jones recorded that ‘One of the finest Roman stones found in this country was ploughed up in a field at Battle in 1877’, two feet high, the tombstone of a young horseman of a Spanish cavalry unit, aged twenty. It was found ‘about a mile from the Roman camp at Bannium’, and in 1902 it was kept at Pennoyre.[[cite:" + _JRS + "]]",
     "Rhoddodd caeau Battle faen o oes y Rhufeiniaid hefyd. Cofnododd golygyddion Jones yn 1909 i un o’r meini Rhufeinig gorau a gafwyd yn y wlad hon gael ei godi gan yr aradr mewn cae yn Battle yn 1877, dwy droedfedd o uchder, carreg fedd marchog ifanc o uned farchogion o Sbaen, yn ugain oed. Cafwyd ef tua milltir o’r gwersyll Rhufeinig yn Bannium, ac yn 1902 fe’i cedwid ym Mhennoyre.[[cite:" + _JRS + "]]"),
    ("The Yscir itself, Jones wrote, takes its two streams from the Epynt hills; they meet at Pontfaen and run down together to fall into the Usk at Aberyscir.[[cite:" + _TJA + "]]",
     "Mae Ysgir ei hun, ysgrifennodd Jones, yn cael ei dwy ffrwd o fryniau Epynt; maent yn cwrdd ym Mhont-faen ac yn rhedeg i lawr gyda’i gilydd i syrthio i Wysg yn Aberysgir.[[cite:" + _TJA + "]]"),

    ("## Fennifach Between the Road and the Railway",
     "## Fenni-fach rhwng y Ffordd a’r Rheilffordd"),
    ("The second stone of Yscir stands 0.7 miles east-south-east of the Battle stone and 0.9 miles east-north-east of Y Gaer. Cadw records it as 2 metres high, 1.5 metres broad and 0.3 to 0.4 metres wide, ‘roughly trapezoidal in shape’, and dates it probably to the Bronze Age. It stands ‘in an area of overgrown scrub between an old roadway and a railway embankment.’[[cite:" + _FE + "]]",
     "Saif ail faen Ysgyr 0.7 milltir i’r dwyrain-de-ddwyrain o faen Battle a 0.9 milltir i’r dwyrain-gogledd-ddwyrain o’r Gaer. Mae Cadw yn ei gofnodi’n 2 fetr o uchder, 1.5 metr o drwch a 0.3 i 0.4 metr o led, yn fras ar siâp trapesiwm, ac yn ei ddyddio i’r Oes Efydd yn ôl pob tebyg. Saif mewn llecyn o brysgwydd wedi tyfu’n wyllt rhwng hen ffordd ac arglawdd rheilffordd.[[cite:" + _FE + "]]"),
    ("The name is the name of the wooded hill Lewis saw from the house of Pennoyre in Battle parish: ‘nearly opposite to the house is the knoll of Venny-Vach, luxuriantly clothed with wood, beyond which the precipitous and majestic summits of the Beacons lift their aspiring heads.’[[cite:" + _LBA + "]]",
     "Enw’r bryn coediog a welodd Lewis o dŷ Pennoyre ym mhlwyf Battle yw’r enw: bron gyferbyn â’r tŷ, meddai, mae bryncyn Fenni-fach, wedi’i wisgo’n doreithiog â choed, a thu hwnt iddo mae copaon serth a mawreddog y Bannau yn codi eu pennau.[[cite:" + _LBA + "]]"),

    ("## Maen Richard on Mynydd Epynt",
     "## Maen Richard ar Fynydd Epynt"),
    ("Maen Richard stands on the Middle Eppynt Common, between the parishes of Llanfihangel Nant Bran and Merthyr Cynog, and Cadw lists it in the community of Trallong. It is a stone of volcanic agglomerate, 0.81 metres by 0.45 metres, standing 1.52 metres high, and Cadw dates it probably to the Bronze Age, c. 2300–800 BC.[[cite:" + _MR + "]]",
     "Saif Maen Richard ar Gomin Canol Epynt, rhwng plwyfi Llanfihangel Nant Brân a Merthyr Cynog, ac mae Cadw yn ei restru yng nghymuned Trallwng. Maen o grynswth folcanig ydyw, 0.81 metr wrth 0.45 metr, yn sefyll 1.52 metr o uchder, ac mae Cadw yn ei ddyddio i’r Oes Efydd yn ôl pob tebyg, tua 2300–800 CC.[[cite:" + _MR + "]]"),
    ("!! mon-maen-richard", "!! mon-maen-richard"),
    ("The people of the country knew it by name. John Rhys, looking for stones with inscriptions, wrote: ‘From Trallong, Brecknockshire, I walked many miles to the top of a mountain to see a stone called Maen Richard, which the natives mentioned to me, and which I thought might possibly have an inscription on it. Such I found, however, not to be the case.’ Hübner printed his words in 1876 among the inscribed stones of Britain, beside the stone of Trallong church.[[cite:" + _HU + "]]",
     "Roedd pobl y wlad yn ei adnabod wrth ei enw. Ysgrifennodd John Rhys, a oedd yn chwilio am feini ag arysgrifau arnynt, iddo gerdded lawer o filltiroedd o Drallwng, Sir Frycheiniog, i ben mynydd i weld maen a elwid Maen Richard, y soniodd y brodorion wrtho amdano, ac y tybiai y gallai fod arysgrif arno; ond cafodd nad felly yr oedd. Cyhoeddodd Hübner ei eiriau yn 1876 ymhlith meini arysgrifedig Prydain, wrth ymyl maen eglwys Trallwng.[[cite:" + _HU + "]]"),
    ("Trallong, where Rhys set out, lies by the Usk below the Epynt. Lewis wrote that the parish is bounded on the south by the Usk and on the east by the little river Bran, and that ‘It is said, at an early period, to have been entirely covered with woods, which were frequented by wild boars.’ Jones gave the readings of its name by Richards of Coity and by Edward Llwyd, and named a hill in the parish, Twyn y gaer, ‘where an artificial mound or barrow is still seen.’[[cite:" + _LTR + "," + _JTR + "]]",
     "Mae Trallwng, lle cychwynnodd Rhys, ger Wysg islaw’r Epynt. Ysgrifennodd Lewis fod Wysg yn ffin i’r plwyf ar y de ac afon fach Brân ar y dwyrain, ac y dywedir iddo fod yn gynnar wedi’i orchuddio’n llwyr gan goedwigoedd lle crwydrai baeddod gwyllt. Rhoddodd Jones ddarlleniadau Richards o Goety ac Edward Llwyd o’i enw, ac enwodd fryn yn y plwyf, Twyn y Gaer, lle gwelir twmpath neu grug o hyd.[[cite:" + _LTR + "," + _JTR + "]]"),

    ("## The Hill Parishes of Nant Bran and Merthyr Cynog",
     "## Plwyfi Mynydd Nant Brân a Merthyr Cynog"),
    ("Llanfihangel Nant Bran, on one side of the stone, takes its name, Lewis wrote, from St Michael and ‘from the small rivulet Bran, which intersects the narrow vale in which it is situated.’ The vale runs for about four miles from north-west to south-east, ‘and along the summits of the hills by which it is enclosed are extensive sheepwalks, affording good pasturage for numerous flocks, upon the rearing of which the farmer depends more than upon tillage.’ Its church was once a chapel of ease to Merthyr Cynog.[[cite:" + _LNB + "]]",
     "Mae Llanfihangel Nant Brân, ar un ochr i’r maen, yn cael ei henw, yn ôl Lewis, o Sant Mihangel ac o nant fach Brân, sy’n rhedeg drwy’r cwm cul lle mae’r lle. Mae’r cwm yn ymestyn am tua phedair milltir o’r gogledd-orllewin i’r de-ddwyrain, ac ar hyd copaon y bryniau o’i gwmpas mae rhosydd defaid eang, â phorfa dda i ddiadelloedd niferus, y mae’r ffermwr yn dibynnu ar eu magu yn fwy nag ar drin y tir. Capel anwes i Ferthyr Cynog fu ei heglwys gynt.[[cite:" + _LNB + "]]"),
    ("Merthyr Cynog, on the other side, bears the name of Cynog, son of Brychan Brycheiniog. Jones wrote that Cynog, Brychan’s eldest son, was slain ‘on the summit of the hill in this parish, nearly opposite Castlemadoc, called Vanoleu’, and that the church stands ‘upon a lofty ridge or eminence, between the two vales of Escir fawr and Escir fechan’.[[cite:" + _LMC + "," + _JMC + "]]",
     "Mae Merthyr Cynog, ar yr ochr arall, yn dwyn enw Cynog, mab Brychan Brycheiniog. Ysgrifennodd Jones i Gynog, mab hynaf Brychan, gael ei ladd ar gopa’r bryn yn y plwyf hwn, bron gyferbyn â Chastell Madog, a elwir y Fan Olau, a bod yr eglwys yn sefyll ar grib neu fryncyn uchel rhwng dau gwm Ysgir Fawr ac Ysgir Fechan.[[cite:" + _LMC + "," + _JMC + "]]"),
    ("Lewis described the high ground of that parish: a range of mountains ‘which constitute more than one-half of the parish’, reaching to the hundreds of Talgarth and Builth. ‘Along this whole tract there is scarcely a house, except at the head of the river Honddu’. The small farmers of the hills, he wrote, raised ‘little more corn than what is sufficient for the supply of their families’, and depended ‘greatly on the rearing of their flocks’ and on their right of common.[[cite:" + _LMC + "]]",
     "Disgrifiodd Lewis dir uchel y plwyf hwnnw: cadwyn o fynyddoedd sy’n fwy na hanner y plwyf, yn cyrraedd at gantrefi Talgarth a Buellt; ar hyd y llain gyfan, meddai, prin fod tŷ, ac eithrio ym mlaen afon Honddu. Roedd ffermwyr bach y bryniau, ysgrifennodd, yn codi fawr mwy o ŷd nag sy’n ddigon i’w teuluoedd, ac yn dibynnu’n fawr ar fagu eu diadelloedd ac ar eu hawl comin.[[cite:" + _LMC + "]]"),
    ("The later story of Mynydd Epynt and its people is told on its own page.",
     "Mae hanes diweddarach Mynydd Epynt a’i bobl yn cael ei adrodd ar ei dudalen ei hun."),

    ("## Two Stones on Mynydd Illtud",
     "## Dau Faen ar Fynydd Illtud"),
    ("South of the Usk, two small stones stand on the moorland of Mynydd Illtud. The first, in the community of Glyn Tarell, is 1 metre high, ‘square in section and is made of local red sandstone.’ Cadw notes that ‘It has been worn by sheep rubbing and there is an erosion hollow around the base’, and that ‘An outlying boulder on one side may be an associated feature.’ The stones are on flattish ground in unimproved moorland.[[cite:" + _MI + "]]",
     "I’r de o Wysg, mae dau faen bach yn sefyll ar rostir Mynydd Illtud. Mae’r cyntaf, yng nghymuned Glyn Tarell, yn 1 metr o uchder, yn sgwâr ei drawstoriad ac wedi’i wneud o dywodfaen coch lleol. Mae Cadw yn nodi bod defaid wedi’i dreulio wrth rwbio yn ei erbyn, a bod pant erydu o gwmpas y bôn, ac y gall clogfaen ar wahân ar un ochr fod yn perthyn iddo. Mae’r meini ar dir go wastad mewn rhostir heb ei wella.[[cite:" + _MI + "]]"),
    ("!! mon-mynydd-illtud-stone", "!! mon-mynydd-illtud-stone"),
    ("The second, near Traeth Bach, stands 1.0 mile south-west of the first, and Cadw lists it in the community of Maescar. It is 1 metre high and 70 centimetres by 70 centimetres at its base, of old red sandstone, with ‘no signs of tooling on the worn sides.’ ‘The top is irregular and may have been damaged’, and sheep and weather have worn the ground all round it. ‘There are a number of stone packers around the base.’ Cadw dates both stones probably to the Bronze Age.[[cite:" + _TB + "," + _MI + "]]",
     "Saif yr ail, ger Traeth Bach, 1.0 milltir i’r de-orllewin o’r cyntaf, ac mae Cadw yn ei restru yng nghymuned Maes-car. Mae’n 1 metr o uchder a 70 centimetr wrth 70 centimetr wrth ei fôn, o hen dywodfaen coch, heb ôl naddu ar ei ochrau treuliedig. Mae’r brig yn afreolaidd ac efallai wedi’i ddifrodi, ac mae defaid a’r tywydd wedi treulio’r tir o’i gwmpas i gyd. Mae nifer o gerrig cynnal o gwmpas y bôn. Mae Cadw yn dyddio’r ddau faen i’r Oes Efydd yn ôl pob tebyg.[[cite:" + _TB + "," + _MI + "]]"),
    ("The mountain carries the name of Illtud, and so does its chapel. Lewis wrote of the chapelry of Glyn in the parish of Devynock, ‘on the left bank of the river Tarrell’, that ‘The chapel is dedicated to St. Illtyd, and sometimes gives the name of Llan Illtyd to this division of the parish.’ Evans called the parish ‘Libanus, Llanelltyd, or Glyn’, and wrote that ‘A Roman road ran through the parish and the reputed site of St Illtyd’s grave is on the side of Illtyd Mountain.’[[cite:" + _LGL + "," + _EVP + "]]",
     "Mae’r mynydd yn dwyn enw Illtud, a’i gapel hefyd. Ysgrifennodd Lewis am gapeliaeth Glyn ym mhlwyf Defynnog, ar lan chwith afon Tarell, fod y capel wedi’i gysegru i Sant Illtud, ac weithiau’n rhoi’r enw Llanilltud i’r rhan hon o’r plwyf. Galwodd Evans y plwyf yn Libanus, Llanilltud, neu Glyn, gan ysgrifennu bod ffordd Rufeinig yn rhedeg drwy’r plwyf, a bod safle bedd Sant Illtud, yn ôl yr hanes, ar ochr Mynydd Illtud.[[cite:" + _LGL + "," + _EVP + "]]"),
    ("Lewis told of that grave: ‘On an adjoining eminence, near a pool, are two large stones, placed six feet asunder, at each end of a small tumulus, which is called Bedd Gwyl Illtyd, or “The Grave of St. Illtyd’s Eve,” from the ancient custom of watching there on the eve of the festival of that saint, who was supposed to have been buried here.’ The story of Tŷ Illtud, the saint’s house on the hill above Llanhamlach, 7.6 miles east of the first stone, is told in its own long read.[[cite:" + _LGL + "," + _MI + "]]",
     "Adroddodd Lewis hanes y bedd hwnnw: ar fryncyn gerllaw, ger pwll, meddai, mae dau faen mawr, chwe throedfedd oddi wrth ei gilydd, un ym mhob pen i dwmpath bach a elwir Bedd Gŵyl Illtud, o’r hen arfer o wylio yno ar noswyl gŵyl y sant, y tybid ei fod wedi’i gladdu yno. Mae hanes Tŷ Illtud, tŷ’r sant ar y bryn uwchlaw Llanhamlach, 7.6 milltir i’r dwyrain o’r maen cyntaf, yn cael ei adrodd yn ei erthygl hir ei hun.[[cite:" + _LGL + "," + _MI + "]]"),
    ("Maescar, where the Traeth Bach stone stands, was in Lewis’s day ‘the north-eastern portion’ of the parish of Devynock, ‘bounded on the north by the river Usk, into which the Camlais brook here flows’. The people of ‘the upper part of Cwm Camlais frequent the chapel of Llanilltyd.’[[cite:" + _LMS + "]]",
     "Roedd Maes-car, lle saif maen Traeth Bach, yn amser Lewis yn rhan ogledd-ddwyreiniol plwyf Defynnog, ac afon Wysg yn ffin iddi ar y gogledd, lle mae nant Camlais yn llifo iddi. Roedd pobl rhan uchaf Cwm Camlais, meddai, yn mynychu capel Llanilltud.[[cite:" + _LMS + "]]"),

    ("## The Stones That Remain",
     "## Y Meini Sy’n Aros"),
    ("Five stones make up this page: the great stone of Battle, 4 metres high on its long mound, in the parish that keeps the memory of the fall of Brycheiniog in the names of a lane and a well; the trapezoidal stone of Fennifach between the old road and the railway; Maen Richard of volcanic rock on the Epynt, which the people of the country told John Rhys about; and the two small red stones of Mynydd Illtud, on the mountain of the saint. Cadw dates all five probably to the Bronze Age. They stand in the country of the Usk, the Yscir, the Honddu and the Tarrel, raised in an age long before the kingdom of Brycheiniog.[[cite:" + _ALL + "," + _JBT + "," + _HU + "]]",
     "Pum maen sydd ar y dudalen hon: maen mawr Battle, 4 metr o uchder ar ei dwmpath hir, yn y plwyf sy’n cadw cof am gwymp Brycheiniog yn enwau lôn a ffynnon; maen trapesiwm Fenni-fach rhwng yr hen ffordd a’r rheilffordd; Maen Richard o graig folcanig ar yr Epynt, y soniodd pobl y wlad wrth John Rhys amdano; a dau faen bach coch Mynydd Illtud, ar fynydd y sant. Mae Cadw yn dyddio’r pump i’r Oes Efydd yn ôl pob tebyg. Maent yng ngwlad Wysg, Ysgir, Honddu a Tharell, wedi’u codi mewn oes ymhell cyn teyrnas Brycheiniog.[[cite:" + _ALL + "," + _JBT + "," + _HU + "]]"),

    ("-> story-bleddyn-ap-maenarch.html | Bleddyn ap Maenarch, Last King of Brycheiniog",
     "-> story-bleddyn-ap-maenarch.html | Bleddyn ap Maenarch, Brenin Olaf Brycheiniog"),
    ("-> event-rhys-ap-tewdwr-falls.html | Rhys ap Tewdwr Falls, 1093",
     "-> event-rhys-ap-tewdwr-falls.html | Cwymp Rhys ap Tewdwr, 1093"),
    ("-> place-ygaer.html | Y Gaer, the Roman Fort near Brecon",
     "-> place-ygaer.html | Y Gaer, y Gaer Rufeinig ger Aberhonddu"),
    ("-> story-epynt.html | Epynt",
     "-> story-epynt.html | Epynt"),
    ("-> person-cynog.html | Saint Cynog, son of Brychan",
     "-> person-cynog.html | Sant Cynog, mab Brychan"),
    ("-> story-ty-illtud.html | Tŷ Illtud: The Saint’s House on the Hill",
     "-> story-ty-illtud.html | Tŷ Illtud: Tŷ’r Sant ar y Bryn"),
    ("-> person-illtud.html | Saint Illtud",
     "-> person-illtud.html | Sant Illtud"),
    ("-> place-ty-illtyd-and-the-circles-of-brycheiniog.html | Ty Illtyd and the Stone Circles of Brycheiniog",
     "-> place-ty-illtyd-and-the-circles-of-brycheiniog.html | Tŷ Illtud a Chylchoedd Cerrig Brycheiniog"),
    ("-> town-brecon.html | Brecon",
     "-> town-brecon.html | Aberhonddu"),
    ("-> story-stones.html | The Standing Stones of Wales",
     "-> story-stones.html | Meini Hirion Cymru"),
    ("-> place-maen-madoc-and-the-early-stones-of-defynnog-and-llanfrynach.html | Maen Madoc and the Early Stones of Defynnog and Llanfrynach",
     "-> place-maen-madoc-and-the-early-stones-of-defynnog-and-llanfrynach.html | Maen Madog a Cherrig Cynnar Defynnog a Llanfrynach"),
])

PLACES = [
    ("battle-stone-maen-richard-and-the-stones-of-brecon", "The Battle Stone, Maen Richard and the Stones of Brecon", "Maen Battle, Maen Richard a Meini Aberhonddu", "ancient", 51.96529, -3.44776,
     "Bronze Age", "stone", "",
     "Five scheduled standing stones round Brecon: the Battle stone and Fennifach by the Yscir, Maen Richard on Mynydd Epynt, and two stones on Mynydd Illtud.",
     "Pum maen hir cofrestredig o gwmpas Aberhonddu: maen Battle a Fenni-fach ger Ysgir, Maen Richard ar Fynydd Epynt, a dau faen ar Fynydd Illtud."),
]

PHOTOS = {
 'battle-stone-maen-richard-and-the-stones-of-brecon': ('Battle Standing Stone and cairn - geograph.org.uk - 7958076.jpg', 'The Battle standing stone on its mound, near Brecon', 'Maen hir Battle ar ei dwmpath, ger Aberhonddu', 'Sandy Gerrard, CC BY-SA 2.0'),
}
