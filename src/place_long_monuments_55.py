"""The fuller place pages, monuments of Wales, batch 27, part 55 (src/place_long.py explains the format; it takes every
file's LONG, whatever its era): ONE shared page for four scheduled stone circles of Radnorshire and Builth: Cefn Wylfre
Stone Circle and Round Barrow, Aberedw (RD177); Gelli Hill Stone Circle, Disserth and Trecoed (RD028); Fowler's Arm
Chair Stone Circle and Round Cairns, Banc Du, Llanbadarn Fynydd (RD039); and Banc y Celyn Stone Circle, Erwood (BR206).
Page id "stone-circles-of-radnor-and-builth", pinned at Cefn Wylfre.
Written from Cadw's scheduled-monument records (Cadw's text as reproduced by AncientMonuments.uk under the Open
Government Licence; taken from /tmp/mon/research/night27.md because Cadw, Coflein and AncientMonuments.uk are blocked
from the cloud; no Coflein record numbers were gathered, so no Coflein cite is given) and printed accounts read on the
Internet Archive: Samuel Lewis, A Topographical Dictionary of Wales (1834), 'Aberedw', 'Disserth' and
'Llanbadarn-Vynydd'; Jonathan Williams, The History of Radnorshire (1859, written about 1818), pp. 186-188
(Llanbadarn Fynydd), 231-233 (Abbey Cwmhir and the Fowlers) and 294 (Disserth); Lewis Davies, Radnorshire (Cambridge
County Geographies, 1912), p. 70. Site cites reused by key: cb22-williams-colwyn (src/place_long_castle_b22.py);
cbb-tjones-builth (src/place_long_castle_b12.py); g84-lbs-cewydd (src/proper_g84.py); rbt-cadw-sixstones,
rbt-cadw-four and rbt-cadw-caeglas (src/lr_radnor_bronze.py); cb26-williams-blaidd (src/place_long_castle_b26.py); erw-geograph-wye (src/lr_erwood.py); m46-amw-farmers
(src/place_long_monuments_46.py).
Care taken: Cadw's measurements and counts as Cadw gives them; every date is Cadw's "probably Bronze Age", and the
range c. 2300-800 BC is given only as Cadw's range for the Bronze Age barrows of Cae-glas; no purpose, alignment, dig
or find is claimed for any circle, since none was found in the sources read; Cadw's portal entrance at Banc y Celyn
stays Cadw's reading. No source read says who the Fowler of Fowler's Arm Chair was: the Fowlers of Abbey Cwmhir are
told from Williams as the family whose estate took in part of Llanbadarn Fynydd, never as the namers of the stone.
Lewis's Ffynnon Ddewi and Williams's Ffynon Dafydd y Gof are each kept to their writer. The 1744 Welsh-speaking
witness is given as Lewis Davies reports him. The ley-line page tells the barrow on Gelli Hill: linked, not repeated.
Distances from lat/lon (Cadw: Cefn Wylfre 52.15111, -3.25829; Gelli Hill 52.21632, -3.32524; Fowler's Arm Chair
52.40210, -3.41018; Banc y Celyn 52.10718, -3.38606; site places: Aberedw Castle 52.11713, -3.35025; Builth Castle
52.1492, -3.39855; Colwyn Castle 52.17675, -3.30743; Cefnllys Castle 52.2429, -3.3379; Castell Collen 52.256, -3.384;
Abbey Cwmhir 52.331, -3.390; Castell y Blaidd 52.40918, -3.28819; Cerrig Duon 51.873, -3.670): Cefn Wylfre to
Aberedw Castle 4.6 WSW, to Builth Castle 5.9 W, to Colwyn Castle 2.7 NW, to Gelli Hill 5.3 NNW, to Banc y Celyn 6.2
WSW, to Fowler's Arm Chair 18.5 NNW; Gelli Hill to Builth Castle 5.6 SW, to Castell Collen 3.7 NW, to Colwyn Castle
2.8 SSE, to Cefnllys Castle 1.9 NNW, to Fowler's Arm Chair 13.3 NNW; Fowler's Arm Chair to Abbey Cwmhir 5.0 S, to
Castell y Blaidd 5.2 E; Banc y Celyn to Aberedw Castle 1.7 ENE, to Builth Castle 3.0 N, to Gelli Hill 8.0 NNE, to
Cerrig Duon 20.2 SW.
House rules (EDITORIAL.md): Britons and Cymry; Cymraeg and the Cymry on English pages; miles, metres only for sizes;
the site speaks as "I" and never says how "I" feels; no opening times or prices. New sources have the prefix m55-.
No Wikipedia.
Each page is written as (English, Cymraeg) pairs, so the two languages always pair up line by line.
"""
from person_long_common import src

LONG, CITES = {}, {}

_CADW = ("Cadw’s scheduled-monument record (Open Government Licence), as reproduced by AncientMonuments.uk",
         "Cofnod heneb gofrestredig Cadw (Trwydded Llywodraeth Agored), fel y’i hatgynhyrchir gan AncientMonuments.uk")
_LEWIS = ("Samuel Lewis (scan on the Internet Archive)", "Samuel Lewis (sgan ar yr Internet Archive)")
_WIL = ("Jonathan Williams (Tenby: R. Mason, 1859; written about 1818); Internet Archive",
        "Jonathan Williams (Dinbych-y-pysgod: R. Mason, 1859; ysgrifennwyd tua 1818); Internet Archive")
_IA = "https://archive.org/details/"
_AM = "https://ancientmonuments.uk/"

_CW = "m55-cadw-cefnwylfre"
_GH = "m55-cadw-gellihill"
_FA = "m55-cadw-fowler"
_BC = "m55-cadw-bancycelyn"
_ALL = ",".join([_CW, _GH, _FA, _BC])
_LA = "m55-lewis-aberedw"
_LD = "m55-lewis-disserth"
_LB = "m55-lewis-llanbadarn"
_WD = "m55-williams-disserth"
_WL = "m55-williams-llanbadarn"
_WC = "m55-williams-cwmhir"
_DV = "m55-davies-1912"
_WA = "cb22-williams-colwyn"
_TJ = "cbb-tjones-builth"
_CE = "g84-lbs-cewydd"
_SS = "rbt-cadw-sixstones"
_FS = "rbt-cadw-four"
_CG = "rbt-cadw-caeglas"
_WY = "erw-geograph-wye"
_AF = "m46-amw-farmers"
_BL = "cb26-williams-blaidd"


def _page(pairs):
    return dict(en=[a for a, b in pairs], cy=[b for a, b in pairs])


# ---------- the sources ----------
CITES[_CW] = src(
    "Cadw: RD177", "Cadw: RD177", "Cefn Wylfre Stone Circle and Round Barrow, Aberedw, scheduled monument RD177", *_CADW,
    "Cadw’s description: a stone circle, probably of the Bronze Age, of 12 stones, 11 of them shale slabs and one a glacial erratic, set in an ovoid ring 22 m by 20 m; the stones are set low, their tips mostly no higher than 0.2 m. Inside the circle is a round barrow 7.5 m in diameter and 0.3 m high, surrounded by a shallow ditch up to 1.5 m wide.",
    "Disgrifiad Cadw: cylch cerrig, o’r Oes Efydd yn ôl pob tebyg, o 12 maen, 11 ohonynt yn slabiau siâl ac un yn faen dyfod rhewlifol, wedi’u gosod mewn cylch hirgrwn 22 m wrth 20 m; mae’r meini’n isel, eu blaenau gan mwyaf heb fod yn uwch na 0.2 m. Y tu mewn i’r cylch mae crug crwn 7.5 m ar draws a 0.3 m o uchder, â ffos fas hyd at 1.5 m o led o’i amgylch.",
    url=_AM + "128898-cefn-wylfre-stone-circle-and-round-barrow-aberedw")
CITES[_GH] = src(
    "Cadw: RD028", "Cadw: RD028", "Gelli Hill Stone Circle, Disserth and Trecoed, scheduled monument RD028", *_CADW,
    "Cadw’s description: a stone circle, probably of the Bronze Age, in a low col on a plateau; about 22 m in diameter; eight stones visible and apparently in situ, with a large flat slab inside the circle on the south-west; four stones on the south, three on the north and one on the west; the tallest 0.65 m; a suggestion of an embankment on the south-west and possible stone holes on the east.",
    "Disgrifiad Cadw: cylch cerrig, o’r Oes Efydd yn ôl pob tebyg, mewn bwlch isel ar lwyfandir; tua 22 m ar draws; wyth maen i’w gweld ac yn eu lle gwreiddiol yn ôl pob golwg, â slab mawr gwastad y tu mewn i’r cylch ar y de-orllewin; pedwar maen ar y de, tri ar y gogledd ac un ar y gorllewin; y talaf yn 0.65 m; awgrym o glawdd ar y de-orllewin a thyllau meini posibl ar y dwyrain.",
    url=_AM + "129752-gelli-hill-stone-circle-disserth-and-trecoed")
