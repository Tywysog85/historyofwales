"""The fuller place pages, monuments of Wales, batch 36, part 80 (src/place_long.py explains the format; it takes every
file's LONG, whatever its era): ONE shared page for five scheduled monuments of west Gower: Burry Menhir, Port Eynon
(GM134), Burry Lesser Standing Stone, Port Eynon (GM150), Burry Standing Stone, Port Eynon (GM191), Newton henge,
cropmark, Rhossili (GM580) and Lower Greyhound Inn Standing Stones, Llanrhidian Lower (GM152). Page id
"burry-stones-and-newton-henge-gower", pinned at the Burry Menhir.
Written from Cadw's scheduled-monument records (Cadw's text as reproduced by AncientMonuments.uk under the Open
Government Licence; taken from /tmp/mon/research/night36.md because Cadw and Coflein are blocked from the cloud; no
Coflein record numbers were gathered for these five, so no Coflein cite is given for them) and printed accounts read
on the Internet Archive: Samuel Lewis, A Topographical Dictionary of Wales, vol. 2 (London, 1834), 'Port-Eynon',
'Llanrhidian', 'Reynoldston', 'Llangennith', 'Llanmadock' and 'Llanddewi'; J. H. Wade, Glamorganshire (Cambridge
County Geographies, Cambridge, 1914), pp. 37, 54-55, 122-126, 180, 185-186.
Reused keys: m51-cadw-cefnbryn, m51-cadw-penmaen, m51-cadw-sweyne, m51-lewis-penmaen (file 51); m50-cadw-ffynnonnewydd
(file 50); lp-maenceti-coflein (src/place_long_ancient.py).
Care taken: Cadw's "probably" stays for every date, and the Burry Menhir keeps Cadw's own range (c. 2900-800 BC),
which differs from the other stones' (c. 2300-800 BC); the Burry Menhir is told as fallen in 1947 in Cadw's word and
is never said to have been set up again; the 1948 dig is told only as far as Cadw's summary goes; the lesser stone's
broken top is "suggested", as Cadw says; the distance between the two Burry stones is Cadw's 135 m; no stone is
called the tallest (the Burry Standing Stone and stone A by the Lower Greyhound Inn are both 2.2 m); no stone is said
to be aligned on anything; the henge is told only from Cadw's record and its general lines on henges; the stones are
never said to take their name from the Burry river or brook, whose names are given from Lewis and Wade as names of
the same country; Wade's older theories of the peoples of Britain are left out; Lewis's lines on Arthur's Stone are
used only for the rock it is made of.
Distances from lat/lon (Cadw: Burry Menhir 51.58857,-4.21858; Burry Lesser 51.58848,-4.22128; Burry Standing Stone
51.58059,-4.21122; Newton henge 51.57106,-4.24371; Lower Greyhound Inn stones 51.60630,-4.18831; file 51: Cefn Bryn
51.57811,-4.15514, Penmaen Burrows 51.57276,-4.12029, Sweyne's Howe 51.58528,-4.28015; file 50: Ffynnon Newydd
51.86876,-4.18822; site places: Maen Ceti 51.594,-4.180; Paviland 51.549,-4.255; Weobley Castle 51.6128,-4.19928;
Penrice Castle 51.5752,-4.1708; Oxwich Castle 51.5555,-4.1683; Swansea Castle 51.6203,-3.9418): Burry Menhir to Burry
Standing Stone 0.6 miles SSE (150); Burry Menhir to Newton henge 1.6 SW (222); Burry Standing Stone to Newton henge
1.5 WSW (245); Burry Menhir to Greyhound stones 1.8 NE (47); Greyhound stones to Newton henge 3.4 SW (224); Burry
Menhir to Maen Ceti 1.7 ENE (77); Greyhound stones to Maen Ceti 0.9 SSE (157); Greyhound stones to Weobley Castle 0.7
NW (314); Burry Menhir to Sweyne's Howe 2.7 W (265); Burry Menhir to Cefn Bryn chamber 2.8 ESE (105); Burry Menhir to
Penmaen Burrows 4.4 ESE (104); Newton henge to Paviland 1.6 SSW (198); Burry Menhir to Paviland 3.2 SSW (210); Burry
Menhir to Penrice Castle 2.3 ESE (114); Burry Menhir to Oxwich Castle 3.1 SE (137); Burry Menhir to Swansea Castle
12.1 E (79); Burry Menhir to Ffynnon Newydd 19.4 N (4).
House rules (EDITORIAL.md): Britons and Cymry; Cymraeg and the Cymry on English pages; miles, metres only for sizes
and heights; the site speaks as "I" and never says how "I" feels; no opening times or prices. New sources have the
prefix m80-. No Wikipedia.
Each page is written as (English, Cymraeg) pairs, so the two languages always pair up line by line.
"""
from person_long_common import src

LONG, CITES = {}, {}

_CADW = ("Cadw’s scheduled-monument record (Open Government Licence), as reproduced by AncientMonuments.uk",
         "Cofnod heneb gofrestredig Cadw (Trwydded Llywodraeth Agored), fel y’i hatgynhyrchir gan AncientMonuments.uk")
_IA = "https://archive.org/details/"
_AM = "https://ancientmonuments.uk/"
_LEWIS = ("Samuel Lewis (scan on the Internet Archive)", "Samuel Lewis (sgan ar yr Internet Archive)")
_LEWIS2 = "Samuel Lewis, A Topographical Dictionary of Wales, vol. 2 (London, 1834)"
_WADEB = ("J. H. Wade (scan on the Internet Archive)", "J. H. Wade (sgan ar yr Internet Archive)")
_WADE = "J. H. Wade, Glamorganshire, Cambridge County Geographies (Cambridge: Cambridge University Press, 1914)"

_BM = "m80-cadw-burrymenhir"
_BL = "m80-cadw-burrylesser"
_BS = "m80-cadw-burrystone"
_NH = "m80-cadw-newtonhenge"
_GH = "m80-cadw-greyhound"
_LPE = "m80-lewis-porteynon"
_LLR = "m80-lewis-llanrhidian"
_LLA = "m80-lewis-arthursstone"
_LRE = "m80-lewis-reynoldston"
_LLG = "m80-lewis-llangenydd"
_LLM = "m80-lewis-llanmadock"
_LLD = "m80-lewis-llanddewi"
_WR = "m80-wade-rivers"
_WC = "m80-wade-coast"
_WA = "m80-wade-antiquities"
_WG = "m80-wade-places"
_CB = "m51-cadw-cefnbryn"
_CP = "m51-cadw-penmaen"
_CS = "m51-cadw-sweyne"
_LP = "m51-lewis-penmaen"
_FN = "m50-cadw-ffynnonnewydd"
_MC = "lp-maenceti-coflein"
_BUR = _BM + "," + _BL + "," + _BS
_ALL = _BUR + "," + _NH + "," + _GH


def _page(pairs):
    return dict(en=[a for a, b in pairs], cy=[b for a, b in pairs])


# ---------- the sources ----------
CITES[_BM] = src(
    "Cadw: GM134", "Cadw: GM134", "Burry Menhir, Port Eynon, scheduled monument GM134", *_CADW,
    "Cadw’s description: the remains of a recumbent stone, which probably dates to the Bronze Age (c. 2900–800 BC). The stone is a quartz conglomerate measuring 3 m long, lying in a slight hollow. Its section is irregular but tends towards a wedge shape, 1.8 m wide and with a maximum thickness of 0.8 m. The stone fell from an upright position in 1947. In 1948 its site was excavated by H. N. Savory and J. G. Rutter. Cobble stones used as packing round the base were found. There was no sign of a burial.",
    "Disgrifiad Cadw: gweddillion maen ar ei orwedd, o’r Oes Efydd yn ôl pob tebyg (tua 2900–800 CC). Cyd-dyrfaen cwarts yw’r maen, 3 m o hyd, yn gorwedd mewn pant bach. Mae ei drawstoriad yn afreolaidd ond yn tueddu at siâp lletem, 1.8 m o led a 0.8 m o drwch ar y mwyaf. Syrthiodd y maen o’i safle unionsyth yn 1947. Yn 1948 cloddiwyd ei safle gan H. N. Savory a J. G. Rutter. Cafwyd hyd i gerrig crynion a ddefnyddiwyd i bacio o gwmpas y bôn. Nid oedd unrhyw arwydd o gladdedigaeth.",
    url=_AM + "128355-burry-menhir-port-eynon")
CITES[_BL] = src(
    "Cadw: GM150", "Cadw: GM150", "Burry Lesser Standing Stone, Port Eynon, scheduled monument GM150", *_CADW,
    "Cadw’s description: the remains of a standing stone, which probably dates to the Bronze Age (c. 2300–800 BC). The stone is a quartz conglomerate and measures 1.6 m high with a base 0.6 m square. The top is furrowed and uneven, suggesting a piece has been broken off. The stone lies 135 m due west of GM134 (Burry Menhir).",
    "Disgrifiad Cadw: gweddillion maen hir, o’r Oes Efydd yn ôl pob tebyg (tua 2300–800 CC). Cyd-dyrfaen cwarts yw’r maen, 1.6 m o uchder â bôn 0.6 m wrth 0.6 m. Mae’r pen yn rhychog ac yn anwastad, sy’n awgrymu bod darn wedi torri i ffwrdd. Mae’r maen 135 m i’r gorllewin yn union o GM134 (Maen Hir Burry).",
    url=_AM + "128354-burry-lesser-standing-stone-port-eynon")
