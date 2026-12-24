"""The fuller place pages, monuments of Wales, batch 32, part 70 (src/place_long.py explains the format; it takes every
file's LONG, whatever its era): ONE shared page for three scheduled monuments of Ardudwy, between Llanbedr and Harlech:
Llanbedr Standing Stones, Llanbedr (ME056), Hengaeau Standing Stone, Llanfair (ME207), and the Fonlief Hir Standing
Stones, Harlech (ME057). Page id "standing-stones-of-llanbedr-and-fonlief-hir", pinned at the Llanbedr stones.
Written from Cadw's scheduled-monument records (Cadw's text as reproduced by AncientMonuments.uk under the Open
Government Licence; taken from /tmp/mon/research/night32.md because Cadw, Coflein and AncientMonuments.uk are blocked
from the cloud; no Coflein record numbers were gathered for the three, so no Coflein cite of their own is given) and
printed accounts read on the Internet Archive: Royal Commission, Inventory VI, County of Merioneth (1921), p. 52
(No. 139, the Llanbedr pillar stones; figures checked on the page image: about 10 ft high, 2 1/2 ft broad, 2 ft thick;
the other 6 1/2 ft high, 2 ft broad, 7 in thick), pp. 53-57 (Nos. 143 Mochras, 145 the spiral stone, page 54 checked
on the image; 154 Sarn Hir; 155 Erw Hen Sarn), pp. 58-61 (Llandanwg: Nos. 158 Moel Goedog circles, 158a Y Gaer,
160 Muriau Gwyddelod, 161 Y Lasynys, 167 the ancient trackway), pp. 107-110 (Llanfair: No. 322 Meini Hirion, page
image checked, 'nearly 10 feet'; 327 Gerddi Bluog; 330 the old trackway 'Y Fonlief hir'; 335 Cae'r garnedd on Hen
Gaeau; 338 Maen Eglwys); Samuel Lewis, A Topographical Dictionary of Wales, vol. 2 (London, 1834), 'Llanbedr'
(Ardudwy), 'Llandanwg', 'Llanvair' (Ardudwy); Thomas Pennant, Tours in Wales, ed. John Rhys (Caernarvon, 1883),
vol. II, p. 266 (Glyn Artro), pp. 278-279 (the gold Torques near Harlech), pp. 280-281 (the hill above Harlech and
'Bon-lef Hir').
Reused keys: m13-lewis (Lewis on Llanddwywau and Ardudwy), m14-marked1867 ('Marked Stones in Wales', 1867),
cader-coflein (Coflein on Bryn Cader Faner and the trackway from Llanbedr), m16-gpc-maen, m35-gpc-hir, m14-gpc-hen.
Care taken: Cadw's "probably" stays for every date. Cadw's doubting remark on the trackway is not repeated; the
Commission's own words 'most probably a very early trackway' and Cadw's 'Fonllech Hir prehistoric trackway' (ME207)
are used. The Commission's Meini Hirion (No. 322), about 160 yards east-south-east of Cadw's Hengaeau point, is told
as the Commission's record, not matched to Cadw's stone. Lewis's church tradition is told plainly, without his
judging word. Pennant's guess about the name 'Bon-lef Hir' (a fight) is left out; only his gloss of the name is given.
The 1867 'small stone in a field in Llanbedr parish' is not tied to the spiral stone. No alignment or purpose is
claimed for any stone. No dig is claimed at any of the three.
Distances from lat/lon (Cadw: Llanbedr 52.82190,-4.10381; Hengaeau 52.84005,-4.10324; Fonlief Hir 52.86285,-4.07657;
site: Harlech Castle 52.860,-4.109; Bryn Cader Faner 52.899,-4.011; Dyffryn Ardudwy tombs 52.785,-4.094; Cors-y-gedol
52.78482,-4.07249; Commission points: Gwern Einion 52.8361,-4.0972; Meini Hirion No. 322 52.8397,-4.1011; Moel Goedog
circles 52.8711,-4.0644; Y Gaer 52.8719,-4.0597; Mochras 52.8192,-4.1431; Maes y garnedd 52.8222,-4.0150; the parish
boundary crossing of the trackway 52.8633,-4.0750; Maen Eglwys 52.8608,-4.0794; Y Lasynys 52.8739,-4.0864):
Llanbedr to Hengaeau 1.3 miles N; Llanbedr to Fonlief Hir 3.0 miles NNE; Hengaeau to Fonlief Hir 1.9 miles NE;
Llanbedr to Harlech Castle 2.6 miles N; Hengaeau to Harlech Castle 1.4 miles N; Fonlief Hir to Harlech Castle 1.4
miles W; Fonlief Hir to Bryn Cader Faner 3.7 miles NE; Fonlief Hir to the Moel Goedog circles 0.8 mile NE, to Y Gaer
0.9 mile NE; Hengaeau to Gwern Einion 0.4 mile SE; Llanbedr to the Dyffryn Ardudwy tombs 2.6 miles S; Llanbedr to
Cors-y-gedol 2.9 miles SSE; Llanbedr to Mochras 1.6 miles W; Llanbedr to Maes y garnedd 3.7 miles E; Fonlief Hir to
the boundary crossing and to Maen Eglwys about 0.1 and 0.2 mile; Fonlief Hir to Y Lasynys 0.8 mile NNW.
House rules (EDITORIAL.md): Britons and Cymry; Cymraeg and the Cymry on English pages; miles, metres and feet only for
sizes and heights; the site speaks as "I" and never says how "I" feels; no opening times or prices. New sources have
the prefix m70-. No Wikipedia.
Each page is written as (English, Cymraeg) pairs, so the two languages always pair up line by line.
"""
from person_long_common import src

LONG, CITES = {}, {}

_CADW = ("Cadw’s scheduled-monument record (Open Government Licence), as reproduced by AncientMonuments.uk",
         "Cofnod heneb gofrestredig Cadw (Trwydded Llywodraeth Agored), fel y’i hatgynhyrchir gan AncientMonuments.uk")
_IA = "https://archive.org/details/"
_AM = "https://ancientmonuments.uk/"
_SCAN = ("scan on the Internet Archive", "sgan ar yr Internet Archive")
_INV = ("Royal Commission on the Ancient and Historical Monuments and Constructions in Wales and Monmouthshire, "
        "An Inventory of the Ancient Monuments in Wales and Monmouthshire, VI: County of Merioneth (London, 1921)")
_INVBY = ("Royal Commission on Ancient Monuments in Wales (" + _SCAN[0] + ")",
          "Comisiwn Brenhinol Henebion Cymru (" + _SCAN[1] + ")")
_INVU = _IA + "inventoryofanci06roya"
_LEWIS = "Samuel Lewis, A Topographical Dictionary of Wales, vol. 2 (London, 1834)"
_LEWBY = ("Samuel Lewis (" + _SCAN[0] + ")", "Samuel Lewis (" + _SCAN[1] + ")")
_LEWU = _IA + "topographicaldic12lewi"
_PEN = "Thomas Pennant, Tours in Wales, ed. John Rhys (Caernarvon, 1883), vol. II"
_PENBY = ("Thomas Pennant (" + _SCAN[0] + ")", "Thomas Pennant (" + _SCAN[1] + ")")
_PENU = _IA + "toursinwales02penn"

_LB = "m70-cadw-llanbedr"
_HG = "m70-cadw-hengaeau"
_FH = "m70-cadw-fonlief"
_IL = "m70-inv-llanbedr"
_IS = "m70-inv-spiral"
_IR = "m70-inv-llanbedr-roads"
_IF = "m70-inv-llanfair"
_ID = "m70-inv-llandanwg"
_LL = "m70-lewis-llanbedr"
_LV = "m70-lewis-llanvair"
_LD = "m70-lewis-llandanwg"
_PA = "m70-pennant-artro"
_PT = "m70-pennant-torques"
_PB = "m70-pennant-bonlef"
_L13 = "m13-lewis"
_MK = "m14-marked1867"
_BCF = "cader-coflein"
_GMA = "m16-gpc-maen"
_GHI = "m35-gpc-hir"
_GHE = "m14-gpc-hen"
_ALL = _LB + "," + _HG + "," + _FH


def _page(pairs):
    return dict(en=[a for a, b in pairs], cy=[b for a, b in pairs])


# ---------- the sources ----------
CITES[_LB] = src(
    "Cadw: ME056", "Cadw: ME056", "Llanbedr Standing Stones, Llanbedr, scheduled monument ME056", *_CADW,
    "Cadw’s description: the remains of two standing stones, which probably date to the Bronze Age (c. 2300–800 BC). The two standing stones are about 2 m apart. The northern stone is thin and flat, the wide sides facing west and east, and is about 1.8 m high; the more impressive southern stone is about 3 m high and squarish in cross-section.",
    "Disgrifiad Cadw: gweddillion dau faen hir, o’r Oes Efydd yn ôl pob tebyg (tua 2300–800 CC). Mae’r ddau faen tua 2 m oddi wrth ei gilydd. Mae’r maen gogleddol yn denau ac yn wastad, a’i ochrau llydan yn wynebu’r gorllewin a’r dwyrain, a thua 1.8 m o uchder; mae’r maen deheuol, y mwyaf trawiadol, tua 3 m o uchder ac yn sgwâr fwy neu lai ei drawstoriad.",
    url=_AM + "130221-llanbedr-standing-stones-llanbedr")
CITES[_HG] = src(
    "Cadw: ME207", "Cadw: ME207", "Hengaeau Standing Stone, Llanfair, scheduled monument ME207", *_CADW,
    "Cadw’s description: the remains of a large, impressive and well-preserved standing stone, which probably dates to the Early Bronze Age (c. 2000–1500 BC). It is some 3.0 m high, 0.90 m wide and 0.75 m thick, with the longer axis aligned east to west. It is currently embodied in the wall of a drystone sheepfold. The monument is associated with the Fonllech Hir prehistoric trackway.",
    "Disgrifiad Cadw: gweddillion maen hir mawr, trawiadol ac mewn cyflwr da, o ddechrau’r Oes Efydd yn ôl pob tebyg (tua 2000–1500 CC). Mae tua 3.0 m o uchder, 0.90 m o led a 0.75 m o drwch, a’i echel hwyaf yn rhedeg o’r dwyrain i’r gorllewin. Mae bellach wedi’i gynnwys ym mur corlan gerrig sych. Mae’r heneb yn gysylltiedig â llwybr cynhanesyddol Fonllech Hir.",
    url=_AM + "129952-hengaeau-standing-stone-llanfair")
