"""The fuller place pages, monuments of Wales, batch 30, part 63 (src/place_long.py explains the format; it takes every
file's LONG, whatever its era): ONE shared page for four scheduled standing stones of Carmarthenshire, from the edge of
the Black Mountain to the hills of Caeo: the pair of standing stones on Mynydd Myddfai (CM041, filed by Cadw under
Llanddeusant), Bryngwyn Standing Stone (CM155) and Ffairfach Standing Stone (CM325), both in the community of Dyffryn
Cennen by Llandeilo, and Nant Cilgwyn Standing Stone in Cynwyl Gaeo (CM361). Page id
"standing-stones-of-myddfai-dyffryn-cennen-and-caeo", pinned on Mynydd Myddfai.
Written from Cadw's scheduled-monument records (Cadw's text as reproduced by AncientMonuments.uk under the Open
Government Licence; taken from /tmp/mon/research/night30.md because Cadw, Coflein and AncientMonuments.uk are blocked
from the cloud; no Coflein record numbers were gathered, so no Coflein cite is given for the stones) and Samuel Lewis,
A Topographical Dictionary of Wales (London, 1834), vol. 1 'Cayo, otherwise Cynwyl-Gaio' and vol. 2 'Mothvey
(Myddvai)' and 'Llandilo-Vawr', read on the Internet Archive. The RCAHMW Carmarthenshire Inventory (1917) could not be
found on the Internet Archive, so it is not used. Reused keys: m59-lewis-llanddeusant, m59-cadw-nanttarw,
m59-cadw-waunllwyd, m59-cadw-mynyddbach (file 59), m09-cadw-llwyndu (file 09), g44-mj-myddfai and lg3-genuki-myddfai
(the Physicians of Myddfai and the cairns of Mynydd Bach), g73-coflein-garngoch (Garn Goch), pl-nt-dolaucothi
(Dolaucothi and the fort at Pumsaint), sp-cynwyl-lbs (Saint Cynwyl).
Care taken: Cadw's record of the Mynydd Myddfai pair gives no date, so no date is given for it; the other three keep
Cadw's "probably" Bronze Age. Cadw's line on religious or ceremonial function is given only for Nant Cilgwyn, whose
record carries it. Lewis's suppositions (the habitations near the Cennen, the battle of Maes Llan Wrthwl, the Roman
town of Caeo) stay his. No stone is placed in a hamlet or valley that its record does not name.
Distances from lat/lon (Cadw: Mynydd Myddfai 51.94113,-3.73711; Bryngwyn 51.88473,-3.93293; Ffairfach 51.87600,
-3.99678; Nant Cilgwyn 52.01543,-3.95081; Nant Tarw 51.91859,-3.71879; Waun Llwyd 51.90530,-3.73311; Mynydd Bach
Trecastell 51.96591,-3.69975; site places: Llandeilo 51.885,-3.992; Pumsaint 52.049,-3.958; Llandovery fort 51.995,
-3.795; Carreg Cennen 51.854,-3.936; Dinefwr 51.877,-4.018; Garn Goch 51.902,-3.9038; Talley Abbey 51.977,-3.990;
Bethlehem 51.917,-3.939): Mynydd Myddfai to Bryngwyn 9.2 miles WSW; Bryngwyn to Ffairfach 2.8 WSW; Ffairfach to Nant
Cilgwyn 9.8 NNE; Bryngwyn to Nant Cilgwyn 9.1 N; Mynydd Myddfai to Nant Cilgwyn 10.4 WNW; Mynydd Myddfai to Ffairfach
11.9 WSW; Mynydd Myddfai to Nant Tarw 1.7 SSE, to Waun Llwyd 2.5 S, to Mynydd Bach Trecastell 2.3 NE, to Llandovery
4.5 NNW; Bryngwyn to Carreg Cennen 2.1 S, to Llandeilo 2.5 W, to Garn Goch 1.7 NE, to Bethlehem 2.2 N; Ffairfach to
Llandeilo 0.7 NNE, to Dinefwr 0.9 W, to Carreg Cennen 3.0 ESE; Nant Cilgwyn to Pumsaint 2.3 N, to Talley Abbey 3.1
SSW, to Llandovery 6.8 ESE.
House rules (EDITORIAL.md): Britons and Cymry; Cymraeg and the Cymry on English pages; miles, metres only for sizes;
the site speaks as "I" and never says how "I" feels; no opening times or prices. New sources have the prefix m63-.
No Wikipedia.
Each page is written as (English, Cymraeg) pairs, so the two languages always pair up line by line.
"""
from person_long_common import src

LONG, CITES = {}, {}

_CADW = ("Cadw’s scheduled-monument record (Open Government Licence), as reproduced by AncientMonuments.uk",
         "Cofnod heneb gofrestredig Cadw (Trwydded Llywodraeth Agored), fel y’i hatgynhyrchir gan AncientMonuments.uk")
_IA = "https://archive.org/details/"
_AM = "https://ancientmonuments.uk/"
_LEWBY = ("Samuel Lewis (scan on the Internet Archive)", "Samuel Lewis (sgan ar yr Internet Archive)")

_MM = "m63-cadw-mynyddmyddfai"
_BG = "m63-cadw-bryngwyn"
_FF = "m63-cadw-ffairfach"
_NC = "m63-cadw-nantcilgwyn"
_LM = "m63-lewis-myddfai"
_LL = "m63-lewis-llandeilo"
_LC = "m63-lewis-cayo"
_LD = "m59-lewis-llanddeusant"
_NT = "m59-cadw-nanttarw"
_WL = "m59-cadw-waunllwyd"
_MB = "m59-cadw-mynyddbach"
_LW = "m09-cadw-llwyndu"
_MY = "g44-mj-myddfai"
_GE = "lg3-genuki-myddfai"
_GG = "g73-coflein-garngoch"
_DC = "pl-nt-dolaucothi"
_CY = "sp-cynwyl-lbs"
_ALL = _MM + "," + _BG + "," + _FF + "," + _NC
_DATED = _BG + "," + _FF + "," + _NC


def _page(pairs):
    return dict(en=[a for a, b in pairs], cy=[b for a, b in pairs])


# ---------- the sources ----------
CITES[_MM] = src(
    "Cadw: CM041", "Cadw: CM041", "Mynydd Myddfai Standing Stones, Llanddeusant, scheduled monument CM041", *_CADW,
    "Cadw’s description: the remains of a pair of standing stones. The south-west stone measures 1.6 m high, 2.5 m wide and 0.7 m deep; it is earthfast and has an irregular profile rising to a pointed top. The north-east stone measures 2.2 m high, 1.1 m wide and 0.1 m deep; it is earthfast, a flat slab aligned in the same direction as the other.",
    "Disgrifiad Cadw: gweddillion pâr o feini hirion. Mae’r maen de-orllewinol yn 1.6 m o uchder, 2.5 m o led a 0.7 m o ddyfnder; mae wedi’i sefydlu yn y ddaear ac mae ganddo amlinell afreolaidd yn codi i frig pigfain. Mae’r maen gogledd-ddwyreiniol yn 2.2 m o uchder, 1.1 m o led a 0.1 m o ddyfnder; mae wedi’i sefydlu yn y ddaear, yn slab gwastad wedi’i osod i’r un cyfeiriad â’r llall.",
    url=_AM + "130624-mynydd-myddfai-standing-stones-llanddeusant")
CITES[_BG] = src(
    "Cadw: CM155", "Cadw: CM155", "Bryngwyn Standing Stone, Cyngor Bro Dyffryn Cennen, scheduled monument CM155", *_CADW,
    "Cadw’s description: the remains of a standing stone, which probably dates to the Bronze Age (c. 2300–800 BC). The stone measures 2.1 m high and is 0.5 m square; broken c. 0.5 m above the base, it has been repaired.",
    "Disgrifiad Cadw: gweddillion maen hir, o’r Oes Efydd yn ôl pob tebyg (tua 2300–800 CC). Mae’r maen yn 2.1 m o uchder ac yn 0.5 m wrth 0.5 m; torrodd tua 0.5 m uwchben y bôn, ac fe’i trwsiwyd.",
    url=_AM + "128300-bryngwyn-standing-stone-cyngor-bro-dyffryn-cennen")