CITES[_BS] = src(
    "Cadw: GM191", "Cadw: GM191", "Burry Standing Stone, Port Eynon, scheduled monument GM191", *_CADW,
    "Cadw’s description: the remains of a standing stone, which probably dates to the Bronze Age (c. 2300–800 BC). The stone is situated on level ground at about 50 m above OD. It is a massive slab measuring approximately 0.6 m thick by 2.2 m high. It is of the local conglomerate and is roughly triangular in form.",
    "Disgrifiad Cadw: gweddillion maen hir, o’r Oes Efydd yn ôl pob tebyg (tua 2300–800 CC). Saif y maen ar dir gwastad tua 50 m uwchlaw’r Datwm Ordnans. Slab anferth ydyw, tua 0.6 m o drwch a 2.2 m o uchder. Mae o’r cyd-dyrfaen lleol ac yn fras yn drionglog ei ffurf.",
    url=_AM + "128356-burry-standing-stone-port-eynon")
CITES[_NH] = src(
    "Cadw: GM580", "Cadw: GM580", "Newton henge, cropmark, Rhossili, scheduled monument GM580", *_CADW,
    "Cadw’s description: the remains of a henge monument, indicated by soilmarks and cropmarks on aerial photographs and situated in enclosed improved pasture on the Gower peninsula. The cropmarks indicate a large circular ditch, measuring 53 m in overall diameter and about 5 m in width. Henges are ceremonial monuments dating from the Late Neolithic and Early Bronze Age (c. 3000–1500 BC). They comprise circular areas defined by a bank and internal ditch. They seem to be ceremonial centres carefully designed and situated to control community participation and link into the surrounding landscape. It is thought that they marked a change in social attitudes towards the disposal of the dead, with burial rites previously focused solely on the chambered tomb. It is also possible that the later tradition of stone circles developed from the henge monument: while stone circles occur in only a very few henge monuments, most excavated examples of henges have been shown to contain circular settings of timber posts.",
    "Disgrifiad Cadw: gweddillion heneb hengor, a ddangosir gan olion pridd ac olion cnydau ar ffotograffau o’r awyr, mewn porfa wedi’i gwella a’i chau ar benrhyn Gŵyr. Mae’r olion cnydau yn dangos ffos gron fawr, 53 m ar draws i gyd a thua 5 m o led. Henebion seremonïol o’r Oes Neolithig Ddiweddar a’r Oes Efydd Gynnar (tua 3000–1500 CC) yw hengorau. Maent yn cynnwys mannau crwn wedi’u diffinio gan glawdd a ffos fewnol. Ymddengys eu bod yn ganolfannau seremonïol wedi’u cynllunio a’u lleoli’n ofalus i reoli cyfranogiad y gymuned ac i gysylltu â’r dirwedd o’u cwmpas. Credir eu bod yn nodi newid yn yr agwedd gymdeithasol at drin y meirw, a’r defodau claddu cyn hynny wedi’u canoli ar y siambr gladdu yn unig. Mae’n bosibl hefyd mai o’r hengor y datblygodd traddodiad diweddarach y cylchoedd cerrig: er mai mewn ychydig iawn o hengorau y ceir cylchoedd cerrig, dangoswyd bod y rhan fwyaf o’r hengorau a gloddiwyd yn cynnwys cylchoedd o byst pren.",
    url=_AM + "130738-newton-henge-cropmark-rhossili")
CITES[_GH] = src(
    "Cadw: GM152", "Cadw: GM152", "Lower Greyhound Inn Standing Stones, Llanrhidian Lower, scheduled monument GM152", *_CADW,
    "Cadw’s description: the remains of two standing stones, which probably date to the Bronze Age (c. 2300–800 BC). The stones are a quartz conglomerate and are situated approximately 275 m apart. Both are incorporated into hedge banks. Stone A: the visible portion is 2.2 m high with the base measuring 1.6 m by 0.7 m. Stone B: a triangular block of quartz conglomerate with base 1.1 m by 0.4 m and 1.5 m high above the top of the bank.",
    "Disgrifiad Cadw: gweddillion dau faen hir, o’r Oes Efydd yn ôl pob tebyg (tua 2300–800 CC). Cyd-dyrfaen cwarts yw’r meini, a saif tua 275 m rhyngddynt. Mae’r ddau wedi’u cynnwys mewn cloddiau. Maen A: mae’r rhan a welir yn 2.2 m o uchder a’r bôn yn 1.6 m wrth 0.7 m. Maen B: bloc trionglog o gyd-dyrfaen cwarts â bôn 1.1 m wrth 0.4 m ac 1.5 m o uchder uwchben pen y clawdd.",
    url=_AM + "130388-lower-greyhound-inn-standing-stones-llanrhidian-lower")
CITES[_LPE] = src(
    "Lewis, 1834, ‘Port-Eynon’", "Lewis, 1834, ‘Port-Eynon’", _LEWIS2 + ", ‘Port-Eynon (Porth-Einion)’", *_LEWIS,
    "‘PORT-EYNON (PORTH-EINION), a parish in the hundred of Swansea, county of Glamorgan, South Wales, 15 miles (W. S. W.) from Swansea, containing 368 inhabitants. It is situated on the Bristol channel … There is an extensive oyster fishery on the coast … There are from fifteen to twenty vessels, varying in burden from thirty to sixty tons, engaged in this and the limestone trade, the oysters, when obtained in sufficient quantity, being shipped off to Bristol. The parish abounds with limestone … On that which is exported a toll of twopence per ton, called “cliffage,” is paid to the lord of the manor, and frequently amounts to £40 per month … The church is dedicated to St. Cadocus.’",
    "‘PORT-EYNON (PORTH-EINION)’, plwyf yng nghantref Abertawe, Morgannwg, 15 milltir i’r gorllewin-de-orllewin o Abertawe, â 368 o drigolion, ar Fôr Hafren; mae pysgodfa wystrys helaeth ar yr arfordir, a rhwng pymtheg ac ugain o longau, rhwng deg ar hugain a thrigain tunnell, yn y fasnach hon a’r fasnach galchfaen, a’r wystrys, pan geid digon ohonynt, yn cael eu hanfon i Fryste; mae’r plwyf yn llawn calchfaen, a thelir toll o ddwy geiniog y dunnell, a elwir yn ‘cliffage’, i arglwydd y faenor ar yr hyn a allforir, sy’n aml yn cyrraedd £40 y mis; cysegrwyd yr eglwys i Sant Cadog.",
    url=_IA + "topographicaldic12lewi")
CITES[_LLR] = src(
    "Lewis, 1834, ‘Llanrhidian’", "Lewis, 1834, ‘Llanrhidian’", _LEWIS2 + ", ‘Llanrhidian, or Llanridian’", *_LEWIS,
    "Llanrhidian, ‘a parish in the hundred of Swansea … 11 miles (W. by N.) from Swansea, consisting of a Higher and Lower division, which separately maintain their own poor’. ‘The village is pleasantly situated on the south bank of the river Burry, immediately opposite to the town of Llanelly’. ‘At the village of Penclawdd, in the Higher division of the parish, were formerly extensive copper-works’. ‘The church is dedicated to St. Illtyd.’ ‘Within a quarter of a mile of the river, and near the western extremity of the parish, are the ruins of Weobley castle, occupying an eminence commanding the navigable river Burry’.",
    "Llanrhidian, plwyf yng nghantref Abertawe, 11 milltir i’r gorllewin wrth ogledd o Abertawe, mewn rhaniad Uchaf ac Isaf a gynhaliai eu tlodion ar wahân; mae’r pentref ar lan ddeheuol afon Burry, gyferbyn yn union â thref Llanelli; ym mhentref Pen-clawdd, yn y rhaniad Uchaf, bu gweithfeydd copr helaeth gynt; cysegrwyd yr eglwys i Sant Illtud; o fewn chwarter milltir i’r afon, ger pen gorllewinol y plwyf, mae adfeilion castell Weble ar fryncyn uwchlaw afon fordwyol Burry.",
    url=_IA + "topographicaldic12lewi")
CITES[_LLA] = src(
    "Lewis, 1834, ‘Llanrhidian’: Arthur’s Stone", "Lewis, 1834, ‘Llanrhidian’: Maen Ceti", _LEWIS2 + ", ‘Llanrhidian, or Llanridian’ (Arthur’s Stone)", *_LEWIS,
    "‘On the summit of Cevn Bryn is a large cromlech, called Arthur’s Stone … it is the common pudding-stone, or millstone grit, of the country; and, within the recollection of persons still living, a huge fragment, which had been broken off with great labour, by means of wedges, and intended for a millstone, was found totally unfit for that purpose, from the cavities left in the surface by the falling out of the pebbles of which it consisted.’",
    "Ar gopa Cefn Bryn mae cromlech fawr a elwir Maen Arthur; carreg bwdin gyffredin, neu grut melinfaen, y wlad ydyw; o fewn cof rhai sy’n fyw, torrwyd darn anferth ohoni â llafur mawr, â lletemau, i fod yn faen melin, ond cafwyd ei fod yn gwbl anaddas i’r gwaith oherwydd y pantiau a adawyd yn ei wyneb gan y cerrig mân y gwnaed ef ohonynt wrth iddynt syrthio allan.",
    url=_IA + "topographicaldic12lewi")