CITES[_FH] = src(
    "Cadw: ME057", "Cadw: ME057", "Fonlief Hir Standing Stones, Harlech, scheduled monument ME057", *_CADW,
    "Cadw’s description: the monument consists of five standing stones, probably dating to the Bronze Age (c. 2300–800 BC). These five standing stones are situated along what is believed to be an ancient trackway (cf. ME058 a–d and ME107).",
    "Disgrifiad Cadw: mae’r heneb yn cynnwys pum maen hir, o’r Oes Efydd yn ôl pob tebyg (tua 2300–800 CC). Saif y pum maen hyn ar hyd yr hyn a gredir yn hen lwybr (cymharer ME058 a–d ac ME107).",
    url=_AM + "129644-fonlief-hir-standing-stones-harlech")
CITES[_IL] = src(
    "RCAHMW, Merioneth, 1921, No. 139", "Comisiwn Brenhinol, Meirionnydd, 1921, Rhif 139",
    _INV + ", Llanbedr, No. 139, p. 52 (fig. 71a)", *_INVBY,
    "‘About 100 yards to the north-west of the parish church are two pillar stones, each of which is now enclosed within iron railings to preserve it from injury.’ The Commission thought a remark in Lewis’s Topographical Dictionary recording a traditional belief that the church was to have been built where there were ‘four or five broad stones, 8 feet high, standing upright’ might refer to a carnedd or circle of which the two stones are the survivors. ‘One is about 10 feet high, 2½ feet broad, and 2 feet thick at the base; the other is 6½ feet high, 2 feet broad, and 7 inches thick. The stones bear no signs of tooling.’ Visited 26 May 1914.",
    "Tua 100 llath i’r gogledd-orllewin o eglwys y plwyf mae dau faen piler, pob un bellach o fewn rheiliau haearn i’w ddiogelu rhag niwed. Tybiai’r Comisiwn y gallai sylw yn Geiriadur Topograffyddol Lewis, sy’n cofnodi cred draddodiadol mai’r bwriad oedd codi’r eglwys lle’r oedd ‘pedwar neu bump o feini llydan, 8 troedfedd o uchder, yn sefyll ar eu traed’, gyfeirio at garnedd neu gylch y mae’r ddau faen yn weddill ohono. Mae un tua 10 troedfedd o uchder, 2½ troedfedd o led a 2 droedfedd o drwch wrth ei fôn; mae’r llall yn 6½ troedfedd o uchder, 2 droedfedd o led a 7 modfedd o drwch. Nid oes ôl naddu ar y meini. Ymwelwyd 26 Mai 1914.",
    url=_INVU)
CITES[_IS] = src(
    "RCAHMW, Merioneth, 1921, No. 145", "Comisiwn Brenhinol, Meirionnydd, 1921, Rhif 145",
    _INV + ", Llanbedr, No. 145, ‘Stone with Spiral Ornament’, pp. 54–55 (fig. 72)", *_INVBY,
    "Placed against the outside west wall of the parish church is ‘a stone which bears upon one of its surfaces a spiral device that is artificial and not natural’; ‘a rough and apparently unhewn boulder of andesite granite, 2 feet 9 inches high, 2 feet broad at the base and 1 foot at the top, and 14 inches thick. Until five or six years ago it stood between the two pillar stones just described (No. 139), where it is known to have been placed by Dr. Griffith Griffiths of Taltreuddyn, Llanenddwyn, somewhere in the ’50’s.’ At the Cambrian Archaeological Association’s meeting at Machynlleth in 1866 Dr Griffiths said it ‘had been found by him in Dyffryn Ardudwy, on the hills near some early stone remains, and to save it from destruction he had brought it down into the vale and had it placed where it now is, between the two meinihirion at Llanbedr’. The design is ‘an incised groove of about an inch in width, and a depth of about one quarter of an inch, carried round seven times in ever enlarging circles’, covering a square of 12 inches. Note: J. Romilly Allen concluded that the markings had some religious significance and that the stone ‘in all probability belongs to the Bronze Age’ (Arch. Camb., 1904). Visited 26 May 1914.",
    "Wedi’i osod yn erbyn mur gorllewinol allanol eglwys y plwyf mae maen sy’n dwyn ar un o’i wynebau gynllun troellog sydd wedi’i wneud gan ddyn ac nid gan natur; clogfaen garw, heb ei naddu i bob golwg, o wenithfaen andesit, 2 droedfedd 9 modfedd o uchder, 2 droedfedd o led wrth ei fôn ac 1 droedfedd ar y brig, a 14 modfedd o drwch. Hyd bump neu chwe blynedd cynt safai rhwng y ddau faen piler (Rhif 139), lle y gwyddys i Dr Griffith Griffiths o Daltreuddyn, Llanenddwyn, ei osod rywbryd yn y 1850au. Yng nghyfarfod Cymdeithas Hynafiaethau Cymru ym Machynlleth yn 1866 dywedodd Dr Griffiths iddo ei ganfod yn Nyffryn Ardudwy, ar y bryniau ger rhai olion cerrig cynnar, ac er mwyn ei achub rhag cael ei ddinistrio iddo ddod ag ef i lawr i’r dyffryn a’i osod rhwng y ddau faen hir yn Llanbedr. Mae’r cynllun yn rhych wedi’i dorri, tua modfedd o led a chwarter modfedd o ddyfnder, yn mynd o gwmpas saith gwaith mewn cylchoedd sy’n lledu o hyd, ac yn llenwi sgwâr 12 modfedd. Nodyn: daeth J. Romilly Allen i’r casgliad fod gan y marciau ystyr grefyddol a bod y maen ‘yn ôl pob tebyg yn perthyn i’r Oes Efydd’ (Arch. Camb., 1904). Ymwelwyd 26 Mai 1914.",
    url=_INVU)
CITES[_IR] = src(
    "RCAHMW, Merioneth, 1921, Nos. 143–155", "Comisiwn Brenhinol, Meirionnydd, 1921, Rhifau 143–155",
    _INV + ", Llanbedr, Nos. 143 (Mochras), 146 (the Artro), 147 (Pen y garnedd, Mochras), 154 (Sarn Hir), 155 (Erw Hen Sarn), pp. 53, 55–57", *_INVBY,
    "No. 143: Mochras ‘was the residence of Sion Phylip of Mochras, the poet, who died in 1620.’ No. 146: the little river Artro runs ‘from the source of its northern branch in Cwm bychan to its arrival at the village of Llanbedr, beyond which it soon falls into Cardigan Bay.’ No. 147: Pen y garnedd, ‘a field contiguous to the sea shore at Mochras, in the outlying portion of the parish of Llanbedr.’ No. 154: ‘A part of the main road between Llanbedr village and Harlech is known by this name. It is probable that from very early times there existed a line of road along the coast’; the causeway ran over low ground between the crossing of the Artro and ‘the village which received the name Pen sarn because the pebbled surface or causeway terminated there.’ No. 155: Erw Hen Sarn, four small fields ‘lying along the course of an old trackway leading from Harlech to the valley of the Artro.’",
    "Rhif 143: Mochras oedd cartref Siôn Phylip o Fochras, y bardd, a fu farw yn 1620. Rhif 146: mae afon fach Artro yn rhedeg o darddiad ei changen ogleddol yng Nghwm Bychan hyd at bentref Llanbedr, ac wedi hynny mae’n disgyn yn fuan i Fae Ceredigion. Rhif 147: Pen y garnedd, cae ar lan y môr ym Mochras, yn rhan allanol plwyf Llanbedr. Rhif 154: gelwir rhan o’r brif ffordd rhwng pentref Llanbedr a Harlech wrth yr enw Sarn Hir; mae’n debygol bod llinell o ffordd ar hyd yr arfordir er yr amseroedd cynharaf; rhedai’r sarn dros dir isel rhwng croesfan yr Artro a’r pentref a gafodd yr enw Pen-sarn am mai yno y daeth yr wyneb caregog, neu’r sarn, i ben. Rhif 155: Erw Hen Sarn, pedwar cae bach ar hyd hen lwybr o Harlech i ddyffryn Artro.",
    url=_INVU)
CITES[_IF] = src(
    "RCAHMW, Merioneth, 1921, Llanfair", "Comisiwn Brenhinol, Meirionnydd, 1921, Llanfair",
    _INV + ", Llanfair, Nos. 322, 327, 330, 335 and 338, pp. 107–110", *_INVBY,
    "No. 322, Meini Hirion (lat. 52° 50′ 23″, long. 4° 6′ 4″): ‘a field called “Cae meini hirion bach” which doubtless obtained this name from the presence within it of two or perhaps more standing stones, and in which at the present day there remains a fine monolith nearly 10 feet in length. In the corner of the field another maenhir has been built into the wall.’ Visited 13 July 1914. No. 327: Gerddi Bluog, ‘traditionally stated to be the birthplace of Edmund Prys, archdeacon of Merioneth, and author of the Welsh version of the Psalms’. No. 330, Old Trackway: ‘What is most probably a very early trackway’; ‘It proceeds in a north-easterly direction over high-lying and mostly unenclosed land, part of which is called Moel y Senicl’; it leaves Llanfair for Llandanwg at lat. 52° 51′ 48″, long. 4° 4′ 30″; ‘It is called “Y Fonlief hir” on the Ordnance sheet’; ‘Two stones standing on its course were evidently intended to serve the purpose of guide stones.’ Traversed 7 July 1914. No. 335: Cae’r garnedd, ‘A field on the farm of Hen Gaeau — a suggestive name’. No. 338, Maen Eglwys: ‘A huge stone placed on the boundary line of this parish and that of Llandanwg, which probably received its name from some ceremony that took place at or upon it on the occasion of beating the parish bounds.’",
    "Rhif 322, Meini Hirion (lled. 52° 50′ 23″, hyd. 4° 6′ 4″): cae o’r enw ‘Cae meini hirion bach’ a gafodd yr enw, yn ddiau, am fod ynddo ddau neu ragor o feini hirion, ac y mae ynddo heddiw fonolith gwych bron 10 troedfedd o hyd. Yng nghornel y cae mae maen hir arall wedi’i adeiladu i mewn i’r wal. Ymwelwyd 13 Gorffennaf 1914. Rhif 327: Gerddi Bluog, y dywedir yn ôl traddodiad mai yno y ganed Edmwnd Prys, archddiacon Meirionnydd, awdur y Salmau Cymraeg. Rhif 330, Hen Lwybr: llwybr cynnar iawn yn ôl pob tebyg; mae’n mynd tua’r gogledd-ddwyrain dros dir uchel, heb ei gau gan mwyaf, a gelwir rhan ohono yn Foel y Senicl; mae’n gadael Llanfair am Landanwg yn lled. 52° 51′ 48″, hyd. 4° 4′ 30″; fe’i gelwir ‘Y Fonlief hir’ ar fap yr Arolwg Ordnans; roedd dau faen yn sefyll ar ei hyd yn amlwg i fod yn feini arwain. Teithiwyd 7 Gorffennaf 1914. Rhif 335: Cae’r garnedd, cae ar fferm Hen Gaeau, ‘enw awgrymog’. Rhif 338, Maen Eglwys: maen anferth ar y ffin rhwng y plwyf hwn a Llandanwg, a gafodd ei enw, yn ôl pob tebyg, o ryw seremoni ynddo neu arno wrth guro ffiniau’r plwyf.",
    url=_INVU)
