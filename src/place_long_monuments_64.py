"""The fuller place pages, monuments of Wales, batch 30, part 64 (src/place_long.py explains the format; it takes every
file's LONG, whatever its era): ONE shared page for six scheduled carved and standing stones of Glamorgan: Maen
Cattwg, the cup-marked stone at Gelligaer (GM176); the Bridgend Standing Stone, with grooves and cup marks (GM145);
Cefn Cross Standing Stone, Cefn Cribwr (GM241); and three rock-art sites scheduled lately by Cadw in the hills round
Gelligaer and Nelson: Pant Ffos-yr-hebog Cup-Marked Stone in the Darran Valley (GM641), Prehistoric Rock Art at Tai'r
Waun Isaf (GM637) and Prehistoric Rock Art on Mynydd Eglwysilan Common (GM628). Page id
"maen-cattwg-and-the-cup-marked-stones-of-glamorgan", pinned at Maen Cattwg.
Written from Cadw's scheduled-monument records (Cadw's text as reproduced by AncientMonuments.uk under the Open
Government Licence; taken from /tmp/mon/research/night30.md because Cadw, Coflein and AncientMonuments.uk are blocked
from the cloud; no Coflein record numbers were gathered, so no Coflein cite is given; the three newest sites have no
Cadw text, so only their names, places and scheduling are told) and printed accounts read on the Internet Archive:
Samuel Lewis, A Topographical Dictionary of Wales, vol. 1 (London, 1834), 'Gellygaer' and 'Eglwysilan'; 'The Cambrian
Archaeological Association', The Builder, vol. 79, no. 3003 (25 August 1900), the Merthyr Tydfil meeting; C. J. Evans,
The Story of Glamorgan (Cardiff, 1908), pp. 136-137 and 259; Handbook to Cardiff and the Neighbourhood, British
Association Cardiff Meeting, 1920, ed. Howard M. Hallett, p. 18 (the figures read from the page image). Keys reused
from other site files: t3e-lbs-cadoc-churches and t3e-lbs-capelgwladys (Lives of the British Saints),
t1215c7-cadw-stcatwg (Cadw, Gelligaer church), t1215c7-ggat-gelligaer (Gelligaer historic landscape), gqd-past-rockart
(Current Archaeology 410), m32-cadw-trellyffaint, m32-cadw-trefael, m14-cadw-bachwen.
Care taken: Cadw's "probably" stays for every date. Each old writer's words are kept to him: Lewis's supposition about
the two upright stones stays his; Evans's "found recently" is his; the 1900 report's account of Colonel Morgan's view
is the report's. Asides in the 1900 and 1920 accounts that cast doubt on the carving are left out (Cadw records the
cups as carved). The Bargoed stone of the 1920 handbook is not tied to any scheduled site.
Distances from lat/lon (Cadw: Maen Cattwg 51.66879,-3.26370; Bridgend 51.50387,-3.58321; Cefn Cross 51.53137,-3.62481;
Pant Ffos-yr-hebog 51.71377,-3.28087; Tai'r Waun Isaf 51.63288,-3.29849; Mynydd Eglwysilan 51.62281,-3.28920; site
places: Llancaiach Fawr 51.663,-3.276; Senghenydd 51.611,-3.281; Pontypridd Old Bridge 51.605,-3.339; Coity Castle
51.52212,-3.5534; Newcastle Castle 51.50886,-3.58325; Coity cromlechs page 51.52616,-3.54817): Maen Cattwg to Pant
Ffos-yr-hebog 3.2 miles NNW; to Tai'r Waun Isaf 2.9 SSW; to Mynydd Eglwysilan 3.4 SSW; Tai'r Waun Isaf to Mynydd
Eglwysilan 0.8 SSE; Llancaiach Fawr 0.7 SW of Maen Cattwg; Mynydd Eglwysilan 0.9 NNW of Senghenydd and 2.5 ENE of
Pontypridd Old Bridge; Maen Cattwg to Bridgend stone 17.8 SW; Bridgend stone 0.3 S of Newcastle Castle; Coity Castle
1.8 NE of the Bridgend stone; Cefn Cross 2.6 NW of the Bridgend stone and 3.3 W of the Coity cromlechs pin.
House rules (EDITORIAL.md): Britons and Cymry; Cymraeg and the Cymry on English pages; miles, metres and inches only
for sizes; the site speaks as "I" and never says how "I" feels; no opening times or prices. New sources have the
prefix m64-. No Wikipedia.
Each page is written as (English, Cymraeg) pairs, so the two languages always pair up line by line.
"""
from person_long_common import src

LONG, CITES = {}, {}

_CADW = ("Cadw’s scheduled-monument record (Open Government Licence), as reproduced by AncientMonuments.uk",
         "Cofnod heneb gofrestredig Cadw (Trwydded Llywodraeth Agored), fel y’i hatgynhyrchir gan AncientMonuments.uk")
_IA = "https://archive.org/details/"
_AM = "https://ancientmonuments.uk/"
_LEWBY = ("Samuel Lewis (scan on the Internet Archive)", "Samuel Lewis (sgan ar yr Internet Archive)")
_EVBY = ("C. J. Evans (scan on the Internet Archive)", "C. J. Evans (sgan ar yr Internet Archive)")

_MC = "m64-cadw-maencattwg"
_BS = "m64-cadw-bridgend"
_CX = "m64-cadw-cefncross"
_NEW = "m64-cadw-rockart"
_CF = "m64-cadw-cairnfield"
_LG = "m64-lewis-gelligaer"
_LE = "m64-lewis-eglwysilan"
_BU = "m64-builder-1900"
_EV = "m64-evans-stones"
_EC = "m64-evans-cattwg"
_HB = "m64-handbook-1920"
_LBC = "t3e-lbs-cadoc-churches"
_LBG = "t3e-lbs-capelgwladys"
_CH = "t1215c7-cadw-stcatwg"
_GG = "t1215c7-ggat-gelligaer"
_CA = "gqd-past-rockart"
_TL = "m32-cadw-trellyffaint"
_TF = "m32-cadw-trefael"
_BW = "m14-cadw-bachwen"
_ALL = _MC + "," + _BS + "," + _CX + "," + _NEW


def _page(pairs):
    return dict(en=[a for a, b in pairs], cy=[b for a, b in pairs])


# ---------- the sources ----------
CITES[_MC] = src(
    "Cadw: GM176", "Cadw: GM176", "Maen Cattwg Cup-Marked Stone, Gelligaer, scheduled monument GM176", *_CADW,
    "Cadw’s description: a cup-marked rock, probably of the Neolithic or Bronze Age (c. 4,000–1,000 BC). Cupmarks are simple round depressions carved on stone surfaces, probably made by pecking; they are usually found on prominent natural boulders and rock outcrops, but also on standing stones, the stones of stone circles and stones in burial chambers and cists. ‘Such rocks have been explained as territorial markers, sacrificial altars or religious symbols for use perhaps in rites of passage and ancestor worship.’ The stone is roughly rectangular and flat-topped, 2 m by 1.5 m by 0.5 m; on its upper surface are about 40 cup marks, some larger and deeper than others; two are joined by grooves.",
    "Disgrifiad Cadw: craig â nodau cwpan, o’r Oes Neolithig neu’r Oes Efydd yn ôl pob tebyg (tua 4,000–1,000 CC). Pantiau crwn syml wedi’u cerfio ar wyneb carreg yw nodau cwpan, wedi’u gwneud drwy bigo yn ôl pob tebyg; fe’u ceir fel arfer ar glogfeini naturiol amlwg a brigiadau craig, ond hefyd ar feini hirion, ar feini cylchoedd cerrig ac ar feini mewn siambrau claddu a chistiau. Esboniwyd creigiau o’r fath fel nodau tiriogaeth, allorau aberth neu symbolau crefyddol at ddefodau newid byd ac addoli’r hynafiaid efallai. Mae’r maen yn fras yn betryal ac yn wastad ei ben, 2 m wrth 1.5 m wrth 0.5 m; ar ei wyneb uchaf mae tua 40 o nodau cwpan, rhai’n fwy ac yn ddyfnach na’i gilydd; mae dau wedi’u cysylltu â rhychau.",
    url=_AM + "130404-maen-cattwg-cup-marked-stone-gelligaer")