CITES[_FA] = src(
    "Cadw: RD039", "Cadw: RD039", "Fowler’s Arm Chair Stone Circle and Round Cairns, Banc Du, Llanbadarn Fynydd, scheduled monument RD039", *_CADW,
    "Cadw’s description: a stone circle and nearby cairn, probably of the Bronze Age, at the southern end of an upland ridge, close to a trackway. ‘Fowler’s Arm Chair’ is an upright stone about 1.2 m by 0.9 m by 0.6 m, set off-centre within the circle; three stones, all east of the Arm Chair, survive to any height, and up to nine were described in previous sources; from air photographs the circle is about 15 m east to west and more north to south. About 15 m to the south-west is a cairn about 13 m across and 0.4 m high, with three kerb stones on the north-east and one on the south; its surface stones were disturbed in the 1990s, but its lower levels are intact.",
    "Disgrifiad Cadw: cylch cerrig a charnedd gerllaw, o’r Oes Efydd yn ôl pob tebyg, ym mhen deheuol crib ucheldir, yn agos at lwybr. Maen unionsyth tua 1.2 m wrth 0.9 m wrth 0.6 m yw ‘Fowler’s Arm Chair’, wedi’i osod oddi ar ganol y cylch; mae tri maen, pob un i’r dwyrain o’r Gadair, wedi goroesi i unrhyw uchder, a disgrifiwyd hyd at naw mewn ffynonellau cynharach; o awyrluniau mae’r cylch tua 15 m o’r dwyrain i’r gorllewin ac yn fwy o’r gogledd i’r de. Tua 15 m i’r de-orllewin mae carnedd tua 13 m ar draws a 0.4 m o uchder, â thri maen cwrb ar y gogledd-ddwyrain ac un ar y de; tarfwyd ar ei cherrig wyneb yn y 1990au, ond mae ei haenau isaf yn gyfan.",
    url=_AM + "129662-fowlers-arm-chair-stone-circle-round-cairns-banc-du-llanbadarn-fynydd")
CITES[_BC] = src(
    "Cadw: BR206", "Cadw: BR206", "Banc y Celyn Stone Circle, Erwood, scheduled monument BR206", *_CADW,
    "Cadw’s description: a stone circle, probably of the Bronze Age, on a slight east-west spur on open moorland above the River Wye; 18 m in diameter, of 24 stones, nine of them visible above the ground; two more are missing, estimated from the spacing; the visible stones are no more than 0.6 m high; on the east two slabs set at right angles, with a low slab between them, suggest a portal entrance.",
    "Disgrifiad Cadw: cylch cerrig, o’r Oes Efydd yn ôl pob tebyg, ar sbardun bach o’r dwyrain i’r gorllewin ar rostir agored uwchben afon Gwy; 18 m ar draws, o 24 maen, naw ohonynt i’w gweld uwchben y ddaear; mae dau arall ar goll, yn ôl y bylchau rhyngddynt; nid yw’r meini gweladwy’n uwch na 0.6 m; ar y dwyrain mae dau slab ar ongl sgwâr, â slab isel rhyngddynt, yn awgrymu mynedfa borth.",
    url=_AM + "128090-banc-y-celyn-stone-circle-erwood")
CITES[_LA] = src(
    "Lewis, Topographical Dictionary (1834): Aberedw", "Lewis, Topographical Dictionary (1834): Aberedw",
    "A Topographical Dictionary of Wales, vol. I (London, 1834): ‘Aberedw (Aber-Edwy)’", *_LEWIS,
    "‘ABEREDW (ABER-EDWY), a parish in the hundred of Colwyn, county of Radnor, South Wales, 4½ miles (S. E.) from Builth, containing 344 inhabitants. It derives its name from being situated at the mouth of the river Edwy, which, after flowing through the parish, empties itself into the Wye, the latter river here forming the line of boundary between the counties of Radnor and Brecknock: the Edwy is only a small stream, famous for its trout and eels.’ The church is dedicated to St Cewydd; among the rocks of the Edwy ‘a rude cave, about six feet square, called Llewelyn’s Cave, is said to have been occasionally used as an asylum by that brave, but unfortunate, prince Llewelyn ab Grufydd, the last royal defender of Welsh liberty and independence’.",
    "‘ABEREDW (ABER-EDWY)’, plwyf yng nghantref Colwyn, sir Faesyfed, 4½ milltir (D.Dn.) o Lanfair-ym-Muallt, â 344 o drigolion. Daw ei enw o’i safle wrth aber afon Edw, sydd, ar ôl llifo drwy’r plwyf, yn arllwys i Wy, a Gwy yma’n ffin rhwng siroedd Maesyfed a Brycheiniog: nant fach yn unig yw Edw, enwog am ei brithyll a’i llysywod. Mae’r eglwys wedi’i chysegru i Sant Cewydd; ymhlith creigiau Edw mae ogof arw tua chwe throedfedd sgwâr, a elwir yn Ogof Llywelyn, y dywedir i’r tywysog dewr ond anffodus Llywelyn ap Gruffudd, ‘the last royal defender of Welsh liberty and independence’, ei defnyddio weithiau’n lloches.",
    url=_IA + "topographicaldic11lewi")
CITES[_LD] = src(
    "Lewis, Topographical Dictionary (1834): Disserth", "Lewis, Topographical Dictionary (1834): Diserth",
    "A Topographical Dictionary of Wales, vol. I (London, 1834): ‘Disserth (Diserth)’, Radnorshire", *_LEWIS,
    "‘DISSERTH (DISERTH), a parish in the hundred of Colwyn, county of Radnor, South Wales, 5 miles (N.) from Builth, comprising the townships of Disserth and Tre ’r Coed … and containing 610 inhabitants’; on the banks of the Wye, crossed by the turnpike roads from Builth to Newtown and to Aberystwyth; the surface ‘gently undulating, with the exception of a range of hills called Carneddau, which rise to a considerable height, and command an extensive and interesting prospect’; ‘The Carneddau hills afford good pasturage to numerous flocks of sheep, of which the wool is of very superior quality and highly esteemed’; fairs were held on Hawey common; the church dedicated to St Cewydd, ‘a spacious and venerable structure’ with a lofty tower.",
    "‘DISSERTH (DISERTH)’, plwyf yng nghantref Colwyn, sir Faesyfed, 5 milltir (G.) o Lanfair-ym-Muallt, yn cynnwys trefgorddau Diserth a Thre’r Coed, â 610 o drigolion; ar lannau Gwy, a’r ffyrdd tyrpeg o Lanfair-ym-Muallt i’r Drenewydd ac i Aberystwyth yn ei groesi; y tir yn donnog yn dyner, ac eithrio cadwyn o fryniau o’r enw Carneddau, sy’n codi’n uchel ac yn rhoi golygfa eang a diddorol; mae bryniau’r Carneddau’n borfa dda i ddiadelloedd niferus o ddefaid, a’u gwlân o ansawdd rhagorol ac yn uchel ei barch; cynhelid ffeiriau ar gomin Howy; yr eglwys wedi’i chysegru i Sant Cewydd, adeilad eang a hybarch â thŵr uchel.",
    url=_IA + "topographicaldic11lewi")
CITES[_LB] = src(
    "Lewis, Topographical Dictionary (1834): Llanbadarn Fynydd", "Lewis, Topographical Dictionary (1834): Llanbadarn Fynydd",
    "A Topographical Dictionary of Wales, vol. II (London, 1834): ‘Llanbadarn-Vynydd (Llan-Badarn-Vynydd)’", *_LEWIS,
    "‘LLANBADARN-VYNYDD … a parish in the hundred of Knighton, county of Radnor, South Wales, 10 miles (S.) from Newtown, containing 518 inhabitants’, on the banks of the Ithon, in a mountainous district; ‘The mountains, notwithstanding their appearance of barrenness, afford pasturage to numerous flocks of sheep’; a new inn in the village on the turnpike road from Builth to Newtown; the church dedicated to St Padarn; ‘There is a well called Fynnon Ddewi, or “David’s Well,” the water of which is slightly impregnated with sulphur, and is considered efficacious in the cure of scorbutic complaints.’",
    "‘LLANBADARN-VYNYDD’, plwyf yng nghantref Trefyclo, sir Faesyfed, 10 milltir (D.) o’r Drenewydd, â 518 o drigolion, ar lannau Ieithon, mewn ardal fynyddig; mae’r mynyddoedd, er eu golwg ddiffaith, yn borfa i ddiadelloedd niferus o ddefaid; tafarn newydd yn y pentref ar y ffordd dyrpeg o Lanfair-ym-Muallt i’r Drenewydd; yr eglwys wedi’i chysegru i Sant Padarn; mae ffynnon o’r enw Ffynnon Ddewi, a’i dŵr ychydig yn sylffwraidd, a ystyrir yn effeithiol at wella’r llwg.",
    url=_IA + "topographicaldic12lewi")
CITES[_WD] = src(
    "Williams, History of Radnorshire: Disserth", "Williams, History of Radnorshire: Diserth",
    "The History of Radnorshire, p. 294: Diserth", *_WIL,
    "The parish ‘is divided into two townships, viz., Duserth and Tre ’r Coed, the latter being a woody township, as its name implies’; about 4,000 acres, nearly 3,000 enclosed and cultivated, the rest commons and hills; ‘Relics of antiquity are extremely rare. Neither a tommen, nor a cairn, nor a cromlech, nor a castle, have been discovered’; a farmhouse named Yr-heol, ‘the street, or causeway, through the fold of which the Roman road passed, and of which the course may be traced from the river Wye to the Roman station Magos, or Caerfagu, on the river Ieithon’.",
    "Rhennir y plwyf ‘into two townships, viz., Duserth and Tre ’r Coed, the latter being a woody township, as its name implies’; tua 4,000 erw, bron 3,000 wedi’u cau a’u trin, a’r gweddill yn gomin a bryniau; ‘Relics of antiquity are extremely rare. Neither a tommen, nor a cairn, nor a cromlech, nor a castle, have been discovered’; ffermdy o’r enw Yr Heol, y stryd neu’r sarn, yr âi’r ffordd Rufeinig drwy ei fuarth, a gellir dilyn ei chwrs o afon Gwy at yr orsaf Rufeinig Magos, neu Gaerfagu, ar afon Ieithon.",
    url=_IA + "historyradnorsh00willgoog")