CITES[_FF] = src(
    "Cadw: CM325", "Cadw: CM325", "Ffairfach Standing Stone, Cyngor Bro Dyffryn Cennen, scheduled monument CM325", *_CADW,
    "Cadw’s description: an impressive standing stone, probably dating to the Bronze Age (c. 2300–800 BC). It is a large block of stone, standing 1.6 m in height and measuring 0.9 m in thickness and 0.7 m in width.",
    "Disgrifiad Cadw: maen hir trawiadol, o’r Oes Efydd yn ôl pob tebyg (tua 2300–800 CC). Bloc mawr o garreg ydyw, yn sefyll 1.6 m o uchder, 0.9 m o drwch a 0.7 m o led.",
    url=_AM + "129571-ffairfach-standing-stone-cyngor-bro-dyffryn-cennen")
CITES[_NC] = src(
    "Cadw: CM361", "Cadw: CM361", "Nant Cilgwyn Standing Stone, Cynwyl Gaeo, scheduled monument CM361", *_CADW,
    "Cadw’s description: a fine quartzitic standing stone, probably dating to the Bronze Age (c. 2300–800 BC), situated within improved pasture on the rounded slopes above and to the north of the Nant Cilgwyn. It measures 1.1 m in height, 1 m in thickness from north-west to south-east and 0.7 m in width. ‘Such standing stones are assumed to have had some form of religious or ceremonial function – they may have formed a link to the celestial landscape that ruled the days, seasons’.",
    "Disgrifiad Cadw: maen hir cwartsitig gwych, o’r Oes Efydd yn ôl pob tebyg (tua 2300–800 CC), mewn porfa wedi’i gwella ar y llethrau crwn uwchben Nant Cilgwyn ac i’r gogledd ohoni. Mae’n 1.1 m o uchder, 1 m o drwch o’r gogledd-orllewin i’r de-ddwyrain a 0.7 m o led. Tybir bod gan feini hirion o’r fath ryw swyddogaeth grefyddol neu seremonïol, ac efallai eu bod yn ddolen â’r wybren a reolai’r dyddiau a’r tymhorau.",
    url=_AM + "130657-nant-cilgwyn-standing-stone-cynwyl-gaeo")
CITES[_LM] = src(
    "Lewis, 1834, ‘Mothvey (Myddvai)’", "Lewis, 1834, ‘Mothvey (Myddvai)’",
    "Samuel Lewis, A Topographical Dictionary of Wales, vol. 2 (London, 1834), ‘Mothvey (Myddvai)’", *_LEWBY,
    "A parish of the Upper and Lower divisions in the hundred of Perveth, Carmarthenshire, ‘3 miles (S.) from Llandovery’, with 1,192 inhabitants; ‘watered by the rivers Towy, Rhythan, Gwytherig, Sevin, Clydach, Bran, and Usk, which last river is said to have its source among the Black Mountains within its limits. The surface is boldly undulated, and in some parts hilly and even mountainous’; ‘The luxuriant richness of the vales is finely contrasted with the rugged barrenness of the mountains’. The church ‘is dedicated to St. Michael, from which circumstance the parish is sometimes called “Llanvihangel Myddvai”’; in the churchyard ‘an ancient yew tree, twenty-five feet, and a sycamore, fifty-four feet, in girth’; ‘in the year 1807, thirty small silver coins were found near the ruins of Dol Hywel chapel. In a field not far from the vicarage-house, called Monks’ Field, are two tumuli. In the mountainous district is Craig Cwm Clyd, a rock nearly sixty yards in perpendicular height.’ ‘During the thirteenth century this place was much frequented by physicians, among whom was Rhiwallon, who, in conjunction with his three sons, during his residence here, distinguished himself by a manuscript treatise on the practice of physic’; ‘Tradition affirms that his descendants continued to follow the practice of medicine at this place till within the memory of persons living at the beginning of the present century.’",
    "Plwyf o ddwy ran, yr Uchaf a’r Isaf, yng nghantref Perfedd, Sir Gaerfyrddin, tair milltir i’r de o Lanymddyfri, â 1,192 o drigolion; fe’i dyfrheir gan afonydd Tywi, Rhythan, Gwydderig, Sefin, Clydach, Brân a Wysg, a dywedir bod tarddiad yr olaf ymhlith y Mynyddoedd Duon o fewn ei ffiniau. Mae’r tir yn donnog iawn, ac mewn mannau’n fryniog a hyd yn oed yn fynyddig; mae cyfoeth toreithiog y dyffrynnoedd yn wrthgyferbyniad hardd i ddiffeithwch garw’r mynyddoedd. Mae’r eglwys wedi’i chysegru i Sant Mihangel, ac am hynny gelwir y plwyf weithiau yn Llanfihangel Myddfai; yn y fynwent mae hen ywen, pum troedfedd ar hugain o gwmpas, a sycamorwydden, pum deg pedair troedfedd o gwmpas. Yn 1807 cafwyd deg ar hugain o ddarnau arian bach ger adfeilion capel Dôl Hywel; mewn cae heb fod ymhell o’r ficerdy, a elwir Cae’r Mynachod, mae dau dwmpath; yn y rhan fynyddig mae Craig Cwm Clyd, craig bron drigain llath o uchder syth. Yn y drydedd ganrif ar ddeg roedd meddygon yn cyrchu’n fawr i’r lle, ac yn eu plith Rhiwallon, a wnaeth enw iddo’i hun, gyda’i dri mab, â llawysgrif ar arfer meddygaeth; yn ôl traddodiad, parhaodd ei ddisgynyddion i arfer meddygaeth yno hyd o fewn cof pobl a oedd yn fyw ar ddechrau’r ganrif.",
    url=_IA + "topographicaldic12lewi")
CITES[_LL] = src(
    "Lewis, 1834, ‘Llandilo-Vawr’", "Lewis, 1834, ‘Llandilo-Vawr’",
    "Samuel Lewis, A Topographical Dictionary of Wales, vol. 2 (London, 1834), ‘Llandilo-Vawr (Llan-Deilo-Vawr)’", *_LEWBY,
    "A parish of the hundreds of Perveth, Cayo and Iscennen, with ‘the hamlets of Bryn y Beirdd, Glyn-Aman, Pentrev Cwn, Trecastell, and Tregib, in the hundred of Iscennen’, and 5,149 inhabitants. ‘The name of this place is derived from the dedication of its church to St. Teilo, an eminent British saint’. The town ‘derived all its former importance and present historical interest from the neighbouring castle of Dinas Vawr, or Dynevor, originally erected as a royal palace, by Roderic the Great, sovereign of all Wales’; in the castle, ‘in the tenth century, was deposited a copy of the celebrated code of laws compiled and enacted by Hywel Dda’. ‘The town is beautifully situated on an eminence rising from the right bank of the river Towy’. ‘About four miles from the town, and in that part of the parish which is in the hundred of Iscennen, are the remains of Carreg Cennen castle, occupying the summit of an isolated rock, nearly one hundred yards in perpendicular height, at the base of which flows the small river Cennen, from which it derives its name’; ‘some coins of the Emperor Domitian, which have been found here within the last few years, lead to an opinion of its occupation by the Romans; and a stone hatchet has been found in the immediate vicinity, which is evidently of a date anterior to the use of metal in Britain’. ‘Near the source of the small river Cennen are numerous excavations, the interior surface of which is covered with fine grass: these are supposed to have been habitations of the aboriginal Britons’.",
    "Plwyf yng nghantrefi Perfedd, Caeo ac Is Cennen, â threfgorddau Bryn-y-beirdd, Glynaman, Pentref Cwn, Trecastell a Thregib yng nghantref Is Cennen, a 5,149 o drigolion. Daw enw’r lle o gysegru ei eglwys i Sant Teilo, sant Brythonig enwog. Cafodd y dref ei holl bwysigrwydd gynt, a’i diddordeb hanesyddol yn nyddiau Lewis, o gastell cyfagos Dinas Fawr neu Ddinefwr, a godwyd yn wreiddiol yn llys brenhinol gan Rodri Fawr, brenin Cymru gyfan; yn y castell, yn y ddegfed ganrif, y cadwyd copi o’r cyfreithiau enwog a luniwyd ac a ddeddfwyd gan Hywel Dda. Saif y dref yn hardd ar godiad tir o lan dde afon Tywi. Tua phedair milltir o’r dref, yn y rhan o’r plwyf sydd yng nghantref Is Cennen, mae olion castell Carreg Cennen, ar ben craig unig bron gan llath o uchder syth, ac wrth ei throed mae afon fach Cennen, sy’n rhoi ei henw iddo; mae rhai darnau arian o eiddo’r Ymerawdwr Domitian, a gafwyd yno ychydig flynyddoedd ynghynt, yn arwain at y farn i’r Rhufeiniaid fod yno, a chafwyd bwyell garreg gerllaw sy’n amlwg o gyfnod cyn defnyddio metel ym Mhrydain. Ger tarddiad afon fach Cennen mae llawer o bantiau, a’u hwyneb mewnol dan laswellt mân; tybid mai anheddau’r Brythoniaid cynharaf oeddent.",
    url=_IA + "topographicaldic12lewi")