CITES[_BS] = src(
    "Cadw: GM145", "Cadw: GM145", "Bridgend Standing Stone, Bridgend, scheduled monument GM145", *_CADW,
    "Cadw’s description: the remains of a standing stone, probably of the Bronze Age (c. 2300–800 BC); 1.8 m high, 0.8 m across and 0.6 m wide, its sides roughly vertical. On the north side are a series of vertical grooves, some with cup marks along them; there are one or two cup marks on the south side.",
    "Disgrifiad Cadw: gweddillion maen hir, o’r Oes Efydd yn ôl pob tebyg (tua 2300–800 CC); 1.8 m o uchder, 0.8 m ar draws a 0.6 m o led, a’i ochrau’n fras yn unionsyth. Ar yr ochr ogleddol mae cyfres o rychau unionsyth, rhai â nodau cwpan ar eu hyd; mae un neu ddau nod cwpan ar yr ochr ddeheuol.",
    url=_AM + "128222-bridgend-standing-stone-bridgend")
CITES[_CX] = src(
    "Cadw: GM241", "Cadw: GM241", "Cefn Cross Standing Stone, Cefn Cribwr, scheduled monument GM241", *_CADW,
    "Cadw’s description: the remains of a standing stone, probably of the Bronze Age (c. 2300–800 BC); 2 m high and leaning to the south; triangular in section, its sides about 0.6 m across, tapering towards the top.",
    "Disgrifiad Cadw: gweddillion maen hir, o’r Oes Efydd yn ôl pob tebyg (tua 2300–800 CC); 2 m o uchder ac yn gwyro tua’r de; trionglog ei drawstoriad, a’i ochrau tua 0.6 m ar draws, yn meinhau tua’r brig.",
    url=_AM + "128862-cefn-cross-standing-stone-cefn-cribwr")
CITES[_NEW] = src(
    "Cadw: GM641, GM637, GM628", "Cadw: GM641, GM637, GM628",
    "Cadw, list of scheduled monuments (Cof Cymru): Pant Ffos-yr-hebog Cup-Marked Stone, Darran Valley (GM641); Prehistoric Rock Art at Tai’r Waun Isaf, Nelson (GM637); Prehistoric Rock Art on Mynydd Eglwysilan Common, Nelson (GM628)",
    "Cadw, Cof Cymru", "Cadw, Cof Cymru",
    "Three sites of prehistoric rock art scheduled by Cadw; no description of them was available. Locations: GM641 51.71377, -3.28087; GM637 51.63288, -3.29849; GM628 51.62281, -3.28920.",
    "Tri safle celf graig gynhanesyddol a gofrestrwyd gan Cadw; nid oedd disgrifiad ohonynt ar gael. Lleoliadau: GM641 51.71377, -3.28087; GM637 51.63288, -3.29849; GM628 51.62281, -3.28920.")
CITES[_CF] = src(
    "Cadw: cairnfield, Mynydd Eglwysilan", "Cadw: carneddfa, Mynydd Eglwysilan",
    "Cairnfield on Mynydd Eglwysilan, Aber Valley, scheduled monument", *_CADW,
    "Cadw’s record of a cairnfield, a field of cairns, on Mynydd Eglwysilan, in the Aber Valley community.",
    "Cofnod Cadw o garneddfa, cae o garneddau, ar Fynydd Eglwysilan, yng nghymuned Cwm Aber.",
    url=_AM + "128511-cairnfield-on-mynydd-eglwysilan-aber-valley")
CITES[_LG] = src(
    "Lewis, 1834, ‘Gellygaer’", "Lewis, 1834, ‘Gellygaer’",
    "Samuel Lewis, A Topographical Dictionary of Wales, vol. 1 (London: S. Lewis and Co., 1834), ‘Gellygaer (Gelli-Gaer)’", *_LEWBY,
    "The parish name signifies ‘the fortress of the hazel grove’, from an ancient fortification; about the close of the eleventh century the Welsh, ‘feigning a retreat, drew the enemy into the interior of the country … and turning round upon the Anglo-Norman forces, at Gellygaer, defeated them with prodigious slaughter’; the parish is bounded on the north-east and east by the river Rumney, on the west and north-west by the rivers Bargoed Taf and Clydach; ‘It extends nearly fourteen miles in length, and is almost four miles broad’; ‘numerous extensive tracts of waste land, comprising some thousands of acres, which are common to the parishioners, for depasturing their flocks; and many acres of peat, which supply them with fuel’; ‘The church, dedicated to St. Cadocus, is a neat plain structure, with a square tower, and contains an ancient font of the eleventh century’; remains of the camp, ‘a redoubt of earth and stones, enclosing a quadrangular area’, where Roman bricks, tiles and other relics are frequently dug up; ‘On the mountains are two upright stones, about nine feet in height, supposed to have been originally placed there as landmarks to some cairns in the vicinity’; one near Brithdir chapel, the other on the mountain road to Merthyr Tydfil, bearing an inscription read ‘Deffro da i ti, “a joyous or blessed resurrection to thee.”’",
    "Ystyr enw’r plwyf yw ‘caer y gelli’, o hen amddiffynfa; tua diwedd yr unfed ganrif ar ddeg, ffugiodd y Cymry encilio, denu’r gelyn i berfedd y wlad, a throi ar y lluoedd Eingl-Normanaidd yng Ngelli-gaer a’u gorchfygu â lladdfa fawr; ffinnir y plwyf ar y gogledd-ddwyrain a’r dwyrain gan afon Rhymni, ac ar y gorllewin a’r gogledd-orllewin gan Daf Bargod a Chlydach; mae bron i bedair milltir ar ddeg o hyd a bron i bedair milltir o led; llawer o diroedd comin helaeth, rhai miloedd o erwau, at bori praidd y plwyfolion, a llawer erw o fawn at danwydd; mae’r eglwys, wedi’i chysegru i Sant Cadog, yn adeilad plaen taclus â thŵr sgwâr a bedyddfaen hynafol o’r unfed ganrif ar ddeg; olion y gaer, gwrthglawdd o bridd a cherrig o amgylch man pedair ochr, lle cloddir yn aml briddfeini, teils a chreiriau Rhufeinig eraill; ar y mynyddoedd mae dau faen unionsyth tua naw troedfedd o uchder, y tybir iddynt gael eu gosod yno’n wreiddiol yn nodau tir i garneddau gerllaw; un ger capel Brithdir, a’r llall ar ochr ffordd y mynydd i Ferthyr Tudful, ag arysgrif a ddarllenwyd ‘Deffro da i ti’, sef atgyfodiad llawen neu fendigaid i ti.",
    url=_IA + "topographicaldic11lewi")
CITES[_LE] = src(
    "Lewis, 1834, ‘Eglwysilan’", "Lewis, 1834, ‘Eglwysilan’",
    "Samuel Lewis, A Topographical Dictionary of Wales, vol. 1 (London: S. Lewis and Co., 1834), ‘Eglwysilan (Eglwys-Ilan)’", *_LEWBY,
    "A parish in the hundred of Caerphilly, comprising the market town of Caerphilly; ‘bounded on the east by the river Romney, and on the west by the Taf’, about fifteen thousand acres; ‘William Edwards, the self-taught architect of Pont y Prydd, who rose gradually by his own talents to be the most celebrated bridge-builder in this part of the kingdom … was born in this parish, in 1719’.",
    "Plwyf yng nghwmwd Caerffili, yn cynnwys tref farchnad Caerffili; wedi’i ffinio ar y dwyrain gan afon Rhymni ac ar y gorllewin gan Daf, tua phymtheng mil o erwau; ganed William Edwards, pensaer hunanddysgedig Pontypridd, a gododd drwy ei ddawn ei hun i fod yr adeiladydd pontydd enwocaf yn y rhan hon o’r deyrnas, yn y plwyf hwn yn 1719.",
    url=_IA + "topographicaldic11lewi")