CITES[_WL] = src(
    "Williams, History of Radnorshire: Llanbadarn Fynydd", "Williams, History of Radnorshire: Llanbadarn Fynydd",
    "The History of Radnorshire, pp. 186–188: Llanbadarn Fynydd", *_WIL,
    "‘This mountainous region, forming a chain of natural fortifications …’; Castell y Blaidd; ‘No druidical circles have been met with, nor any relics of antiquity discovered. About a century ago the Welsh language was generally spoken in this parish, and even used in the Divine Service of the Church’; ‘a mineral spring, called Ffynon-Dafydd-y-gof, i.e., the well of David the Smith, who was the discoverer. This water is strongly impregnated with sulphur, and has proved exceedingly efficacious in all cutaneous and scorbutic affections’; the church dedicated to St Padarn.",
    "‘This mountainous region, forming a chain of natural fortifications …’; Castell y Blaidd; ‘No druidical circles have been met with, nor any relics of antiquity discovered. About a century ago the Welsh language was generally spoken in this parish, and even used in the Divine Service of the Church’; ffynnon fwynol o’r enw Ffynnon Dafydd y Gof, ffynnon Dafydd y Gof, a’i darganfu, a’i dŵr yn sylffwraidd iawn ac yn effeithiol dros ben at bob anhwylder ar y croen a’r llwg; yr eglwys wedi’i chysegru i Sant Padarn.",
    url=_IA + "historyradnorsh00willgoog")
CITES[_WC] = src(
    "Williams, History of Radnorshire: Abbey Cwmhir", "Williams, History of Radnorshire: Abaty Cwm-hir",
    "The History of Radnorshire, pp. 231–233: Abbey Cwmhir and the family of Fowler", *_WIL,
    "On a hill north-east of the abbey ‘is a large excavation, out of which has been extracted the stone used in the construction of the old monastery. This has been called Fowler’s Cave’; the lordship of Golon with the manors of Cwmhir and Dolelfeu took in part of the parishes of Llanbadarn Fynydd, Llanbister, Llanddewi Ystradenni, Llananno, Nantmel and St Harmon; before the end of the sixteenth century these lands came to ‘an ancient and a respectable family of the name of Fowler, in the county of Stafford’; Sir Richard Fowler of Abbey Cwmhir high sheriff in 1600 and 1616; Sir Richard Fowler, member for the county from 1714; one moiety of the estate sold about 1760; Sir Hans Fowler died 1 March 1771.",
    "Ar fryn i’r gogledd-ddwyrain o’r abaty mae cloddfa fawr, y codwyd ohoni’r garreg i adeiladu’r hen fynachlog, ‘This has been called Fowler’s Cave’; cymerai arglwyddiaeth Golon gyda maenorau Cwm-hir a Dolelfeu ran o blwyfi Llanbadarn Fynydd, Llanbister, Llanddewi Ystradenni, Llananno, Nantmel a St Harmon; cyn diwedd yr unfed ganrif ar bymtheg daeth y tiroedd hyn i deulu hen a pharchus o’r enw Fowler, o swydd Stafford; Syr Richard Fowler o Abaty Cwm-hir yn siryf yn 1600 ac 1616; Syr Richard Fowler yn aelod dros y sir o 1714; gwerthwyd hanner yr ystad tua 1760; bu farw Syr Hans Fowler ar 1 Mawrth 1771.",
    url=_IA + "historyradnorsh00willgoog")
CITES[_DV] = src(
    "Lewis Davies, Radnorshire (1912)", "Lewis Davies, Radnorshire (1912)",
    "Radnorshire, Cambridge County Geographies (Cambridge University Press, 1912), p. 70", "Lewis Davies; Internet Archive",
    "Lewis Davies; Internet Archive",
    "‘A Shropshire solicitor touring the county in 1744 says of the frequenters of the Disserth feast that “they played very well, but spoke, as almost everyone else did, in the Welsh tongue.” The same thing struck him at Aberedw, for he says, “Against the tower were some of the most active lads I have seen playing at fives. Their language was entirely Welsh”’; Lewis Morris said in 1747 that ‘in all the Radnor Churches divine service was given in Welsh alone’.",
    "Yn ôl Lewis Davies, dywedodd cyfreithiwr o swydd Amwythig a deithiai drwy’r sir yn 1744 am y rhai a fynychai wylmabsant Diserth eu bod yn chwarae’n dda iawn, ond yn siarad, fel bron pawb arall, Gymraeg; trawodd yr un peth ef yn Aberedw, lle chwaraeai rhai o’r llanciau mwyaf heini a welodd erioed bêl-law yn erbyn y tŵr, a’u hiaith yn Gymraeg i gyd; dywedodd Lewis Morris yn 1747 mai yn Gymraeg yn unig y cynhelid y gwasanaeth ym mhob un o eglwysi Maesyfed.",
    url=_IA + "radnorshire00daviuoft")