CITES[_LC] = src(
    "Lewis, 1834, ‘Cayo’", "Lewis, 1834, ‘Cayo’",
    "Samuel Lewis, A Topographical Dictionary of Wales, vol. 1 (London, 1834), ‘Cayo, otherwise Cynwyl-Gaio’", *_LEWBY,
    "A parish in the higher division of the hundred of Cayo, ‘8 miles (N.W. by N.) from Llandovery, intersected by the road from that town to Lampeter, and containing 1971 inhabitants’; ‘in some ancient writings it is called Caer Gaio, a name evidently implying that it was defended either by a castle or some other military work’; ‘According to tradition, a large town was erected here by the Romans, the houses of which, being chiefly of brick, obtained for it the name of Y drev Goch yn Neheubarth, or the “Red Town in South Wales.”’ ‘The rivers Cothy and Twrch unite in this parish.’ ‘The church, dedicated to St. Cynwyl, is a spacious structure’; ‘There were anciently chapels of ease at Court y Cadno, in the north-eastern part of the parish, and at Pump Saint’. ‘At a place called Pant y Polion stood two monumental stones’, on one of which was the inscription ‘Servator fidei, patriæque semper amator, Hic Paulinus jacet, cultor pientissimus æqui’; ‘This memorial is supposed to have been in honour of a warrior, who fell in a great battle which took place at Maes Llan Wrthwl, in this parish, between the Romans and the Britons’. ‘At Cwm Cothi there are some remains of ancient mines, now called Gogovau mines, supposed to have been worked by the Romans’; ‘two beautiful torques of gold, ploughed up on the estate of John Johnes, Esq., of Dolcothy’. ‘On the road to Llandewy Brevi are the remains of a Roman causeway, called Sarn Helen’. ‘There are several tumuli in the vicinity, especially near Pont Rhyd Remus’.",
    "Plwyf yn rhan uchaf cantref Caeo, wyth milltir i’r gogledd-orllewin wrth ogledd o Lanymddyfri, a’r ffordd o’r dref honno i Lanbedr Pont Steffan yn ei groesi, â 1,971 o drigolion; mewn rhai hen ysgrifau fe’i gelwir yn Gaer Gaio, enw sy’n amlwg yn awgrymu ei fod wedi’i amddiffyn gan gastell neu ryw waith milwrol arall. Yn ôl traddodiad, codwyd tref fawr yno gan y Rhufeiniaid, a chan mai o friciau yr oedd ei thai’n bennaf, cafodd yr enw Y Dref Goch yn Neheubarth. Mae afonydd Cothi a Thwrch yn uno yn y plwyf. Mae’r eglwys, a gysegrwyd i Sant Cynwyl, yn adeilad helaeth; gynt roedd capeli anwes yng Nghwrt-y-cadno, yng ngogledd-ddwyrain y plwyf, ac ym Mhumsaint. Mewn lle o’r enw Pant-y-polion safai dau faen coffa, ac ar un ohonynt yr arysgrif ‘Servator fidei, patriæque semper amator, Hic Paulinus jacet, cultor pientissimus æqui’ (Ceidwad y ffydd a charwr ei wlad bob amser, yma y gorwedd Paulinus, a feithrinodd gyfiawnder yn dduwiolaf); tybid mai er cof am ryfelwr a syrthiodd mewn brwydr fawr ym Maes Llan Wrthwl, yn y plwyf, rhwng y Rhufeiniaid a’r Brythoniaid y codwyd ef. Yng Nghwm Cothi mae olion hen fwyngloddiau, a elwir bellach yn Ogofâu, y tybir i’r Rhufeiniaid eu gweithio; aredig dwy dorch aur hardd ar ystad John Johnes o Ddolaucothi. Ar y ffordd i Landdewi Brefi mae olion sarn Rufeinig o’r enw Sarn Helen. Mae nifer o dwmpathau gerllaw, yn enwedig ger Pont Rhyd Remus.",
    url=_IA + "topographicaldic11lewi")