CITES[_BU] = src(
    "The Builder, 25 August 1900", "The Builder, 25 Awst 1900",
    "‘The Cambrian Archaeological Association’, The Builder, vol. 79, no. 3003 (25 August 1900), report of the annual meeting at Merthyr Tydfil",
    "The Builder (scan on the Internet Archive)", "The Builder (sgan ar yr Internet Archive)",
    "The Association held its annual gathering at Merthyr Tydfil in the week commencing 13 August 1900, under the presidency of Lord Aberdare; the antiquities of the neighbourhood ‘had been practically unvisited by any one of the present generation’. The party drove along ‘the ridge called Cefn Gelligaer, which divides the Rhymney valley from that of Merthyr’, halted at Capel Brithdir, where ‘A few yards from the church is a famous inscribed stone commemorating an early Briton who bore the Latinised name of Tegernacus—the Welsh Teyrnog, “kingly,” or, perhaps, “of royal race.”’ Capel Gwladys was on the programme, but ‘Time, however, did not permit of a visit’. ‘Not far from the village of Gelligaer the carriages drew up for the inspection of a stone called Maen Cattwg, the stone of Cattwg … The stone, a sandstone boulder, bears no inscription, but has on its surface a cluster of cup-shaped holes of various depths’; Colonel Morgan, R.E., late of the Ordnance Survey Department, ‘was strongly of opinion that the cavities had been artificially made’. On the return the party visited Llancaiach House, built at the opening of the seventeenth century by a Prichard; ‘it is said on the authority of the Iter Carolinum that Charles I. was sheltered in this mansion in the year 1645.’",
    "Cynhaliodd y Gymdeithas ei chyfarfod blynyddol ym Merthyr Tudful yn yr wythnos a ddechreuodd 13 Awst 1900, dan lywyddiaeth yr Arglwydd Aberdâr; prin fod neb o’r genhedlaeth honno wedi ymweld â hynafiaethau’r gymdogaeth. Teithiodd y criw ar hyd y grib a elwir Cefn Gelli-gaer, sy’n gwahanu cwm Rhymni oddi wrth gwm Merthyr, ac oedi yng Nghapel Brithdir, lle saif, ychydig lathenni o’r eglwys, faen arysgrifedig enwog yn coffáu Brython cynnar a’r enw Lladin Tegernacus arno, sef y Gymraeg Teyrnog, ‘brenhinol’, neu efallai ‘o hil frenhinol’. Roedd Capel Gwladys ar y rhaglen, ond nid oedd amser i ymweld ag ef. Heb fod ymhell o bentref Gelli-gaer arhosodd y cerbydau i weld maen a elwir Maen Cattwg; clogfaen o dywodfaen ydyw, heb arysgrif, ond ar ei wyneb mae clwstwr o dyllau ar ffurf cwpan o wahanol ddyfnder; roedd y Cyrnol Morgan, R.E., gynt o Adran yr Arolwg Ordnans, yn gryf o’r farn mai dwylo dyn a wnaeth y pantiau. Ar y ffordd yn ôl ymwelodd y criw â Llancaiach, a adeiladwyd ar ddechrau’r ail ganrif ar bymtheg gan un o’r Prichardiaid; dywedir, ar sail yr Iter Carolinum, i Siarl I gael lloches yn y plasty yn 1645.",
    url=_IA + "sim_building-uk_1900-08-25_79_3003")
CITES[_EV] = src(
    "Evans, 1908, p. 259", "Evans, 1908, t. 259",
    "C. J. Evans, The Story of Glamorgan (Cardiff: The Educational Publishing Company, 1908), p. 259", *_EVBY,
    "Among the chief standing stones of the county Evans names ‘Garreg Bica (the Pointed Stone) on Mynydd y Drummau near Skewen’ and ‘y Maen Hir on Cefn Gelligaer’; ‘A large stone with round cup-like holes—“a cup-marked stone”—has been found recently at Gelligaer. It is called Maen Cattwg, or Cadoc’s Stone.’",
    "Ymhlith prif feini hirion y sir mae Evans yn enwi Carreg Bica (y Maen Pigfain) ar Fynydd Drumau ger Sgiwen a ‘y Maen Hir ar Gefn Gelli-gaer’; cafwyd yn ddiweddar yng Ngelli-gaer, meddai, faen mawr â thyllau crwn fel cwpanau, ‘maen â nodau cwpan’, a elwir Maen Cattwg, neu Faen Cadog.",
    url=_IA + "storyofglamorgan00evaniala")
CITES[_EC] = src(
    "Evans, 1908, pp. 136–137", "Evans, 1908, tt. 136–137",
    "C. J. Evans, The Story of Glamorgan (Cardiff: The Educational Publishing Company, 1908), pp. 136–137", *_EVBY,
    "The monastery at Llancarfan ‘was called Cor or Bangor Cattwg after the name of its most famous head, Cattwg Ddoeth (Cadoc the Wise). Cattwg was heir to the province of Gwentllwg, in Monmouthshire. He abandoned all his claims to his inheritance, preferring to devote his life to study. He remained at Llancarfan until his death … Cattwg gathered together the proverbs and sayings, on which his fame is based, and he also taught in the college.’",
    "Galwyd mynachlog Llancarfan yn Gôr neu’n Fangor Cattwg ar ôl ei phennaeth enwocaf, Cattwg Ddoeth. Roedd Cattwg yn etifedd talaith Gwynllŵg, yn Sir Fynwy; rhoddodd y gorau i bob hawl ar ei etifeddiaeth gan ddewis rhoi ei fywyd i ddysg; arhosodd yn Llancarfan hyd ei farw; casglodd y diarhebion a’r dywediadau y mae ei enw da’n seiliedig arnynt, a dysgai hefyd yn y coleg.",
    url=_IA + "storyofglamorgan00evaniala")
CITES[_HB] = src(
    "Handbook to Cardiff, 1920, p. 18", "Llawlyfr Caerdydd, 1920, t. 18",
    "Handbook to Cardiff and the Neighbourhood, British Association Cardiff Meeting, 1920, ed. Howard M. Hallett (Cardiff, 1920), ‘Prehistoric Remains’, p. 18",
    "British Association (scan on the Internet Archive)", "Y Gymdeithas Brydeinig (sgan ar yr Internet Archive)",
    "‘Cup-marked and other stones.—Near Gellygaer, there is a large weathered recumbent block of Pennant-grit, known as Maen Cattwg, the upper surface of which contains a number of cup-shaped depressions from 3 to 1½ inches in diameter. There is another recumbent block of the same rock on the summit of the west side of the valley at Bargoed, similarly pitted. In addition to the “cups” this has some faint grooves … At Rhiwderin, near Rogerston, there is a third cup-marked stone which is figured in “Arch. Camb.” 1895, p. 233.’",
    "‘Meini â nodau cwpan a meini eraill’: ger Gelli-gaer mae bloc mawr gorweddol, hindreuliedig, o grut Pennant, a elwir Maen Cattwg, ac ar ei wyneb uchaf mae nifer o bantiau ar ffurf cwpan o 3 i 1½ modfedd ar draws. Mae bloc gorweddol arall o’r un graig ar gopa ochr orllewinol y cwm ym Margod, a phantiau tebyg ynddo, a rhai rhychau gwan yn ogystal â’r cwpanau. Yn Rhiwderin, ger Tŷ-du, mae trydydd maen â nodau cwpan, a ddarluniwyd yn Archaeologia Cambrensis 1895, t. 233.",
    url=_IA + "handbooktocardif00brit")