CITES[_ID] = src(
    "RCAHMW, Merioneth, 1921, Llandanwg", "Comisiwn Brenhinol, Meirionnydd, 1921, Llandanwg",
    _INV + ", Llandanwg, Nos. 158, 158a, 160, 161 and 167, pp. 58–61", *_INVBY,
    "No. 158, Moel Goedog Circles: ‘On the south-western slope of Moel Goedog, and the upper part of the mountain, are two stone circles, with an intervening space of about 50 yards’, each about 20 feet across; ‘Edward Lhuyd gives figures of the circles as they appeared about 1698’. No. 158a, Y Gaer, Moel Goedog: ‘one of the finest of the hill forts of the county, and the meeting place of the three parishes of Llandanwg, Llanfair, and Talsarnau’; about 250 yards across. No. 160, Muriau Gwyddelod, ‘the Irishmen’s’ or ‘the wood-men’s Walls’: a large nearly circular enclosure about 60 feet across inside. No. 161, Y Lasynys: ‘the home of the Rev. Ellis Wynne, author of Y Bardd Cwsg and other less-known works, who died in the year 1734.’ No. 167, Ancient Trackway: ‘The trackway which is referred to in the last article is unquestionably old’; it enters the parish from Llanfair (No. 330) at lat. 52° 51′ 48″, long. 4° 4′ 30″, ‘just where the Ordnance sheet shows the bench mark of 900.7. Shortly after it divides, one branch skirting the western slopes of Moel Goedog; the other and more important branch going directly northward. It has an average width of 10 feet, and is roughly cobbled here and there. Many upright guide stones are dotted along its course.’ Traversed 7 July 1914.",
    "Rhif 158, Cylchoedd Moel Goedog: ar lethr de-orllewinol Moel Goedog, a rhan uchaf y mynydd, mae dau gylch cerrig, tua 50 llath rhyngddynt, pob un tua 20 troedfedd ar draws; mae Edward Lhuyd yn rhoi lluniau o’r cylchoedd fel yr oeddent tua 1698. Rhif 158a, Y Gaer, Moel Goedog: un o fryngaerau gorau’r sir, a man cyfarfod tri phlwyf Llandanwg, Llanfair a Thalsarnau; tua 250 llath ar draws. Rhif 160, Muriau Gwyddelod, ‘muriau’r Gwyddelod’ neu ‘furiau’r coedwigwyr’: lloc mawr bron yn grwn, tua 60 troedfedd ar draws o’r tu mewn. Rhif 161, Y Lasynys: cartref y Parchedig Ellis Wynne, awdur Gweledigaetheu y Bardd Cwsc a gweithiau eraill llai adnabyddus, a fu farw yn 1734. Rhif 167, Hen Lwybr: mae’r llwybr yn ddi-os yn hen; daw i mewn i’r plwyf o Lanfair (Rhif 330) yn lled. 52° 51′ 48″, hyd. 4° 4′ 30″, lle mae map yr Arolwg Ordnans yn dangos y nod meincnod 900.7. Yn fuan wedyn mae’n rhannu, un gangen yn mynd ar hyd llethrau gorllewinol Moel Goedog, a’r llall, y bwysicaf, yn mynd yn syth tua’r gogledd. Mae tua 10 troedfedd o led ar gyfartaledd, a cherrig crynion garw yma a thraw. Mae llawer o feini arwain ar eu sefyll ar hyd ei gwrs. Teithiwyd 7 Gorffennaf 1914.",
    url=_INVU)
CITES[_LL] = src(
    "Lewis, 1834, ‘Llanbedr’ (Ardudwy)", "Lewis, 1834, ‘Llanbedr’ (Ardudwy)",
    _LEWIS + ", ‘Llanbedr’, parish in the hundred of Ardudwy", *_LEWBY,
    "Llanbedr, ‘3 miles (S. S. E.) from Harlech, on the road to Barmouth, containing 403 inhabitants. This parish is situated on the river Artro, which has its source near Cwm Bychan’. ‘At the mouth of this river, according to some accounts was anciently situated a weir, granted by Gwyddno Garanir’ to his son Elphin, ‘by whom was discovered, in a coracle hanging from one of the poles of the weir, the infant Taliesin, who afterwards became the celebrated British bard of that name’; Elphin had him ‘carefully brought up and properly educated; and among the compositions of the bard is an ode to his preserver’. ‘Among the mountains which surround Cwm Bychan is Carreg y Saeth, on the summit of which are a maen hir and a carnedd. The parish is extensive, being seven miles in length and four in breadth’. ‘The church, dedicated to St. Peter, is an ancient structure.’ By local tradition ‘it was originally intended to erect it at a place about forty yards to the right, of the road, where there are four or five broad stones, eight feet high, standing upright; but the workmen found that what they executed by day was removed at night, and therefore commenced the building on its present site.’",
    "Llanbedr, tair milltir i’r de-de-ddwyrain o Harlech, ar y ffordd i’r Bermo, â 403 o drigolion. Saif y plwyf ar afon Artro, sy’n tarddu ger Cwm Bychan. Wrth aber yr afon hon, yn ôl rhai hanesion, safai gynt gored a roddodd Gwyddno Garanhir i’w fab Elffin, a ganfu, mewn corwgl yn crogi wrth un o bolion y gored, y baban Taliesin, a ddaeth wedyn yn fardd enwog y Brythoniaid o’r enw hwnnw; magodd Elffin ef yn ofalus a’i addysgu’n briodol, ac ymhlith cerddi’r bardd mae awdl i’r gŵr a’i hachubodd. Ymhlith y mynyddoedd o gwmpas Cwm Bychan mae Carreg y Saeth, ac ar ei chopa mae maen hir a charnedd. Mae’r plwyf yn helaeth, saith milltir o hyd a phedair o led. Mae’r eglwys, a gysegrwyd i Sant Pedr, yn adeilad hynafol. Yn ôl traddodiad lleol, y bwriad cyntaf oedd ei chodi mewn lle tua deugain llath i’r dde o’r ffordd, lle mae pedwar neu bump o feini llydan, wyth troedfedd o uchder, yn sefyll ar eu traed; ond canfu’r gweithwyr fod yr hyn a godent yn y dydd yn cael ei symud yn y nos, ac felly dechreuwyd yr adeilad ar ei safle presennol.",
    url=_LEWU)
CITES[_LV] = src(
    "Lewis, 1834, ‘Llanvair’ (Ardudwy)", "Lewis, 1834, ‘Llanvair’ (Ardudwy)",
    _LEWIS + ", ‘Llanvair’, parish in the hundred of Ardudwy", *_LEWBY,
    "Llanvair, ‘1½ mile (S.) from Harlech, containing 385 inhabitants’, ‘on the road from Barmouth to Harlech, and upon the shore of Cardigan bay’; it ‘was visited, towards the latter part of the twelfth century, by Archbishop Baldwin, accompanied by Giraldus Cambrensis’, who passed one night there on the way from Towyn to Nevin. ‘The church, dedicated to St. Mary, is an ancient edifice, romantically situated in a very retired spot under the shelter of some precipitous mountains’. ‘On the farm of Gwerneinion, in this parish, are the remains of a cromlech.’",
    "Llanfair, milltir a hanner i’r de o Harlech, â 385 o drigolion, ar y ffordd o’r Bermo i Harlech ac ar lan Bae Ceredigion; daeth yr Archesgob Baldwin, gyda Gerallt Gymro, yma tua diwedd y ddeuddegfed ganrif, gan dreulio noson yma ar y ffordd o Dywyn i Nefyn. Mae’r eglwys, a gysegrwyd i Fair, yn adeilad hynafol mewn llecyn neilltuedig iawn dan gysgod mynyddoedd serth. Ar fferm Gwerneinion yn y plwyf mae gweddillion cromlech.",
    url=_LEWU)
CITES[_LD] = src(
    "Lewis, 1834, ‘Llandanwg’", "Lewis, 1834, ‘Llandanwg’",
    _LEWIS + ", ‘Llandanwg’", *_LEWBY,
    "Llandanwg, ‘a parish in the hundred of Ardudwy, county of Merioneth, North Wales, including the small corporate and market town of Harlech’; the living ‘is a rectory, with Llanbedr annexed’; the church, dedicated to St Tanwg, stands on a small isthmus at the mouth of the Artro, ‘so close to the sea that in stormy weather the waves inundate the churchyard.’ ‘On the mountains in this parish are numerous foundations and remains of the rude dwellings of wood-rangers, erected for the purpose of accommodating the hunters, and called by the Welsh Gyttiawr Gwyddelod.’",
    "Llandanwg, plwyf yng nghantref Ardudwy, Sir Feirionnydd, Gogledd Cymru, sy’n cynnwys tref fach gorfforedig a thref farchnad Harlech; mae’r fywoliaeth yn rheithoriaeth a Llanbedr ynghlwm wrthi; saif yr eglwys, a gysegrwyd i Sant Tanwg, ar wddf bach o dir wrth aber yr Artro, mor agos at y môr nes bod y tonnau mewn storm yn gorlifo’r fynwent. Ar fynyddoedd y plwyf mae llawer o sylfeini a gweddillion anheddau garw coedwigwyr, a godwyd i letya’r helwyr, ac a elwir gan y Cymry yn Gyttiau’r Gwyddelod.",
    url=_LEWU)
CITES[_PA] = src(
    "Pennant, Tours in Wales, II, p. 266", "Pennant, Tours in Wales, II, t. 266",
    _PEN + ", p. 266", *_PENBY,
    "On the way from Corsygedol towards Harlech, to Cwm Bychan: ‘We approached it through Glyn Artro, a little valley, watered by a river of the same name, and prettily wooded. The view upwards was extremely picturesque, of a conic rock, skirted by a sweet grove; and beyond soared the naked mountains, which bounded the object of our ride.’ ‘After passing through the wood, and ascending Dinas Porchellyn, we had before us a wild horizon of rocks and rocky mountains.’",
    "Ar y ffordd o Gorsygedol tua Harlech, i Gwm Bychan: aeth Pennant drwy Lyn Artro, dyffryn bach a dyfrheir gan afon o’r un enw, ac yn goediog dlws. Roedd yr olygfa i fyny yn hynod brydferth, craig gonigol a llwyn hyfryd o’i chwmpas, a thu hwnt iddi’r mynyddoedd moel a ffiniai â nod eu taith. Wedi mynd drwy’r coed a dringo Dinas Porchellyn, roedd ganddynt o’u blaen orwel gwyllt o greigiau a mynyddoedd creigiog.",
    url=_PENU)