LONG["standing-stones-of-myddfai-dyffryn-cennen-and-caeo"] = _page([
    ("Four standing-stone sites of Carmarthenshire are told together on this page, from the edge of the Black Mountain in the east to the hills of Caeo in the north. On Mynydd Myddfai, near the headwaters of the Usk, a pair of stones stands. By Llandeilo, in the community of Dyffryn Cennen, the stone of Bryngwyn and the stone of Ffairfach stand 2.8 miles apart. And in the parish of Cynwyl Gaeo, on the slopes above the Nant Cilgwyn, a single stone of quartzite stands in the pasture.[[cite:" + _ALL + "]]",
     "Mae pedwar safle maen hir o Sir Gaerfyrddin yn cael eu hadrodd gyda’i gilydd ar y dudalen hon, o ymyl y Mynydd Du yn y dwyrain i fryniau Caeo yn y gogledd. Ar Fynydd Myddfai, ger blaenau Wysg, mae pâr o feini’n sefyll. Ger Llandeilo, yng nghymuned Dyffryn Cennen, mae maen Bryngwyn a maen Ffair-fach yn sefyll 2.8 milltir ar wahân. Ac ym mhlwyf Cynwyl Gaeo, ar y llethrau uwchben Nant Cilgwyn, mae maen unigol o gwartsit yn sefyll yn y borfa.[[cite:" + _ALL + "]]"),
    ("Their Cadw records are short, so their story is told here with the country round them: the parish of the Physicians of Myddfai, the valley under Carreg Cennen and the royal seat of Dinefwr, and the parish of Caeo with its gold mines and Roman road, as Samuel Lewis described them in 1834.[[cite:" + _ALL + "," + _LM + "," + _LL + "," + _LC + "]]",
     "Mae cofnodion Cadw amdanynt yn fyr, felly adroddir eu hanes yma gyda’r wlad o’u cwmpas: plwyf Meddygon Myddfai, y dyffryn islaw Carreg Cennen a llys brenhinol Dinefwr, a phlwyf Caeo gyda’i fwyngloddiau aur a’i ffordd Rufeinig, fel y’u disgrifiwyd gan Samuel Lewis yn 1834.[[cite:" + _ALL + "," + _LM + "," + _LL + "," + _LC + "]]"),
    ("|| Kind | Five standing stones: a pair and three single stones[[cite:" + _ALL + "]]",
     "|| Math | Pum maen hir: pâr a thri maen unigol[[cite:" + _ALL + "]]"),
    ("|| Monuments | Mynydd Myddfai Standing Stones (CM041); Bryngwyn Standing Stone (CM155); Ffairfach Standing Stone (CM325); Nant Cilgwyn Standing Stone, Cynwyl Gaeo (CM361)[[cite:" + _ALL + "]]",
     "|| Henebion | Meini Hirion Mynydd Myddfai (CM041); Maen Hir Bryngwyn (CM155); Maen Hir Ffair-fach (CM325); Maen Hir Nant Cilgwyn, Cynwyl Gaeo (CM361)[[cite:" + _ALL + "]]"),
    ("|| Where | Mynydd Myddfai on the edge of the Black Mountain; Dyffryn Cennen by Llandeilo; Cynwyl Gaeo, Carmarthenshire[[cite:" + _ALL + "]]",
     "|| Ble | Mynydd Myddfai ar ymyl y Mynydd Du; Dyffryn Cennen ger Llandeilo; Cynwyl Gaeo, Sir Gaerfyrddin[[cite:" + _ALL + "]]"),
    ("|| Date | Bryngwyn, Ffairfach and Nant Cilgwyn: probably Bronze Age, c. 2300–800 BC (Cadw); Mynydd Myddfai: no date in its record[[cite:" + _ALL + "]]",
     "|| Dyddiad | Bryngwyn, Ffair-fach a Nant Cilgwyn: o’r Oes Efydd yn ôl pob tebyg, tua 2300–800 CC (Cadw); Mynydd Myddfai: dim dyddiad yn ei gofnod[[cite:" + _ALL + "]]"),
    ("|| Tallest | The north-east stone on Mynydd Myddfai, 2.2 metres[[cite:" + _MM + "]]",
     "|| Talaf | Y maen gogledd-ddwyreiniol ar Fynydd Myddfai, 2.2 metr[[cite:" + _MM + "]]"),
    ("|| Recorded | Cadw scheduled monument records; the parishes round them by Samuel Lewis (1834)[[cite:" + _ALL + "," + _LM + "," + _LL + "," + _LC + "]]",
     "|| Cofnodwyd | Cofnodion henebion cofrestredig Cadw; y plwyfi o’u cwmpas gan Samuel Lewis (1834)[[cite:" + _ALL + "," + _LM + "," + _LL + "," + _LC + "]]"),

    ("## Where Are These Standing Stones?",
     "## Ble Mae’r Meini Hirion Hyn?"),
    ("The four sites lie across the middle of Carmarthenshire. The pair on Mynydd Myddfai is the eastern-most. Bryngwyn is 9.2 miles to its west-south-west, and Ffairfach, the western-most and southern-most of the four, is 2.8 miles beyond Bryngwyn in the same direction. Nant Cilgwyn, the northern-most, is 9.1 miles north of Bryngwyn and 10.4 miles west-north-west of Mynydd Myddfai. The pin of this page is on Mynydd Myddfai.[[cite:" + _ALL + "]]",
     "Mae’r pedwar safle’n gorwedd ar draws canol Sir Gaerfyrddin. Y pâr ar Fynydd Myddfai yw’r mwyaf dwyreiniol. Mae Bryngwyn 9.2 milltir i’r gorllewin-de-orllewin ohono, a Ffair-fach, y mwyaf gorllewinol a’r mwyaf deheuol o’r pedwar, 2.8 milltir y tu hwnt i Fryngwyn i’r un cyfeiriad. Mae Nant Cilgwyn, y mwyaf gogleddol, 9.1 milltir i’r gogledd o Fryngwyn a 10.4 milltir i’r gorllewin-gogledd-orllewin o Fynydd Myddfai. Mae pin y dudalen hon ar Fynydd Myddfai.[[cite:" + _ALL + "]]"),
    ("Between them runs the Tywi. Lewis placed Myddfai ‘3 miles (S.) from Llandovery’ and wrote that the town of Llandeilo ‘is beautifully situated on an eminence rising from the right bank of the river Towy’. Caeo, he wrote, lay ‘8 miles (N.W. by N.) from Llandovery, intersected by the road from that town to Lampeter’. So the stones stand round the middle Tywi: Mynydd Myddfai on the hills to the south-east, Bryngwyn and Ffairfach by Llandeilo, and Nant Cilgwyn in the hills to the north.[[cite:" + _LM + "," + _LL + "," + _LC + "]]",
     "Rhyngddynt mae afon Tywi’n rhedeg. Gosododd Lewis Fyddfai dair milltir i’r de o Lanymddyfri, ac ysgrifennodd fod tref Llandeilo yn sefyll yn hardd ar godiad tir o lan dde afon Tywi. Roedd Caeo, meddai, wyth milltir i’r gogledd-orllewin wrth ogledd o Lanymddyfri, a’r ffordd o’r dref honno i Lanbedr Pont Steffan yn ei groesi. Felly mae’r meini’n sefyll o gwmpas canol Dyffryn Tywi: Mynydd Myddfai ar y bryniau i’r de-ddwyrain, Bryngwyn a Ffair-fach ger Llandeilo, a Nant Cilgwyn yn y bryniau i’r gogledd.[[cite:" + _LM + "," + _LL + "," + _LC + "]]"),

    ("## The Pair on Mynydd Myddfai",
     "## Y Pâr ar Fynydd Myddfai"),
    ("Mynydd Myddfai is the mountain of the parish of Myddfai. Cadw files its pair of stones under Llanddeusant. The two stones are very different in shape. The south-western stone is low and broad: 1.6 metres high, 2.5 metres wide and 0.7 metres deep, earthfast, with an irregular profile rising to a pointed top.[[cite:" + _MM + "]]",
     "Mynydd Myddfai yw mynydd plwyf Myddfai. Mae Cadw yn ffeilio ei bâr o feini dan Landdeusant. Mae’r ddau faen yn wahanol iawn o ran siâp. Mae’r maen de-orllewinol yn isel ac yn llydan: 1.6 metr o uchder, 2.5 metr o led a 0.7 metr o ddyfnder, wedi’i sefydlu yn y ddaear, ag amlinell afreolaidd yn codi i frig pigfain.[[cite:" + _MM + "]]"),
    ("The north-eastern stone is taller and thin: 2.2 metres high, 1.1 metres wide and only 0.1 metres deep, a flat slab. Cadw records it as ‘a flat slab aligned in the same direction as the other’, so the two stones are set the same way on the hill. At 2.2 metres it is the tallest stone on this page.[[cite:" + _MM + "]]",
     "Mae’r maen gogledd-ddwyreiniol yn dalach ac yn denau: 2.2 metr o uchder, 1.1 metr o led a dim ond 0.1 metr o ddyfnder, yn slab gwastad. Mae Cadw yn ei gofnodi fel slab gwastad wedi’i osod i’r un cyfeiriad â’r llall, felly mae’r ddau faen wedi’u gosod yr un ffordd ar y bryn. Ar 2.2 metr dyma’r maen talaf ar y dudalen hon.[[cite:" + _MM + "]]"),
    ("Cadw’s record of this pair gives no date. The pair stands among monuments that Cadw does date. The Nant Tarw stone circles, probably of the Bronze Age, are 1.7 miles to the south-south-east; the stone setting on Waun Llwyd, of the Late Neolithic or Early Bronze Age, is 2.5 miles to the south; and the two stone circles on Mynydd Bach Trecastell, probably of the Bronze Age, are 2.3 miles to the north-east. All three are told on their own page, the stone circles of the Usk headwaters.[[cite:" + _MM + "," + _NT + "," + _WL + "," + _MB + "]]",
     "Nid yw cofnod Cadw am y pâr hwn yn rhoi dyddiad. Saif y pâr ymhlith henebion y mae Cadw yn eu dyddio. Mae cylchoedd cerrig Nant Tarw, o’r Oes Efydd yn ôl pob tebyg, 1.7 milltir i’r de-dde-ddwyrain; mae trefniant cerrig Waun Llwyd, o’r Oes Neolithig Ddiweddar neu’r Oes Efydd Gynnar, 2.5 milltir i’r de; ac mae’r ddau gylch cerrig ar Fynydd Bach Trecastell, o’r Oes Efydd yn ôl pob tebyg, 2.3 milltir i’r gogledd-ddwyrain. Adroddir hanes y tri ar eu tudalen eu hunain, cylchoedd cerrig blaenau Wysg.[[cite:" + _MM + "," + _NT + "," + _WL + "," + _MB + "]]"),
    ("The stones are 4.5 miles south-south-east of Llandovery. Lewis wrote that the parish of Myddfai was ‘watered by the rivers Towy, Rhythan, Gwytherig, Sevin, Clydach, Bran, and Usk, which last river is said to have its source among the Black Mountains within its limits’. So the Mynydd Myddfai pair stands in a parish that Lewis tied to the source of the Usk.[[cite:" + _MM + "," + _LM + "]]",
     "Mae’r meini 4.5 milltir i’r de-dde-ddwyrain o Lanymddyfri. Ysgrifennodd Lewis fod plwyf Myddfai yn cael ei ddyfrhau gan afonydd Tywi, Rhythan, Gwydderig, Sefin, Clydach, Brân a Wysg, a bod tarddiad yr olaf, yn ôl y sôn, ymhlith y Mynyddoedd Duon o fewn ei ffiniau. Felly mae pâr Mynydd Myddfai yn sefyll mewn plwyf a gysylltodd Lewis â tharddiad Wysg.[[cite:" + _MM + "," + _LM + "]]"),

    ("## Myddfai, the Parish of the Physicians",
     "## Myddfai, Plwyf y Meddygon"),
    ("Lewis described the land of Myddfai as a land of contrasts. ‘The surface is boldly undulated, and in some parts hilly and even mountainous’, he wrote, and ‘The luxuriant richness of the vales is finely contrasted with the rugged barrenness of the mountains’. In the mountainous part of the parish he named Craig Cwm Clyd, ‘a rock nearly sixty yards in perpendicular height’.[[cite:" + _LM + "]]",
     "Disgrifiodd Lewis dir Myddfai fel tir o wrthgyferbyniadau. Mae’r tir yn donnog iawn, ysgrifennodd, ac mewn mannau’n fryniog a hyd yn oed yn fynyddig, ac mae cyfoeth toreithiog y dyffrynnoedd yn wrthgyferbyniad hardd i ddiffeithwch garw’r mynyddoedd. Yn rhan fynyddig y plwyf enwodd Graig Cwm Clyd, craig bron drigain llath o uchder syth.[[cite:" + _LM + "]]"),
    ("The parish has other old monuments too. Lewis recorded that ‘In a field not far from the vicarage-house, called Monks’ Field, are two tumuli’, and that ‘in the year 1807, thirty small silver coins were found near the ruins of Dol Hywel chapel’. The history of the parish, Myddfai: Its Land and Peoples, records nine or ten cairns on Mynydd Bach, and names the two largest Tomen y Rhos and Carn Pant Meddygon.[[cite:" + _LM + "," + _GE + "]]",
     "Mae gan y plwyf hen henebion eraill hefyd. Cofnododd Lewis fod dau dwmpath mewn cae heb fod ymhell o’r ficerdy, a elwir Cae’r Mynachod, ac i ddeg ar hugain o ddarnau arian bach gael eu canfod yn 1807 ger adfeilion capel Dôl Hywel. Mae hanes y plwyf, Myddfai: Its Land and Peoples, yn cofnodi naw neu ddeg carnedd ar Fynydd Bach, ac yn enwi’r ddwy fwyaf yn Domen y Rhos a Charn Pant Meddygon.[[cite:" + _LM + "," + _GE + "]]"),
    ("Lewis gave the church its dedication: it ‘is dedicated to St. Michael, from which circumstance the parish is sometimes called “Llanvihangel Myddvai”’. In its churchyard, he wrote, stood ‘an ancient yew tree, twenty-five feet, and a sycamore, fifty-four feet, in girth’.[[cite:" + _LM + "]]",
     "Rhoddodd Lewis gysegriad yr eglwys: Sant Mihangel, ac am hynny, meddai, gelwir y plwyf weithiau yn Llanfihangel Myddfai. Yn y fynwent, ysgrifennodd, safai hen ywen bum troedfedd ar hugain o gwmpas, a sycamorwydden bum deg pedair troedfedd o gwmpas.[[cite:" + _LM + "]]"),
    ("Myddfai is best known for its physicians. Lewis wrote: ‘During the thirteenth century this place was much frequented by physicians, among whom was Rhiwallon, who, in conjunction with his three sons, during his residence here, distinguished himself by a manuscript treatise on the practice of physic’. He added: ‘Tradition affirms that his descendants continued to follow the practice of medicine at this place till within the memory of persons living at the beginning of the present century.’[[cite:" + _LM + "]]",
     "Mae Myddfai yn fwyaf adnabyddus am ei meddygon. Ysgrifennodd Lewis fod meddygon yn cyrchu’n fawr i’r lle yn y drydedd ganrif ar ddeg, ac yn eu plith Rhiwallon, a wnaeth enw iddo’i hun, gyda’i dri mab, tra bu’n byw yno, â llawysgrif ar arfer meddygaeth. Ychwanegodd fod traddodiad yn dweud i’w ddisgynyddion barhau i arfer meddygaeth yno hyd o fewn cof pobl a oedd yn fyw ar ddechrau’r ganrif.[[cite:" + _LM + "]]"),
    ("The story of how Rhiwallon came by his skill belongs to the lake below the Black Mountain. The lady of Llyn y Fan Fach married a young man of Blaensawdde near Llanddeusant; she met her eldest son, Rhiwallon, at Llidiad y Meddygon and gave him a bag of medical prescriptions, saying that he and his family would be the most skilful physicians in the country for many generations. Lewis wrote of that lake, in the parish of Llanddeusant, that ‘The river Sawdde has its source in this lake’. The full story is told on the page of the Physicians of Myddfai.[[cite:" + _MY + "," + _LD + "]]",
     "Mae’r stori am sut y cafodd Rhiwallon ei fedr yn perthyn i’r llyn islaw’r Mynydd Du. Priododd arglwyddes Llyn y Fan Fach ŵr ifanc o Flaensawdde ger Llanddeusant; cyfarfu â’i mab hynaf, Rhiwallon, yn Llidiad y Meddygon a rhoi iddo gwdyn o gyfarwyddiadau meddygol, gan ddweud mai ef a’i deulu fyddai meddygon medrusaf y wlad am genedlaethau lawer. Ysgrifennodd Lewis am y llyn hwnnw, ym mhlwyf Llanddeusant, mai ynddo y mae tarddiad afon Sawdde. Adroddir y stori’n llawn ar dudalen Meddygon Myddfai.[[cite:" + _MY + "," + _LD + "]]"),

    ("## Bryngwyn, by Llandeilo",
     "## Bryngwyn, ger Llandeilo"),
    ("Bryngwyn, the white hill, gives its name to the next stone. It stands in the community of Dyffryn Cennen, 2.5 miles east of Llandeilo. Cadw dates it probably to the Bronze Age, c. 2300–800 BC. It is a slender pillar, 2.1 metres high and 0.5 metres square.[[cite:" + _BG + "]]",
     "Bryngwyn sy’n rhoi ei enw i’r maen nesaf. Saif yng nghymuned Dyffryn Cennen, 2.5 milltir i’r dwyrain o Landeilo. Mae Cadw yn ei ddyddio i’r Oes Efydd yn ôl pob tebyg, tua 2300–800 CC. Colofn fain ydyw, 2.1 metr o uchder a 0.5 metr wrth 0.5 metr.[[cite:" + _BG + "]]"),
    ("!! mon-bryngwyn-stone", "!! mon-bryngwyn-stone"),
    ("The Bryngwyn stone has been broken and mended. Cadw records that it was ‘broken c 0.5m above the base’ and ‘has been repaired’, so the pillar stands again to its full height of 2.1 metres.[[cite:" + _BG + "]]",
     "Mae maen Bryngwyn wedi’i dorri a’i drwsio. Mae Cadw yn cofnodi iddo dorri tua 0.5 metr uwchben y bôn ac iddo gael ei drwsio, felly mae’r golofn yn sefyll eto i’w huchder llawn o 2.1 metr.[[cite:" + _BG + "]]"),
    ("The stone has great neighbours. Garn Goch, the red cairn, is 1.7 miles to its north-east. Its larger fort, Y Gaer Fawr, is a very large stone-walled hillfort on an isolated ridge, most likely of the Late Bronze Age or Iron Age, and one of the largest hillforts in Wales. The village of Bethlehem lies 2.2 miles north of the stone.[[cite:" + _BG + "," + _GG + "]]",
     "Mae gan y maen gymdogion mawr. Mae Garn Goch 1.7 milltir i’r gogledd-ddwyrain ohono. Mae ei chaer fwyaf, Y Gaer Fawr, yn fryngaer fawr iawn â muriau cerrig ar grib unig, o ddiwedd yr Oes Efydd neu’r Oes Haearn yn fwyaf tebygol, ac yn un o fryngaerau mwyaf Cymru. Mae pentref Bethlehem 2.2 milltir i’r gogledd o’r maen.[[cite:" + _BG + "," + _GG + "]]"),
    ("Carreg Cennen castle is 2.1 miles to the south of the stone. Lewis described it ‘occupying the summit of an isolated rock, nearly one hundred yards in perpendicular height, at the base of which flows the small river Cennen, from which it derives its name’. The Cennen gives its name to the community of Dyffryn Cennen, the valley of the Cennen, in which both Bryngwyn and Ffairfach stand.[[cite:" + _BG + "," + _FF + "," + _LL + "]]",
     "Mae castell Carreg Cennen 2.1 milltir i’r de o’r maen. Disgrifiodd Lewis ef ar ben craig unig, bron gan llath o uchder syth, ac wrth ei throed afon fach Cennen, sy’n rhoi ei henw iddo. Mae Cennen yn rhoi ei henw hefyd i gymuned Dyffryn Cennen, lle saif Bryngwyn a Ffair-fach.[[cite:" + _BG + "," + _FF + "," + _LL + "]]"),
    ("Lewis also recorded finds round the castle rock older than the castle. ‘Some coins of the Emperor Domitian, which have been found here within the last few years, lead to an opinion of its occupation by the Romans’, he wrote, ‘and a stone hatchet has been found in the immediate vicinity, which is evidently of a date anterior to the use of metal in Britain.’ Near the source of the Cennen he noted ‘numerous excavations, the interior surface of which is covered with fine grass’, which in his words ‘are supposed to have been habitations of the aboriginal Britons’.[[cite:" + _LL + "]]",
     "Cofnododd Lewis hefyd ddarganfyddiadau o amgylch craig y castell sy’n hŷn na’r castell. Yn ei eiriau ef, roedd rhai darnau arian o eiddo’r Ymerawdwr Domitian, a gafwyd yno ychydig flynyddoedd ynghynt, yn arwain at y farn i’r Rhufeiniaid fod yno, a chafwyd bwyell garreg gerllaw a oedd yn amlwg o gyfnod cyn defnyddio metel ym Mhrydain. Ger tarddiad Cennen nododd lawer o bantiau, a’u hwyneb mewnol dan laswellt mân; tybid, meddai, mai anheddau’r Brythoniaid cynharaf oeddent.[[cite:" + _LL + "]]"),

    ("## The Ffairfach Stone",
     "## Maen Ffair-fach"),
    ("The next stone stands at Ffairfach, 2.8 miles west-south-west of Bryngwyn and 0.7 miles south-south-west of Llandeilo. Cadw calls it ‘an impressive standing stone’ and dates it probably to the Bronze Age, c. 2300–800 BC.[[cite:" + _FF + "]]",
     "Mae maen nesaf y dudalen hon yn sefyll yn Ffair-fach, 2.8 milltir i’r gorllewin-de-orllewin o Fryngwyn a 0.7 milltir i’r de-dde-orllewin o Landeilo. Mae Cadw yn ei alw’n faen hir trawiadol ac yn ei ddyddio i’r Oes Efydd yn ôl pob tebyg, tua 2300–800 CC.[[cite:" + _FF + "]]"),
    ("!! mon-ffairfach-stone", "!! mon-ffairfach-stone"),
    ("It is a different shape from Bryngwyn. Where Bryngwyn is a slim pillar, Ffairfach is ‘a large block of stone’, 1.6 metres high, 0.9 metres thick and 0.7 metres wide: shorter, but much heavier in build.[[cite:" + _FF + "," + _BG + "]]",
     "Mae ei siâp yn wahanol i Fryngwyn. Lle mae Bryngwyn yn golofn fain, mae Ffair-fach yn floc mawr o garreg, 1.6 metr o uchder, 0.9 metr o drwch a 0.7 metr o led: byrrach, ond llawer trymach ei wneuthuriad.[[cite:" + _FF + "," + _BG + "]]"),
    ("The stone stands 0.9 miles east of Dinefwr. Lewis wrote that Llandeilo ‘derived all its former importance and present historical interest from the neighbouring castle of Dinas Vawr, or Dynevor, originally erected as a royal palace, by Roderic the Great, sovereign of all Wales’, and that in the castle, ‘in the tenth century, was deposited a copy of the celebrated code of laws compiled and enacted by Hywel Dda’.[[cite:" + _FF + "," + _LL + "]]",
     "Saif y maen 0.9 milltir i’r dwyrain o Ddinefwr. Ysgrifennodd Lewis fod Llandeilo wedi cael ei holl bwysigrwydd gynt o gastell cyfagos Dinas Fawr neu Ddinefwr, a godwyd yn wreiddiol yn llys brenhinol gan Rodri Fawr, brenin Cymru gyfan, ac mai yn y castell, yn y ddegfed ganrif, y cadwyd copi o’r cyfreithiau enwog a luniwyd ac a ddeddfwyd gan Hywel Dda.[[cite:" + _FF + "," + _LL + "]]"),
    ("The town itself is named from its saint. ‘The name of this place is derived from the dedication of its church to St. Teilo, an eminent British saint’, Lewis wrote. In his day the parish of Llandeilo Fawr reached across three hundreds, and in the hundred of Iscennen he named the hamlets of ‘Bryn y Beirdd, Glyn-Aman, Pentrev Cwn, Trecastell, and Tregib’.[[cite:" + _LL + "]]",
     "Mae’r dref ei hun wedi’i henwi ar ôl ei sant. Daw enw’r lle, ysgrifennodd Lewis, o gysegru ei eglwys i Sant Teilo, sant Brythonig enwog. Yn ei ddydd ef roedd plwyf Llandeilo Fawr yn ymestyn ar draws tri chantref, ac yng nghantref Is Cennen enwodd drefgorddau Bryn-y-beirdd, Glynaman, Pentref Cwn, Trecastell a Thregib.[[cite:" + _LL + "]]"),
    ("So the two stones of Dyffryn Cennen stand between three great places of the Cymry: Dinefwr on the west, Carreg Cennen on the south and Garn Goch on the north-east. Carreg Cennen is 3.0 miles east-south-east of the Ffairfach stone.[[cite:" + _FF + "," + _BG + "," + _LL + "," + _GG + "]]",
     "Felly mae dau faen Dyffryn Cennen yn sefyll rhwng tri o leoedd mawr y Cymry: Dinefwr i’r gorllewin, Carreg Cennen i’r de a Garn Goch i’r gogledd-ddwyrain. Mae Carreg Cennen 3.0 milltir i’r dwyrain-de-ddwyrain o faen Ffair-fach.[[cite:" + _FF + "," + _BG + "," + _LL + "," + _GG + "]]"),

    ("## Nant Cilgwyn, in the Hills of Caeo",
     "## Nant Cilgwyn, ym Mryniau Caeo"),
    ("The last stone of this page stands in the parish of Cynwyl Gaeo, 9.8 miles north-north-east of Ffairfach. Cadw records ‘a fine quartzitic standing stone’, probably of the Bronze Age, c. 2300–800 BC, in improved pasture on the rounded slopes above and to the north of the Nant Cilgwyn.[[cite:" + _NC + "]]",
     "Mae maen olaf y dudalen hon yn sefyll ym mhlwyf Cynwyl Gaeo, 9.8 milltir i’r gogledd-ogledd-ddwyrain o Ffair-fach. Mae Cadw yn cofnodi maen hir cwartsitig gwych, o’r Oes Efydd yn ôl pob tebyg, tua 2300–800 CC, mewn porfa wedi’i gwella ar y llethrau crwn uwchben Nant Cilgwyn ac i’r gogledd ohoni.[[cite:" + _NC + "]]"),
    ("!! mon-nant-cilgwyn-stone", "!! mon-nant-cilgwyn-stone"),
    ("It is the shortest stone on this page, 1.1 metres high, but thick: 1 metre from north-west to south-east and 0.7 metres wide. Its stone is quartzite. Cadw adds a line on stones of this kind: ‘Such standing stones are assumed to have had some form of religious or ceremonial function – they may have formed a link to the celestial landscape that ruled the days, seasons’.[[cite:" + _NC + "]]",
     "Dyma’r maen byrraf ar y dudalen hon, 1.1 metr o uchder, ond yn drwchus: 1 metr o’r gogledd-orllewin i’r de-ddwyrain a 0.7 metr o led. Cwartsit yw ei garreg. Mae Cadw yn ychwanegu llinell am feini o’r fath: tybir bod gan feini hirion fel hyn ryw swyddogaeth grefyddol neu seremonïol, ac efallai eu bod yn ddolen â’r wybren a reolai’r dyddiau a’r tymhorau.[[cite:" + _NC + "]]"),
    ("The stone is 2.3 miles south of Pumsaint and 3.1 miles north-north-east of Talley Abbey. Lewis wrote of the parish: ‘The rivers Cothy and Twrch unite in this parish’, and ‘The church, dedicated to St. Cynwyl, is a spacious structure’. Cynwyl was a saint of the Old North who settled in the fertile mountain basin of Caeo, where the parish of Cynwyl Gaeo carries his name.[[cite:" + _NC + "," + _LC + "," + _CY + "]]",
     "Mae’r maen 2.3 milltir i’r de o Bumsaint a 3.1 milltir i’r gogledd-ogledd-ddwyrain o Abaty Talyllychau. Ysgrifennodd Lewis am y plwyf fod afonydd Cothi a Thwrch yn uno ynddo, a bod yr eglwys, a gysegrwyd i Sant Cynwyl, yn adeilad helaeth. Sant o’r Hen Ogledd oedd Cynwyl a ymgartrefodd ym masn mynyddig ffrwythlon Caeo, lle mae plwyf Cynwyl Gaeo yn dwyn ei enw.[[cite:" + _NC + "," + _LC + "," + _CY + "]]"),
    ("Lewis gave Caeo a long history. ‘In some ancient writings it is called Caer Gaio, a name evidently implying that it was defended either by a castle or some other military work’, he wrote, and ‘According to tradition, a large town was erected here by the Romans, the houses of which, being chiefly of brick, obtained for it the name of Y drev Goch yn Neheubarth, or the “Red Town in South Wales.”’ He named old chapels of ease ‘at Court y Cadno, in the north-eastern part of the parish, and at Pump Saint’.[[cite:" + _LC + "]]",
     "Rhoddodd Lewis hanes hir i Gaeo. Mewn rhai hen ysgrifau, meddai, fe’i gelwir yn Gaer Gaio, enw sy’n amlwg yn awgrymu ei fod wedi’i amddiffyn gan gastell neu ryw waith milwrol arall; ac yn ôl traddodiad, codwyd tref fawr yno gan y Rhufeiniaid, a chan mai o friciau yr oedd ei thai’n bennaf, cafodd yr enw Y Dref Goch yn Neheubarth. Enwodd hen gapeli anwes yng Nghwrt-y-cadno, yng ngogledd-ddwyrain y plwyf, ac ym Mhumsaint.[[cite:" + _LC + "]]"),
    ("The parish holds the gold mines of Dolaucothi. Lewis wrote: ‘At Cwm Cothi there are some remains of ancient mines, now called Gogovau mines, supposed to have been worked by the Romans’. Gold was mined at Dolaucothi at least two thousand years ago, and the Roman fort at Pumsaint was dug in the 1980s and 1990s. Lewis also recorded ‘two beautiful torques of gold, ploughed up on the estate of John Johnes, Esq., of Dolcothy’.[[cite:" + _LC + "," + _DC + "]]",
     "Yn y plwyf mae mwyngloddiau aur Dolaucothi. Ysgrifennodd Lewis fod olion hen fwyngloddiau yng Nghwm Cothi, a elwir bellach yn Ogofâu, y tybir i’r Rhufeiniaid eu gweithio. Cloddiwyd aur yn Nolaucothi o leiaf ddwy fil o flynyddoedd yn ôl, a chloddiwyd y gaer Rufeinig ym Mhumsaint yn yr 1980au a’r 1990au. Cofnododd Lewis hefyd ddwy dorch aur hardd a gafwyd wrth aredig ar ystad John Johnes o Ddolaucothi.[[cite:" + _LC + "," + _DC + "]]"),
    ("Caeo has old stones of a later age too. Lewis wrote that ‘At a place called Pant y Polion stood two monumental stones’, one of them carved with the Latin lines ‘Servator fidei, patriæque semper amator, Hic Paulinus jacet, cultor pientissimus æqui’: here lies Paulinus, keeper of the faith and lover of his country. The memorial, in Lewis’s words, ‘is supposed to have been in honour of a warrior, who fell in a great battle which took place at Maes Llan Wrthwl, in this parish, between the Romans and the Britons’. He named the Roman road too, ‘a Roman causeway, called Sarn Helen’, and wrote that ‘There are several tumuli in the vicinity, especially near Pont Rhyd Remus’.[[cite:" + _LC + "]]",
     "Mae gan Gaeo hen feini o oes ddiweddarach hefyd. Ysgrifennodd Lewis fod dau faen coffa yn sefyll mewn lle o’r enw Pant-y-polion, ac ar un ohonynt y llinellau Lladin ‘Servator fidei, patriæque semper amator, Hic Paulinus jacet, cultor pientissimus æqui’: yma y gorwedd Paulinus, ceidwad y ffydd a charwr ei wlad. Yn ôl Lewis, tybid mai er cof am ryfelwr a syrthiodd mewn brwydr fawr ym Maes Llan Wrthwl, yn y plwyf, rhwng y Rhufeiniaid a’r Brythoniaid y codwyd y maen. Enwodd y ffordd Rufeinig hefyd, sarn Rufeinig o’r enw Sarn Helen, ac ysgrifennodd fod nifer o dwmpathau gerllaw, yn enwedig ger Pont Rhyd Remus.[[cite:" + _LC + "]]"),

    ("## Who Raised the Stones?",
     "## Pwy a Gododd y Meini?"),
    ("Cadw dates three of these stones, Bryngwyn, Ffairfach and Nant Cilgwyn, probably to the Bronze Age, c. 2300–800 BC: the age of metal-working in Wales, which followed the Neolithic, the age of the first farmers. The pair on Mynydd Myddfai has no date in its record.[[cite:" + _DATED + "," + _MM + "]]",
     "Mae Cadw yn dyddio tri o’r meini hyn, Bryngwyn, Ffair-fach a Nant Cilgwyn, i’r Oes Efydd yn ôl pob tebyg, tua 2300–800 CC: oes gweithio metel yng Nghymru, a ddaeth ar ôl yr Oes Neolithig, oes y ffermwyr cyntaf. Nid oes dyddiad i’r pâr ar Fynydd Myddfai yn ei gofnod.[[cite:" + _DATED + "," + _MM + "]]"),
    ("The stones show how differently their builders worked. On Mynydd Myddfai they set two stones together, a broad low stone with a pointed top and a thin slab set the same way. At Bryngwyn they raised a slim square pillar more than two metres high. At Ffairfach they chose a heavy block, and at Nant Cilgwyn a thick, low stone of quartzite.[[cite:" + _ALL + "]]",
     "Mae’r meini’n dangos mor wahanol y gweithiai eu codwyr. Ar Fynydd Myddfai gosodasant ddau faen gyda’i gilydd, maen llydan isel â brig pigfain a slab tenau wedi’i osod yr un ffordd. Ym Mryngwyn codasant golofn sgwâr fain dros ddau fetr o uchder. Yn Ffair-fach dewisasant floc trwm, ac yn Nant Cilgwyn faen trwchus, isel o gwartsit.[[cite:" + _ALL + "]]"),
    ("Some of them stand by works of other ages. The Mynydd Myddfai pair is close to the Bronze Age circles of the Usk headwaters, Bryngwyn is close to the great fort of Garn Goch, and Nant Cilgwyn stands in the parish of the Roman gold mines.[[cite:" + _ALL + "," + _NT + "," + _GG + "," + _DC + "]]",
     "Mae rhai ohonynt yn sefyll ger gwaith oesoedd eraill. Mae pâr Mynydd Myddfai yn agos at gylchoedd Oes Efydd blaenau Wysg, mae Bryngwyn yn agos at gaer fawr Garn Goch, ac mae Nant Cilgwyn yn sefyll ym mhlwyf y mwyngloddiau aur Rhufeinig.[[cite:" + _ALL + "," + _NT + "," + _GG + "," + _DC + "]]"),

    ("## The Stones and Their Neighbours",
     "## Y Meini a’u Cymdogion"),
    ("Up the Tywi valley stand more stones of the same kind. South of Llwyn Du farm by Llangadog, a single stone 3.3 metres high, 0.9 metres wide and 0.5 metres deep, which Cadw dates probably to the Bronze Age, stands on a slope above the valley; it is told on the page of the ancient monuments of Llandovery and Llangadog, with the stone and five cairns of Tyle-Pengam in Llanddeusant.[[cite:" + _LW + "]]",
     "I fyny Dyffryn Tywi mae rhagor o feini o’r un math. I’r de o fferm Llwyn Du ger Llangadog, mae maen unigol 3.3 metr o uchder, 0.9 metr o led a 0.5 metr o ddyfnder, a ddyddir gan Cadw i’r Oes Efydd yn ôl pob tebyg, yn sefyll ar lethr uwchben y dyffryn; adroddir ei hanes ar dudalen henebion hynafol Llanymddyfri a Llangadog, gyda maen a phum carnedd Tyle Pen-gam yn Llanddeusant.[[cite:" + _LW + "]]"),
    ("Across Wales, standing stones of the Bronze Age stand alone or in pairs on hillsides and in farmland, from the Preseli country to Anglesey. The four sites on this page belong to that family, in the heart of Carmarthenshire.",
     "Ar draws Cymru, mae meini hirion o’r Oes Efydd yn sefyll ar eu pennau eu hunain neu mewn parau ar lethrau ac ar dir fferm, o wlad y Preseli i Fôn. Mae’r pedwar safle ar y dudalen hon yn perthyn i’r teulu hwnnw, yng nghalon Sir Gaerfyrddin."),

    ("## Five Stones Round the Middle Tywi",
     "## Pum Maen o Gwmpas Canol Tywi"),
    ("From the pair on Mynydd Myddfai to the quartzite stone above the Nant Cilgwyn, these five stones stand round the middle of the Tywi valley: on the edge of the Black Mountain where the Usk begins, by Llandeilo between Dinefwr, Carreg Cennen and Garn Goch, and in the hills of Caeo where Cynwyl’s church stands and gold was mined at Dolaucothi. Three of them Cadw dates probably to the Bronze Age; long after them came the Roman road and the gold mines of Caeo and the royal seat of Dinefwr, and the parish of Myddfai kept the memory of Rhiwallon and his sons. The stones are still on their hills, in the parishes that Lewis described, in the heart of Carmarthenshire.[[cite:" + _ALL + "," + _LM + "," + _LL + "," + _LC + "," + _GG + "," + _DC + "]]",
     "O’r pâr ar Fynydd Myddfai i’r maen cwartsit uwchben Nant Cilgwyn, mae’r pum maen hyn yn sefyll o gwmpas canol Dyffryn Tywi: ar ymyl y Mynydd Du lle mae Wysg yn dechrau, ger Llandeilo rhwng Dinefwr, Carreg Cennen a Garn Goch, ac ym mryniau Caeo lle saif eglwys Cynwyl ac y cloddiwyd aur yn Nolaucothi. Mae Cadw yn dyddio tri ohonynt i’r Oes Efydd yn ôl pob tebyg; ymhell ar eu hôl daeth y ffordd Rufeinig a mwyngloddiau aur Caeo a llys brenhinol Dinefwr, a chadwodd plwyf Myddfai gof am Riwallon a’i feibion. Mae’r meini ar eu bryniau o hyd, yn y plwyfi a ddisgrifiodd Lewis, yng nghalon Sir Gaerfyrddin.[[cite:" + _ALL + "," + _LM + "," + _LL + "," + _LC + "," + _GG + "," + _DC + "]]"),

    ("-> place-stone-circles-of-the-usk-headwaters.html | The Stone Circles of the Usk Headwaters",
     "-> place-stone-circles-of-the-usk-headwaters.html | Cylchoedd Cerrig Blaenau Wysg a’r Mynydd Du"),
    ("-> place-standing-stones-of-cilycwm-and-mynydd-mallaen.html | The Standing Stones of Cilycwm and Mynydd Mallaen",
     "-> place-standing-stones-of-cilycwm-and-mynydd-mallaen.html | Meini Hirion Cil-y-cwm a Mynydd Mallaen"),
    ("-> place-monuments-of-llandovery-and-llangadog.html | The Ancient Monuments of Llandovery and Llangadog",
     "-> place-monuments-of-llandovery-and-llangadog.html | Henebion Hynafol Llanymddyfri a Llangadog"),
    ("-> person-meddygon-myddfai.html | Rhiwallon and the Physicians of Myddfai",
     "-> person-meddygon-myddfai.html | Rhiwallon a Meddygon Myddfai"),
    ("-> town-myddfai.html | Myddfai",
     "-> town-myddfai.html | Myddfai"),
    ("-> town-llandeilo.html | Llandeilo",
     "-> town-llandeilo.html | Llandeilo"),
    ("-> town-llandovery.html | Llandovery",
     "-> town-llandovery.html | Llanymddyfri"),
    ("-> town-pumsaint.html | Pumsaint",
     "-> town-pumsaint.html | Pumsaint"),
    ("-> place-garn-goch.html | Garn Goch Hillforts",
     "-> place-garn-goch.html | Bryngaerau Garn Goch"),
    ("-> place-carregcennen.html | Carreg Cennen Castle",
     "-> place-carregcennen.html | Castell Carreg Cennen"),
    ("-> place-dinefwr.html | Dinefwr Castle",
     "-> place-dinefwr.html | Castell Dinefwr"),
    ("-> place-dolaucothi.html | Dolaucothi Gold Mines",
     "-> place-dolaucothi.html | Mwyngloddiau Aur Dolaucothi"),
    ("-> place-talley.html | Talley Abbey",
     "-> place-talley.html | Abaty Talyllychau"),
    ("-> person-cynwyl.html | Saint Cynwyl",
     "-> person-cynwyl.html | Sant Cynwyl"),
    ("-> story-stones.html | The Standing Stones of Wales",
     "-> story-stones.html | Meini hirion Cymru"),
    ("-> place-stones-of-abermarlais-cilgwyn-and-garn-fawr.html | Standing Stones of Abermarlais, Cilgwyn and Garn Fawr",
     "-> place-stones-of-abermarlais-cilgwyn-and-garn-fawr.html | Meini Hirion Abermarlais, Cilgwyn a Garn Fawr"),
    ("-> place-stones-of-pen-y-coed-banc-wernwgan-and-st-dyfans-well.html | Standing Stones of Pen-y-Coed, Banc Wernwgan and St Dyfan’s Well",
     "-> place-stones-of-pen-y-coed-banc-wernwgan-and-st-dyfans-well.html | Meini Hirion Pen-y-coed, Banc Wernwgan a Ffynnon Sant Dyfan"),
])