# ---------- the page ----------
LONG["maen-cattwg-and-the-cup-marked-stones-of-glamorgan"] = _page([
    ("On the high ground of Gelligaer, a little to the north-west of the village, lies a flat-topped block of stone with about forty round hollows carved into its upper face. It is Maen Cattwg, the stone of Cattwg, and it carries the name of the saint to whom the parish church of Gelligaer is dedicated. Cadw dates it probably to the Neolithic or the Bronze Age, c. 4,000–1,000 BC.[[cite:" + _MC + "," + _GG + "," + _EV + "]]",
     "Ar dir uchel Gelli-gaer, ychydig i’r gogledd-orllewin o’r pentref, gorwedd bloc o garreg â phen gwastad a thua deugain o bantiau crwn wedi’u cerfio i’w wyneb uchaf. Dyma Faen Cattwg, maen Cattwg, ac mae’n dwyn enw’r sant y cysegrwyd eglwys blwyf Gelli-gaer iddo. Mae Cadw yn ei ddyddio i’r Oes Neolithig neu’r Oes Efydd yn ôl pob tebyg, tua 4,000–1,000 CC.[[cite:" + _MC + "," + _GG + "," + _EV + "]]"),
    ("This page tells Maen Cattwg together with five more carved and standing stones of Glamorgan that Cadw schedules: three sites of rock art in the hills round Gelligaer and Nelson, scheduled in recent years, and two standing stones by Bridgend, one of them marked with grooves and cups like the stone of Cattwg.[[cite:" + _ALL + "]]",
     "Mae’r dudalen hon yn adrodd hanes Maen Cattwg ynghyd â phump arall o feini cerfiedig a meini hirion Morgannwg y mae Cadw yn eu cofrestru: tri safle celf graig yn y bryniau o amgylch Gelli-gaer a Nelson, a gofrestrwyd yn y blynyddoedd diwethaf, a dau faen hir ger Pen-y-bont ar Ogwr, un ohonynt wedi’i nodi â rhychau a chwpanau fel maen Cattwg.[[cite:" + _ALL + "]]"),

    ("|| Kind | A cup-marked stone, three rock-art sites and two standing stones[[cite:" + _ALL + "]]",
     "|| Math | Maen â nodau cwpan, tri safle celf graig a dau faen hir[[cite:" + _ALL + "]]"),
    ("|| Monuments | Maen Cattwg, Gelligaer (GM176); Bridgend Standing Stone (GM145); Cefn Cross Standing Stone, Cefn Cribwr (GM241); Pant Ffos-yr-hebog Cup-Marked Stone, Darran Valley (GM641); Prehistoric Rock Art at Tai’r Waun Isaf, Nelson (GM637); Prehistoric Rock Art on Mynydd Eglwysilan Common, Nelson (GM628)[[cite:" + _ALL + "]]",
     "|| Henebion | Maen Cattwg, Gelli-gaer (GM176); Maen Hir Pen-y-bont ar Ogwr (GM145); Maen Hir Cefn Cross, Cefn Cribwr (GM241); Maen â Nodau Cwpan Pant Ffos-yr-hebog, Cwm Darran (GM641); Celf Graig Gynhanesyddol yn Nhai’r Waun Isaf, Nelson (GM637); Celf Graig Gynhanesyddol ar Gomin Mynydd Eglwysilan, Nelson (GM628)[[cite:" + _ALL + "]]"),
    ("|| Where | Gelligaer and the hills round Nelson; Bridgend and Cefn Cribwr, Glamorgan[[cite:" + _ALL + "]]",
     "|| Ble | Gelli-gaer a’r bryniau o amgylch Nelson; Pen-y-bont ar Ogwr a Chefn Cribwr, Morgannwg[[cite:" + _ALL + "]]"),
    ("|| Date | Maen Cattwg: probably Neolithic or Bronze Age, c. 4,000–1,000 BC; the standing stones: probably Bronze Age, c. 2300–800 BC (Cadw)[[cite:" + _MC + "," + _BS + "," + _CX + "]]",
     "|| Dyddiad | Maen Cattwg: Neolithig neu’r Oes Efydd yn ôl pob tebyg, tua 4,000–1,000 CC; y meini hirion: yr Oes Efydd yn ôl pob tebyg, tua 2300–800 CC (Cadw)[[cite:" + _MC + "," + _BS + "," + _CX + "]]"),
    ("|| Carvings | Maen Cattwg: about 40 cup marks, two joined by grooves; Bridgend: vertical grooves with cup marks along them[[cite:" + _MC + "," + _BS + "]]",
     "|| Cerfiadau | Maen Cattwg: tua 40 nod cwpan, dau wedi’u cysylltu â rhychau; Pen-y-bont: rhychau unionsyth â nodau cwpan ar eu hyd[[cite:" + _MC + "," + _BS + "]]"),
    ("|| Recorded | Cadw scheduled monument records; Maen Cattwg visited by the Cambrian Archaeological Association in 1900 and described by Evans (1908) and the Cardiff handbook (1920)[[cite:" + _ALL + "," + _BU + "," + _EV + "," + _HB + "]]",
     "|| Cofnodwyd | Cofnodion henebion cofrestredig Cadw; ymwelodd Cymdeithas Hynafiaethau Cymru â Maen Cattwg yn 1900, a disgrifiwyd ef gan Evans (1908) a llawlyfr Caerdydd (1920)[[cite:" + _ALL + "," + _BU + "," + _EV + "," + _HB + "]]"),

    ("## Where Is Maen Cattwg?",
     "## Ble Mae Maen Cattwg?"),
    ("Maen Cattwg lies north-west of Gelligaer, on Cefn Gelligaer, the ridge that, in the words of a report of 1900, ‘divides the Rhymney valley from that of Merthyr’. The landscape study of Gelligaer describes the common and the land to its south-east as about five miles long and well under a mile wide, the ridge rising from about 250 metres at Gelligaer to over 470 metres at Pen Garnbugail and Mynydd Fochriw. Bronze Age burial and ritual sites cluster on Pen Garnbugail, at the high end of the same ridge.[[cite:" + _GG + "," + _BU + "]]",
     "Gorwedd Maen Cattwg i’r gogledd-orllewin o Gelli-gaer, ar Gefn Gelli-gaer, y grib sydd, yng ngeiriau adroddiad o 1900, yn gwahanu cwm Rhymni oddi wrth gwm Merthyr. Mae astudiaeth tirwedd Gelli-gaer yn disgrifio’r comin a’r tir i’r de-ddwyrain ohono fel tua phum milltir o hyd a llai o lawer na milltir o led, a’r grib yn codi o tua 250 metr yng Ngelli-gaer i dros 470 metr ar Ben Garnbugail a Mynydd Fochriw. Mae safleoedd claddu a defodol o’r Oes Efydd yn clystyru ar Ben Garnbugail, ym mhen uchaf yr un grib.[[cite:" + _GG + "," + _BU + "]]"),
    ("Samuel Lewis described the parish in 1834. Its name, he wrote, signifies ‘the fortress of the hazel grove’, from an ancient fortification within its bounds. The river Rumney bounded it on the north-east and east, and the Bargoed Taf and the Clydach on the west and north-west. ‘It extends nearly fourteen miles in length, and is almost four miles broad.’ Much of it was open hill: ‘numerous extensive tracts of waste land, comprising some thousands of acres, which are common to the parishioners, for depasturing their flocks; and many acres of peat, which supply them with fuel.’[[cite:" + _LG + "]]",
     "Disgrifiodd Samuel Lewis y plwyf yn 1834. Ystyr ei enw, meddai, yw ‘caer y gelli’, o hen amddiffynfa o fewn ei ffiniau. Afon Rhymni oedd ei ffin ar y gogledd-ddwyrain a’r dwyrain, a Thaf Bargod a Chlydach ar y gorllewin a’r gogledd-orllewin. Yn ei eiriau ef, roedd y plwyf bron i bedair milltir ar ddeg o hyd a bron i bedair milltir o led. Bryn agored oedd llawer ohono: tiroedd comin helaeth, rhai miloedd o erwau, at bori praidd y plwyfolion, a llawer erw o fawn yn danwydd iddynt.[[cite:" + _LG + "]]"),
    ("Llancaiach Fawr, the house of the Prichards, stands 0.7 miles to the south-west of the stone.[[cite:" + _MC + "," + _BU + "]]",
     "Saif Llancaiach Fawr, tŷ’r Prichardiaid, 0.7 milltir i’r de-orllewin o’r maen.[[cite:" + _MC + "," + _BU + "]]"),

    ("## What Is Carved on Maen Cattwg?",
     "## Beth Sydd Wedi’i Gerfio ar Faen Cattwg?"),
    ("Cadw records the stone as roughly rectangular and flat-topped, 2 metres by 1.5 metres and 0.5 metres high. On its upper surface are about forty cup marks, some larger and deeper than others. Two of them are joined by grooves.[[cite:" + _MC + "]]",
     "Mae Cadw yn cofnodi’r maen fel un sydd yn fras yn betryal ac yn wastad ei ben, 2 fetr wrth 1.5 metr a 0.5 metr o uchder. Ar ei wyneb uchaf mae tua deugain o nodau cwpan, rhai’n fwy ac yn ddyfnach na’i gilydd. Mae dau ohonynt wedi’u cysylltu â rhychau.[[cite:" + _MC + "]]"),
    ("The Cardiff handbook of 1920, written for the British Association’s meeting in the city, gave the size of its cups in inches: ‘Near Gellygaer, there is a large weathered recumbent block of Pennant-grit, known as Maen Cattwg, the upper surface of which contains a number of cup-shaped depressions from 3 to 1½ inches in diameter.’[[cite:" + _HB + "]]",
     "Rhoddodd llawlyfr Caerdydd 1920, a ysgrifennwyd ar gyfer cyfarfod y Gymdeithas Brydeinig yn y ddinas, faint ei gwpanau mewn modfeddi. Yn ei eiriau: ger Gelli-gaer mae bloc mawr gorweddol, hindreuliedig, o grut Pennant, a elwir Maen Cattwg, ac ar ei wyneb uchaf mae nifer o bantiau ar ffurf cwpan o 3 i 1½ modfedd ar draws.[[cite:" + _HB + "]]"),
    ("Cadw explains what such marks are. ‘Cupmarks are simple round depressions carved on stone surfaces, probably created by using a pecking technique.’ They are usually found on prominent natural boulders and rock outcrops, and also on standing stones, on the stones of stone circles, and on stones built into burial chambers and cists. Maen Cattwg is of the first kind: a single recumbent block, carved on its upper surface.[[cite:" + _MC + "]]",
     "Mae Cadw yn esbonio beth yw nodau o’r fath: pantiau crwn syml wedi’u cerfio ar wyneb carreg, wedi’u gwneud drwy bigo’r garreg yn ôl pob tebyg. Fe’u ceir fel arfer ar glogfeini naturiol amlwg a brigiadau craig, a hefyd ar feini hirion, ar feini cylchoedd cerrig, ac ar feini a godwyd yn rhan o siambrau claddu a chistiau. Mae Maen Cattwg o’r math cyntaf: un bloc gorweddol, wedi’i gerfio ar ei wyneb uchaf.[[cite:" + _MC + "]]"),
    ("Of their meaning, Cadw writes: ‘Such rocks have been explained as territorial markers, sacrificial altars or religious symbols for use perhaps in rites of passage and ancestor worship.’[[cite:" + _MC + "]]",
     "Am eu hystyr, mae Cadw yn ysgrifennu i greigiau o’r fath gael eu hesbonio fel nodau tiriogaeth, allorau aberth neu symbolau crefyddol at ddefodau newid byd ac addoli’r hynafiaid efallai.[[cite:" + _MC + "]]"),
    ("## Why Is It Called the Stone of Cattwg?",
     "## Pam y Gelwir Ef yn Faen Cattwg?"),
    ("The name remembers Cattwg, Cadog in another form of the name, the saint of Llancarfan. C. J. Evans gave both forms in 1908: ‘It is called Maen Cattwg, or Cadoc’s Stone.’[[cite:" + _EV + "]]",
     "Mae’r enw’n cofio Cattwg, sef Cadog mewn ffurf arall ar yr enw, sant Llancarfan. Rhoddodd C. J. Evans y ddwy ffurf yn 1908: fe’i gelwir yn Faen Cattwg, neu Faen Cadog.[[cite:" + _EV + "]]"),
    ("Evans told who Cattwg was. The monastery at Llancarfan, he wrote, ‘was called Cor or Bangor Cattwg after the name of its most famous head, Cattwg Ddoeth (Cadoc the Wise). Cattwg was heir to the province of Gwentllwg, in Monmouthshire. He abandoned all his claims to his inheritance, preferring to devote his life to study.’ He stayed at Llancarfan for the rest of his life, and ‘gathered together the proverbs and sayings, on which his fame is based, and he also taught in the college.’[[cite:" + _EC + "]]",
     "Adroddodd Evans pwy oedd Cattwg. Galwyd mynachlog Llancarfan, meddai, yn Gôr neu’n Fangor Cattwg ar ôl ei phennaeth enwocaf, Cattwg Ddoeth. Roedd Cattwg yn etifedd talaith Gwynllŵg, yn Sir Fynwy, ond rhoddodd y gorau i bob hawl ar ei etifeddiaeth gan ddewis rhoi ei fywyd i ddysg. Arhosodd yn Llancarfan weddill ei oes, a chasglodd y diarhebion a’r dywediadau y mae ei enw da’n seiliedig arnynt, a dysgai hefyd yn y coleg.[[cite:" + _EC + "]]"),
    ("Gelligaer is one of his parishes. Lewis wrote in 1834 that ‘The church, dedicated to St. Cadocus, is a neat plain structure, with a square tower, and contains an ancient font of the eleventh century.’ The Lives of the British Saints lists Gelligaer among the churches of Glamorgan under his patronage, with Llancarfan, Llanmaes, Pendoylan, Pentyrch, Cadoxton-juxta-Barry, Cadoxton-juxta-Neath and Port Eynon.[[cite:" + _LG + "," + _LBC + "]]",
     "Mae Gelli-gaer yn un o’i blwyfi. Ysgrifennodd Lewis yn 1834 fod yr eglwys, wedi’i chysegru i Sant Cadog, yn adeilad plaen taclus â thŵr sgwâr, a bod ynddi fedyddfaen hynafol o’r unfed ganrif ar ddeg. Mae The Lives of the British Saints yn rhestru Gelli-gaer ymhlith eglwysi Morgannwg dan ei nawdd, gyda Llancarfan, Llan-faes, Pendeulwyn, Pentyrch, Tregatwg ger y Barri, Llangatwg Glyn Nedd a Phorth Einon.[[cite:" + _LG + "," + _LBC + "]]"),
    ("Cadw’s record of the parish church says that St Catwg, who lived from about AD 500 to 570, is believed to have dwelt at the nearby Capel Gwladys about AD 530. Capel Gwladys, on Gelligaer Mountain about two miles north of the church, keeps the name of his mother, Gwladys; its foundations, a west tower, a nave and a chancel within an enclosure, can still be traced.[[cite:" + _CH + "," + _LBG + "]]",
     "Dywed cofnod Cadw o eglwys y plwyf y credir i Sant Catwg, a fu fyw o tua 500 hyd 570 OC, drigo yng Nghapel Gwladys gerllaw tua 530 OC. Mae Capel Gwladys, ar Fynydd Gelli-gaer tua dwy filltir i’r gogledd o’r eglwys, yn cadw enw ei fam, Gwladys; gellir olrhain ei sylfeini o hyd, tŵr gorllewinol, corff a changell o fewn clostir.[[cite:" + _CH + "," + _LBG + "]]"),
    ("His name is on the land beside the church too. ‘A meadow, Cae Maen Catwg (his stonefield), is near Gelligaer church,’ the Lives of the British Saints records. So in Gelligaer the name of Cattwg is held by the church, by a meadow called after his stone, and by the carved boulder on the ridge.[[cite:" + _LBC + "," + _MC + "]]",
     "Mae ei enw ar y tir wrth ymyl yr eglwys hefyd. Mae dôl, Cae Maen Catwg, ger eglwys Gelli-gaer, yn ôl The Lives of the British Saints. Felly yng Ngelli-gaer cedwir enw Cattwg gan yr eglwys, gan ddôl a enwyd ar ôl ei faen, a chan y clogfaen cerfiedig ar y grib.[[cite:" + _LBC + "," + _MC + "]]"),

    ("## The Antiquaries at Maen Cattwg in 1900",
     "## Yr Hynafiaethwyr wrth Faen Cattwg yn 1900"),
    ("In August 1900 the Cambrian Archaeological Association held its annual meeting at Merthyr Tydfil, under the presidency of Lord Aberdare. The Builder, reporting the meeting, wrote that the antiquities of the neighbourhood ‘had been practically unvisited by any one of the present generation’.[[cite:" + _BU + "]]",
     "Ym mis Awst 1900 cynhaliodd Cymdeithas Hynafiaethau Cymru ei chyfarfod blynyddol ym Merthyr Tudful, dan lywyddiaeth yr Arglwydd Aberdâr. Ysgrifennodd The Builder, wrth adrodd hanes y cyfarfod, mai prin fod neb o’r genhedlaeth honno wedi ymweld â hynafiaethau’r gymdogaeth.[[cite:" + _BU + "]]"),
    ("One day’s journey took the party along ‘the ridge called Cefn Gelligaer, which divides the Rhymney valley from that of Merthyr’. They halted at Capel Brithdir, where, in the report’s words, ‘A few yards from the church is a famous inscribed stone commemorating an early Briton who bore the Latinised name of Tegernacus—the Welsh Teyrnog, “kingly,” or, perhaps, “of royal race.”’ Capel Gwladys was on the programme, but ‘Time, however, did not permit of a visit’.[[cite:" + _BU + "]]",
     "Aeth un diwrnod o daith â’r criw ar hyd y grib a elwir Cefn Gelli-gaer, sy’n gwahanu cwm Rhymni oddi wrth gwm Merthyr, yn ôl yr adroddiad. Arhosent yng Nghapel Brithdir, lle saif, ychydig lathenni o’r eglwys, faen arysgrifedig enwog yn coffáu Brython cynnar a’r enw Lladin Tegernacus arno, sef y Gymraeg Teyrnog, ‘brenhinol’, neu efallai ‘o hil frenhinol’. Roedd Capel Gwladys ar y rhaglen, ond nid oedd amser i ymweld ag ef.[[cite:" + _BU + "]]"),
    ("Then came the stone. ‘Not far from the village of Gelligaer the carriages drew up for the inspection of a stone called Maen Cattwg, the stone of Cattwg.’ The report described it: ‘The stone, a sandstone boulder, bears no inscription, but has on its surface a cluster of cup-shaped holes of various depths.’[[cite:" + _BU + "]]",
     "Yna daeth y maen. Heb fod ymhell o bentref Gelli-gaer, meddai’r adroddiad, arhosodd y cerbydau i weld maen a elwir Maen Cattwg, maen Cattwg. Disgrifiodd yr adroddiad ef fel clogfaen o dywodfaen heb arysgrif, ond â chlwstwr o dyllau ar ffurf cwpan o wahanol ddyfnder ar ei wyneb.[[cite:" + _BU + "]]"),
    ("Among the visitors was Colonel Morgan, R.E., late of the Ordnance Survey Department, who, the report says, ‘was strongly of opinion that the cavities had been artificially made’. Cadw’s record today agrees with him: the hollows are carved cup marks, about forty of them, made by pecking.[[cite:" + _BU + "," + _MC + "]]",
     "Ymhlith yr ymwelwyr roedd y Cyrnol Morgan, R.E., gynt o Adran yr Arolwg Ordnans, a oedd, yn ôl yr adroddiad, yn gryf o’r farn mai dwylo dyn a wnaeth y pantiau. Mae cofnod Cadw heddiw yn cytuno ag ef: nodau cwpan wedi’u cerfio yw’r pantiau, tua deugain ohonynt, wedi’u gwneud drwy bigo.[[cite:" + _BU + "," + _MC + "]]"),
    ("On the way back the party called at Llancaiach House, which the report describes as ‘a fine specimen of a country gentleman’s residence built at the opening of the seventeenth century’ by a Prichard, and adds that ‘it is said on the authority of the Iter Carolinum that Charles I. was sheltered in this mansion in the year 1645.’[[cite:" + _BU + "]]",
     "Ar y ffordd yn ôl galwodd y criw yn Llancaiach, a ddisgrifir yn yr adroddiad fel enghraifft wych o gartref bonheddwr gwlad a adeiladwyd ar ddechrau’r ail ganrif ar bymtheg gan un o’r Prichardiaid; ychwanega’r adroddiad y dywedir, ar sail yr Iter Carolinum, i Siarl I gael lloches yn y plasty yn 1645.[[cite:" + _BU + "]]"),
    ("Eight years after the visit, Evans wrote of the stone as a new find: ‘A large stone with round cup-like holes—“a cup-marked stone”—has been found recently at Gelligaer.’[[cite:" + _EV + "]]",
     "Wyth mlynedd ar ôl yr ymweliad, ysgrifennodd Evans am y maen fel darganfyddiad newydd: cafwyd yn ddiweddar yng Ngelli-gaer, meddai, faen mawr â thyllau crwn fel cwpanau, ‘maen â nodau cwpan’.[[cite:" + _EV + "]]"),

    ("## The Other Old Stones of Gelligaer",
     "## Hen Feini Eraill Gelli-gaer"),
    ("Maen Cattwg is not the only old stone on these hills. Lewis wrote: ‘On the mountains are two upright stones, about nine feet in height, supposed to have been originally placed there as landmarks to some cairns in the vicinity.’ One stood near Brithdir chapel; the other was on the side of the mountain road to Merthyr Tydfil and bore an inscription, then nearly worn away, that Lewis gave as ‘Deffro da i ti’, ‘a joyous or blessed resurrection to thee.’[[cite:" + _LG + "]]",
     "Nid Maen Cattwg yw’r unig hen faen ar y bryniau hyn. Ysgrifennodd Lewis fod dau faen unionsyth ar y mynyddoedd, tua naw troedfedd o uchder, y tybid iddynt gael eu gosod yno’n wreiddiol yn nodau tir i garneddau gerllaw. Safai un ger capel Brithdir; roedd y llall ar ochr ffordd y mynydd i Ferthyr Tudful ac arno arysgrif, bron wedi treulio i ffwrdd erbyn hynny, a roddodd Lewis fel ‘Deffro da i ti’, sef atgyfodiad llawen neu fendigaid i ti.[[cite:" + _LG + "]]"),
    ("Evans, naming the chief standing stones of Glamorgan in 1908, put ‘y Maen Hir on Cefn Gelligaer’ in his list, beside Carreg Bica on Mynydd Drumau near Skewen.[[cite:" + _EV + "]]",
     "Wrth enwi prif feini hirion Morgannwg yn 1908, rhoddodd Evans ‘y Maen Hir ar Gefn Gelli-gaer’ yn ei restr, wrth ochr Carreg Bica ar Fynydd Drumau ger Sgiwen.[[cite:" + _EV + "]]"),
    ("By the parish church is the Roman fort from which, Lewis wrote, the parish takes its name. Lewis described ‘a redoubt of earth and stones, enclosing a quadrangular area’, where ‘Roman bricks, tiles, domestic utensils, fragments of pavement … and other relics of antiquity, are frequently dug up.’ The Gelligaer landscape study places the stone fort on the spur of Cefn Gelligaer, across the Roman road south from Brecon, with a larger earlier fort of about 2.4 hectares from the first-century campaigns in south Wales. The fort has its own story on the Gelligaer page.[[cite:" + _LG + "," + _GG + "]]",
     "Wrth eglwys y plwyf mae’r gaer Rufeinig y mae’r plwyf, yn ôl Lewis, yn cymryd ei enw ohoni. Disgrifiodd Lewis wrthglawdd o bridd a cherrig o amgylch man pedair ochr, lle cloddid yn aml briddfeini, teils, llestri tŷ, darnau o balmant a chreiriau hynafol eraill o’r cyfnod Rhufeinig. Mae astudiaeth tirwedd Gelli-gaer yn gosod y gaer garreg ar drwyn Cefn Gelli-gaer, ar draws y ffordd Rufeinig tua’r de o Aberhonddu, â chaer gynharach fwy o tua 2.4 hectar o ymgyrchoedd y ganrif gyntaf yn ne Cymru. Mae hanes y gaer ar dudalen Gelli-gaer.[[cite:" + _LG + "," + _GG + "]]"),
    ("Lewis also told of a victory won here. About the close of the eleventh century, he wrote, the Norman settlers of Glamorgan invaded Gower and were beaten; they came back reinforced by Roger de Montgomery, Earl of Shrewsbury, and the Welsh, ‘feigning a retreat, drew the enemy into the interior of the country, where the mountainous inequality of the surface gave them a decided superiority; and turning round upon the Anglo-Norman forces, at Gellygaer, defeated them with prodigious slaughter’.[[cite:" + _LG + "]]",
     "Adroddodd Lewis hefyd am fuddugoliaeth a enillwyd yma. Tua diwedd yr unfed ganrif ar ddeg, meddai, ymosododd ymsefydlwyr Normanaidd Morgannwg ar Fro Gŵyr a chael eu curo; daethant yn ôl wedi’u hatgyfnerthu gan Roger de Montgomery, iarll Amwythig, a ffugiodd y Cymry encilio a denu’r gelyn i berfedd y wlad, lle rhoddai garwedd y mynyddoedd fantais bendant iddynt; yna troesant ar y lluoedd Eingl-Normanaidd yng Ngelli-gaer a’u gorchfygu â lladdfa fawr.[[cite:" + _LG + "]]"),

    ("## The Rock Art of the Hills Round Gelligaer",
     "## Celf Graig y Bryniau o Amgylch Gelli-gaer"),
    ("George Nash, Kim Allen and Dewi Bowen, writing in Current Archaeology in 2024, note that in 1976 the region had only one recorded rock-art site; today eighteen are known in the south of Wales.[[cite:" + _CA + "]]",
     "Mae George Nash, Kim Allen a Dewi Bowen, yn ysgrifennu yn Current Archaeology yn 2024, yn nodi mai dim ond un safle celf graig a gofnodwyd yn y rhanbarth yn 1976; heddiw mae deunaw yn hysbys yn ne Cymru.[[cite:" + _CA + "]]"),
    ("Three more rock-art sites lie close to Maen Cattwg, and Cadw now schedules them. Pant Ffos-yr-hebog Cup-Marked Stone, in the Darran Valley, is 3.2 miles to the north-north-west. Prehistoric Rock Art at Tai’r Waun Isaf, by Nelson, is 2.9 miles to the south-south-west, and Prehistoric Rock Art on Mynydd Eglwysilan Common lies 3.4 miles to the south-south-west, 0.8 miles south-south-east of Tai’r Waun Isaf.[[cite:" + _NEW + "," + _MC + "]]",
     "Mae tri safle celf graig arall yn agos i Faen Cattwg, ac mae Cadw bellach yn eu cofrestru. Mae Maen â Nodau Cwpan Pant Ffos-yr-hebog, yng Nghwm Darran, 3.2 milltir i’r gogledd-gogledd-orllewin. Mae Celf Graig Gynhanesyddol yn Nhai’r Waun Isaf, ger Nelson, 2.9 milltir i’r de-dde-orllewin, ac mae Celf Graig Gynhanesyddol ar Gomin Mynydd Eglwysilan 3.4 milltir i’r de-dde-orllewin, 0.8 milltir i’r de-dde-ddwyrain o Dai’r Waun Isaf.[[cite:" + _NEW + "," + _MC + "]]"),
    ("So the stone of Cattwg is now one of a group spread over 6.3 miles of upland from the Darran Valley to Mynydd Eglwysilan, carved boulders on the ridges between the Taff and the Rhymney. Cadw also records a cairnfield, a field of cairns, on Mynydd Eglwysilan.[[cite:" + _NEW + "," + _CF + "]]",
     "Felly mae maen Cattwg bellach yn un o grŵp wedi’i wasgaru dros 6.3 milltir o ucheldir o Gwm Darran i Fynydd Eglwysilan, clogfeini cerfiedig ar y cribau rhwng Taf a Rhymni. Mae Cadw hefyd yn cofnodi carneddfa, cae o garneddau, ar Fynydd Eglwysilan.[[cite:" + _NEW + "," + _CF + "]]"),
    ("Mynydd Eglwysilan carries the name of the old parish of Eglwysilan, which Lewis described as ‘bounded on the east by the river Romney, and on the west by the Taf’. He recorded that William Edwards, ‘the self-taught architect of Pont y Prydd, who rose gradually by his own talents to be the most celebrated bridge-builder in this part of the kingdom’, was born in the parish in 1719. Pontypridd Old Bridge stands 2.5 miles west-south-west of the rock art on the common, and Senghenydd lies 0.9 miles south-south-east of it.[[cite:" + _LE + "," + _NEW + "]]",
     "Mae Mynydd Eglwysilan yn dwyn enw hen blwyf Eglwysilan, a ddisgrifiodd Lewis fel plwyf wedi’i ffinio ar y dwyrain gan afon Rhymni ac ar y gorllewin gan Daf. Cofnododd i William Edwards, pensaer hunanddysgedig Pontypridd, a gododd drwy ei ddawn ei hun i fod yr adeiladydd pontydd enwocaf yn y rhan hon o’r deyrnas, gael ei eni yn y plwyf yn 1719. Saif Hen Bont Pontypridd 2.5 milltir i’r gorllewin-dde-orllewin o’r gelf graig ar y comin, ac mae Senghennydd 0.9 milltir i’r de-dde-ddwyrain ohoni.[[cite:" + _LE + "," + _NEW + "]]"),
    ("The 1920 handbook knew of two more cup-marked stones in the same country. ‘There is another recumbent block of the same rock on the summit of the west side of the valley at Bargoed, similarly pitted. In addition to the “cups” this has some faint grooves.’ And ‘At Rhiwderin, near Rogerston, there is a third cup-marked stone which is figured in “Arch. Camb.” 1895, p. 233.’[[cite:" + _HB + "]]",
     "Gwyddai llawlyfr 1920 am ddau faen arall â nodau cwpan yn yr un wlad. Yn ei eiriau, mae bloc gorweddol arall o’r un graig ar gopa ochr orllewinol y cwm ym Margod, a phantiau tebyg ynddo, a rhai rhychau gwan yn ogystal â’r cwpanau. Ac yn Rhiwderin, ger Tŷ-du, mae trydydd maen â nodau cwpan, a ddarluniwyd yn Archaeologia Cambrensis yn 1895, tudalen 233.[[cite:" + _HB + "]]"),

    ("## The Bridgend Standing Stone",
     "## Maen Hir Pen-y-bont ar Ogwr"),
    ("Cup marks are also cut on standing stones, as Cadw notes, and Glamorgan has one of them 17.8 miles south-west of Maen Cattwg, at Bridgend. Cadw records the remains of a standing stone, probably of the Bronze Age, c. 2300–800 BC, 1.8 metres high, 0.8 metres across and 0.6 metres wide, its sides roughly vertical.[[cite:" + _MC + "," + _BS + "]]",
     "Torrir nodau cwpan ar feini hirion hefyd, fel y noda Cadw, ac mae un ohonynt ym Morgannwg 17.8 milltir i’r de-orllewin o Faen Cattwg, ym Mhen-y-bont ar Ogwr. Mae Cadw yn cofnodi gweddillion maen hir, o’r Oes Efydd yn ôl pob tebyg, tua 2300–800 CC, 1.8 metr o uchder, 0.8 metr ar draws a 0.6 metr o led, a’i ochrau’n fras yn unionsyth.[[cite:" + _MC + "," + _BS + "]]"),
    ("On its north side are a series of vertical grooves, some with cup marks along them, and there are one or two cup marks on the south side. Grooves joined to cups are the same work as on Maen Cattwg, where two of the forty cups are joined by grooves; at Bridgend the carving runs down the upright face of a raised stone instead of across a lying boulder.[[cite:" + _BS + "," + _MC + "]]",
     "Ar ei ochr ogleddol mae cyfres o rychau unionsyth, rhai â nodau cwpan ar eu hyd, ac mae un neu ddau nod cwpan ar yr ochr ddeheuol. Yr un gwaith yw rhychau wedi’u huno â chwpanau ag ar Faen Cattwg, lle mae dau o’r deugain cwpan wedi’u cysylltu â rhychau; ym Mhen-y-bont mae’r cerfio’n rhedeg i lawr wyneb unionsyth maen a godwyd yn hytrach nag ar draws clogfaen gorweddol.[[cite:" + _BS + "," + _MC + "]]"),
    ("Newcastle Castle stands 0.3 miles north of the stone, and Coity Castle 1.8 miles to its north-east. The cromlechs round Coity are told on their own page; its pin is 2.2 miles north-east of the stone.[[cite:" + _BS + "," + _EV + "]]",
     "Saif y Castell Newydd 0.3 milltir i’r gogledd o’r maen, a Chastell Coety 1.8 milltir i’r gogledd-ddwyrain ohono. Adroddir hanes y cromlechi o amgylch Coety ar eu tudalen eu hunain; mae ei phin 2.2 milltir i’r gogledd-ddwyrain o’r maen.[[cite:" + _BS + "," + _EV + "]]"),

    ("## Cefn Cross Standing Stone",
     "## Maen Hir Cefn Cross"),
    ("Cefn Cross Standing Stone stands at Cefn Cribwr, 2.6 miles north-west of the Bridgend stone and 3.3 miles west of the pin of the Coity tombs page. Cadw records it as the remains of a standing stone, probably of the Bronze Age, 2 metres high and leaning to the south. It is triangular in section, with sides about 0.6 metres across that taper towards the top. Cadw records no carving on it.[[cite:" + _CX + "," + _BS + "]]",
     "Saif Maen Hir Cefn Cross yng Nghefn Cribwr, 2.6 milltir i’r gogledd-orllewin o faen Pen-y-bont a 3.3 milltir i’r gorllewin o bin tudalen beddrodau Coety. Mae Cadw yn ei gofnodi fel gweddillion maen hir, o’r Oes Efydd yn ôl pob tebyg, 2 fetr o uchder ac yn gwyro tua’r de. Mae’n drionglog ei drawstoriad, a’i ochrau tua 0.6 metr ar draws yn meinhau tua’r brig. Nid yw Cadw yn cofnodi cerfio arno.[[cite:" + _CX + "," + _BS + "]]"),

    ("## Cup Marks across Wales",
     "## Nodau Cwpan ar Draws Cymru"),
    ("Cadw notes that cup marks are found on the stones of burial chambers as well as on boulders and standing stones, and Wales has fine examples of each. At Trellyffaint, near Nevern in Pembrokeshire, 35 cup marks, small saucer-like hollows about 5 centimetres across, are carved on the capstone of a double tomb. East of Tre-fael, in the same parish, a slab 2.5 metres by 1.6 metres, thought to have been the capstone of a Neolithic burial chamber, has eighteen or more. At Bachwen, by Clynnog in Arfon, the capstone of a small early Neolithic tomb carries 110 cup marks and two shallow grooves.[[cite:" + _MC + "," + _TL + "," + _TF + "," + _BW + "]]",
     "Mae Cadw yn nodi y ceir nodau cwpan ar feini siambrau claddu yn ogystal ag ar glogfeini a meini hirion, ac mae gan Gymru enghreifftiau gwych o bob un. Yn Nhrellyffaint, ger Nanhyfer yn Sir Benfro, mae 35 nod cwpan, pantiau bach fel soseri tua 5 centimetr ar draws, wedi’u cerfio ar faen capan beddrod dwbl. I’r dwyrain o Dre-fael, yn yr un plwyf, mae gan slab 2.5 metr wrth 1.6 metr, y credir mai maen capan siambr gladdu Neolithig ydoedd, ddeunaw neu ragor. Ym Machwen, ger Clynnog yn Arfon, mae maen capan beddrod bach o’r cyfnod Neolithig cynnar yn dwyn 110 nod cwpan a dwy rych fas.[[cite:" + _MC + "," + _TL + "," + _TF + "," + _BW + "]]"),
    ("Maen Cattwg belongs with them as a boulder carved for its own sake, and the Bridgend stone as a standing stone carved with grooves and cups. In Glamorgan the hills of Mynydd Drumau above the Neath valley hold more cup-marked stones, found in surveys from 2017 to 2023.[[cite:" + _MC + "," + _BS + "," + _CA + "]]",
     "Mae Maen Cattwg yn perthyn iddynt fel clogfaen a gerfiwyd er ei fwyn ei hun, a maen Pen-y-bont fel maen hir wedi’i gerfio â rhychau a chwpanau. Ym Morgannwg mae bryniau Mynydd Drumau uwchben cwm Nedd yn dal rhagor o feini â nodau cwpan, a gafwyd mewn arolygon rhwng 2017 a 2023.[[cite:" + _MC + "," + _BS + "," + _CA + "]]"),

    ("## The Stone of Cattwg",
     "## Maen Cattwg"),
    ("Maen Cattwg lies on Cefn Gelligaer, its forty cups pecked into the Pennant rock probably in the Neolithic or the Bronze Age. It carries the name of Cattwg the Wise of Llancarfan, the saint whose church stands in Gelligaer, whose mother is remembered at Capel Gwladys on the mountain, and whose name is kept in the meadow of Cae Maen Catwg. The antiquaries came to it in 1900, and Cadw now schedules its neighbours too, in the Darran Valley, at Tai’r Waun Isaf and on Mynydd Eglwysilan, while at Bridgend a standing stone carries the same grooves and cups. The carvings are still on the stones, across the hills and valleys of Glamorgan.[[cite:" + _ALL + "," + _LBC + "," + _LBG + "," + _BU + "," + _EC + "," + _CA + "]]",
     "Mae Maen Cattwg yn gorwedd ar Gefn Gelli-gaer, a’i ddeugain cwpan wedi’u pigo i graig Pennant yn yr Oes Neolithig neu’r Oes Efydd yn ôl pob tebyg. Mae’n dwyn enw Cattwg Ddoeth o Lancarfan, y sant y saif ei eglwys yng Ngelli-gaer, y cofir ei fam yng Nghapel Gwladys ar y mynydd, ac y cedwir ei enw yn nôl Cae Maen Catwg. Daeth yr hynafiaethwyr ato yn 1900, ac mae Cadw bellach yn cofrestru ei gymdogion hefyd, yng Nghwm Darran, yn Nhai’r Waun Isaf ac ar Fynydd Eglwysilan, tra bo maen hir ym Mhen-y-bont ar Ogwr yn dwyn yr un rhychau a chwpanau. Mae’r cerfiadau ar y meini o hyd, ar draws bryniau a chymoedd Morgannwg.[[cite:" + _ALL + "," + _LBC + "," + _LBG + "," + _BU + "," + _EC + "," + _CA + "]]"),

    ("-> town-gelligaer.html | Gelligaer",
     "-> town-gelligaer.html | Gelli-gaer"),
    ("-> place-gelligaer-common-stone-and-the-tegernacus-stone.html | The Gelligaer Common Stone and the Tegernacus Stone",
     "-> place-gelligaer-common-stone-and-the-tegernacus-stone.html | Maen Comin Gelli-gaer a Maen Tegernacus"),
    ("-> place-carreg-bica-and-the-standing-stones-of-neath-and-margam.html | Carreg Bica and the Standing Stones of Neath and Margam",
     "-> place-carreg-bica-and-the-standing-stones-of-neath-and-margam.html | Carreg Bica a Meini Hirion Castell-nedd a Margam"),
    ("-> person-cadog.html | Saint Cadog",
     "-> person-cadog.html | Sant Cadog"),
    ("-> person-gwladys.html | Saint Gwladys",
     "-> person-gwladys.html | Santes Gwladys"),
    ("-> text-cattwg.html | The Book of Cattwg",
     "-> text-cattwg.html | Llyfr Cattwg"),
    ("-> place-llancaiach-fawr.html | Llancaiach Fawr",
     "-> place-llancaiach-fawr.html | Llancaiach Fawr"),
    ("-> town-bargoed.html | Bargoed",
     "-> town-bargoed.html | Bargod"),
    ("-> town-nelson.html | Nelson",
     "-> town-nelson.html | Nelson"),
    ("-> town-senghenydd.html | Senghenydd",
     "-> town-senghenydd.html | Senghennydd"),
    ("-> place-pontypridd-old-bridge.html | Pontypridd Old Bridge",
     "-> place-pontypridd-old-bridge.html | Hen Bont Pontypridd"),
    ("-> person-william-edwards.html | William Edwards",
     "-> person-william-edwards.html | William Edwards"),
    ("-> town-bridgend.html | Bridgend",
     "-> town-bridgend.html | Pen-y-bont ar Ogwr"),
    ("-> place-newcastle-castle-bridgend.html | Newcastle Castle, Bridgend",
     "-> place-newcastle-castle-bridgend.html | Y Castell Newydd, Pen-y-bont ar Ogwr"),
    ("-> place-coity-castle.html | Coity Castle",
     "-> place-coity-castle.html | Castell Coety"),
    ("-> place-cromlechs-coity-tythegston-creigiau.html | The Cromlechs of Coity, Tythegston and Creigiau",
     "-> place-cromlechs-coity-tythegston-creigiau.html | Cromlechi Coety, Llandudwg a Chreigiau"),
    ("-> place-drumau.html | Mynydd Drumau",
     "-> place-drumau.html | Mynydd Drumau"),
    ("-> place-trellyffaint-and-the-cup-marked-stones.html | Trellyffaint and the Cup-Marked Stones of Nevern",
     "-> place-trellyffaint-and-the-cup-marked-stones.html | Trellyffaint a Meini Nodau Cwpan Nanhyfer"),
    ("-> place-bachwen-and-the-monuments-of-clynnog.html | Bachwen and the Monuments of Clynnog",
     "-> place-bachwen-and-the-monuments-of-clynnog.html | Bachwen a Henebion Clynnog"),
    ("-> story-stones.html | The Standing Stones of Wales",
     "-> story-stones.html | Meini Hirion Cymru"),
])