CITES[_LRE] = src(
    "Lewis, 1834, ‘Reynoldston’", "Lewis, 1834, ‘Reynoldston’", _LEWIS2 + ", ‘Reynoldston’ (Glamorgan)", *_LEWIS,
    "‘The village … is pleasantly situated under the southern declivity of the mountainous ridge called Cevn y Bryn, from the summit of which a most extensive and magnificent view is obtained … the river Burry hence forms a conspicuous and interesting object, with the town of Llanelly on the opposite bank … while in intervening spaces are scattered the pleasing villages of Reynoldston, Knelston, and Llanddewi.’ ‘A small rivulet, which has its rise on Cevn y Bryn, after traversing the parish, falls into the Loughor, below the church at Cheriton, and gives to that river its own name, the Burry, during the finest part of its course, extending from the ferry at Loughor to its mouth.’",
    "Mae’r pentref dan lethr deheuol y gefnen fynyddig a elwir Cefn y Bryn, ac o’i chopa ceir golygfa eang a godidog; mae afon Burry yn amlwg oddi yno, a thref Llanelli ar y lan gyferbyn, ac yn y bylchau rhwng mae pentrefi Reynoldston, Llan-y-tair-mair a Llanddewi; mae nant fach sy’n tarddu ar Gefn y Bryn, ar ôl croesi’r plwyf, yn llifo i Lwchwr islaw’r eglwys yn Cheriton, ac yn rhoi ei henw ei hun, y Burry, i’r afon honno ar ran orau ei chwrs, o’r fferi yng Nghasllwchwr hyd at ei haber.",
    url=_IA + "topographicaldic12lewi")
CITES[_LLG] = src(
    "Lewis, 1834, ‘Llangennith’", "Lewis, 1834, ‘Llangennith’", _LEWIS2 + ", ‘Llangennith (Llan-Genydd)’", *_LEWIS,
    "‘The village is situated near the south-western foot of Llanmadoc hill, and commands a fine view of the adjacent country, through which flows the river Burry’. ‘On Holmes island, which is contiguous to this part of the coast, are the remains of an ancient chapel, formerly belonging to the church. In the small village of Burry’s Green is one of Lady Barham’s chapels for dissenters’.",
    "Mae’r pentref ger troed de-orllewinol bryn Llanmadog, ac mae golygfa braf ohono dros y wlad gyfagos, y mae afon Burry yn llifo drwyddi; ar ynys Holmes, gerllaw’r rhan hon o’r arfordir, mae gweddillion hen gapel a berthynai gynt i’r eglwys; ym mhentref bach Burry’s Green mae un o gapeli’r Arglwyddes Barham i’r anghydffurfwyr.",
    url=_IA + "topographicaldic12lewi")
CITES[_LLM] = src(
    "Lewis, 1834, ‘Llanmadock’", "Lewis, 1834, ‘Llanmadock’", _LEWIS2 + ", ‘Llanmadock’", *_LEWIS,
    "Llanmadock ‘is situated on Whitford harbour, at the mouth of the Burry river. The most striking feature on its surface is Llanmadock hill, generally considered as the highest point in the peninsula of Gower, which is a well-known landmark to mariners’. ‘The church is dedicated to St. Madoc, the son of Gildas, a saint in Gower.’ ‘On Llanmadock hill are traces of an ancient encampment, comprising a nearly circular area of about four acres, defended by triple ramparts, and commanding the entrance of the Burry river.’",
    "Mae Llanmadog ar harbwr Whitford, wrth aber afon Burry; ei nodwedd amlycaf yw bryn Llanmadog, a ystyrir fel arfer yn bwynt uchaf penrhyn Gŵyr, nod tir adnabyddus i forwyr; cysegrwyd yr eglwys i Sant Madog, mab Gildas, sant yng Ngŵyr; ar fryn Llanmadog mae olion hen wersyll, yn cynnwys llecyn bron yn grwn o tua phedair erw, wedi’i amddiffyn gan dri chlawdd, uwchlaw mynedfa afon Burry.",
    url=_IA + "topographicaldic12lewi")
CITES[_LLD] = src(
    "Lewis, 1834, ‘Llanddewi’", "Lewis, 1834, ‘Llanddewi’", _LEWIS2 + ", ‘Llanddewi, or Llandewy’ (Glamorgan)", *_LEWIS,
    "‘LLANDDEWI, or LLANDEWY, a parish in the hundred of Swansea, county of Glamorgan, South Wales, 14 miles (W. by S.) from Swansea, containing 150 inhabitants. A castle is said to have been anciently erected here, the reputed site of which is now occupied by a farm-house’. ‘The church, dedicated to St. David, is a small edifice. The parishioners of Knelston perform their various religious duties and ceremonies at this church, their own being in a state of dilapidation’.",
    "‘LLANDDEWI, neu LLANDEWY’, plwyf yng nghantref Abertawe, Morgannwg, 14 milltir i’r gorllewin wrth dde o Abertawe, â 150 o drigolion; dywedir i gastell gael ei godi yma gynt, a ffermdy sydd bellach ar ei safle tybiedig; mae’r eglwys, a gysegrwyd i Dewi Sant, yn adeilad bach, ac mae plwyfolion Llan-y-tair-mair yn cynnal eu gwasanaethau a’u defodau ynddi, gan fod eu heglwys eu hunain yn adfail.",
    url=_IA + "topographicaldic12lewi")
CITES[_WR] = src(
    "Wade, Glamorganshire (1914), p. 37", "Wade, Glamorganshire (1914), t. 37", _WADE + ", p. 37", *_WADEB,
    "‘The streams which drain the peninsula of Gower are few and trivial. They are the Clyne river, which flows across the eastern end of the peninsula and falls into Swansea Bay; the Ilston brook, which waters the centre and empties itself into Oxwich Bay; and the Burry brook in the western extremity, which flows northwards and joins the Burry Inlet near Cheriton.’",
    "Ychydig a dibwys yw’r nentydd sy’n draenio penrhyn Gŵyr: afon Clun, sy’n llifo ar draws pen dwyreiniol y penrhyn i Fae Abertawe; nant Llanilltud Gŵyr, sy’n dyfrhau’r canol ac yn llifo i Fae Oxwich; a nant Burry yn y pen gorllewinol, sy’n llifo tua’r gogledd ac yn ymuno â moryd Burry ger Cheriton.",
    url=_IA + "glamorganshire00wadeuoft")
CITES[_WC] = src(
    "Wade, Glamorganshire (1914), pp. 54–55", "Wade, Glamorganshire (1914), tt. 54–55", _WADE + ", pp. 54–55", *_WADEB,
    "‘On the further side of this massive promontory is another bay, in which nestles the village of Port Eynon, and from Port Eynon Point a wild and impressive series of cliffs stretch for five miles to the Worms Head, which forms the western termination of the peninsula.’ ‘On the northern side of Worms Head are the village and bay of Rhossili. The bay faces west and behind it rises a chain of breezy downs, which form some of the highest land in Gower. The northern extremity of this extensive bay is formed by the Llangenydd Burrows and the little islet of Burry Holm, whereon is a ruined chapel.’ Thence ‘the coast turns abruptly eastward to form the Burry Inlet, a shallow and sand-choked estuary which separates the peninsula from the opposite coast of Carmarthenshire’; ‘Standing on the ridge of land which walls in the marsh are the villages of Llanmadoc, Cheriton, and Llanrhidian, and between the latter two places are the remains of Landimore and Weobley castles.’",
    "Yr ochr draw i’r penrhyn cadarn hwn mae bae arall, a phentref Porth Einon yn swatio ynddo, ac o Drwyn Porth Einon mae cyfres wyllt a thrawiadol o glogwyni yn ymestyn am bum milltir i Ben Pyrod, pen gorllewinol y penrhyn; ar ochr ogleddol Pen Pyrod mae pentref a bae Rhosili, a’r bae’n wynebu’r gorllewin a chadwyn o dwyni gwyntog yn codi y tu ôl iddo, rhai o diroedd uchaf Gŵyr; caeir pen gogleddol y bae gan Dywyn Llangynydd ac ynysig fach Burry Holm, ac arni gapel adfeiliedig; oddi yno mae’r arfordir yn troi’n sydyn tua’r dwyrain i ffurfio moryd Burry, aber bas a thywodlyd sy’n gwahanu’r penrhyn oddi wrth arfordir Sir Gaerfyrddin gyferbyn; ar y gefnen sy’n cau’r gors mae pentrefi Llanmadog, Cheriton a Llanrhidian, a rhwng y ddau olaf mae olion cestyll Landimôr a Weble.",
    url=_IA + "glamorganshire00wadeuoft")
CITES[_WA] = src(
    "Wade, Glamorganshire (1914), pp. 122–126", "Wade, Glamorganshire (1914), tt. 122–126", _WADE + ", pp. 122–126", *_WADEB,
    "‘Glamorganshire as a whole is particularly rich in such remains. The chief objects of antiquarian interest are encampments, cromlechs, barrows, cairns, stone circles, and menhirs or long stones.’ ‘The menhir (maen-hir or long stone) … is simply an unhewn or roughly-shaped stone or slab placed upright in the earth, often of large size. Of these there are many in the county.’",
    "Mae Morgannwg drwyddi draw yn arbennig o gyfoethog yn y fath olion; prif wrthrychau diddordeb yr hynafiaethwyr yw gwersylloedd, cromlechi, crugiau, carneddau, cylchoedd cerrig, a meini hirion; nid yw’r maen hir ond carreg neu slab heb ei naddu, neu wedi’i naddu’n fras, wedi’i gosod ar ei sefyll yn y ddaear, yn aml yn fawr iawn, ac mae llawer ohonynt yn y sir.",
    url=_IA + "glamorganshire00wadeuoft")