# ---------- the page ----------
LONG["stone-circles-of-radnor-and-builth"] = _page([
    ("Four stone circles of the Bronze Age share this page, on the hills that rise on either side of the Wye between Builth Wells and the upper Ithon. Cefn Wylfre lies high above Aberedw, Gelli Hill in the parish of Disserth, and Banc y Celyn across the Wye on the Breconshire side, above Erwood. The fourth, Fowler’s Arm Chair, stands far to the north on Banc Du in Llanbadarn Fynydd, 18.5 miles from Cefn Wylfre. Each is a ring of stones on open hill ground, and Cadw dates each probably to the Bronze Age.[[cite:" + _ALL + "]]",
     "Mae pedwar cylch cerrig o’r Oes Efydd yn rhannu’r dudalen hon, ar y bryniau sy’n codi bob ochr i afon Gwy rhwng Llanfair-ym-Muallt a blaenau Ieithon. Mae Cefn Wylfre yn uchel uwchben Aberedw, Gelli Hill ym mhlwyf Diserth, a Banc y Celyn dros afon Gwy ar ochr Brycheiniog, uwchben Erwyd. Saif y pedwerydd, Fowler’s Arm Chair, ymhell i’r gogledd ar Fanc Du yn Llanbadarn Fynydd, 18.5 milltir o Gefn Wylfre. Cylch o feini ar dir agored y bryniau yw pob un, ac mae Cadw yn dyddio pob un i’r Oes Efydd yn ôl pob tebyg.[[cite:" + _ALL + "]]"),
    ("I give them here one at a time, with what Cadw has recorded of each, and with the country round them as the old writers of Radnorshire described it: the gorge of the Edw and the prince who sheltered there, the sheep walks of the Carneddau, the Wye that was once the line between two counties, and the high moors of the Ithon where the Fowlers of Abbey Cwmhir held their lands.[[cite:" + _ALL + "]]",
     "Rwy’n eu rhoi yma fesul un, gyda’r hyn a gofnododd Cadw am bob un, a chyda’r wlad o’u cwmpas fel y disgrifiodd hen awduron Maesyfed hi: ceunant Edw a’r tywysog a gafodd loches yno, rhodfeydd defaid y Carneddau, afon Gwy a fu unwaith yn ffin rhwng dwy sir, a rhosydd uchel Ieithon lle daliai teulu Fowler o Abaty Cwm-hir eu tiroedd.[[cite:" + _ALL + "]]"),
    ("|| Kind | Bronze Age stone circles; a round barrow inside Cefn Wylfre and a cairn beside Fowler’s Arm Chair[[cite:" + _ALL + "]]",
     "|| Math | Cylchoedd cerrig o’r Oes Efydd; crug crwn y tu mewn i Gefn Wylfre a charnedd wrth ymyl Fowler’s Arm Chair[[cite:" + _ALL + "]]"),
    ("|| Monuments | Cefn Wylfre Stone Circle and Round Barrow, Aberedw (RD177); Gelli Hill Stone Circle, Disserth and Trecoed (RD028); Fowler’s Arm Chair Stone Circle and Round Cairns, Banc Du, Llanbadarn Fynydd (RD039); Banc y Celyn Stone Circle, Erwood (BR206)[[cite:" + _ALL + "]]",
     "|| Henebion | Cylch Cerrig a Chrug Crwn Cefn Wylfre, Aberedw (RD177); Cylch Cerrig Gelli Hill, Diserth a Threcoed (RD028); Cylch Cerrig a Charneddau Crwn Fowler’s Arm Chair, Banc Du, Llanbadarn Fynydd (RD039); Cylch Cerrig Banc y Celyn, Erwyd (BR206)[[cite:" + _ALL + "]]"),
    ("|| Where | Hills on both sides of the Wye near Builth Wells, and Banc Du on the upper Ithon, 5 miles north of Abbey Cwmhir[[cite:" + _ALL + "]]",
     "|| Ble | Bryniau bob ochr i afon Gwy ger Llanfair-ym-Muallt, a Banc Du ar Ieithon uchaf, 5 milltir i’r gogledd o Abaty Cwm-hir[[cite:" + _ALL + "]]"),
    ("|| Date | Probably Bronze Age (Cadw)[[cite:" + _ALL + "]]",
     "|| Dyddiad | O’r Oes Efydd yn ôl pob tebyg (Cadw)[[cite:" + _ALL + "]]"),
    ("|| Sizes | Cefn Wylfre 22 m by 20 m; Gelli Hill about 22 m across; Fowler’s Arm Chair about 15 m east to west; Banc y Celyn 18 m across (Cadw)[[cite:" + _ALL + "]]",
     "|| Maint | Cefn Wylfre 22 m wrth 20 m; Gelli Hill tua 22 m ar draws; Fowler’s Arm Chair tua 15 m o’r dwyrain i’r gorllewin; Banc y Celyn 18 m ar draws (Cadw)[[cite:" + _ALL + "]]"),

    ("## Where Are the Four Circles?",
     "## Ble Mae’r Pedwar Cylch?"),
    ("Three of the circles lie close together round Builth Wells. Cefn Wylfre is on the high ground east of the Wye, in the community of Aberedw: Aberedw Castle by the river is 4.6 miles to the west-south-west, Colwyn Castle 2.7 miles to the north-west, and the castle mound at Builth 5.9 miles to the west. Gelli Hill lies 5.3 miles north-north-west of Cefn Wylfre, in the community of Disserth and Trecoed, with Builth Castle 5.6 miles to the south-west.[[cite:" + _CW + "," + _GH + "]]",
     "Mae tri o’r cylchoedd yn agos at ei gilydd o gwmpas Llanfair-ym-Muallt. Mae Cefn Wylfre ar y tir uchel i’r dwyrain o afon Gwy, yng nghymuned Aberedw: mae Castell Aberedw ger yr afon 4.6 milltir i’r gorllewin-de-orllewin, Castell Colwyn 2.7 milltir i’r gogledd-orllewin, a thwmpath y castell yn Llanfair-ym-Muallt 5.9 milltir i’r gorllewin. Mae Gelli Hill 5.3 milltir i’r gogledd-gogledd-orllewin o Gefn Wylfre, yng nghymuned Diserth a Threcoed, a Chastell Llanfair-ym-Muallt 5.6 milltir i’r de-orllewin.[[cite:" + _CW + "," + _GH + "]]"),
    ("Banc y Celyn is across the river, on the Breconshire bank, in the community of Erwood. It lies 6.2 miles west-south-west of Cefn Wylfre and 8.0 miles south-south-west of Gelli Hill, only 1.7 miles from Aberedw Castle on the far bank and 3.0 miles south of Builth Castle. Fowler’s Arm Chair stands apart, on Banc Du in the parish of Llanbadarn Fynydd, 13.3 miles north-north-west of Gelli Hill and 5.0 miles north of Abbey Cwmhir.[[cite:" + _BC + "," + _FA + "]]",
     "Mae Banc y Celyn dros yr afon, ar lan Brycheiniog, yng nghymuned Erwyd. Mae 6.2 milltir i’r gorllewin-de-orllewin o Gefn Wylfre ac 8.0 milltir i’r de-de-orllewin o Gelli Hill, dim ond 1.7 milltir o Gastell Aberedw ar y lan arall a 3.0 milltir i’r de o Gastell Llanfair-ym-Muallt. Saif Fowler’s Arm Chair ar ei ben ei hun, ar Fanc Du ym mhlwyf Llanbadarn Fynydd, 13.3 milltir i’r gogledd-gogledd-orllewin o Gelli Hill a 5.0 milltir i’r gogledd o Abaty Cwm-hir.[[cite:" + _BC + "," + _FA + "]]"),
    ("The names on the map are mostly plain Cymraeg (Welsh). Cefn is a ridge or back of a hill. Gelli is celli, a grove, in the soft form it often takes in place names. Banc is a bank or hill, celyn is holly, and Banc y Celyn is the hill of the holly; Banc Du is the black hill. Only the Arm Chair carries a wholly English name.",
     "Cymraeg plaen yw’r rhan fwyaf o’r enwau ar y map. Cefn yw crib neu gefn bryn. Celli yw gelli, sef llwyn o goed, yn y ffurf dreigledig a gymer yn aml mewn enwau lleoedd. Bryn neu lethr yw banc, a celyn yw’r pren celyn, felly bryn y celyn yw Banc y Celyn; y bryn du yw Banc Du. Dim ond y Gadair sy’n dwyn enw cwbl Saesneg."),

    ("## Who Raised the Circles?",
     "## Pwy a Gododd y Cylchoedd?"),
    ("Cadw dates all four circles probably to the Bronze Age. For the round barrows of Cae-glas Hill in Llanbister, Cadw gives that age as about 2300 to 800 BC. Farming had come to Wales about 6,000 years ago, when the first farmers cleared the woodland with axes and fire; the builders of the circles came long after them.[[cite:" + _ALL + "," + _CG + "," + _AF + "]]",
     "Mae Cadw yn dyddio’r pedwar cylch i’r Oes Efydd yn ôl pob tebyg. Ar gyfer crugiau crwn Bryn Cae-glas yn Llanbister, mae Cadw yn rhoi’r oes honno fel tua 2300 i 800 CC. Roedd ffermio wedi dod i Gymru tua 6,000 o flynyddoedd yn ôl, pan gliriodd y ffermwyr cyntaf y coed â bwyeill a thân; daeth adeiladwyr y cylchoedd ymhell ar eu hôl.[[cite:" + _ALL + "," + _CG + "," + _AF + "]]"),
    ("The people of the Bronze Age left their mark on these hills in rings of stone and in round mounds of earth and stone over their dead. Two of the four circles keep such a mound with them: a round barrow inside the ring of Cefn Wylfre, and a cairn beside the Arm Chair on Banc Du. The circles were raised on the open hill, on a spur, a col or the end of a ridge, and they are still there to be read.[[cite:" + _CW + "," + _FA + "," + _GH + "," + _BC + "]]",
     "Gadawodd pobl yr Oes Efydd eu hôl ar y bryniau hyn mewn cylchoedd o gerrig ac mewn twmpathau crwn o bridd a cherrig dros eu meirw. Mae dau o’r pedwar cylch yn cadw twmpath o’r fath gyda hwy: crug crwn y tu mewn i gylch Cefn Wylfre, a charnedd wrth ymyl y Gadair ar Fanc Du. Codwyd y cylchoedd ar y bryn agored, ar sbardun, mewn bwlch neu ar ben crib, ac maent yno o hyd i’w darllen.[[cite:" + _CW + "," + _FA + "," + _GH + "," + _BC + "]]"),

    ("## What Is on Cefn Wylfre?",
     "## Beth Sydd ar Gefn Wylfre?"),
    ("Cadw records a ring of twelve stones on Cefn Wylfre. Eleven are slabs of shale, the rock of these hills, and the twelfth is a glacial erratic, a boulder brought to the hill by the ice long before any people came. The ring is not quite round but ovoid, 22 metres one way and 20 metres the other.[[cite:" + _CW + "]]",
     "Mae Cadw yn cofnodi cylch o ddeuddeg maen ar Gefn Wylfre. Mae un ar ddeg yn slabiau o siâl, craig y bryniau hyn, a’r deuddegfed yn faen dyfod rhewlifol, clogfaen a gludwyd i’r bryn gan yr iâ ymhell cyn i unrhyw bobl ddod. Nid yw’r cylch yn hollol grwn ond yn hirgrwn, 22 metr un ffordd ac 20 metr y ffordd arall.[[cite:" + _CW + "]]"),
    ("The stones are set low. Their tips mostly stand no higher than 0.2 metres above the turf, so that the ring lies close to the ground. Inside it is a round barrow, 7.5 metres across and 0.3 metres high, and round the barrow runs a shallow ditch up to 1.5 metres wide.[[cite:" + _CW + "]]",
     "Mae’r meini’n isel. Nid yw eu blaenau gan mwyaf yn codi’n uwch na 0.2 metr uwchben y dywarchen, fel bod y cylch yn gorwedd yn agos at y ddaear. Y tu mewn iddo mae crug crwn, 7.5 metr ar draws a 0.3 metr o uchder, ac o gwmpas y crug mae ffos fas hyd at 1.5 metr o led.[[cite:" + _CW + "]]"),
    ("So Cefn Wylfre is two monuments in one: a ring of stones, and a burial mound with its own ditch at its heart. The builders chose eleven slabs of the local shale and one great stone that the ice had left, and set them round the mound in an oval.[[cite:" + _CW + "]]",
     "Felly mae Cefn Wylfre yn ddwy heneb mewn un: cylch o feini, a chrug claddu â’i ffos ei hun yn ei ganol. Dewisodd yr adeiladwyr un slab ar ddeg o’r siâl lleol ac un maen mawr a adawyd gan yr iâ, a’u gosod o gwmpas y crug mewn hirgylch.[[cite:" + _CW + "]]"),

    ("## Aberedw Below the Hill",
     "## Aberedw islaw’r Bryn",),
    ("Below Cefn Wylfre lies the parish of Aberedw. Samuel Lewis, in 1834, set it 4½ miles south-east of Builth, with 344 inhabitants. It takes its name from the mouth of the Edw, which flows through the parish into the Wye, and the Wye there formed ‘the line of boundary between the counties of Radnor and Brecknock’. The Edw, he wrote, ‘is only a small stream, famous for its trout and eels’. The church is dedicated to St Cewydd.[[cite:" + _LA + "]]",
     "Islaw Cefn Wylfre mae plwyf Aberedw. Gosododd Samuel Lewis ef, yn 1834, 4½ milltir i’r de-ddwyrain o Lanfair-ym-Muallt, â 344 o drigolion. Mae’n cymryd ei enw o aber afon Edw, sy’n llifo drwy’r plwyf i afon Gwy, ac yno roedd Gwy yn ffin rhwng siroedd Maesyfed a Brycheiniog. Nant fach yn unig yw Edw, ysgrifennodd, ond enwog am ei brithyll a’i llysywod. Mae’r eglwys wedi’i chysegru i Sant Cewydd.[[cite:" + _LA + "]]"),
    ("Cewydd is also the saint of Disserth, the parish of Gelli Hill. He is the rain saint of Wales: in many parts of the south his day, 15 July, was called Dygwyl Gewydd, and it was believed that if it rained that day it would rain for forty days together.[[cite:" + _CE + "]]",
     "Cewydd hefyd yw sant Diserth, plwyf Gelli Hill. Ef yw sant y glaw yng Nghymru: mewn llawer rhan o’r De gelwid ei ddydd, 15 Gorffennaf, yn Ddygwyl Gewydd, a chredid pe bai’n bwrw y diwrnod hwnnw y byddai’n bwrw am ddeugain diwrnod gyda’i gilydd.[[cite:" + _CE + "]]"),
    ("Aberedw belongs above all to Llywelyn ap Gruffudd. Among the rocks of the Edw, Lewis wrote, a rough cave about six feet square, ‘called Llewelyn’s Cave, is said to have been occasionally used as an asylum by that brave, but unfortunate, prince Llewelyn ab Grufydd, the last royal defender of Welsh liberty and independence’. Jonathan Williams wrote down what the parish said: that in this cave the prince hid from those who hunted him and waited for help from the south, and that here ‘he was betrayed by the blacksmith, who recognized the horse he was employed to shoe’.[[cite:" + _LA + "," + _WA + "]]",
     "Perthyn Aberedw yn anad dim i Lywelyn ap Gruffudd. Ymhlith creigiau Edw, ysgrifennodd Lewis, mae ogof arw tua chwe throedfedd sgwâr, a elwir yn Ogof Llywelyn, y dywedir i’r tywysog dewr Llywelyn ap Gruffudd, ‘the last royal defender of Welsh liberty and independence’, ei defnyddio weithiau’n lloches. Cofnododd Jonathan Williams yr hyn a ddywedai’r plwyf: i’r tywysog guddio yn yr ogof hon rhag y rhai a’i hela, gan aros am gymorth o’r De, ac iddo gael ei fradychu yma gan y gof a adnabu’r ceffyl y gofynnwyd iddo ei bedoli.[[cite:" + _LA + "," + _WA + "]]"),
    ("The whole story of the prince’s last days, and of the castle by the Wye, is told on the page for Aberedw Castle. The people of the parish kept their own tongue long after. Lewis Davies, in his book on Radnorshire of 1912, gave the words of a Shropshire solicitor who toured the county in 1744 and saw lads playing fives against the tower of Aberedw church: ‘Their language was entirely Welsh’.[[cite:" + _DV + "]]",
     "Adroddir holl hanes dyddiau olaf y tywysog, a hanes y castell ger afon Gwy, ar dudalen Castell Aberedw. Cadwodd pobl y plwyf eu hiaith eu hunain am amser hir wedyn. Rhoddodd Lewis Davies, yn ei lyfr ar Faesyfed yn 1912, eiriau cyfreithiwr o swydd Amwythig a deithiodd drwy’r sir yn 1744 ac a welodd lanciau’n chwarae pêl-law yn erbyn tŵr eglwys Aberedw. Yn ei eiriau ef, ‘Their language was entirely Welsh’.[[cite:" + _DV + "]]"),

    ("## What Is on Gelli Hill?",
     "## Beth Sydd ar Gelli Hill?"),
    ("The circle on Gelli Hill lies in a low col on a plateau, a dip in the high ground. Cadw records a ring about 22 metres across, with eight stones visible and apparently still where they were set. Four stand on the south side, three on the north and one on the west. The tallest is 0.65 metres high.[[cite:" + _GH + "]]",
     "Mae’r cylch ar Gelli Hill mewn bwlch isel ar lwyfandir, pant yn y tir uchel. Mae Cadw yn cofnodi cylch tua 22 metr ar draws, ag wyth maen i’w gweld ac, yn ôl pob golwg, yn dal yn y man lle’u gosodwyd. Saif pedwar ar yr ochr ddeheuol, tri ar y gogledd ac un ar y gorllewin. Mae’r talaf yn 0.65 metr o uchder.[[cite:" + _GH + "]]"),
    ("!! mon-gelli-hill", "!! mon-gelli-hill"),
    ("Inside the ring, on the south-west, lies a large flat slab. On the south-west there is a suggestion of an embankment, and on the east there may be holes where stones once stood. The ring of Gelli Hill is a little wider than Cefn Wylfre, and its stones stand a little taller.[[cite:" + _GH + "," + _CW + "]]",
     "Y tu mewn i’r cylch, ar y de-orllewin, mae slab mawr gwastad. Ar y de-orllewin mae awgrym o glawdd, ac ar y dwyrain efallai fod tyllau lle safai meini unwaith. Mae cylch Gelli Hill ychydig yn lletach na Chefn Wylfre, a’i feini’n sefyll ychydig yn dalach.[[cite:" + _GH + "," + _CW + "]]"),
    ("The site’s page on the ley lines of Wales follows a line from the hills of Elenydd that runs past the barrow on Gelli Hill. Below the hill, Cefnllys Castle is 1.9 miles to the north-north-west, Castell Collen, the Roman fort on the Ithon, 3.7 miles to the north-west, and Colwyn Castle 2.8 miles to the south-south-east.[[cite:" + _GH + "]]",
     "Mae tudalen y wefan ar linellau ley Cymru yn dilyn llinell o fryniau Elenydd sy’n rhedeg heibio i’r crug ar Gelli Hill. Islaw’r bryn, mae Castell Cefnllys 1.9 milltir i’r gogledd-gogledd-orllewin, Castell Collen, y gaer Rufeinig ar Ieithon, 3.7 milltir i’r gogledd-orllewin, a Chastell Colwyn 2.8 milltir i’r de-de-ddwyrain.[[cite:" + _GH + "]]"),

    ("## The Parish of Disserth",
     "## Plwyf Diserth"),
    ("Lewis set Disserth five miles north of Builth, on the banks of the Wye, with 610 inhabitants in its two townships, Disserth and Tre’r Coed. Williams explained the second name: Tre’r Coed was ‘a woody township, as its name implies’. That is the Trecoed of the community’s name today. The turnpike roads from Builth to Newtown and to Aberystwyth crossed the parish.[[cite:" + _LD + "," + _WD + "]]",
     "Gosododd Lewis Diserth bum milltir i’r gogledd o Lanfair-ym-Muallt, ar lannau Gwy, â 610 o drigolion yn ei dwy drefgordd, Diserth a Thre’r Coed. Esboniodd Williams yr ail enw: roedd Tre’r Coed yn drefgordd goediog, fel y dywed ei henw. Dyna Drecoed yn enw’r gymuned heddiw. Croesai’r ffyrdd tyrpeg o Lanfair-ym-Muallt i’r Drenewydd ac i Aberystwyth y plwyf.[[cite:" + _LD + "," + _WD + "]]"),
    ("The land, Lewis wrote, was gently undulating, ‘with the exception of a range of hills called Carneddau, which rise to a considerable height, and command an extensive and interesting prospect’ over north Breconshire and much of Radnorshire. ‘The Carneddau hills afford good pasturage to numerous flocks of sheep, of which the wool is of very superior quality and highly esteemed.’ Fairs for livestock were held on Hawey common.[[cite:" + _LD + "]]",
     "Roedd y tir, ysgrifennodd Lewis, yn donnog yn dyner, ac eithrio cadwyn o fryniau o’r enw Carneddau, sy’n codi’n uchel ac yn rhoi golygfa eang a diddorol dros ogledd Brycheiniog a llawer o Faesyfed. Roedd bryniau’r Carneddau’n borfa dda i ddiadelloedd niferus o ddefaid, a’u gwlân, meddai, o ansawdd rhagorol ac yn uchel ei barch. Cynhelid ffeiriau anifeiliaid ar gomin Howy.[[cite:" + _LD + "]]"),
    ("Williams, writing about 1818, found the parish thin in old remains: ‘Neither a tommen, nor a cairn, nor a cromlech, nor a castle, have been discovered.’ His account names no circle. But he knew the old road. At the farmhouse called Yr-heol, ‘the street, or causeway’, the Roman road passed through the fold, and its course could be traced from the Wye to the Roman station on the Ithon.[[cite:" + _WD + "]]",
     "Cafodd Williams, yn ysgrifennu tua 1818, y plwyf yn brin o hen olion: ni chafwyd, meddai, na thomen, na charnedd, na chromlech, na chastell yno. Nid yw ei hanes yn enwi unrhyw gylch. Ond fe wyddai am yr hen ffordd. Yn y ffermdy o’r enw Yr Heol, y stryd neu’r sarn, âi’r ffordd Rufeinig drwy’r buarth, a gellid dilyn ei chwrs o afon Gwy at yr orsaf Rufeinig ar Ieithon.[[cite:" + _WD + "]]"),
    ("Disserth kept its Cymraeg as Aberedw did. Lewis Davies gave the words of the same traveller of 1744 on those who came to the Disserth feast: ‘they played very well, but spoke, as almost everyone else did, in the Welsh tongue.’ In 1747, Davies added, Lewis Morris said that ‘in all the Radnor Churches divine service was given in Welsh alone’.[[cite:" + _DV + "]]",
     "Cadwodd Diserth ei Chymraeg fel y gwnaeth Aberedw. Rhoddodd Lewis Davies eiriau’r un teithiwr yn 1744 am y rhai a ddaeth i wylmabsant Diserth: roeddent yn chwarae’n dda iawn, meddai, ond yn siarad, fel bron pawb arall, Gymraeg. Yn 1747, ychwanegodd Davies, dywedodd Lewis Morris mai yn Gymraeg yn unig y cynhelid y gwasanaeth ym mhob un o eglwysi Maesyfed.[[cite:" + _DV + "]]"),

    ("## What Is on Banc y Celyn?",
     "## Beth Sydd ar Fanc y Celyn?"),
    ("Across the Wye, Banc y Celyn stands on a slight spur running east and west on open moorland above the river. Cadw records a circle 18 metres across, made of 24 stones. Nine of them are visible above the ground, and from the spacing of the ring Cadw reckons that two more are missing. The visible stones are no more than 0.6 metres high.[[cite:" + _BC + "]]",
     "Dros afon Gwy, saif Banc y Celyn ar sbardun bach sy’n rhedeg o’r dwyrain i’r gorllewin ar rostir agored uwchben yr afon. Mae Cadw yn cofnodi cylch 18 metr ar draws, wedi’i wneud o 24 maen. Mae naw ohonynt i’w gweld uwchben y ddaear, ac o’r bylchau yn y cylch mae Cadw yn cyfrif bod dau arall ar goll. Nid yw’r meini gweladwy’n uwch na 0.6 metr.[[cite:" + _BC + "]]"),
    ("!! mon-banc-y-celyn", "!! mon-banc-y-celyn"),
    ("On the east side of the ring two slabs are set at right angles, with a low slab between them. Cadw reads them as a portal, an entrance into the circle. Banc y Celyn is the smallest of the three rings near Builth, but it holds the most stones, set close together round its edge.[[cite:" + _BC + "," + _CW + "," + _GH + "]]",
     "Ar ochr ddwyreiniol y cylch mae dau slab ar ongl sgwâr, â slab isel rhyngddynt. Mae Cadw yn eu darllen fel porth, mynedfa i’r cylch. Banc y Celyn yw’r lleiaf o’r tri chylch ger Llanfair-ym-Muallt, ond mae’n dal y nifer mwyaf o feini, wedi’u gosod yn agos at ei gilydd o gwmpas ei ymyl.[[cite:" + _BC + "," + _CW + "," + _GH + "]]"),

    ("## Between Aberedw and Builth",
     "## Rhwng Aberedw a Llanfair-ym-Muallt"),
    ("Banc y Celyn stands above the stretch of the Wye between Aberedw and Builth, the road of Llywelyn’s last journey. It lies 1.7 miles from Aberedw Castle and 3.0 miles south of Builth. The river below was the boundary between Breconshire and Radnorshire; today both banks are in Powys.[[cite:" + _BC + "," + _WY + "]]",
     "Saif Banc y Celyn uwchben y darn o afon Gwy rhwng Aberedw a Llanfair-ym-Muallt, ffordd taith olaf Llywelyn. Mae 1.7 milltir o Gastell Aberedw a 3.0 milltir i’r de o Lanfair-ym-Muallt. Yr afon islaw oedd y ffin rhwng Brycheiniog a Maesyfed; heddiw mae’r ddwy lan ym Mhowys.[[cite:" + _BC + "," + _WY + "]]"),
    ("Theophilus Jones, the historian of Brecknock, told how the prince came to Aberedwy, three miles below Builth, expecting to meet friends, and how a force from Herefordshire, told of his road by some of the people of the country, almost surrounded him. He rode for Builth and broke down the bridge behind him, but the garrison of Builth castle, ‘awed by the approach of Mortimer, refused to treat with or support him’.[[cite:" + _TJ + "]]",
     "Adroddodd Theophilus Jones, hanesydd Brycheiniog, sut y daeth y tywysog i Aberedw, dair milltir islaw Llanfair-ym-Muallt, gan ddisgwyl cwrdd â chyfeillion, a sut y bu i lu o swydd Henffordd, wedi clywed ei ffordd gan rai o bobl y wlad, bron â chau amdano. Marchogodd am Lanfair-ym-Muallt a thorri’r bont i lawr y tu ôl iddo, ond gwrthododd garsiwn castell Llanfair-ym-Muallt, wedi’u brawychu gan ddynesiad Mortimer, drafod ag ef na’i gynnal.[[cite:" + _TJ + "]]"),
    ("Jones believed that the saying which ‘has stuck by them ever since’ began then: Bradwyr Aberedwy, Bradwyr Buallt, the traitors of Aberedw, the traitors of Builth. The ring of Banc y Celyn lies on the hill above the river between those two places, and the Bronze Age people who set its stones had raised it thousands of years before.[[cite:" + _TJ + "," + _BC + "]]",
     "Credai Jones mai bryd hynny y dechreuodd y dywediad sydd wedi glynu wrthynt byth er hynny: Bradwyr Aberedw, Bradwyr Buallt. Mae cylch Banc y Celyn ar y bryn uwchben yr afon rhwng y ddau le hynny, a’i godi filoedd o flynyddoedd ynghynt gan bobl yr Oes Efydd a osododd ei feini.[[cite:" + _TJ + "," + _BC + "]]"),

    ("## What Is Fowler’s Arm Chair?",
     "## Beth Yw Fowler’s Arm Chair?"),
    ("Far to the north, Fowler’s Arm Chair stands at the southern end of an upland ridge on Banc Du, close to a trackway. The Arm Chair itself is one upright stone, about 1.2 metres by 0.9 metres by 0.6 metres, set off the centre of a stone circle. From air photographs the circle measures about 15 metres east to west, and more from north to south.[[cite:" + _FA + "]]",
     "Ymhell i’r gogledd, saif Fowler’s Arm Chair ym mhen deheuol crib ucheldir ar Fanc Du, yn agos at lwybr. Un maen unionsyth yw’r Gadair ei hun, tua 1.2 metr wrth 0.9 metr wrth 0.6 metr, wedi’i osod oddi ar ganol cylch cerrig. O awyrluniau mae’r cylch yn mesur tua 15 metr o’r dwyrain i’r gorllewin, a mwy o’r gogledd i’r de.[[cite:" + _FA + "]]"),
    ("Three stones of the ring, all to the east of the Arm Chair, still stand to any height, and earlier accounts described up to nine. About 15 metres to the south-west is a cairn about 13 metres across and 0.4 metres high. Three kerb stones mark its edge on the north-east and one on the south. Its surface stones were disturbed in the 1990s, but its lower levels are intact.[[cite:" + _FA + "]]",
     "Mae tri maen o’r cylch, pob un i’r dwyrain o’r Gadair, yn dal i sefyll i unrhyw uchder, a disgrifiodd hanesion cynharach hyd at naw. Tua 15 metr i’r de-orllewin mae carnedd tua 13 metr ar draws a 0.4 metr o uchder. Mae tri maen cwrb yn nodi ei hymyl ar y gogledd-ddwyrain ac un ar y de. Tarfwyd ar ei cherrig wyneb yn y 1990au, ond mae ei haenau isaf yn gyfan.[[cite:" + _FA + "]]"),
    ("The Arm Chair is the only stone on this page with a name of its own. The ring round it and the cairn beside it make one group on the end of the ridge.[[cite:" + _FA + "," + _ALL + "]]",
     "Y Gadair yw’r unig faen ar y dudalen hon ag enw ei hun. Mae’r cylch o’i chwmpas a’r garnedd wrth ei hymyl yn gwneud un grŵp ar ben y grib.[[cite:" + _FA + "," + _ALL + "]]"),

    ("## The Parish of Llanbadarn Fynydd",
     "## Plwyf Llanbadarn Fynydd"),
    ("Lewis set Llanbadarn Fynydd ten miles south of Newtown, on the banks of the Ithon, ‘in a mountainous district’, with 518 inhabitants. ‘The mountains,’ he wrote, ‘notwithstanding their appearance of barrenness, afford pasturage to numerous flocks of sheep.’ A new inn stood in the village on the turnpike road from Builth to Newtown, and the church was dedicated to St Padarn.[[cite:" + _LB + "]]",
     "Gosododd Lewis Lanbadarn Fynydd ddeg milltir i’r de o’r Drenewydd, ar lannau Ieithon, mewn ardal fynyddig, â 518 o drigolion. Roedd y mynyddoedd, ysgrifennodd, er eu golwg ddiffaith, yn borfa i ddiadelloedd niferus o ddefaid. Safai tafarn newydd yn y pentref ar y ffordd dyrpeg o Lanfair-ym-Muallt i’r Drenewydd, ac roedd yr eglwys wedi’i chysegru i Sant Padarn.[[cite:" + _LB + "]]"),
    ("The parish had its healing well. Lewis called it Ffynnon Ddewi, ‘David’s Well’, slightly sulphurous and ‘considered efficacious in the cure of scorbutic complaints’. Williams named a spring of the parish Ffynon Dafydd y Gof, ‘the well of David the Smith, who was the discoverer’, its water strongly sulphurous and ‘exceedingly efficacious in all cutaneous and scorbutic affections’.[[cite:" + _LB + "," + _WL + "]]",
     "Roedd gan y plwyf ei ffynnon iacháu. Ffynnon Ddewi y galwodd Lewis hi, ychydig yn sylffwraidd ac yn effeithiol, meddai, at wella’r llwg. Enwodd Williams ffynnon yn y plwyf yn Ffynnon Dafydd y Gof, ffynnon Dafydd y Gof, a’i darganfu, a’i dŵr yn sylffwraidd iawn ac yn effeithiol dros ben, meddai, at bob anhwylder ar y croen a’r llwg.[[cite:" + _LB + "," + _WL + "]]"),
    ("Williams, about 1818, wrote of this parish that ‘No druidical circles have been met with’. The ring on Banc Du is known from the accounts that came after him, which described up to nine of its stones. He also left a proud line on the parish’s speech: ‘About a century ago the Welsh language was generally spoken in this parish, and even used in the Divine Service of the Church.’[[cite:" + _WL + "," + _FA + "]]",
     "Ysgrifennodd Williams, tua 1818, am y plwyf hwn na chafwyd yno, meddai, ‘druidical circles’. Mae’r cylch ar Fanc Du yn hysbys o’r hanesion a ddaeth ar ei ôl, a ddisgrifiodd hyd at naw o’i feini. Gadawodd hefyd linell falch am iaith y plwyf. Yn ei eiriau ef, ‘About a century ago the Welsh language was generally spoken in this parish, and even used in the Divine Service of the Church.’[[cite:" + _WL + "," + _FA + "]]"),
    ("Castell y Blaidd, which Williams called ‘the castle of Blaidd, the original proprietor’, stands in the same parish, 5.2 miles east of the Arm Chair.[[cite:" + _BL + "]]",
     "Saif Castell y Blaidd, castell Blaidd, perchennog cyntaf y tir yn ôl Williams, yn yr un plwyf, 5.2 milltir i’r dwyrain o’r Gadair.[[cite:" + _BL + "]]"),

    ("## Who Was Fowler?",
     "## Pwy Oedd Fowler?"),
    ("No source I have read says who the Fowler of the Arm Chair was. But the name was a great one in these hills. Jonathan Williams wrote that the lands of Abbey Cwmhir, 5.0 miles to the south, with the lordship of Golon and its manors, took in part of the parishes of Llanbadarn Fynydd, Llanbister, Llanddewi Ystradenni, Llananno, Nantmel and St Harmon. Before the end of the sixteenth century they came to ‘an ancient and a respectable family of the name of Fowler, in the county of Stafford’.[[cite:" + _WC + "," + _FA + "]]",
     "Nid yw’r un ffynhonnell a ddarllenais yn dweud pwy oedd y Fowler a roddodd ei enw i’r Gadair. Ond roedd yr enw’n un mawr yn y bryniau hyn. Ysgrifennodd Jonathan Williams fod tiroedd Abaty Cwm-hir, 5.0 milltir i’r de, gydag arglwyddiaeth Golon a’i maenorau, yn cymryd rhan o blwyfi Llanbadarn Fynydd, Llanbister, Llanddewi Ystradenni, Llananno, Nantmel a St Harmon. Cyn diwedd yr unfed ganrif ar bymtheg daethant i deulu hen a pharchus o’r enw Fowler, o swydd Stafford.[[cite:" + _WC + "," + _FA + "]]"),
    ("Sir Richard Fowler of Abbey Cwmhir was high sheriff of Radnorshire in 1600 and again in 1616, and another Sir Richard Fowler sat for the county in Parliament from 1714. About 1760 half the estate was sold, and Sir Hans Fowler died on 1 March 1771, leaving no male heir. On a hill north-east of the abbey, Williams added, the great quarry from which the stone of the monastery had been cut ‘has been called Fowler’s Cave’.[[cite:" + _WC + "]]",
     "Bu Syr Richard Fowler o Abaty Cwm-hir yn siryf Maesyfed yn 1600 ac eto yn 1616, ac eisteddodd Syr Richard Fowler arall dros y sir yn y Senedd o 1714. Tua 1760 gwerthwyd hanner yr ystad, a bu farw Syr Hans Fowler ar 1 Mawrth 1771, heb etifedd gwryw. Ar fryn i’r gogledd-ddwyrain o’r abaty, ychwanegodd Williams, gelwid y chwarel fawr y torrwyd carreg y fynachlog ohoni yn Fowler’s Cave.[[cite:" + _WC + "]]"),
    ("So the Fowlers left their name on a cave by the abbey and held land in the parish where the Arm Chair stands. The stone itself is far older than any of them: Cadw places it, with its ring and its cairn, probably in the Bronze Age.[[cite:" + _WC + "," + _FA + "]]",
     "Felly gadawodd teulu Fowler eu henw ar ogof ger yr abaty a dal tir yn y plwyf lle saif y Gadair. Mae’r maen ei hun yn llawer hŷn na’r un ohonynt: mae Cadw yn ei osod, gyda’i gylch a’i garnedd, yn yr Oes Efydd yn ôl pob tebyg.[[cite:" + _WC + "," + _FA + "]]"),

    ("## The Stone Circles of Radnorshire and Beyond",
     "## Cylchoedd Cerrig Maesyfed a Thu Hwnt"),
    ("These four are not alone. In Elfael, near the source of the Glasnant in the community of Painscastle, the Six Stones circle lies on a natural platform in a valley bottom, roughly egg-shaped, about 27.5 metres by 23.5 metres; a survey of 1986 found up to 23 stones there, seven of them buried under the turf. By Old Radnor the Four Stones, four great stones in a rough square, date from the late Neolithic or the early Bronze Age. Both are told on the site’s page on the bronze tools of Radnorshire.[[cite:" + _SS + "," + _FS + "]]",
     "Nid yw’r pedwar hyn ar eu pennau eu hunain. Yn Elfael, ger tarddiad y Glasnant yng nghymuned Castell-paen, mae cylch y Chwe Charreg ar lwyfan naturiol yng ngwaelod dyffryn, siâp wy fwy neu lai, tua 27.5 metr wrth 23.5 metr; cafodd arolwg yn 1986 hyd at 23 o feini yno, saith ohonynt wedi’u claddu dan y dywarchen. Ger Pencraig saif y Pedwar Maen, pedwar maen mawr mewn sgwâr garw, o ddiwedd y cyfnod Neolithig neu ddechrau’r Oes Efydd. Adroddir hanes y ddau ar dudalen y wefan ar offer efydd Maesyfed.[[cite:" + _SS + "," + _FS + "]]"),
    ("To the south-west, Cerrig Duon lies 20.2 miles from Banc y Celyn, and further west lie Gors Fawr in Pembrokeshire and the ring of Meini Gwyr in Carmarthenshire, each with its own page. To the north, the circles of Llanbrynmair and Llyn y Tarw in Montgomeryshire and the circles of the Ceredigion hills are told on their own two pages. Together they show how widely the people of the Bronze Age set their rings of stone across the uplands of Wales.[[cite:" + _BC + "]]",
     "I’r de-orllewin, mae Cerrig Duon 20.2 milltir o Fanc y Celyn, ac ymhellach i’r gorllewin mae Gors Fawr yn Sir Benfro a chylch Meini Gwŷr yn Sir Gaerfyrddin, pob un â’i dudalen ei hun. I’r gogledd, adroddir hanes cylchoedd Llanbryn-mair a Llyn y Tarw yn Sir Drefaldwyn a chylchoedd bryniau Ceredigion ar eu dwy dudalen eu hunain. Gyda’i gilydd maent yn dangos mor eang y gosododd pobl yr Oes Efydd eu cylchoedd cerrig ar draws ucheldir Cymru.[[cite:" + _BC + "]]"),

    ("## What Do the Four Rings Tell?",
     "## Beth Mae’r Pedwar Cylch yn ei Ddweud?"),
    ("Each ring has its own shape. Cefn Wylfre is an oval of twelve low stones round a barrow with its own ditch, eleven of shale and one carried there by the ice. Gelli Hill is a ring of eight standing stones in a col, with a great flat slab within. Banc y Celyn is the smallest and the most closely set, 24 stones round a ring 18 metres across, with a portal on its east side. Fowler’s Arm Chair is one tall stone in a ring, with a kerbed cairn beside it on the end of its ridge.[[cite:" + _ALL + "]]",
     "Mae gan bob cylch ei siâp ei hun. Hirgylch o ddeuddeg maen isel o gwmpas crug â’i ffos ei hun yw Cefn Wylfre, un ar ddeg o siâl ac un a gludwyd yno gan yr iâ. Cylch o wyth maen ar eu sefyll mewn bwlch yw Gelli Hill, â slab mawr gwastad oddi mewn. Banc y Celyn yw’r lleiaf a’r un â’r meini agosaf at ei gilydd, 24 maen o gwmpas cylch 18 metr ar draws, â phorth ar ei ochr ddwyreiniol. Un maen tal mewn cylch yw Fowler’s Arm Chair, â charnedd â chwrb wrth ei ochr ar ben ei grib.[[cite:" + _ALL + "]]"),
    ("Around them, later ages wrote their own history on the same hills: the saint of the rain at Aberedw and Disserth, the Roman road to the Ithon, the cave and the castle of Llywelyn ap Gruffudd, the sheep walks of the Carneddau, the Welsh-speaking lads at play against a church tower in 1744, and the Fowlers of Abbey Cwmhir. The stone circles were already ancient when all of that began. They were raised long before any of it, by the people who lived on these hills in the Bronze Age, and they still stand on the open ground of Radnorshire and Builth where the Bronze Age builders set them.[[cite:" + _ALL + "," + _CE + "," + _WD + "," + _LA + "," + _DV + "," + _WC + "]]",
     "O’u cwmpas, ysgrifennodd oesoedd diweddarach eu hanes eu hunain ar yr un bryniau: sant y glaw yn Aberedw a Diserth, y ffordd Rufeinig at Ieithon, ogof a chastell Llywelyn ap Gruffudd, rhodfeydd defaid y Carneddau, y llanciau Cymraeg yn chwarae yn erbyn tŵr eglwys yn 1744, a theulu Fowler o Abaty Cwm-hir. Roedd y cylchoedd cerrig eisoes yn hen pan ddechreuodd hynny i gyd. Fe’u codwyd ymhell cyn hynny, gan y bobl a fu’n byw ar y bryniau hyn yn yr Oes Efydd, ac maent yn sefyll o hyd ar dir agored Maesyfed a Buellt lle gosododd adeiladwyr yr Oes Efydd hwy.[[cite:" + _ALL + "," + _CE + "," + _WD + "," + _LA + "," + _DV + "," + _WC + "]]"),

    ("-> place-aberedw-castle.html | Aberedw Castle and the Last Days of Llywelyn",
     "-> place-aberedw-castle.html | Castell Aberedw a Dyddiau Olaf Llywelyn"),
    ("-> place-saith-maen-and-the-standing-stones-of-llanafanfawr.html | Saith Maen and the Standing Stones of Llanafanfawr",
     "-> place-saith-maen-and-the-standing-stones-of-llanafanfawr.html | Saith Maen a Meini Hirion Llanafan Fawr"),
    ("-> place-maen-serth-and-the-stone-rows-of-rhayader.html | Maen Serth and the Stone Rows of Rhayader",
     "-> place-maen-serth-and-the-stone-rows-of-rhayader.html | Maen Serth a Rhesi Meini Rhaeadr Gwy"),
    ("-> place-standing-stones-of-llandrindod-glascwm-and-radnor-forest.html | The Standing Stones of Llandrindod, Glascwm and Radnor Forest",
     "-> place-standing-stones-of-llandrindod-glascwm-and-radnor-forest.html | Meini Hirion Llandrindod, Glasgwm a Fforest Clud"),
    ("-> place-stone-circles-of-the-usk-headwaters.html | The Stone Circles of the Usk Headwaters",
     "-> place-stone-circles-of-the-usk-headwaters.html | Cylchoedd Cerrig Blaenau Wysg a’r Mynydd Du"),
    ("-> place-ty-illtyd-and-the-circles-of-brycheiniog.html | Ty Illtyd and the Stone Circles of Brycheiniog",
     "-> place-ty-illtyd-and-the-circles-of-brycheiniog.html | Tŷ Illtud a Chylchoedd Cerrig Brycheiniog"),
    ("-> place-six-stones-the-fedw-and-y-capel-circles.html | Six Stones, the Fedw and Y Capel Stone Circles",
     "-> place-six-stones-the-fedw-and-y-capel-circles.html | Six Stones, y Fedw ac Y Capel: Cylchoedd Cerrig Glasgwm a Dwyriw"),
    ("-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd, Prince of Wales",
     "-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd, Tywysog Cymru"),
    ("-> place-builth-castle.html | Builth Castle",
     "-> place-builth-castle.html | Castell Llanfair-ym-Muallt"),
    ("-> place-colwyn-castle.html | Colwyn Castle",
     "-> place-colwyn-castle.html | Castell Colwyn"),
    ("-> place-cefnllys-castle.html | Cefnllys Castle",
     "-> place-cefnllys-castle.html | Castell Cefnllys"),
    ("-> place-castell-collen.html | Castell Collen Roman Fort",
     "-> place-castell-collen.html | Caer Rufeinig Castell Collen"),
    ("-> place-castell-y-blaidd.html | Castell y Blaidd, the Castle of the Wolf",
     "-> place-castell-y-blaidd.html | Castell y Blaidd"),
    ("-> place-cwmhir.html | Abbey Cwmhir",
     "-> place-cwmhir.html | Abaty Cwm-hir"),
    ("-> person-cewydd.html | Saint Cewydd, the Rain Saint",
     "-> person-cewydd.html | Sant Cewydd, Sant y Glaw"),
    ("-> story-leys.html | Lines Across the Land: the Ley Lines and Cairns of Wales",
     "-> story-leys.html | Llinellau Ar Draws y Tir: Llinellau Ley a Charneddau Cymru"),
    ("-> story-radnorshire-bronze-tools.html | Radnorshire’s Bronze Tools and Weapons",
     "-> story-radnorshire-bronze-tools.html | Offer ac Arfau Efydd Maesyfed"),
    ("-> story-erwood.html | Erwood, Where the Drovers Crossed the Wye",
     "-> story-erwood.html | Erwyd, Lle Croesai’r Porthmyn Afon Gwy"),
    ("-> story-radnorshire-cymraeg.html | When Radnorshire Spoke Cymraeg",
     "-> story-radnorshire-cymraeg.html | Pan Siaradai Maesyfed Gymraeg"),
    ("-> place-cerrig-duon-stone-circle.html | Cerrig Duon Stone Circle",
     "-> place-cerrig-duon-stone-circle.html | Cylch Cerrig Duon"),
    ("-> place-gors-fawr-stone-circle.html | Gors Fawr Stone Circle",
     "-> place-gors-fawr-stone-circle.html | Cylch Cerrig Gors Fawr"),
    ("-> place-meini-gwyr-castell-garw-and-ffynnon-newydd.html | Meini Gwyr, Castell Garw and Ffynnon Newydd",
     "-> place-meini-gwyr-castell-garw-and-ffynnon-newydd.html | Meini Gwŷr, Castell Garw a Ffynnon Newydd"),
    ("-> place-stone-circles-of-llanbrynmair-and-llyn-y-tarw.html | The Stone Circles of Llanbrynmair and Llyn y Tarw",
     "-> place-stone-circles-of-llanbrynmair-and-llyn-y-tarw.html | Cylchoedd Cerrig Llanbryn-mair a Llyn y Tarw"),
    ("-> place-stone-circles-of-the-ceredigion-hills.html | The Stone Circles of the Ceredigion Hills",
     "-> place-stone-circles-of-the-ceredigion-hills.html | Cylchoedd Cerrig Bryniau Ceredigion"),
    ("-> story-stones.html | The Standing Stones of Wales",
     "-> story-stones.html | Meini Hirion Cymru"),
    ("-> event-the-first-farmers.html | The First Farmers",
     "-> event-the-first-farmers.html | Y Ffermwyr Cyntaf"),
])