PLACES = [
    ("maen-cattwg-and-the-cup-marked-stones-of-glamorgan", "Maen Cattwg and the Cup-Marked Stones of Glamorgan", "Maen Cattwg a Meini Cwpanog Morgannwg", "ancient", 51.66879, -3.26370,
     "Neolithic", "stone", "",
     "Maen Cattwg, a boulder carved with about forty cup marks on the ridge above Gelligaer, with three newly scheduled rock-art sites near Gelligaer and Nelson and two standing stones by Bridgend, one carved with grooves and cups.",
     "Maen Cattwg, clogfaen â thua deugain nod cwpan wedi’u cerfio arno ar y grib uwchben Gelli-gaer, gyda thri safle celf graig a gofrestrwyd yn ddiweddar ger Gelli-gaer a Nelson a dau faen hir ger Pen-y-bont ar Ogwr, un wedi’i gerfio â rhychau a chwpanau."),
]

PHOTOS = {
 'maen-cattwg-and-the-cup-marked-stones-of-glamorgan': ('Maen Catwg (geograph 2200289).jpg', 'The cup marks on the upper face of Maen Cattwg, Gelligaer', 'Y nodau cwpan ar wyneb uchaf Maen Cattwg, Gelli-gaer', "Alan Richards, CC BY-SA 2.0"),
}