CITES[_WG] = src(
    "Wade, Glamorganshire (1914), pp. 180, 185–186", "Wade, Glamorganshire (1914), tt. 180, 185–186", _WADE + ", pp. 180, 185–186", *_WADEB,
    "‘Llanrhidian, a village in Gower bordering on the Burry inlet. In the vicinity are the ruins of Weobley Castle, and on the ridge of Cefn-y-Bryn is the famous cromlech, Arthur’s Stone. The parish also possesses more than one menhir and some traces of a camp.’ ‘Port Eynon (207), a village in the south of the Gower peninsula standing on its own bay, and possessing some fine cliff scenery. In the neighbourhood are the Culver Hole and the Paviland Caves.’ ‘Rhossili (246), a village at the south-west extremity of Gower near the Worms Head. The cliff scenery is bold and impressive, and behind the bay rise extensive downs on which are some prehistoric antiquities.’",
    "Llanrhidian, pentref yng Ngŵyr ar lan moryd Burry; gerllaw mae adfeilion Castell Weble, ac ar gefnen Cefn y Bryn mae’r gromlech enwog, Maen Arthur; mae gan y plwyf hefyd fwy nag un maen hir ac olion gwersyll. Porth Einon (207), pentref yn ne penrhyn Gŵyr ar ei fae ei hun, â golygfeydd clogwyn braf; gerllaw mae Twll Culver ac Ogofâu Paviland. Rhosili (246), pentref ym mhen de-orllewinol Gŵyr ger Pen Pyrod; mae golygfeydd y clogwyni yn feiddgar a thrawiadol, a thu ôl i’r bae mae twyni eang lle mae rhai hynafiaethau cynhanesyddol.",
    url=_IA + "glamorganshire00wadeuoft")