CITES[_PT] = src(
    "Pennant, Tours in Wales, II, pp. 278–279", "Pennant, Tours in Wales, II, tt. 278–279",
    _PEN + ", pp. 278–279", *_PENBY,
    "At Harlech: ‘Near this place was found the celebrated piece of antiquity, on which the learned have thought fit to bestow the name of Torques. It is well described in Camden, as a wreathed rod of gold, about four feet long, with three spiral furrows, with sharp intervening ridges running its whole length to the ends, which are plain, truncated, and turn back like pot-hooks.’ Pennant’s note: ‘In possession of Sir Roger Mostyn.’",
    "Yn Harlech: ger y lle hwn y caed yr hynafiaeth enwog y gwelodd y dysgedig yn dda roi’r enw Torques arni. Fe’i disgrifir yn dda gan Camden fel gwialen blethedig o aur, tua phedair troedfedd o hyd, â thair rhych droellog a chribau miniog rhyngddynt yn rhedeg ei hyd i gyd hyd at y pennau, sy’n blaen, yn gwta ac yn troi’n ôl fel bachau crochan. Nodyn Pennant: ym meddiant Syr Roger Mostyn.",
    url=_PENU)
CITES[_PB] = src(
    "Pennant, Tours in Wales, II, pp. 280–281", "Pennant, Tours in Wales, II, tt. 280–281",
    _PEN + ", pp. 280–281", *_PENBY,
    "p. 280: ‘From Harlech I ascended a very steep hill, and on my way observed several maeni hirion, and circles formed of large common pebble-stones, and of different diameters; sometimes appears circle within circle; in other places, they intersect each other.’ He compared them with the Cyttiau’r Gwyddelod, ‘the cottages of the wood rangers, a sort of temporary hovels, erected for the purpose of hunting, by our remotest ancestors’. p. 281: ‘I must observe that this place is called Bon-lef Hir, or the loud shout or cry to battle’; ‘one of the maeni hirion is of a distinguished size.’ ‘From hence the road is intolerably bad and stoney’, as far as Glyn.",
    "t. 280: o Harlech dringodd Pennant fryn serth iawn, a gwelodd ar y ffordd sawl maen hir, a chylchoedd o gerrig crynion mawr cyffredin, o wahanol feintiau; weithiau cylch o fewn cylch; mewn mannau eraill maent yn croesi ei gilydd. Fe’u cymharodd â Chyttiau’r Gwyddelod, bythynnod y coedwigwyr, math o gytiau dros dro a godwyd i hela gan ein hynafiaid pellaf. t. 281: ‘Rhaid i mi nodi,’ meddai, fod y lle hwn yn cael ei alw’n Bon-lef Hir, sef y waedd uchel neu’r gri i’r gad; mae un o’r meini hirion o faint nodedig. Oddi yno roedd y ffordd yn anhygoel o ddrwg a charegog, hyd y Glyn.",
    url=_PENU)