PLACES = [
    ("stone-circles-of-radnor-and-builth", "The Stone Circles of Radnorshire and Builth", "Cylchoedd Cerrig Maesyfed a Buellt", "ancient", 52.15111, -3.25829,
     "Bronze Age", "stone", "",
     "Four Bronze Age stone circles on the hills round the Wye and the Ithon: Cefn Wylfre above Aberedw with a barrow inside it, Gelli Hill in Disserth, Banc y Celyn above Erwood with a portal on its east side, and Fowler’s Arm Chair on Banc Du in Llanbadarn Fynydd.",
     "Pedwar cylch cerrig o’r Oes Efydd ar y bryniau o gwmpas Gwy ac Ieithon: Cefn Wylfre uwchben Aberedw â chrug y tu mewn iddo, Gelli Hill yn Niserth, Banc y Celyn uwchben Erwyd â phorth ar ei ochr ddwyreiniol, a Fowler’s Arm Chair ar Fanc Du yn Llanbadarn Fynydd."),
]

PHOTOS = {
 "stone-circles-of-radnor-and-builth": ("Cefn Wylfre (Viewed from Rhulen) - geograph.org.uk - 7519838.jpg", "Cefn Wylfre, the hill of the stone circle above Aberedw, seen from Rhulen", "Cefn Wylfre, bryn y cylch cerrig uwchben Aberedw, o Riwlen", "Fabian Musto, CC BY-SA 2.0"),
}