# ---------- the page ----------
LONG["burry-stones-and-newton-henge-gower"] = _page([
    ("In the west of Gower, between the cliffs of Port Eynon and the marshes of the Burry Inlet, five monuments of the first farmers and the people of the Bronze Age are protected by law, and this page tells them together. Three standing stones of conglomerate take the name Burry: the Burry Menhir, now lying where it fell in 1947, the lesser stone 135 metres to its west, and the Burry Standing Stone to the south. Below them, in the pasture towards Rhossili, aerial photographs have shown the ring ditch of Newton henge. North-east, by the Lower Greyhound Inn in Llanrhidian Lower, two more stones of the same rock stand in the hedge banks.[[cite:" + _ALL + "]]",
     "Yng ngorllewin Gŵyr, rhwng clogwyni Porth Einon a chorsydd moryd Burry, mae pum heneb o waith y ffermwyr cyntaf a phobl yr Oes Efydd wedi’u gwarchod gan y gyfraith, ac mae’r dudalen hon yn eu hadrodd gyda’i gilydd. Mae tri maen hir o gyd-dyrfaen yn dwyn yr enw Burry: Maen Hir Burry, sydd bellach yn gorwedd lle syrthiodd yn 1947, y maen llai 135 metr i’r gorllewin ohono, a maen hir deheuol Burry i’r de-dde-ddwyrain. Islaw iddynt, yn y borfa tua Rhosili, mae ffotograffau o’r awyr wedi dangos ffos gron hengor Newton. I’r gogledd-ddwyrain, ger tafarn y Lower Greyhound yn Llanrhidian Isaf, mae dau faen arall o’r un graig yn sefyll yn y cloddiau.[[cite:" + _ALL + "]]"),
    ("Cadw’s records of the five are short, so I tell them here with the country round them as the old writers described it: Samuel Lewis, whose Topographical Dictionary of Wales went through every parish of Gower in 1834, and J. H. Wade, who wrote the Cambridge account of Glamorgan in 1914. Their pages give the rivers, the hills, the churches and the trades of the parishes in which these stones stand.[[cite:" + _ALL + "," + _LPE + "," + _LLR + "," + _WC + "," + _WG + "]]",
     "Mae cofnodion Cadw am y pump yn fyr, felly rwy’n eu hadrodd yma gyda’r wlad o’u cwmpas fel y disgrifiodd yr hen awduron hi: Samuel Lewis, a aeth drwy bob plwyf yng Ngŵyr yn ei Topographical Dictionary of Wales yn 1834, a J. H. Wade, a ysgrifennodd gyfrol Caergrawnt ar Forgannwg yn 1914. Mae eu tudalennau’n rhoi afonydd, bryniau, eglwysi a masnach y plwyfi lle saif y meini hyn.[[cite:" + _ALL + "," + _LPE + "," + _LLR + "," + _WC + "," + _WG + "]]"),
    ("|| Kind | Four scheduled standing-stone monuments (five stones, one fallen) and a henge seen as a cropmark[[cite:" + _ALL + "]]",
     "|| Math | Pedair heneb maen hir gofrestredig (pum maen, un wedi syrthio) a hengor a welir fel ôl cnwd[[cite:" + _ALL + "]]"),
    ("|| Monuments | Burry Menhir (GM134); Burry Lesser Standing Stone (GM150); Burry Standing Stone (GM191); Newton henge (GM580); Lower Greyhound Inn Standing Stones (GM152)[[cite:" + _ALL + "]]",
     "|| Henebion | Maen Hir Burry (GM134); Maen Hir Llai Burry (GM150); maen hir deheuol Burry (GM191); hengor Newton (GM580); Meini Hirion y Lower Greyhound (GM152)[[cite:" + _ALL + "]]"),
    ("|| Where | West Gower: Port Eynon, Rhossili and Llanrhidian Lower, 3.4 miles from the henge to the Greyhound stones[[cite:" + _ALL + "]]",
     "|| Ble | Gorllewin Gŵyr: Porth Einon, Rhosili a Llanrhidian Isaf, 3.4 milltir o’r hengor i feini’r Greyhound[[cite:" + _ALL + "]]"),
    ("|| Date | Stones probably Bronze Age (Cadw); henges c. 3000–1500 BC[[cite:" + _ALL + "]]",
     "|| Dyddiad | Y meini o’r Oes Efydd yn ôl pob tebyg (Cadw); hengorau tua 3000–1500 CC[[cite:" + _ALL + "]]"),
    ("|| Rock | Conglomerate; quartz conglomerate in four of the stones[[cite:" + _BM + "," + _BL + "," + _BS + "," + _GH + "]]",
     "|| Craig | Cyd-dyrfaen; cyd-dyrfaen cwarts mewn pedwar o’r meini[[cite:" + _BM + "," + _BL + "," + _BS + "," + _GH + "]]"),
    ("|| Dig | Burry Menhir, 1948, by H. N. Savory and J. G. Rutter[[cite:" + _BM + "]]",
     "|| Cloddio | Maen Hir Burry, 1948, gan H. N. Savory a J. G. Rutter[[cite:" + _BM + "]]"),

    ("## Where Are the Burry Stones and Newton Henge?",
     "## Ble Mae Meini Burry a Hengor Newton?"),
    ("The five lie in the western half of the peninsula. The Burry Menhir, the pin of this page, is 12.1 miles west of Swansea Castle. The Burry Standing Stone is 0.6 miles south-south-east of it, and Newton henge 1.6 miles to its south-west. The two stones by the Lower Greyhound Inn are 1.8 miles north-east of the menhir, so that 3.4 miles separate the henge, the most southerly of the five, from the stones of Llanrhidian, the most northerly.[[cite:" + _ALL + "]]",
     "Mae’r pump yn hanner gorllewinol y penrhyn. Mae Maen Hir Burry, pin y dudalen hon, 12.1 milltir i’r gorllewin o Gastell Abertawe. Mae maen hir deheuol Burry 0.6 milltir i’r de-dde-ddwyrain ohono, a hengor Newton 1.6 milltir i’r de-orllewin. Mae’r ddau faen ger y Lower Greyhound 1.8 milltir i’r gogledd-ddwyrain o’r maen hir, fel bod 3.4 milltir rhwng yr hengor, y mwyaf deheuol o’r pump, a meini Llanrhidian, y mwyaf gogleddol.[[cite:" + _ALL + "]]"),
    ("Wade described the coast that frames them. Past Oxwich, he wrote, ‘is another bay, in which nestles the village of Port Eynon, and from Port Eynon Point a wild and impressive series of cliffs stretch for five miles to the Worms Head, which forms the western termination of the peninsula.’ North of the Worms Head lie Rhossili and its bay, with ‘a chain of breezy downs, which form some of the highest land in Gower’, and at the northern end of the bay ‘the little islet of Burry Holm, whereon is a ruined chapel.’[[cite:" + _WC + "]]",
     "Disgrifiodd Wade yr arfordir sydd o’u cwmpas. Heibio i Oxwich, meddai, mae bae arall, a phentref Porth Einon yn swatio ynddo, ac o Drwyn Porth Einon mae cyfres wyllt a thrawiadol o glogwyni yn ymestyn am bum milltir i Ben Pyrod, pen gorllewinol y penrhyn. I’r gogledd o Ben Pyrod mae Rhosili a’i fae, gyda chadwyn o dwyni gwyntog sy’n rhai o diroedd uchaf Gŵyr, ac ym mhen gogleddol y bae, yn ei eiriau ef, ynysig fach Burry Holm, ac arni gapel adfeiliedig.[[cite:" + _WC + "]]"),
    ("From there, Wade went on, ‘the coast turns abruptly eastward to form the Burry Inlet, a shallow and sand-choked estuary which separates the peninsula from the opposite coast of Carmarthenshire.’ Along its southern shore, ‘Standing on the ridge of land which walls in the marsh are the villages of Llanmadoc, Cheriton, and Llanrhidian’, with the castles of Landimore and Weobley between the last two. The Greyhound stones stand on that northern side of Gower, 0.7 miles south-east of Weobley Castle.[[cite:" + _WC + "," + _GH + "]]",
     "Oddi yno, aeth Wade yn ei flaen, mae’r arfordir yn troi’n sydyn tua’r dwyrain i ffurfio moryd Burry, aber bas a thywodlyd sy’n gwahanu’r penrhyn oddi wrth arfordir Sir Gaerfyrddin gyferbyn. Ar hyd ei glan ddeheuol, meddai, mae pentrefi Llanmadog, Cheriton a Llanrhidian yn sefyll ar y gefnen sy’n cau’r gors, a chestyll Landimôr a Weble rhwng y ddau olaf. Saif meini’r Greyhound ar yr ochr ogleddol honno i Ŵyr, 0.7 milltir i’r de-ddwyrain o Gastell Weble.[[cite:" + _WC + "," + _GH + "]]"),

    ("## The Burry Menhir",
     "## Maen Hir Burry"),
    ("The greatest of the Burry stones no longer stands. Cadw records the Burry Menhir as the remains of ‘a recumbent stone’, probably of the Bronze Age, which it dates c. 2900–800 BC. The stone is a quartz conglomerate 3 metres long, lying in a slight hollow. Its section is irregular but tends towards a wedge shape, 1.8 metres wide and at most 0.8 metres thick.[[cite:" + _BM + "]]",
     "Nid yw’r mwyaf o feini Burry yn sefyll mwyach. Mae Cadw yn cofnodi Maen Hir Burry fel gweddillion maen ar ei orwedd, o’r Oes Efydd yn ôl pob tebyg, ac yn ei ddyddio tua 2900–800 CC. Cyd-dyrfaen cwarts yw’r maen, 3 metr o hyd, yn gorwedd mewn pant bach. Mae ei drawstoriad yn afreolaidd ond yn tueddu at siâp lletem, 1.8 metr o led a 0.8 metr o drwch ar y mwyaf.[[cite:" + _BM + "]]"),
    ("It stood upright until 1947, when it fell. The next year its site was excavated by H. N. Savory and J. G. Rutter. They found cobble stones that had been used as packing round its base to hold it upright. There was no sign of a burial.[[cite:" + _BM + "]]",
     "Safai ar ei draed hyd 1947, pan syrthiodd. Y flwyddyn ganlynol cloddiwyd ei safle gan H. N. Savory a J. G. Rutter. Cawsant hyd i gerrig crynion a ddefnyddiwyd i bacio o gwmpas ei fôn i’w ddal ar ei sefyll. Nid oedd unrhyw arwydd o gladdedigaeth.[[cite:" + _BM + "]]"),

    ("## The Lesser Stone, 135 Metres to the West",
     "## Y Maen Llai, 135 Metr i’r Gorllewin"),
    ("Cadw places the Burry Lesser Standing Stone ‘135m due west’ of the menhir. It is a quartz conglomerate too, probably of the Bronze Age, c. 2300–800 BC. It stands 1.6 metres high on a base 0.6 metres square. Its top is furrowed and uneven, which, in Cadw’s words, suggests ‘a piece has been broken off’.[[cite:" + _BL + "]]",
     "Mae Cadw yn gosod Maen Hir Llai Burry 135 metr i’r gorllewin yn union o’r maen hir. Cyd-dyrfaen cwarts yw hwn hefyd, o’r Oes Efydd yn ôl pob tebyg, tua 2300–800 CC. Saif 1.6 metr o uchder ar fôn 0.6 metr wrth 0.6 metr. Mae ei ben yn rhychog ac yn anwastad, sydd, yng ngeiriau Cadw, yn awgrymu bod darn wedi torri i ffwrdd.[[cite:" + _BL + "]]"),
    ("The two Burry stones are of the same rock, a great slab and a slender square pillar, set 135 metres apart on a line from east to west. Cadw records no dig at the lesser stone.[[cite:" + _BM + "," + _BL + "]]",
     "Mae’r ddau faen Burry o’r un graig, slab mawr a cholofn sgwâr fain, wedi’u gosod 135 metr oddi wrth ei gilydd ar linell o’r dwyrain i’r gorllewin. Nid yw Cadw yn cofnodi unrhyw gloddio wrth y maen llai.[[cite:" + _BM + "," + _BL + "]]"),

    ("## The Burry Standing Stone on Level Ground",
     "## Maen Hir Deheuol Burry ar Dir Gwastad"),
    ("The third stone of the name stands 0.6 miles south-south-east of the menhir. Cadw records the Burry Standing Stone on level ground about 50 metres above sea level. It is ‘a massive slab’, about 0.6 metres thick and 2.2 metres high, of the local conglomerate, and roughly triangular in form. Cadw dates it, like the lesser stone, probably to the Bronze Age, c. 2300–800 BC.[[cite:" + _BS + "]]",
     "Saif trydydd maen yr enw 0.6 milltir i’r de-dde-ddwyrain o’r maen hir. Mae Cadw yn cofnodi maen hir deheuol Burry ar dir gwastad tua 50 metr uwchlaw’r môr. Slab anferth ydyw, tua 0.6 metr o drwch a 2.2 metr o uchder, o’r cyd-dyrfaen lleol, ac yn fras yn drionglog ei ffurf. Mae Cadw yn ei ddyddio, fel y maen llai, i’r Oes Efydd yn ôl pob tebyg, tua 2300–800 CC.[[cite:" + _BS + "]]"),
    ("From this stone Newton henge lies 1.5 miles to the west-south-west, and Penrice Castle 1.8 miles to the east-south-east.[[cite:" + _BS + "," + _NH + "]]",
     "O’r maen hwn mae hengor Newton 1.5 milltir i’r gorllewin-de-orllewin, a Chastell Pen-rhys 1.8 milltir i’r dwyrain-de-ddwyrain.[[cite:" + _BS + "," + _NH + "]]"),

    ("## The Rock of Gower",
     "## Craig Gŵyr"),
    ("Every stone on this page is of one rock. Cadw calls the Burry Menhir, the lesser Burry stone and both Greyhound stones quartz conglomerate, and of the Burry Standing Stone it says ‘the local conglomerate’: a rock of pebbles bound together into stone.[[cite:" + _BM + "," + _BL + "," + _BS + "," + _GH + "]]",
     "Mae pob maen ar y dudalen hon o’r un graig. Mae Cadw yn galw Maen Hir Burry, y maen Burry llai a dau faen y Greyhound yn gyd-dyrfaen cwarts, ac am faen hir deheuol Burry dywed mai o’r cyd-dyrfaen lleol y mae: craig o gerrig mân wedi’u rhwymo ynghyd yn garreg.[[cite:" + _BM + "," + _BL + "," + _BS + "," + _GH + "]]"),
    ("The greatest monument of Gower is made of the same rock. Coflein records the capstone of Maen Ceti, Arthur’s Stone, on Cefn Bryn as ‘local quartz-rich conglomerate’. Lewis, writing of Arthur’s Stone in 1834, called it ‘the common pudding-stone, or millstone grit, of the country’. He told how a huge piece had been broken off it with wedges to make a millstone, and was found ‘totally unfit for that purpose, from the cavities left in the surface by the falling out of the pebbles of which it consisted.’[[cite:" + _MC + "," + _LLA + "]]",
     "O’r un graig y gwnaed heneb fwyaf Gŵyr. Mae Coflein yn cofnodi maen capan Maen Ceti ar Gefn Bryn fel cyd-dyrfaen lleol llawn cwarts. Wrth ysgrifennu am y maen yn 1834, galwodd Lewis ef yn garreg bwdin gyffredin, neu grut melinfaen, y wlad. Adroddodd sut y torrwyd darn anferth ohono â lletemau i wneud maen melin, a chafwyd ei fod yn gwbl anaddas i’r gwaith oherwydd y pantiau a adawyd yn ei wyneb gan y cerrig mân y gwnaed ef ohonynt wrth iddynt syrthio allan.[[cite:" + _MC + "," + _LLA + "]]"),
    ("The Burry Menhir is 1.7 miles west-south-west of Maen Ceti, and the Greyhound stones 0.9 miles north-north-west of it. The builders of the tomb on the ridge and the raisers of the stones below it took their monuments from the rock of the same country.[[cite:" + _BM + "," + _GH + "," + _MC + "]]",
     "Mae Maen Hir Burry 1.7 milltir i’r gorllewin-de-orllewin o Faen Ceti, a meini’r Greyhound 0.9 milltir i’r gogledd-gogledd-orllewin ohono. Cymerodd adeiladwyr y siambr ar y gefnen a chodwyr y meini islaw iddi eu henebion o graig yr un wlad.[[cite:" + _BM + "," + _GH + "," + _MC + "]]"),

    ("## Burry: a Name of West Gower",
     "## Burry: Enw o Orllewin Gŵyr"),
    ("Burry is a name that runs through the west of the peninsula. Lewis traced it to a stream: ‘A small rivulet, which has its rise on Cevn y Bryn, after traversing the parish’ of Reynoldston, ‘falls into the Loughor, below the church at Cheriton, and gives to that river its own name, the Burry, during the finest part of its course, extending from the ferry at Loughor to its mouth.’[[cite:" + _LRE + "]]",
     "Mae Burry yn enw sy’n rhedeg drwy orllewin y penrhyn. Olrheiniodd Lewis ef i nant: mae nant fach sy’n tarddu ar Gefn y Bryn, meddai, ar ôl croesi plwyf Reynoldston, yn llifo i Lwchwr islaw’r eglwys yn Cheriton, ac yn rhoi ei henw ei hun, y Burry, i’r afon honno ar ran orau ei chwrs, o’r fferi yng Nghasllwchwr hyd at ei haber.[[cite:" + _LRE + "]]"),
    ("Wade gave the same stream eighty years later as ‘the Burry brook in the western extremity, which flows northwards and joins the Burry Inlet near Cheriton.’ The name was given also to the islet of Burry Holm at the end of Rhossili Bay, and Lewis recorded ‘the small village of Burry’s Green’ in the parish of Llangennith, with one of Lady Barham’s chapels.[[cite:" + _WR + "," + _WC + "," + _LLG + "]]",
     "Rhoddodd Wade yr un nant bedwar ugain mlynedd yn ddiweddarach fel nant Burry yn y pen gorllewinol, sy’n llifo tua’r gogledd ac yn ymuno â moryd Burry ger Cheriton. Rhoddwyd yr enw hefyd i ynysig Burry Holm ym mhen Bae Rhosili, a chofnododd Lewis bentref bach Burry’s Green ym mhlwyf Llangynydd, ac ynddo un o gapeli’r Arglwyddes Barham.[[cite:" + _WR + "," + _WC + "," + _LLG + "]]"),
    ("Lewis set Reynoldston village ‘under the southern declivity of the mountainous ridge called Cevn y Bryn’. From its summit, he wrote, ‘the river Burry hence forms a conspicuous and interesting object, with the town of Llanelly on the opposite bank’, while between lay ‘the pleasing villages of Reynoldston, Knelston, and Llanddewi’.[[cite:" + _LRE + "]]",
     "Gosododd Lewis bentref Reynoldston dan lethr deheuol y gefnen fynyddig a elwir Cefn y Bryn. O’i chopa, meddai, mae afon Burry yn amlwg ac yn ddiddorol, a thref Llanelli ar y lan gyferbyn, ac yn y bylchau rhwng mae pentrefi hyfryd Reynoldston, Llan-y-tair-mair a Llanddewi.[[cite:" + _LRE + "]]"),
    ("Llanddewi was the church of Dewi. Lewis recorded a small church ‘dedicated to St. David’, where ‘The parishioners of Knelston perform their various religious duties and ceremonies’, their own church being in ruin, and a castle ‘said to have been anciently erected here, the reputed site of which is now occupied by a farm-house’.[[cite:" + _LLD + "]]",
     "Eglwys Dewi oedd Llanddewi. Cofnododd Lewis eglwys fach wedi’i chysegru i Dewi Sant, lle roedd plwyfolion Llan-y-tair-mair yn cynnal eu gwasanaethau a’u defodau, gan fod eu heglwys eu hunain yn adfail, a chastell y dywedir iddo gael ei godi yma gynt, a ffermdy bellach ar ei safle tybiedig.[[cite:" + _LLD + "]]"),

    ("## Newton Henge, Seen From the Air",
     "## Hengor Newton, o’r Awyr"),
    ("The fourth monument cannot be seen from the ground at all. Newton henge is known from soilmarks and cropmarks on aerial photographs, in enclosed improved pasture. Cadw records it under Rhossili. The marks show ‘a large circular ditch, measuring 53m in overall diameter and about 5m in width.’[[cite:" + _NH + "]]",
     "Ni ellir gweld y bedwaredd heneb o’r ddaear o gwbl. Adwaenir hengor Newton o olion pridd ac olion cnydau ar ffotograffau o’r awyr, mewn porfa wedi’i gwella a’i chau. Mae Cadw yn ei gofnodi dan Rosili. Mae’r olion yn dangos ffos gron fawr, 53 metr ar draws i gyd a thua 5 metr o led.[[cite:" + _NH + "]]"),
    ("The henge lies 1.6 miles south-west of the Burry Menhir. Paviland Cave, by the hamlet of Paviland that Lewis placed in the parish of Penmaen, is 1.6 miles to its south-south-west, and the chambered cairns of Sweyne’s Howe on Rhossili Down 1.9 miles to its west-north-west.[[cite:" + _NH + "," + _LP + "," + _CS + "]]",
     "Mae’r hengor 1.6 milltir i’r de-orllewin o Faen Hir Burry. Mae Ogof Paviland, ger pentrefan Paviland a osododd Lewis ym mhlwyf Pen-maen, 1.6 milltir i’r de-dde-orllewin ohono, a charneddau siambr Sweyne’s Howe ar Fryn Rhosili 1.9 milltir i’r gorllewin-gogledd-orllewin.[[cite:" + _NH + "," + _LP + "," + _CS + "]]"),

    ("## What Was a Henge?",
     "## Beth Oedd Hengor?"),
    ("Cadw describes henges as ‘ceremonial monuments dating from the Late Neolithic and Early Bronze Age (c. 3000 BC - 1500 BC)’. They ‘comprise circular areas defined by a bank and internal ditch’, and they ‘seem to be ceremonial centres carefully designed and situated to control community participation and link into the surrounding landscape.’[[cite:" + _NH + "]]",
     "Mae Cadw yn disgrifio hengorau fel henebion seremonïol o’r Oes Neolithig Ddiweddar a’r Oes Efydd Gynnar (tua 3000–1500 CC). Maent yn cynnwys mannau crwn wedi’u diffinio gan glawdd a ffos fewnol, ac ymddengys eu bod yn ganolfannau seremonïol wedi’u cynllunio a’u lleoli’n ofalus i reoli cyfranogiad y gymuned ac i gysylltu â’r dirwedd o’u cwmpas.[[cite:" + _NH + "]]"),
    ("Cadw sets them in the story of the first farmers: ‘It is thought that they marked a change in social attitudes towards the disposal of the dead, with burial rites previously focused solely on the chambered tomb.’ Gower holds both sides of that story, the chambered tombs of Cefn Bryn, Penmaen and Sweyne’s Howe and the henge at Newton.[[cite:" + _NH + "," + _CB + "," + _CP + "," + _CS + "]]",
     "Mae Cadw yn eu gosod yn hanes y ffermwyr cyntaf: credir eu bod yn nodi newid yn yr agwedd gymdeithasol at drin y meirw, a’r defodau claddu cyn hynny wedi’u canoli ar y siambr gladdu yn unig. Mae Gŵyr yn dal dwy ochr yr hanes hwnnw, siambrau claddu Cefn Bryn, Pen-maen a Sweyne’s Howe a’r hengor yn Newton.[[cite:" + _NH + "," + _CB + "," + _CP + "," + _CS + "]]"),
    ("Cadw adds that ‘the later tradition of stone circles’ may have grown from the henge: ‘while stone circles occur in only a very few henge monuments, most excavated examples of henges have been shown to contain circular settings of timber posts.’ The henge of Ffynnon Newydd in the Tywi valley, 19.4 miles to the north, shows the link with stone: an oval of about 80 by 90 metres, with two standing stones that mark its entrance.[[cite:" + _NH + "," + _FN + "]]",
     "Ychwanega Cadw ei bod yn bosibl mai o’r hengor y tyfodd traddodiad diweddarach y cylchoedd cerrig: er mai mewn ychydig iawn o hengorau y ceir cylchoedd cerrig, dangoswyd bod y rhan fwyaf o’r hengorau a gloddiwyd yn cynnwys cylchoedd o byst pren. Mae hengor Ffynnon Newydd yn nyffryn Tywi, 19.4 milltir i’r gogledd, yn dangos y cysylltiad â cherrig: hirgylch tua 80 wrth 90 metr, â dau faen hir yn nodi ei fynedfa.[[cite:" + _NH + "," + _FN + "]]"),

    ("## The Two Stones by the Lower Greyhound Inn",
     "## Y Ddau Faen ger y Lower Greyhound"),
    ("North-east of the Burry stones, in the community of Llanrhidian Lower, Cadw records two standing stones of quartz conglomerate, probably of the Bronze Age, c. 2300–800 BC, about 275 metres apart. ‘Both are incorporated into hedge banks.’[[cite:" + _GH + "]]",
     "I’r gogledd-ddwyrain o feini Burry, yng nghymuned Llanrhidian Isaf, mae Cadw yn cofnodi dau faen hir o gyd-dyrfaen cwarts, o’r Oes Efydd yn ôl pob tebyg, tua 2300–800 CC, tua 275 metr oddi wrth ei gilydd. Mae’r ddau wedi’u cynnwys mewn cloddiau.[[cite:" + _GH + "]]"),
    ("Stone A shows 2.2 metres above ground, on a base of 1.6 by 0.7 metres. Stone B is ‘a triangular block’ with a base of 1.1 by 0.4 metres, rising 1.5 metres above the top of the bank.[[cite:" + _GH + "]]",
     "Mae Maen A yn dangos 2.2 metr uwchben y ddaear, ar fôn 1.6 wrth 0.7 metr. Bloc trionglog yw Maen B â bôn 1.1 wrth 0.4 metr, yn codi 1.5 metr uwchben pen y clawdd.[[cite:" + _GH + "]]"),
    ("Wade knew that this parish held such stones. Of Llanrhidian he wrote in 1914: ‘In the vicinity are the ruins of Weobley Castle, and on the ridge of Cefn-y-Bryn is the famous cromlech, Arthur’s Stone. The parish also possesses more than one menhir and some traces of a camp.’ The Greyhound stones stand 0.9 miles north-north-west of Maen Ceti, between Weobley and the ridge.[[cite:" + _WG + "," + _GH + "," + _MC + "]]",
     "Gwyddai Wade fod y plwyf hwn yn dal meini o’r fath. Am Lanrhidian ysgrifennodd yn 1914 fod adfeilion Castell Weble gerllaw, a’r gromlech enwog, Maen Arthur, ar gefnen Cefn y Bryn, a bod gan y plwyf hefyd fwy nag un maen hir ac olion gwersyll. Saif meini’r Greyhound 0.9 milltir i’r gogledd-gogledd-orllewin o Faen Ceti, rhwng Weble a’r gefnen.[[cite:" + _WG + "," + _GH + "," + _MC + "]]"),
    ("Wade gave the long stone its Cymraeg (Welsh) name: ‘The menhir (maen-hir or long stone) … is simply an unhewn or roughly-shaped stone or slab placed upright in the earth, often of large size. Of these there are many in the county.’ He counted ‘menhirs or long stones’ among the chief antiquities of a county ‘particularly rich in such remains.’[[cite:" + _WA + "]]",
     "Rhoddodd Wade ei enw Cymraeg i’r maen hir. Nid yw’r maen hir, meddai, ond carreg neu slab heb ei naddu, neu wedi’i naddu’n fras, wedi’i gosod ar ei sefyll yn y ddaear, yn aml yn fawr iawn, ac mae llawer ohonynt yn y sir. Cyfrifodd y meini hirion ymhlith prif hynafiaethau sir a oedd, yn ei eiriau ef, yn arbennig o gyfoethog yn y fath olion.[[cite:" + _WA + "]]"),

    ("## The Parish of Llanrhidian",
     "## Plwyf Llanrhidian"),
    ("Lewis described Llanrhidian in 1834 as a parish ‘consisting of a Higher and Lower division, which separately maintain their own poor’, and the Greyhound stones stand in the Lower. ‘The village is pleasantly situated on the south bank of the river Burry, immediately opposite to the town of Llanelly’. The church is dedicated to St Illtud.[[cite:" + _LLR + "," + _GH + "]]",
     "Disgrifiodd Lewis Lanrhidian yn 1834 fel plwyf mewn rhaniad Uchaf ac Isaf a gynhaliai eu tlodion ar wahân, ac yn yr Isaf y saif meini’r Greyhound. Mae’r pentref, meddai, mewn lle hyfryd ar lan ddeheuol afon Burry, gyferbyn yn union â thref Llanelli. Cysegrwyd yr eglwys i Sant Illtud.[[cite:" + _LLR + "," + _GH + "]]"),
    ("In the Higher division, at Penclawdd, ‘were formerly extensive copper-works’. Near the western end of the parish, ‘Within a quarter of a mile of the river’, Lewis placed ‘the ruins of Weobley castle, occupying an eminence commanding the navigable river Burry’. That castle stands 0.7 miles north-west of the Greyhound stones.[[cite:" + _LLR + "," + _GH + "]]",
     "Yn y rhaniad Uchaf, ym Mhen-clawdd, bu gweithfeydd copr helaeth gynt. Ger pen gorllewinol y plwyf, o fewn chwarter milltir i’r afon, gosododd Lewis adfeilion castell Weble, ar fryncyn uwchlaw afon fordwyol Burry. Saif y castell hwnnw 0.7 milltir i’r gogledd-orllewin o feini’r Greyhound.[[cite:" + _LLR + "," + _GH + "]]"),
    ("Further west along the same shore rises Llanmadoc hill, which Lewis called ‘generally considered as the highest point in the peninsula of Gower’ and ‘a well-known landmark to mariners’. On it he recorded ‘traces of an ancient encampment, comprising a nearly circular area of about four acres, defended by triple ramparts, and commanding the entrance of the Burry river.’ Its church is dedicated, he wrote, to ‘St. Madoc, the son of Gildas, a saint in Gower.’[[cite:" + _LLM + "]]",
     "Ymhellach i’r gorllewin ar hyd yr un lan mae bryn Llanmadog, a ystyrid fel arfer, meddai Lewis, yn bwynt uchaf penrhyn Gŵyr, ac yn nod tir adnabyddus i forwyr. Arno cofnododd olion hen wersyll, yn cynnwys llecyn bron yn grwn o tua phedair erw, wedi’i amddiffyn gan dri chlawdd, uwchlaw mynedfa afon Burry. Cysegrwyd ei eglwys, meddai, i Sant Madog, mab Gildas, sant yng Ngŵyr.[[cite:" + _LLM + "]]"),

    ("## The Parish of Port Eynon",
     "## Plwyf Porth Einon"),
    ("The Burry stones and the henge lie towards the south coast, and Cadw lists the Burry stones under Port Eynon. Lewis gave the parish its Welsh form, Porth-Einion, ‘15 miles (W. S. W.) from Swansea, containing 368 inhabitants’, and its church ‘dedicated to St. Cadocus’, the saint Cadog.[[cite:" + _BUR + "," + _LPE + "]]",
     "Mae meini Burry a’r hengor tua’r arfordir deheuol, ac mae Cadw yn rhestru meini Burry dan Borth Einon. Rhoddodd Lewis ffurf Gymraeg y plwyf, Porth-Einion, 15 milltir i’r gorllewin-de-orllewin o Abertawe, â 368 o drigolion, a’i eglwys wedi’i chysegru i Sant Cadog.[[cite:" + _BUR + "," + _LPE + "]]"),
    ("Its people lived from the sea and the rock. ‘There is an extensive oyster fishery on the coast’, Lewis wrote, and ‘from fifteen to twenty vessels, varying in burden from thirty to sixty tons, engaged in this and the limestone trade, the oysters, when obtained in sufficient quantity, being shipped off to Bristol.’ The parish ‘abounds with limestone’, and on what was exported ‘a toll of twopence per ton, called “cliffage,” is paid to the lord of the manor, and frequently amounts to £40 per month.’[[cite:" + _LPE + "]]",
     "Roedd ei phobl yn byw ar y môr a’r graig. Mae pysgodfa wystrys helaeth ar yr arfordir, ysgrifennodd Lewis, a rhwng pymtheg ac ugain o longau, rhwng deg ar hugain a thrigain tunnell, yn y fasnach hon a’r fasnach galchfaen, a’r wystrys, pan geid digon ohonynt, yn cael eu hanfon i Fryste. Mae’r plwyf yn llawn calchfaen, ac ar yr hyn a allforid telid toll o ddwy geiniog y dunnell, a elwid yn ‘cliffage’, i arglwydd y faenor, a oedd yn aml yn cyrraedd £40 y mis.[[cite:" + _LPE + "]]"),
    ("Wade in 1914 gave Port Eynon ‘some fine cliff scenery’, with ‘the Culver Hole and the Paviland Caves’ in its neighbourhood, and of Rhossili he wrote that ‘behind the bay rise extensive downs on which are some prehistoric antiquities.’ The Burry stones and Newton henge belong to that same old country between the two bays.[[cite:" + _WG + "," + _ALL + "]]",
     "Rhoddodd Wade yn 1914 olygfeydd clogwyn braf i Borth Einon, gyda Thwll Culver ac Ogofâu Paviland gerllaw, ac am Rosili ysgrifennodd fod twyni eang y tu ôl i’r bae lle mae rhai hynafiaethau cynhanesyddol. Mae meini Burry a hengor Newton yn perthyn i’r un hen wlad honno rhwng y ddau fae.[[cite:" + _WG + "," + _ALL + "]]"),

    ("## The Monuments of Gower Around Them",
     "## Henebion Gŵyr o’u Cwmpas"),
    ("The five monuments of this page stand among the oldest works of Gower, each told on its own page. Sweyne’s Howe, the pair of chambered cairns on Rhossili Down, is 2.7 miles west of the Burry Menhir. The long cairn of Cefn Bryn, dug in 1939, is 2.8 miles to its east-south-east, and the tomb in the dunes of Penmaen Burrows 4.4 miles in the same direction.[[cite:" + _BM + "," + _CS + "," + _CB + "," + _CP + "]]",
     "Mae pum heneb y dudalen hon yn sefyll ymysg gweithiau hynaf Gŵyr, pob un wedi’i hadrodd ar ei thudalen ei hun. Mae Sweyne’s Howe, y ddwy garnedd siambr ar Fryn Rhosili, 2.7 milltir i’r gorllewin o Faen Hir Burry. Mae carnedd hir Cefn Bryn, a gloddiwyd yn 1939, 2.8 milltir i’r dwyrain-de-ddwyrain ohono, a’r siambr yn nhwyni Tywyn Pen-maen 4.4 milltir i’r un cyfeiriad.[[cite:" + _BM + "," + _CS + "," + _CB + "," + _CP + "]]"),
    ("Above them all, 1.7 miles from the Burry Menhir, is Maen Ceti. Coflein records that its Welsh name appears in a triad of the sixteenth century, which counts the raising of the stone among the ‘three mighty achievements of the isle of Britain’, and that Edward Lhuyd noted the English name, Arthur’s Stone, in 1695, from the story of a pebble from a giant’s shoe thrown by Arthur from Llanelli. The name remembers Arthur across the whole of Gower.[[cite:" + _MC + "," + _BM + "]]",
     "Uwchlaw’r cyfan, 1.7 milltir o Faen Hir Burry, mae Maen Ceti. Mae Coflein yn cofnodi bod ei enw Cymraeg i’w gael mewn triawd o’r unfed ganrif ar bymtheg, sy’n cyfrif codi’r maen ymhlith ‘tair gorchest ynys Prydain’, a bod Edward Lhuyd wedi nodi’r enw Saesneg, Arthur’s Stone, yn 1695, o’r stori am garreg fach o esgid cawr a daflwyd gan Arthur o Lanelli. Mae’r enw’n cofio Arthur ar draws Gŵyr i gyd.[[cite:" + _MC + "," + _BM + "]]"),
    ("The later lords of Gower built close by: Penrice Castle is 2.3 miles east-south-east of the Burry Menhir and Oxwich Castle 3.1 miles to its south-east. Paviland Cave is 3.2 miles to the south-south-west. In a few miles of west Gower lie works of every age, from the cave and the tombs to the henge, the standing stones and the castles.[[cite:" + _BM + "," + _LP + "]]",
     "Adeiladodd arglwyddi diweddarach Gŵyr gerllaw: mae Castell Pen-rhys 2.3 milltir i’r dwyrain-de-ddwyrain o Faen Hir Burry a Chastell Oxwich 3.1 milltir i’r de-ddwyrain. Mae Ogof Paviland 3.2 milltir i’r de-dde-orllewin. O fewn ychydig filltiroedd o orllewin Gŵyr mae gweithiau o bob oes, o’r ogof a’r siambrau hyd at yr hengor, y meini hirion a’r cestyll.[[cite:" + _BM + "," + _LP + "]]"),

    ("## The Stones That Remain",
     "## Y Meini Sy’n Aros"),
    ("Five monuments make up this page: a henge ring 53 metres across, known only from the air; a great menhir 3 metres long that stood until 1947 and was dug in 1948; its lesser partner 135 metres to the west; the three-cornered slab of the Burry Standing Stone; and the two Greyhound stones kept in the hedge banks of Llanrhidian. All the stones are of the pebbled rock of Gower, the same rock as the capstone of Maen Ceti on the ridge above them.[[cite:" + _ALL + "," + _MC + "]]",
     "Pum heneb sydd ar y dudalen hon: cylch hengor 53 metr ar draws, a adwaenir o’r awyr yn unig; maen hir mawr 3 metr o hyd a safai hyd 1947 ac a gloddiwyd yn 1948; ei gymar llai 135 metr i’r gorllewin; slab tair cornel maen hir deheuol Burry; a dau faen y Greyhound a gadwyd yng nghloddiau Llanrhidian. Mae’r meini i gyd o graig garegog Gŵyr, yr un graig â maen capan Maen Ceti ar y gefnen uwch eu pennau.[[cite:" + _ALL + "," + _MC + "]]"),
    ("Round them the parishes kept the names of the ages since: Dewi’s church at Llanddewi, Cadog’s at Port Eynon, Illtud’s at Llanrhidian and Madog’s under his hill, the oyster boats and the limestone trade, and the Burry, the little stream from Cefn Bryn that gave its name to a river. The stones were raised long before any of these, by the people of the Bronze Age who first set them in this ground, and they remain among the fields of the Cymry of Gower.[[cite:" + _LLD + "," + _LPE + "," + _LLR + "," + _LLM + "," + _LRE + "," + _ALL + "]]",
     "O’u cwmpas cadwodd y plwyfi enwau’r oesoedd wedyn: eglwys Dewi yn Llanddewi, eglwys Cadog ym Mhorth Einon, eglwys Illtud yn Llanrhidian ac eglwys Madog dan ei fryn, cychod yr wystrys a’r fasnach galchfaen, a’r Burry, y nant fach o Gefn Bryn a roddodd ei henw i afon. Codwyd y meini ymhell cyn yr un o’r rhain, gan bobl yr Oes Efydd a’u gosododd gyntaf yn y tir hwn, ac maent yn aros ymysg caeau Cymry Gŵyr.[[cite:" + _LLD + "," + _LPE + "," + _LLR + "," + _LLM + "," + _LRE + "," + _ALL + "]]"),

    ("-> town-port-eynon.html | Port Eynon",
     "-> town-port-eynon.html | Porth Einon"),
    ("-> place-sampsons-jack-and-the-standing-stones-of-west-gower.html | Sampson's Jack and the Standing Stones of West Gower",
     "-> place-sampsons-jack-and-the-standing-stones-of-west-gower.html | Sampson's Jack a Meini Hirion Gorllewin Gŵyr"),
    ("-> place-standing-stones-of-llannon-llanedi-and-swansea.html | The Standing Stones of Llannon, Llanedi and Swansea",
     "-> place-standing-stones-of-llannon-llanedi-and-swansea.html | Meini Hirion Llannon, Llanedi ac Abertawe"),
    ("-> town-rhossili.html | Rhossili",
     "-> town-rhossili.html | Rhosili"),
    ("-> town-penclawdd.html | Penclawdd",
     "-> town-penclawdd.html | Pen-clawdd"),
    ("-> town-swansea.html | Swansea",
     "-> town-swansea.html | Abertawe"),
    ("-> town-llanelli.html | Llanelli",
     "-> town-llanelli.html | Llanelli"),
    ("-> place-maenceti.html | Maen Ceti",
     "-> place-maenceti.html | Maen Ceti"),
    ("-> place-tombs-of-gower-cefn-bryn-penmaen-and-sweynes-howe.html | The Tombs of Gower: Cefn Bryn, Penmaen and Sweyne’s Howe",
     "-> place-tombs-of-gower-cefn-bryn-penmaen-and-sweynes-howe.html | Beddrodau Gŵyr: Cefn Bryn, Pen-maen a Sweyne’s Howe"),
    ("-> place-paviland.html | Paviland Cave",
     "-> place-paviland.html | Ogof Paviland"),
    ("-> place-weobley-castle.html | Weobley Castle",
     "-> place-weobley-castle.html | Castell Weble"),
    ("-> place-penrice-castle.html | Penrice Castle",
     "-> place-penrice-castle.html | Castell Pen-rhys"),
    ("-> place-oxwich-castle.html | Oxwich Castle",
     "-> place-oxwich-castle.html | Castell Oxwich"),
    ("-> place-meini-gwyr-castell-garw-and-ffynnon-newydd.html | Meini Gwyr, Castell Garw and Ffynnon Newydd",
     "-> place-meini-gwyr-castell-garw-and-ffynnon-newydd.html | Meini Gwŷr, Castell Garw a Ffynnon Newydd"),
    ("-> event-the-henges-of-llandygai.html | The Henges of Llandygai",
     "-> event-the-henges-of-llandygai.html | Hengorau Llandygái"),
    ("-> place-maen-cattwg-and-the-cup-marked-stones-of-glamorgan.html | Maen Cattwg and the Cup-Marked Stones of Glamorgan",
     "-> place-maen-cattwg-and-the-cup-marked-stones-of-glamorgan.html | Maen Cattwg a Meini Cwpanog Morgannwg"),
    ("-> story-stones.html | The Standing Stones of Wales",
     "-> story-stones.html | Meini Hirion Cymru"),
])

PLACES = [
    ("burry-stones-and-newton-henge-gower", "The Burry Stones and Newton Henge, Gower", "Meini Burry a Henge Newton, Gŵyr", "ancient", 51.58857, -4.21858,
     "Bronze Age", "stone", "",
     "Five scheduled monuments of west Gower: the three Burry standing stones of quartz conglomerate, one fallen in 1947 and dug in 1948, the ring ditch of Newton henge seen from the air, and two stones in the hedge banks by the Lower Greyhound Inn.",
     "Pum heneb gofrestredig yng ngorllewin Gŵyr: tri maen hir Burry o gyd-dyrfaen cwarts, un a syrthiodd yn 1947 ac a gloddiwyd yn 1948, ffos gron hengor Newton a welir o’r awyr, a dau faen yn y cloddiau ger y Lower Greyhound."),
]

PHOTOS = {
 'burry-stones-and-newton-henge-gower': ('Burry Pill - geograph.org.uk - 5924608.jpg', 'Burry Pill, the stream by the hamlet of Burry in west Gower', 'Burry Pill, y nant ger pentrefan Burry yng ngorllewin Gŵyr', 'Alan Hughes, CC BY-SA 2.0'),
}