LONG["standing-stones-of-llanbedr-and-fonlief-hir"] = _page([
    ("Between the river Artro and the hills above Harlech, in the old commote of Ardudwy, three scheduled monuments of the Bronze Age stand along the ways that people have walked between the sea and the mountains. By the village of Llanbedr two standing stones rise side by side near the church. A little to the north, on the farm of Hengaeau in the parish of Llanfair, a great stone 3 metres high stands built into the wall of a sheepfold. And high on the hill east of Harlech, five standing stones mark the old trackway that the maps call Y Fonlief Hir.[[cite:" + _ALL + "]]",
     "Rhwng afon Artro a’r bryniau uwchben Harlech, yn hen gwmwd Ardudwy, saif tair heneb gofrestredig o’r Oes Efydd ar hyd y ffyrdd y mae pobl wedi’u cerdded rhwng y môr a’r mynyddoedd. Ger pentref Llanbedr mae dau faen hir yn codi ochr yn ochr wrth yr eglwys. Ychydig i’r gogledd, ar fferm Hengaeau ym mhlwyf Llanfair, saif maen mawr 3 metr o uchder wedi’i adeiladu i mewn i fur corlan. Ac yn uchel ar y bryn i’r dwyrain o Harlech, mae pum maen hir yn nodi’r hen lwybr a elwir ar y mapiau yn Y Fonlief Hir.[[cite:" + _ALL + "]]"),
    ("Cadw’s records of the three are short, so their story is told here with the country round them: the Royal Commission’s survey of Merioneth in 1914, Samuel Lewis’s account of the parishes in 1834, and Thomas Pennant’s climb over the hill above Harlech, where he recorded the old name of the place, Bon-lef Hir.[[cite:" + _ALL + "," + _IL + "," + _LL + "," + _PB + "]]",
     "Mae cofnodion Cadw am y tair yn fyr, felly adroddir eu hanes yma gyda’r wlad o’u cwmpas: arolwg y Comisiwn Brenhinol o Feirionnydd yn 1914, disgrifiad Samuel Lewis o’r plwyfi yn 1834, a dringfa Thomas Pennant dros y bryn uwchben Harlech, lle cofnododd hen enw’r lle, Bon-lef Hir.[[cite:" + _ALL + "," + _IL + "," + _LL + "," + _PB + "]]"),
    ("|| Kind | A pair of standing stones, a single great standing stone, and five standing stones along an old trackway[[cite:" + _ALL + "]]",
     "|| Math | Pâr o feini hirion, un maen hir mawr, a phum maen hir ar hyd hen lwybr[[cite:" + _ALL + "]]"),
    ("|| Monuments | Llanbedr Standing Stones, Llanbedr (ME056); Hengaeau Standing Stone, Llanfair (ME207); Fonlief Hir Standing Stones, Harlech (ME057)[[cite:" + _ALL + "]]",
     "|| Henebion | Meini Hirion Llanbedr, Llanbedr (ME056); Maen Hir Hengaeau, Llanfair (ME207); Meini Hirion Fonlief Hir, Harlech (ME057)[[cite:" + _ALL + "]]"),
    ("|| Where | Ardudwy, Gwynedd: by Llanbedr church; Hengaeau, Llanfair; the hill east of Harlech[[cite:" + _ALL + "]]",
     "|| Ble | Ardudwy, Gwynedd: ger eglwys Llanbedr; Hengaeau, Llanfair; y bryn i’r dwyrain o Harlech[[cite:" + _ALL + "]]"),
    ("|| Date | Probably Bronze Age, c. 2300–800 BC; Hengaeau probably Early Bronze Age, c. 2000–1500 BC (Cadw)[[cite:" + _ALL + "]]",
     "|| Dyddiad | O’r Oes Efydd yn ôl pob tebyg, tua 2300–800 CC; Hengaeau o ddechrau’r Oes Efydd yn ôl pob tebyg, tua 2000–1500 CC (Cadw)[[cite:" + _ALL + "]]"),
    ("|| Tallest | Hengaeau, some 3.0 metres high; the southern Llanbedr stone, about 3 metres[[cite:" + _HG + "," + _LB + "]]",
     "|| Talaf | Hengaeau, tua 3.0 metr o uchder; maen deheuol Llanbedr, tua 3 metr[[cite:" + _HG + "," + _LB + "]]"),
    ("|| Recorded | Cadw scheduled monument records; Royal Commission (visits of 1914); Samuel Lewis (1834); Thomas Pennant[[cite:" + _ALL + "," + _IL + "," + _IF + "," + _LL + "," + _PB + "]]",
     "|| Cofnodwyd | Cofnodion henebion cofrestredig Cadw; y Comisiwn Brenhinol (ymweliadau 1914); Samuel Lewis (1834); Thomas Pennant[[cite:" + _ALL + "," + _IL + "," + _IF + "," + _LL + "," + _PB + "]]"),

    ("## Where Are the Standing Stones of Llanbedr and Fonlief Hir?",
     "## Ble Mae Meini Hirion Llanbedr a Fonlief Hir?"),
    ("The three monuments lie in a line from south to north along the coast of Ardudwy. The Llanbedr stones, the pin of this page, stand by the village on the Artro, which Lewis placed three miles south-south-east of Harlech on the road to Barmouth. The Hengaeau stone is 1.3 miles to the north of them, and the Fonlief Hir stones are 3.0 miles to the north-north-east, on the high ground above Harlech.[[cite:" + _ALL + "," + _LL + "]]",
     "Mae’r tair heneb mewn llinell o’r de i’r gogledd ar hyd arfordir Ardudwy. Saif meini Llanbedr, pin y dudalen hon, ger y pentref ar lan yr Artro, a osododd Lewis dair milltir i’r de-de-ddwyrain o Harlech ar y ffordd i’r Bermo. Mae maen Hengaeau 1.3 milltir i’r gogledd ohonynt, ac mae meini Fonlief Hir 3.0 milltir i’r gogledd-gogledd-ddwyrain, ar y tir uchel uwchben Harlech.[[cite:" + _ALL + "," + _LL + "]]"),
    ("Harlech Castle is 2.6 miles to the north of the Llanbedr stones and 1.4 miles to the north of the Hengaeau stone; from the Fonlief Hir stones the castle lies 1.4 miles to the west, below the hill. The sea is close on the west: the outlying part of Llanbedr parish at Mochras, on the shore, is 1.6 miles west of the village stones.[[cite:" + _ALL + "," + _IR + "]]",
     "Mae Castell Harlech 2.6 milltir i’r gogledd o feini Llanbedr ac 1.4 milltir i’r gogledd o faen Hengaeau; o feini Fonlief Hir mae’r castell 1.4 milltir i’r gorllewin, islaw’r bryn. Mae’r môr yn agos ar y gorllewin: mae rhan allanol plwyf Llanbedr ym Mochras, ar y traeth, 1.6 milltir i’r gorllewin o feini’r pentref.[[cite:" + _ALL + "," + _IR + "]]"),
    ("Three parishes meet in this story. The Llanbedr stones stand in Llanbedr, the Hengaeau stone in Llanfair, and the Fonlief Hir stones on the high ground where the old trackway passes from Llanfair into Llandanwg, the parish that holds the town of Harlech. Lewis wrote that the living of Llandanwg was ‘a rectory, with Llanbedr annexed’, so the church of St Tanwg by the mouth of the Artro and the church of St Peter at Llanbedr were served together.[[cite:" + _ALL + "," + _IF + "," + _LD + "]]",
     "Mae tri phlwyf yn cyfarfod yn yr hanes hwn. Saif meini Llanbedr yn Llanbedr, maen Hengaeau yn Llanfair, a meini Fonlief Hir ar y tir uchel lle mae’r hen lwybr yn croesi o Lanfair i Landanwg, y plwyf sy’n cynnwys tref Harlech. Ysgrifennodd Lewis fod bywoliaeth Llandanwg yn rheithoriaeth a Llanbedr ynghlwm wrthi, felly roedd eglwys Sant Tanwg wrth aber yr Artro ac eglwys Sant Pedr yn Llanbedr yn cael eu gwasanaethu gyda’i gilydd.[[cite:" + _ALL + "," + _IF + "," + _LD + "]]"),

    ("## The Two Stones by Llanbedr Church",
     "## Y Ddau Faen ger Eglwys Llanbedr"),
    ("Cadw records ‘the remains of two standing stones, which probably date to the Bronze Age’. The two stand about 2 metres apart. The northern stone is thin and flat, with its wide sides facing west and east, and it is about 1.8 metres high. The southern stone, which Cadw calls ‘the more impressive’, is about 3 metres high and squarish in cross-section.[[cite:" + _LB + "]]",
     "Mae Cadw yn cofnodi gweddillion dau faen hir, o’r Oes Efydd yn ôl pob tebyg. Saif y ddau tua 2 fetr oddi wrth ei gilydd. Mae’r maen gogleddol yn denau ac yn wastad, a’i ochrau llydan yn wynebu’r gorllewin a’r dwyrain, a thua 1.8 metr o uchder. Mae’r maen deheuol, y mae Cadw yn ei alw’r mwyaf trawiadol, tua 3 metr o uchder ac yn sgwâr fwy neu lai ei drawstoriad.[[cite:" + _LB + "]]"),
    ("The Royal Commission’s inspector came to them on 26 May 1914. He found ‘two pillar stones’ about 100 yards to the north-west of the parish church, ‘each of which is now enclosed within iron railings to preserve it from injury.’ He measured one at about 10 feet high, 2½ feet broad and 2 feet thick at the base, and the other at 6½ feet high, 2 feet broad and 7 inches thick, and he noted that ‘the stones bear no signs of tooling.’[[cite:" + _IL + "]]",
     "Daeth arolygydd y Comisiwn Brenhinol atynt ar 26 Mai 1914. Cafodd ddau faen piler tua 100 llath i’r gogledd-orllewin o eglwys y plwyf, pob un bellach o fewn rheiliau haearn i’w ddiogelu rhag niwed. Mesurodd un yn tua 10 troedfedd o uchder, 2½ troedfedd o led a 2 droedfedd o drwch wrth ei fôn, a’r llall yn 6½ troedfedd o uchder, 2 droedfedd o led a 7 modfedd o drwch, a nododd nad oes ôl naddu ar y meini.[[cite:" + _IL + "]]"),
    ("The two records agree in their shape: one broad, heavy pillar and one thin slab beside it. The Commission found no sign of tooling on either stone, and the larger still stands about as tall as the 10 feet that the Commission gave it a century ago.[[cite:" + _LB + "," + _IL + "]]",
     "Mae’r ddau gofnod yn cytuno ar eu siâp: un golofn lydan, drom ac un slab tenau wrth ei hochr. Ni chafodd y Comisiwn ôl naddu ar yr un o’r ddau faen, ac mae’r mwyaf yn dal i sefyll tua mor dal â’r 10 troedfedd a roddodd y Comisiwn iddo ganrif yn ôl.[[cite:" + _LB + "," + _IL + "]]"),

    ("## The Church That Was to Stand Among the Stones",
     "## Yr Eglwys a Oedd i Sefyll Ymhlith y Meini"),
    ("Samuel Lewis told a tradition of Llanbedr church in 1834. The church of St Peter, he wrote, ‘was originally intended to erect’ at a place ‘about forty yards to the right, of the road, where there are four or five broad stones, eight feet high, standing upright; but the workmen found that what they executed by day was removed at night, and therefore commenced the building on its present site.’[[cite:" + _LL + "]]",
     "Adroddodd Samuel Lewis draddodiad am eglwys Llanbedr yn 1834. Y bwriad cyntaf, meddai, oedd codi eglwys Sant Pedr mewn lle tua deugain llath i’r dde o’r ffordd, lle mae pedwar neu bump o feini llydan, wyth troedfedd o uchder, yn sefyll ar eu traed; ond canfu’r gweithwyr fod yr hyn a godent yn y dydd yn cael ei symud yn y nos, ac felly dechreuwyd yr adeilad ar ei safle presennol.[[cite:" + _LL + "]]"),
    ("The Royal Commission linked this tradition with the two stones. It wrote that Lewis’s remark ‘may refer to the remains of a carnedd or circle of which the two stones in question are the survivors.’ So in 1834 Lewis heard of four or five broad stones near the road at Llanbedr, and in 1914 the Commission found two pillar stones a hundred yards from the church.[[cite:" + _IL + "," + _LL + "]]",
     "Cysylltodd y Comisiwn Brenhinol y traddodiad hwn â’r ddau faen. Ysgrifennodd y gallai sylw Lewis gyfeirio at weddillion carnedd neu gylch y mae’r ddau faen dan sylw yn weddill ohono. Felly yn 1834 clywodd Lewis am bedwar neu bump o feini llydan ger y ffordd yn Llanbedr, ac yn 1914 cafodd y Comisiwn ddau faen piler ganllath o’r eglwys.[[cite:" + _IL + "," + _LL + "]]"),
    ("The story Lewis heard is one that the people of Llanbedr kept about their own church and their own stones, and it ties the church and the standing stones together in the memory of the parish.[[cite:" + _LL + "]]",
     "Mae’r stori a glywodd Lewis yn un a gadwodd pobl Llanbedr am eu heglwys eu hunain a’u meini eu hunain, ac mae’n clymu’r eglwys a’r meini hirion ynghyd yng nghof y plwyf.[[cite:" + _LL + "]]"),

    ("## The Spiral Stone Between the Pillars",
     "## Y Maen Troellog Rhwng y Pileri"),
    ("For about half a century the two Llanbedr stones had a smaller companion between them. The Commission recorded a boulder of andesite granite, 2 feet 9 inches high, 2 feet broad at the base and 1 foot at the top, and 14 inches thick, which ‘bears upon one of its surfaces a spiral device that is artificial and not natural.’ It had been placed between the two pillar stones by Dr Griffith Griffiths of Taltreuddyn, Llanenddwyn, ‘somewhere in the ’50’s’, and it stood there until five or six years before the Commission wrote its account.[[cite:" + _IS + "]]",
     "Am tua hanner canrif roedd gan ddau faen Llanbedr gydymaith llai rhyngddynt. Cofnododd y Comisiwn glogfaen o wenithfaen andesit, 2 droedfedd 9 modfedd o uchder, 2 droedfedd o led wrth ei fôn ac 1 droedfedd ar y brig, a 14 modfedd o drwch, sy’n dwyn ar un o’i wynebau gynllun troellog wedi’i wneud gan ddyn ac nid gan natur. Roedd Dr Griffith Griffiths o Daltreuddyn, Llanenddwyn, wedi’i osod rhwng y ddau faen piler rywbryd yn y 1850au, a safodd yno hyd bump neu chwe blynedd cyn i’r Comisiwn ysgrifennu ei adroddiad.[[cite:" + _IS + "]]"),
    ("Dr Griffiths told the Cambrian Archaeological Association at Machynlleth in 1866 how it came there. The stone, he said, ‘had been found by him in Dyffryn Ardudwy, on the hills near some early stone remains, and to save it from destruction he had brought it down into the vale and had it placed where it now is, between the two meinihirion at Llanbedr’. In 1914 the Commission found it standing upright against the outside west wall of the parish church.[[cite:" + _IS + "]]",
     "Dywedodd Dr Griffiths wrth Gymdeithas Hynafiaethau Cymru ym Machynlleth yn 1866 sut y daeth yno. Roedd wedi canfod y maen, meddai, yn Nyffryn Ardudwy, ar y bryniau ger rhai olion cerrig cynnar, ac er mwyn ei achub rhag cael ei ddinistrio roedd wedi dod ag ef i lawr i’r dyffryn a’i osod lle y mae, rhwng y ddau faen hir yn Llanbedr. Yn 1914 cafodd y Comisiwn ef yn sefyll ar ei draed yn erbyn mur gorllewinol allanol eglwys y plwyf.[[cite:" + _IS + "]]"),
    ("The design fills the upper part of the stone. It is ‘an incised groove of about an inch in width, and a depth of about one quarter of an inch, carried round seven times in ever enlarging circles’, covering a square of 12 inches. The Commission noted slight differences in the depth of the cutting, as if the carver had worked hard against a very hard stone. J. Romilly Allen, who studied it, concluded that the markings had a religious meaning and that the stone ‘in all probability belongs to the Bronze Age’.[[cite:" + _IS + "]]",
     "Mae’r cynllun yn llenwi rhan uchaf y maen. Rhych wedi’i dorri ydyw, tua modfedd o led a chwarter modfedd o ddyfnder, yn mynd o gwmpas saith gwaith mewn cylchoedd sy’n lledu o hyd, ac yn llenwi sgwâr 12 modfedd. Nododd y Comisiwn fân wahaniaethau yn nyfnder y torri, fel petai’r cerfiwr wedi gweithio’n galed yn erbyn maen caled iawn. Daeth J. Romilly Allen, a’i astudiodd, i’r casgliad fod ystyr grefyddol i’r marciau a bod y maen yn ôl pob tebyg yn perthyn i’r Oes Efydd.[[cite:" + _IS + "]]"),
    ("Marked stones were then newly noticed in Wales. An article on marked stones in Archaeologia Cambrensis in 1867 said that ‘in Wales only two, as yet, have been noticed’: the capstone of a cromlech near Clynnog church, and ‘a small stone in a field in Llanbedr parish, near Harlech.’[[cite:" + _MK + "]]",
     "Newydd sylwi ar feini marciedig yng Nghymru yr oedd pobl bryd hynny. Dywedodd erthygl am feini marciedig yn Archaeologia Cambrensis yn 1867 mai dim ond dau a welwyd hyd hynny yng Nghymru: maen capan cromlech ger eglwys Clynnog, a maen bach mewn cae ym mhlwyf Llanbedr ger Harlech.[[cite:" + _MK + "]]"),

    ("## The Parish of Llanbedr and the Artro",
     "## Plwyf Llanbedr a’r Artro"),
    ("Lewis described Llanbedr as a parish ‘situated on the river Artro, which has its source near Cwm Bychan’, seven miles long and four broad, with 403 people in 1834. The Commission followed the Artro ‘from the source of its northern branch in Cwm bychan to its arrival at the village of Llanbedr, beyond which it soon falls into Cardigan Bay.’[[cite:" + _LL + "," + _IR + "]]",
     "Disgrifiodd Lewis Lanbedr fel plwyf ar afon Artro, sy’n tarddu ger Cwm Bychan, saith milltir o hyd a phedair o led, â 403 o bobl yn 1834. Dilynodd y Comisiwn yr Artro o darddiad ei changen ogleddol yng Nghwm Bychan hyd at bentref Llanbedr, ac wedi hynny mae’n disgyn yn fuan i Fae Ceredigion.[[cite:" + _LL + "," + _IR + "]]"),
    ("Thomas Pennant came this way to Cwm Bychan. ‘We approached it through Glyn Artro,’ he wrote, ‘a little valley, watered by a river of the same name, and prettily wooded.’ After passing through the wood and climbing Dinas Porchellyn, he had before him ‘a wild horizon of rocks and rocky mountains.’[[cite:" + _PA + "]]",
     "Daeth Thomas Pennant y ffordd hon i Gwm Bychan. Aeth, meddai, drwy Lyn Artro, dyffryn bach a dyfrheir gan afon o’r un enw, ac yn goediog dlws. Wedi mynd drwy’r coed a dringo Dinas Porchellyn, roedd ganddo o’i flaen orwel gwyllt o greigiau a mynyddoedd creigiog.[[cite:" + _PA + "]]"),
    ("The Artro carries one of the great names of the Cymry. Lewis recorded that ‘according to some accounts’ a weir once stood at the mouth of the river, granted by Gwyddno Garanhir to his son Elffin, ‘by whom was discovered, in a coracle hanging from one of the poles of the weir, the infant Taliesin, who afterwards became the celebrated British bard of that name’. Elffin, Lewis wrote, had the child brought up and taught, and among the bard’s songs is one to the man who saved him.[[cite:" + _LL + "]]",
     "Mae’r Artro yn cario un o enwau mawr y Cymry. Cofnododd Lewis fod cored, yn ôl rhai hanesion, yn sefyll gynt wrth aber yr afon, a roddodd Gwyddno Garanhir i’w fab Elffin, a ganfu, mewn corwgl yn crogi wrth un o bolion y gored, y baban Taliesin, a ddaeth wedyn yn fardd enwog y Brythoniaid o’r enw hwnnw. Magodd Elffin y plentyn a’i addysgu, meddai Lewis, ac ymhlith caneuon y bardd mae un i’r gŵr a’i hachubodd.[[cite:" + _LL + "]]"),
    ("The parish keeps more stones in its hills. Among the mountains round Cwm Bychan, Lewis wrote, ‘is Carreg y Saeth, on the summit of which are a maen hir and a carnedd.’ On the shore at Mochras lived the poet Siôn Phylip, who died in 1620, and the Commission found his house still standing in 1914.[[cite:" + _LL + "," + _IR + "]]",
     "Mae’r plwyf yn cadw rhagor o feini yn ei fryniau. Ymhlith y mynyddoedd o gwmpas Cwm Bychan, ysgrifennodd Lewis, mae Carreg y Saeth, ac ar ei chopa maen hir a charnedd. Ar y traeth ym Mochras roedd y bardd Siôn Phylip yn byw, a fu farw yn 1620, a chafodd y Comisiwn ei dŷ yn dal i sefyll yn 1914.[[cite:" + _LL + "," + _IR + "]]"),
    ("The words maen hir mean a long stone, a standing stone; the plural is meini hirion, and Pennant wrote it ‘maeni hirion’ in his Tours. It is the Cymraeg name for stones like the pair at Llanbedr.[[cite:" + _GMA + "," + _GHI + "]]",
     "Ystyr maen hir yw carreg hir, carreg ar ei sefyll; y lluosog yw meini hirion, ac ysgrifennodd Pennant ‘maeni hirion’ yn ei Tours. Dyma’r enw Cymraeg ar feini fel y pâr yn Llanbedr.[[cite:" + _GMA + "," + _GHI + "]]"),

    ("## The Old Roads From Llanbedr to Harlech",
     "## Yr Hen Ffyrdd o Lanbedr i Harlech"),
    ("The Llanbedr stones stand by old roads. The Commission recorded that part of the main road between Llanbedr and Harlech is called Sarn Hir, and wrote that ‘it is probable that from very early times there existed a line of road along the coast’. The causeway ran over low ground from the crossing of the Artro to ‘the village which received the name Pen sarn because the pebbled surface or causeway terminated there.’[[cite:" + _IR + "]]",
     "Saif meini Llanbedr wrth hen ffyrdd. Cofnododd y Comisiwn fod rhan o’r brif ffordd rhwng Llanbedr a Harlech yn cael ei galw’n Sarn Hir, ac ysgrifennodd ei bod yn debygol bod llinell o ffordd ar hyd yr arfordir er yr amseroedd cynharaf. Rhedai’r sarn dros dir isel o groesfan yr Artro i’r pentref a gafodd yr enw Pen-sarn am mai yno y daeth yr wyneb caregog, neu’r sarn, i ben.[[cite:" + _IR + "]]"),
    ("A second way climbed from the coast into the hills. The Commission noted the fields of Erw Hen Sarn, ‘lying along the course of an old trackway leading from Harlech to the valley of the Artro.’ And the Royal Commission’s Coflein record of the cairn of Bryn Cader Faner places that monument on the upland stretch of a Bronze Age trackway from Llanbedr.[[cite:" + _IR + "," + _BCF + "]]",
     "Dringai ail ffordd o’r arfordir i’r bryniau. Nododd y Comisiwn gaeau Erw Hen Sarn, ar hyd hen lwybr o Harlech i ddyffryn Artro. Ac mae cofnod Coflein y Comisiwn Brenhinol am garnedd Bryn Cader Faner yn gosod yr heneb honno ar ran ucheldirol llwybr o’r Oes Efydd o Lanbedr.[[cite:" + _IR + "," + _BCF + "]]"),

    ("## Hengaeau: the Great Stone in the Sheepfold",
     "## Hengaeau: y Maen Mawr yn y Gorlan"),
    ("North of Llanbedr, on the farm of Hengaeau in the parish of Llanfair, stands a stone as tall as the greater of the Llanbedr pair. Cadw describes it as ‘a large, impressive and well-preserved standing stone’, which probably dates to the Early Bronze Age, c. 2000–1500 BC. It is some 3.0 metres high, 0.90 metres wide and 0.75 metres thick, with its longer axis running east to west.[[cite:" + _HG + "]]",
     "I’r gogledd o Lanbedr, ar fferm Hengaeau ym mhlwyf Llanfair, saif maen cyn daled â’r mwyaf o bâr Llanbedr. Mae Cadw yn ei ddisgrifio fel maen hir mawr, trawiadol ac mewn cyflwr da, o ddechrau’r Oes Efydd yn ôl pob tebyg, tua 2000–1500 CC. Mae tua 3.0 metr o uchder, 0.90 metr o led a 0.75 metr o drwch, a’i echel hwyaf yn rhedeg o’r dwyrain i’r gorllewin.[[cite:" + _HG + "]]"),
    ("The stone is now part of the farm’s work: Cadw records that it is ‘embodied in the wall of a drystone sheepfold.’ The dry walls of the fold were built to take the great stone into them. Cadw also ties it to the road over the hill: ‘The monument is associated with the Fonllech Hir prehistoric trackway.’[[cite:" + _HG + "]]",
     "Mae’r maen bellach yn rhan o waith y fferm: mae Cadw yn cofnodi ei fod wedi’i gynnwys ym mur corlan gerrig sych. Adeiladwyd muriau sych y gorlan i gynnwys y maen mawr ynddynt. Mae Cadw hefyd yn ei glymu wrth y ffordd dros y bryn: mae’r heneb yn gysylltiedig â llwybr cynhanesyddol Fonllech Hir.[[cite:" + _HG + "]]"),
    ("The name of the farm is plain Cymraeg: hen means old, ancient, and caeau are fields, so Hengaeau is the old fields. The Royal Commission called Hen Gaeau ‘a suggestive name’ when it recorded a field there called Cae’r garnedd, the cairn field, with a big heap of stones on its south side.[[cite:" + _GHE + "," + _IF + "]]",
     "Cymraeg plaen yw enw’r fferm: ystyr hen yw hen, hynafol, a chaeau yw’r meysydd, felly Hengaeau yw’r hen gaeau. Galwodd y Comisiwn Brenhinol Hen Gaeau yn ‘enw awgrymog’ pan gofnododd gae yno o’r enw Cae’r garnedd, a thomen fawr o gerrig ar ei ochr ddeheuol.[[cite:" + _GHE + "," + _IF + "]]"),
    ("In 1914 the Commission’s inspector recorded standing stones close by. About 160 yards east-south-east of Cadw’s point, at the place he called Meini Hirion, was a field named Cae meini hirion bach, ‘which doubtless obtained this name from the presence within it of two or perhaps more standing stones, and in which at the present day there remains a fine monolith nearly 10 feet in length. In the corner of the field another maenhir has been built into the wall.’[[cite:" + _IF + "]]",
     "Yn 1914 cofnododd arolygydd y Comisiwn feini hirion gerllaw. Tua 160 llath i’r dwyrain-de-ddwyrain o bwynt Cadw, yn y lle a alwodd yn Meini Hirion, roedd cae o’r enw Cae meini hirion bach, a gafodd yr enw, yn ddiau, am fod ynddo ddau neu ragor o feini hirion, ac y mae ynddo heddiw fonolith gwych bron 10 troedfedd o hyd. Yng nghornel y cae mae maen hir arall wedi’i adeiladu i mewn i’r wal.[[cite:" + _IF + "]]"),
    ("The cromlech of Gwern Einion, which Lewis noted ‘on the farm of Gwerneinion’ in the same parish, lies 0.4 mile south-east of the Hengaeau stone. It is told on its own shared page with the tombs of Dyffryn Ardudwy.[[cite:" + _LV + "]]",
     "Mae cromlech Gwern Einion, a nododd Lewis ar fferm Gwerneinion yn yr un plwyf, 0.4 milltir i’r de-ddwyrain o faen Hengaeau. Fe’i hadroddir ar ei thudalen gyffredin ei hun gyda beddrodau Dyffryn Ardudwy.[[cite:" + _LV + "]]"),

    ("## Y Fonlief Hir: the Old Way Over the Hill",
     "## Y Fonlief Hir: yr Hen Ffordd dros y Bryn"),
    ("High on the hill east of Harlech, Cadw records ‘5 standing stones, probably dating to the Bronze Age’. ‘These five standing stones,’ Cadw writes, ‘are situated along what is believed to be an ancient trackway’, and its record refers to two other scheduled monuments, ME058 and ME107.[[cite:" + _FH + "]]",
     "Yn uchel ar y bryn i’r dwyrain o Harlech, mae Cadw yn cofnodi pum maen hir, o’r Oes Efydd yn ôl pob tebyg. Mae’r pum maen hyn, meddai Cadw, yn sefyll ar hyd yr hyn a gredir yn hen lwybr, ac mae ei gofnod yn cyfeirio at ddwy heneb gofrestredig arall, ME058 ac ME107.[[cite:" + _FH + "]]"),
    ("The Royal Commission traversed the way on 7 July 1914. In Llanfair it called it ‘what is most probably a very early trackway’, going ‘in a north-easterly direction over high-lying and mostly unenclosed land, part of which is called Moel y Senicl.’ It noted that ‘two stones standing on its course were evidently intended to serve the purpose of guide stones.’ The trackway left Llanfair for Llandanwg ‘just where the Ordnance sheet shows the bench mark of 900.7’, and Cadw’s point for the five stones lies about 0.1 mile from that crossing.[[cite:" + _IF + "," + _ID + "," + _FH + "]]",
     "Teithiodd y Comisiwn Brenhinol y ffordd ar 7 Gorffennaf 1914. Yn Llanfair fe’i galwodd yn llwybr cynnar iawn yn ôl pob tebyg, yn mynd tua’r gogledd-ddwyrain dros dir uchel, heb ei gau gan mwyaf, a gelwir rhan ohono yn Foel y Senicl. Nododd fod dau faen yn sefyll ar ei hyd yn amlwg i fod yn feini arwain. Gadawai’r llwybr Lanfair am Landanwg yn union lle mae map yr Arolwg Ordnans yn dangos y nod meincnod 900.7, ac mae pwynt Cadw ar gyfer y pum maen tua 0.1 milltir o’r groesfan honno.[[cite:" + _IF + "," + _ID + "," + _FH + "]]"),
    ("In Llandanwg the Commission found the trackway ‘unquestionably old’. Shortly after entering the parish it divides, ‘one branch skirting the western slopes of Moel Goedog; the other and more important branch going directly northward. It has an average width of 10 feet, and is roughly cobbled here and there. Many upright guide stones are dotted along its course.’[[cite:" + _ID + "]]",
     "Yn Llandanwg cafodd y Comisiwn fod y llwybr yn ddi-os yn hen. Yn fuan wedi dod i mewn i’r plwyf mae’n rhannu, un gangen yn mynd ar hyd llethrau gorllewinol Moel Goedog, a’r llall, y bwysicaf, yn mynd yn syth tua’r gogledd. Mae tua 10 troedfedd o led ar gyfartaledd, a cherrig crynion garw yma a thraw. Mae llawer o feini arwain ar eu sefyll ar hyd ei gwrs.[[cite:" + _ID + "]]"),
    ("The name comes down in several spellings. The Ordnance sheet that the Commission used printed ‘Y Fonlief hir’; Cadw names the scheduled stones Fonlief Hir and the trackway Fonllech Hir. Thomas Pennant, climbing the hill from Harlech, gave the name in his Tours: ‘I must observe that this place is called Bon-lef Hir, or the loud shout or cry to battle.’[[cite:" + _IF + "," + _FH + "," + _HG + "," + _PB + "]]",
     "Daw’r enw i lawr mewn sawl sillafiad. Argraffodd map yr Arolwg Ordnans a ddefnyddiodd y Comisiwn ‘Y Fonlief hir’; mae Cadw yn enwi’r meini cofrestredig yn Fonlief Hir a’r llwybr yn Fonllech Hir. Rhoddodd Thomas Pennant, wrth ddringo’r bryn o Harlech, yr enw yn ei Tours: ‘Rhaid i mi nodi,’ meddai, ‘fod y lle hwn yn cael ei alw’n Bon-lef Hir, sef y waedd uchel neu’r gri i’r gad.’[[cite:" + _IF + "," + _FH + "," + _HG + "," + _PB + "]]"),
    ("Pennant described the hill in his Tours. ‘From Harlech I ascended a very steep hill,’ he wrote, ‘and on my way observed several maeni hirion, and circles formed of large common pebble-stones, and of different diameters; sometimes appears circle within circle; in other places, they intersect each other.’ He added that ‘one of the maeni hirion is of a distinguished size.’[[cite:" + _PB + "]]",
     "Disgrifiodd Pennant y bryn yn ei Tours. O Harlech, meddai, dringodd fryn serth iawn, a gwelodd ar y ffordd sawl maen hir, a chylchoedd o gerrig crynion mawr cyffredin, o wahanol feintiau; weithiau cylch o fewn cylch; mewn mannau eraill maent yn croesi ei gilydd. Ychwanegodd fod un o’r meini hirion o faint nodedig.[[cite:" + _PB + "]]"),
    ("Beyond the hill, Pennant wrote, ‘the road is intolerably bad and stoney’, and he went on that way to Glyn.[[cite:" + _PB + "," + _FH + "]]",
     "Y tu hwnt i’r bryn, ysgrifennodd Pennant, roedd y ffordd yn anhygoel o ddrwg a charegog, ac aeth ymlaen y ffordd honno i’r Glyn.[[cite:" + _PB + "," + _FH + "]]"),

    ("## Circles, Forts and Old Walls Along the Way",
     "## Cylchoedd, Caerau a Hen Furiau ar hyd y Ffordd"),
    ("The country round the Fonlief Hir stones is full of the works of early people. On the south-western slope of Moel Goedog, 0.8 mile to the north-east, the Commission recorded two stone circles about 50 yards apart, each about 20 feet across. Edward Lhuyd drew them ‘as they appeared about 1698’.[[cite:" + _ID + "]]",
     "Mae’r wlad o gwmpas meini Fonlief Hir yn llawn o waith pobl gynnar. Ar lethr de-orllewinol Moel Goedog, 0.8 milltir i’r gogledd-ddwyrain, cofnododd y Comisiwn ddau gylch cerrig tua 50 llath oddi wrth ei gilydd, pob un tua 20 troedfedd ar draws. Tynnodd Edward Lhuyd luniau ohonynt fel yr oeddent tua 1698.[[cite:" + _ID + "]]"),
    ("On the top of the same hill, 0.9 mile to the north-east, is Y Gaer, which the Commission called ‘one of the finest of the hill forts of the county, and the meeting place of the three parishes of Llandanwg, Llanfair, and Talsarnau.’ Its enclosure is about 250 yards across, and on its northern side it is defended by three banks.[[cite:" + _ID + "]]",
     "Ar ben yr un bryn, 0.9 milltir i’r gogledd-ddwyrain, mae Y Gaer, a alwodd y Comisiwn yn un o fryngaerau gorau’r sir, a man cyfarfod tri phlwyf Llandanwg, Llanfair a Thalsarnau. Mae ei lloc tua 250 llath ar draws, ac ar ei hochr ogleddol fe’i hamddiffynnir gan dri chlawdd.[[cite:" + _ID + "]]"),
    ("Close to the trackway, about 0.2 mile from the five stones, the Commission recorded Maen Eglwys, ‘a huge stone placed on the boundary line’ of Llanfair and Llandanwg. It thought the stone ‘probably received its name from some ceremony that took place at or upon it on the occasion of beating the parish bounds.’[[cite:" + _IF + "]]",
     "Yn agos at y llwybr, tua 0.2 milltir o’r pum maen, cofnododd y Comisiwn Maen Eglwys, maen anferth ar y ffin rhwng Llanfair a Llandanwg. Tybiai fod y maen yn ôl pob tebyg wedi cael ei enw o ryw seremoni ynddo neu arno wrth guro ffiniau’r plwyf.[[cite:" + _IF + "]]"),
    ("Lower down towards Harlech lie the enclosures called Muriau Gwyddelod. Lewis wrote that on the mountains of Llandanwg were ‘numerous foundations and remains of the rude dwellings of wood-rangers, erected for the purpose of accommodating the hunters, and called by the Welsh Gyttiawr Gwyddelod.’ Pennant had called them the cottages of the wood rangers, raised ‘by our remotest ancestors’, and the Commission measured the chief enclosure at about 60 feet across inside.[[cite:" + _LD + "," + _PB + "," + _ID + "]]",
     "Yn is i lawr tua Harlech mae’r llociau a elwir Muriau Gwyddelod. Ysgrifennodd Lewis fod ar fynyddoedd Llandanwg lawer o sylfeini a gweddillion anheddau garw coedwigwyr, a godwyd i letya’r helwyr, ac a elwir gan y Cymry yn Gyttiau’r Gwyddelod. Roedd Pennant wedi’u galw’n fythynnod y coedwigwyr, a godwyd gan ein hynafiaid pellaf, a mesurodd y Comisiwn y prif loc yn tua 60 troedfedd ar draws o’r tu mewn.[[cite:" + _LD + "," + _PB + "," + _ID + "]]"),
    ("Near Harlech itself, Pennant wrote, ‘was found the celebrated piece of antiquity, on which the learned have thought fit to bestow the name of Torques’: ‘a wreathed rod of gold, about four feet long, with three spiral furrows’, whose ends ‘turn back like pot-hooks.’ In his day it was in the hands of Sir Roger Mostyn.[[cite:" + _PT + "]]",
     "Ger Harlech ei hun, ysgrifennodd Pennant, y caed yr hynafiaeth enwog y rhoddodd y dysgedig yr enw Torques arni: gwialen blethedig o aur, tua phedair troedfedd o hyd, â thair rhych droellog, a’i phennau’n troi’n ôl fel bachau crochan. Yn ei ddydd ef roedd ym meddiant Syr Roger Mostyn.[[cite:" + _PT + "]]"),

    ("## The People of the Three Parishes",
     "## Pobl y Tri Phlwyf"),
    ("The same hillsides were later home to some of the great writers of Cymraeg. Y Lasynys, 0.9 mile north-north-west of the Fonlief Hir stones, was ‘the home of the Rev. Ellis Wynne, author of Y Bardd Cwsg’, who died in 1734. In Llanfair, the house of Gerddi Bluog is ‘traditionally stated to be the birthplace of Edmund Prys, archdeacon of Merioneth, and author of the Welsh version of the Psalms’.[[cite:" + _ID + "," + _IF + "]]",
     "Roedd yr un llethrau yn gartref yn ddiweddarach i rai o lenorion mawr y Gymraeg. Y Lasynys, 0.9 milltir i’r gogledd-gogledd-orllewin o feini Fonlief Hir, oedd cartref y Parchedig Ellis Wynne, awdur Gweledigaetheu y Bardd Cwsc, a fu farw yn 1734. Yn Llanfair, dywedir yn ôl traddodiad mai yn nhŷ Gerddi Bluog y ganed Edmwnd Prys, archddiacon Meirionnydd, awdur y Salmau Cymraeg.[[cite:" + _ID + "," + _IF + "]]"),
    ("Llanfair has its own place in the old story of Wales. Lewis wrote that the parish ‘was visited, towards the latter part of the twelfth century, by Archbishop Baldwin, accompanied by Giraldus Cambrensis’, who spent a night there on the way from Tywyn to Nefyn. Its church of St Mary stands, in Lewis’s words, ‘in a very retired spot under the shelter of some precipitous mountains’.[[cite:" + _LV + "]]",
     "Mae gan Lanfair ei lle ei hun yn hen hanes Cymru. Ysgrifennodd Lewis fod yr Archesgob Baldwin, gyda Gerallt Gymro, wedi dod i’r plwyf tua diwedd y ddeuddegfed ganrif, gan dreulio noson yno ar y ffordd o Dywyn i Nefyn. Saif ei heglwys, a gysegrwyd i Fair, mewn llecyn neilltuedig iawn dan gysgod mynyddoedd serth, yng ngeiriau Lewis.[[cite:" + _LV + "]]"),

    ("## The Stones of Ardudwy",
     "## Meini Ardudwy"),
    ("These three monuments stand among many early remains in Ardudwy. Lewis wrote that Ardudwy ‘abounds with numerous Druidical remains and relics of British antiquity’. South of Llanbedr are the chambered tombs of Dyffryn Ardudwy, 2.6 miles away, and the tomb of Cors-y-gedol, 2.9 miles to the south-south-east; farther south lie the long cairns of Carneddau Hengwm and the stone circles above Barmouth.[[cite:" + _L13 + "]]",
     "Saif y tair heneb hyn ymhlith llawer o olion cynnar yn Ardudwy. Ysgrifennodd Lewis fod Ardudwy yn llawn o olion derwyddol a chreiriau hynafiaeth y Brythoniaid. I’r de o Lanbedr mae beddrodau siambr Dyffryn Ardudwy, 2.6 milltir i ffwrdd, a beddrod Cors-y-gedol, 2.9 milltir i’r de-de-ddwyrain; ymhellach i’r de mae carneddau hir Carneddau Hengwm a’r cylchoedd cerrig uwchben y Bermo.[[cite:" + _L13 + "]]"),
    ("To the north-east the same trackway leads into the hills towards Bryn Cader Faner, 3.7 miles from the Fonlief Hir stones, whose crown of upright slabs stands on a knoll with wide views to the coast. The Royal Commission’s Coflein record sets it on the upland stretch of the Bronze Age trackway from Llanbedr, so the stones by Llanbedr church, the great stone at Hengaeau, the five stones of Fonlief Hir and the cairn of Bryn Cader Faner all stand along the old ways between the coast and the hills.[[cite:" + _BCF + "," + _ALL + "]]",
     "I’r gogledd-ddwyrain mae’r un llwybr yn arwain i’r bryniau tua Bryn Cader Faner, 3.7 milltir o feini Fonlief Hir, y saif ei choron o slabiau ar eu sefyll ar fryncyn â golygfeydd eang tua’r arfordir. Mae cofnod Coflein y Comisiwn Brenhinol yn ei gosod ar ran ucheldirol llwybr yr Oes Efydd o Lanbedr, felly mae’r meini ger eglwys Llanbedr, y maen mawr yn Hengaeau, pum maen Fonlief Hir a charnedd Bryn Cader Faner i gyd yn sefyll ar hyd yr hen ffyrdd rhwng yr arfordir a’r bryniau.[[cite:" + _BCF + "," + _ALL + "]]"),

    ("## Why Do the Stones of Llanbedr and Fonlief Hir Matter?",
     "## Pam Mae Meini Llanbedr a Fonlief Hir yn Bwysig?"),
    ("They show a Bronze Age country that still lies plain on the ground. Two stones by the church at Llanbedr, one broad pillar and one thin slab, stand in the village on the Artro. A stone 3 metres high stands in a sheepfold on the old fields of Hengaeau. Five stones mark the way over the hill above Harlech, the place that Pennant recorded as Bon-lef Hir, on the road that the Commission traversed in 1914, 10 feet wide with guide stones along it.[[cite:" + _ALL + "," + _IL + "," + _ID + "," + _PB + "]]",
     "Maent yn dangos gwlad o’r Oes Efydd sy’n dal yn amlwg ar y tir. Saif dau faen ger yr eglwys yn Llanbedr, un golofn lydan ac un slab tenau, yn y pentref ar lan yr Artro. Saif maen 3 metr o uchder mewn corlan ar hen gaeau Hengaeau. Mae pum maen yn nodi’r ffordd dros y bryn uwchben Harlech, y lle a gofnododd Pennant fel Bon-lef Hir, ar y ffordd a deithiodd y Comisiwn yn 1914, 10 troedfedd o led a meini arwain ar ei hyd.[[cite:" + _ALL + "," + _IL + "," + _ID + "," + _PB + "]]"),
    ("The people of Ardudwy have kept these stones in their lives. They kept the tradition of the church that was to have stood among them, they built a sheepfold round the stone at Hengaeau, iron railings were set round the Llanbedr pair to keep them from harm, and a doctor of Llanenddwyn brought a carved spiral stone down from the hills to stand between them. From the sea at the mouth of the Artro to the cairn on the hills, the standing stones of Llanbedr and Fonlief Hir still mark the roads of the Britons of Ardudwy in the Bronze Age.[[cite:" + _LL + "," + _HG + "," + _IL + "," + _IS + "]]",
     "Mae pobl Ardudwy wedi cadw’r meini hyn yn eu bywydau. Cadwasant draddodiad yr eglwys a oedd i fod i sefyll yn eu plith, adeiladasant gorlan o gwmpas y maen yn Hengaeau, gosodwyd rheiliau haearn am bâr Llanbedr i’w cadw rhag niwed, a daeth meddyg o Lanenddwyn â maen troellog cerfiedig i lawr o’r bryniau i sefyll rhyngddynt. O’r môr wrth aber yr Artro hyd at y garnedd ar y bryniau, mae meini hirion Llanbedr a Fonlief Hir yn dal i nodi ffyrdd Brythoniaid Ardudwy yn yr Oes Efydd.[[cite:" + _LL + "," + _HG + "," + _IL + "," + _IS + "]]"),

    ("-> place-tombs-of-dyffryn-ardudwy-and-llanfair.html | Tombs and Stone Circle of Dyffryn Ardudwy and Llanfair",
     "-> place-tombs-of-dyffryn-ardudwy-and-llanfair.html | Siambrau Claddu a Chylch Cerrig Dyffryn Ardudwy a Llanfair"),
    ("-> place-llech-idris-and-the-standing-stones-of-meirionnydd.html | Llech Idris and the Standing Stones of Meirionnydd",
     "-> place-llech-idris-and-the-standing-stones-of-meirionnydd.html | Llech Idris a Meini Hirion Meirionnydd"),
    ("-> place-dyffryn-ardudwy-chambered-tomb.html | Dyffryn Ardudwy Chambered Tomb",
     "-> place-dyffryn-ardudwy-chambered-tomb.html | Beddrod Siambr Dyffryn Ardudwy"),
    ("-> place-carneddau-hengwm-and-the-circles-of-ardudwy.html | Carneddau Hengwm and the Stone Circles of Ardudwy",
     "-> place-carneddau-hengwm-and-the-circles-of-ardudwy.html | Carneddau Hengwm a Chylchoedd Cerrig Ardudwy"),
    ("-> place-bryn-cader-faner-cairn-circle.html | Bryn Cader Faner Cairn Circle",
     "-> place-bryn-cader-faner-cairn-circle.html | Carnedd Gylch Bryn Cader Faner"),
    ("-> place-harlech.html | Harlech Castle",
     "-> place-harlech.html | Castell Harlech"),
    ("-> town-harlech.html | Harlech",
     "-> town-harlech.html | Harlech (tref)"),
    ("-> town-barmouth.html | Barmouth",
     "-> town-barmouth.html | Y Bermo"),
    ("-> town-dyffryn-ardudwy.html | Dyffryn Ardudwy",
     "-> town-dyffryn-ardudwy.html | Dyffryn Ardudwy (pentref)"),
    ("-> place-stone-rows-of-arthog-and-cregennen.html | The Stone Rows and Standing Stones of Arthog and Cregennen",
     "-> place-stone-rows-of-arthog-and-cregennen.html | Rhesi Cerrig a Meini Hirion Arthog a Chregennan"),
    ("-> person-taliesin.html | Taliesin, Chief of the Bards",
     "-> person-taliesin.html | Taliesin, Pen Beirdd"),
    ("-> person-elffin.html | Elffin ap Gwyddno",
     "-> person-elffin.html | Elffin ap Gwyddno"),
    ("-> person-ellis-wynne.html | Ellis Wynne",
     "-> person-ellis-wynne.html | Ellis Wynne, Lasynys"),
    ("-> person-edmwnd-prys.html | Edmwnd Prys",
     "-> person-edmwnd-prys.html | Edmwnd Prys, Archddiacon Meirionnydd"),
    ("-> place-maen-llia-standing-stone.html | Maen Llia Standing Stone",
     "-> place-maen-llia-standing-stone.html | Maen Hir Maen Llia"),
    ("-> story-stones.html | The Standing Stones of Wales",
     "-> story-stones.html | Meini Hirion Cymru"),
])

PLACES = [
    ("standing-stones-of-llanbedr-and-fonlief-hir", "The Standing Stones of Llanbedr and Fonlief Hir", "Meini Hirion Llanbedr a Fonlief Hir", "ancient", 52.82190, -4.10381,
     "Bronze Age", "stone", "",
     "Three Bronze Age monuments of Ardudwy: the pair of standing stones by Llanbedr church, the great standing stone in a sheepfold at Hengaeau, Llanfair, and the five stones along the Fonlief Hir trackway above Harlech.",
     "Tair heneb o’r Oes Efydd yn Ardudwy: y pâr o feini hirion ger eglwys Llanbedr, y maen hir mawr mewn corlan yn Hengaeau, Llanfair, a’r pum maen ar hyd llwybr Fonlief Hir uwchben Harlech."),
]

PHOTOS = {
 'standing-stones-of-llanbedr-and-fonlief-hir': ('Standing stone close to Fonlief Hir - geograph.org.uk - 8423466.jpg', 'A standing stone by the old way of Fonlief Hir, above Harlech', 'Maen hir ger hen ffordd Fonlief Hir, uwchben Harlech', "Gordon Hatton, CC BY-SA 2.0"),
}