PLACES = [
    ("standing-stones-of-myddfai-dyffryn-cennen-and-caeo", "The Standing Stones of Myddfai, Dyffryn Cennen and Caeo",
     "Meini Hirion Myddfai, Dyffryn Cennen a Chaeo", "ancient", 51.94113, -3.73711,
     "Bronze Age", "stone", "",
     "Four scheduled standing-stone sites of Carmarthenshire: a pair on Mynydd Myddfai, the stones of Bryngwyn and Ffairfach by Llandeilo in Dyffryn Cennen, and a quartzite stone above the Nant Cilgwyn in Cynwyl Gaeo.",
     "Pedwar safle maen hir cofrestredig yn Sir Gaerfyrddin: pâr ar Fynydd Myddfai, meini Bryngwyn a Ffair-fach ger Llandeilo yn Nyffryn Cennen, a maen cwartsit uwchben Nant Cilgwyn yng Nghynwyl Gaeo."),
]

PHOTOS = {
 'standing-stones-of-myddfai-dyffryn-cennen-and-caeo': ('Pâr o feini hirion - A pair of standing stones - geograph.org.uk - 6957211.jpg', 'The pair of standing stones on Mynydd Myddfai, by the edge of the forest', 'Y pâr o feini hirion ar Fynydd Myddfai, ger ymyl y goedwig', "Alan Richards, CC BY-SA 2.0"),
}
