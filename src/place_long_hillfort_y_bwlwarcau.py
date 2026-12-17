"""Y Bwlwarcau, Llangynwyd, Morgannwg: the great hill-slope enclosure of many banks on the east side of Mynydd Margam,
above Cwm Cerdin, near the Bodvoc Stone. Ten-minute hillfort page, batch 3 (17 December 2026), writer b. Place id
"y-bwlwarcau", so the page is place-y-bwlwarcau.html. Same format as src/place_long_hillfort_mynydd_y_gaer.py.

Sources read 17 Dec 2026 (prefix bwl-): Coflein (RCAHMW) 301303, from the Glamorgan Inventory I.2 no. 693 (J. Wiles, 2007);
Cadw scheduling record GM059 (Cadw public report id 4353) and the list of nearby scheduled monuments on AncientMonuments.uk;
Archaeologia Cambrensis via Welsh Journals, NLW: 1920 (Scandinavian influence in place-names), 1928 (presidential address at
Aberafan), 1937 (Dinas Noddfa, Gelligaer), 1939 (inscribed stones of Glamorgan and Breconshire) and 1948 ('Platform'
house-sites); Radnorshire Society Transactions 19 (1949); Morgannwg 10 (1966); H. N. Savory, Brycheiniog 1 (1955); Peter
Guest, Britannia 53 (2022); Tacitus, Annals XII (MIT).
Not read: C. and A. Fox, 'Forts and Farms on Margam Mountain', Antiquity 1934; the page names it only as the 1949 paper cites it.
House rules (EDITORIAL.md): the Silures are Britons; distances in miles; heights in metres and feet."""
from person_long_common import src

LONG, CITES = {}, {}

_WJ = "https://journals.library.wales/search?query="

CITES["bwl-coflein"] = src(
    "Coflein 301303", "Coflein 301303", "Y Bwlwarcau (NPRN 301303)",
    "Royal Commission on the Ancient and Historical Monuments of Wales (RCAHMW), J. Wiles, 14 December 2007, from the "
    "Glamorgan Inventory vol. I.2, pp. 57–61, fig. 33, no. 693, and RCAHMW air photographs",
    "Comisiwn Brenhinol Henebion Cymru (CBHC), J. Wiles, 14 Rhagfyr 2007, o Restr Morgannwg cyf. I.2, tt. 57–61, ffig. 33, "
    "rhif 693, ac awyrluniau CBHC",
    "An enclosure complex, Iron Age or rather later, on east-facing slopes on a broad spur of Mynydd Margam; a complex "
    "multiperiod site in which one coherent layout can be seen, with later trackways and medieval-type house platforms; a "
    "strongly defined inner enclosure of 0.3 ha, roughly pentagonal, some 64 m across, defined by two to three lines of "
    "ramparts and ditches, set within a much larger outer enclosure and linked by an approach way; its entrance faces east, "
    "where its outer ramparts turn to form a funnelling approach, at the end of which they swing back to enclose the roughly "
    "concentric curving outer enclosure of 4.3 ha, resting on the steep slopes above Cwm Cerdin to the north and elsewhere "
    "defined by two widely spaced ramparts; a small rectangular enclosure about 50 m by 38 m, with rampart and broad ditch, lies "
    "between the circuits south of the approach and may be contemporary; a continuation of the outer rampart runs across the "
    "mouth of the approach, where there is also a platform house; the outer circuit stands within a larger, weakly defined "
    "7.4 ha enclosure; to the east a further house platform and a cairnfield.",
    "Cyfadail o loc, Oes yr Haearn neu ychydig yn ddiweddarach, ar lethrau sy’n wynebu’r dwyrain ar sbardun llydan o Fynydd "
    "Margam; safle cymhleth o lawer cyfnod lle gellir gweld un cynllun cydlynol, â llwybrau diweddarach a llwyfannau tai o "
    "fath canoloesol; lloc mewnol cryf 0.3 ha, pumochrog yn fras, tua 64 m ar draws, wedi’i ffinio gan ddwy neu dair llinell o "
    "ragfuriau a ffosydd, o fewn lloc allanol llawer mwy ac wedi’i gysylltu ag ef gan ffordd ddynesu; mae ei fynedfa’n wynebu’r "
    "dwyrain, lle mae ei ragfuriau allanol yn troi i ffurfio twndis, ac ar ei ben maent yn troi’n ôl i amgáu’r lloc allanol "
    "crwm, cydganol yn fras, 4.3 ha, sy’n gorffwys ar y llethrau serth uwchben Cwm Cerdin i’r gogledd ac mewn mannau eraill "
    "wedi’i ffinio gan ddau ragfur ymhell oddi wrth ei gilydd; mae lloc petryal bach tua 50 m wrth 38 m, â rhagfur a ffos "
    "lydan, rhwng y cylchoedd i’r de o’r ffordd ddynesu ac efallai’n gyfoes; mae parhad o’r rhagfur allanol yn rhedeg ar draws "
    "ceg y ffordd ddynesu, lle mae llwyfan tŷ hefyd; saif y cylch allanol o fewn lloc mwy, gwan ei ffiniau, 7.4 ha; i’r dwyrain "
    "llwyfan tŷ arall a charneddfa.",
    url="https://coflein.gov.uk/en/site/301303")

CITES["bwl-cadw"] = src(
    "Cadw GM059", "Cadw GM059", "Y Bwlwarcau, scheduled monument GM059",
    "Cadw, scheduling record", "Cadw, cofnod cofrestru",
    "A hillfort probably of the Iron Age (800 BC – AD 74) on the east-facing slope of Mynydd Margam, ‘one of the largest and "
    "best preserved forts in the area of a type which appears to have been primarily pastoral’; its hill-slope position and "
    "small central enclosure with widely spaced banks outside are best explained by a stock-raising function rather than the "
    "defence of a territory; complex, perhaps the result of several phases; in the centre a small, roughly pentagonal area "
    "enclosed by a bank and an impressive steep-sided ditch up to 2 m deep, presumably the living quarters; the main entrance a "
    "simple gap on the east; outside the ditch an outer bank, ditch and low counterscarp bank which may be earlier; a much "
    "larger area surrounded by two and in places three or more less concentric banks and ditches, converging on the "
    "north-west where an old trackway enters through a gap; on the north side, at the top of a steep valley, a single scarp, "
    "ditch and counterscarp bank; on the east an entrance gap with a hollow causeway running to the inner entrance; a "
    "rectangular enclosure in the south-east corner; Llangynwyd Middle, Bridgend.",
    "Bryngaer o Oes yr Haearn mae’n debyg (800 CC – 74 OC) ar lethr dwyreiniol Mynydd Margam, un o gaerau mwyaf a gorau eu "
    "cadw’r ardal o fath sy’n ymddangos yn fugeiliol yn bennaf; esbonnir ei safle ar lethr a’i lloc canol bach â chloddiau ymhell "
    "oddi wrth ei gilydd y tu allan orau gan fagu anifeiliaid yn hytrach nag amddiffyn tiriogaeth; cymhleth, efallai o sawl "
    "cyfnod; yn y canol ardal fach, bumochrog yn fras, wedi’i hamgáu gan glawdd a ffos drawiadol, serth ei hochrau, hyd at 2 m o "
    "ddyfnder, man byw’r preswylwyr mae’n debyg; y brif fynedfa yn fwlch syml ar y dwyrain; y tu allan i’r ffos clawdd allanol, "
    "ffos a gwrthglawdd isel a all fod yn gynharach; ardal lawer mwy wedi’i hamgylchynu gan ddau ac mewn mannau dri neu fwy o "
    "gloddiau a ffosydd llai cydganol, yn cyfarfod ar y gogledd-orllewin lle mae hen lwybr yn dod i mewn drwy fwlch; ar y "
    "gogledd, ar ben cwm serth, un llethr, ffos a gwrthglawdd; ar y dwyrain bwlch mynedfa â sarn bant yn rhedeg at y fynedfa "
    "fewnol; lloc petryal yn y gornel dde-ddwyreiniol; Llangynwyd Ganol, Pen-y-bont ar Ogwr.",
    url="https://cadwpublic-api.azurewebsites.net/reports/sam/FullReport?id=4353")

CITES["bwl-nearby"] = src(
    "AncientMonuments.uk: Y Bwlwarcau", "AncientMonuments.uk: Y Bwlwarcau", "Y Bwlwarcau, Maesteg, Bridgend",
    "AncientMonuments.uk, from Cadw data (source ID 4353, legacy ID GM059)",
    "AncientMonuments.uk, o ddata Cadw (ID ffynhonnell 4353, ID etifeddol GM059)",
    "Location 51.5837 N, 3.6788 W, OS grid SS837885; nearby scheduled monuments listed: Twmpath Diwlith round barrow, a Roman "
    "camp (Llangynwyd Middle), the Site of the Bodvoc Stone, Llangynwyd Castle, camps north of and east of Tonmawr, the "
    "‘Danish Camp’ (Margam) and a ‘British Fortified Residence’ (Llangynwyd Middle).",
    "Lleoliad 51.5837 G, 3.6788 Gn, grid AO SS837885; henebion cofrestredig cyfagos a restrir: crug crwn Twmpath Diwlith, "
    "gwersyll Rhufeinig (Llangynwyd Ganol), Safle Carreg Bodvoc, Castell Llangynwyd, gwersylloedd i’r gogledd ac i’r dwyrain o "
    "Donmawr, y ‘Gwersyll Danaidd’ (Margam) ac ‘Annedd Gaerog Frythonig’ (Llangynwyd Ganol).",
    url="https://ancientmonuments.uk/132129-y-bwlwarcau-maesteg")

CITES["bwl-name"] = src(
    "Arch. Camb. 1920", "Arch. Camb. 1920", "Scandinavian influence in the place-names and early personal names of Glamorgan",
    "Archaeologia Cambrensis, 6th series vol. 20 (1920), p. 95; Welsh Journals, NLW",
    "Archaeologia Cambrensis, 6ed gyfres cyf. 20 (1920), t. 95; Cylchgronau Cymru, LlGC",
    "Bwlwarcau: a large camp in Tir Iarll, near Llangynwyd Church, in a district with many entrenchments and camps; ‘There "
    "appears to be no early record of the name, and it is impossible to say when it came in here’; Skeat derives bulwark from "
    "Danish bulvaerk; in English bulverke is found in 1418.",
    "Bwlwarcau: gwersyll mawr yn Nhir Iarll, ger eglwys Llangynwyd, mewn ardal â llawer o ffosydd a gwersylloedd; nid oes "
    "cofnod cynnar o’r enw, mae’n debyg, ac mae’n amhosibl dweud pryd y daeth yma; mae Skeat yn tarddu bulwark o’r Daneg "
    "bulvaerk; ceir bulverke yn Saesneg yn 1418.",
    url=_WJ + "Bulwarks+Llangynwyd")

CITES["bwl-1928"] = src(
    "Arch. Camb. 1928", "Arch. Camb. 1928", "Presidential address delivered at Aberafan, August 1928",
    "Archaeologia Cambrensis, 7th series vol. 8 (1928), pp. 370–372; Welsh Journals, NLW",
    "Archaeologia Cambrensis, 7fed gyfres cyf. 8 (1928), tt. 370–372; Cylchgronau Cymru, LlGC",
    "Standing on top of Mynydd Margam, at the Bodvoc Stone, and looking east, ‘at one’s feet on the high moorland are a "
    "remarkable series of prehistoric hill-top camps’, with scattered homesteads below along the hillside; ‘on the continuous "
    "moorland called Mynydd Margam and Mynydd Baidan is a splendid group of camps and associated entrenchments’; ‘The immediate "
    "proximity of the Bodvoc Stone … cannot be neglected. The largest of the group of camps bears the name of The Bulwarks or, "
    "according to the O.S. map, the Welsh form Bwlwarcau’; it shows ‘signs or recollections of Roman castrametation, together "
    "with other features which are certainly not Roman’; ‘Tactically it appears to be placed in a distinctly bad position, as "
    "if military considerations had been sacrificed for the sake of better shelter’; on Mynydd Baidan entrenchments are thrown "
    "across the ridgeway to bar the way along it.",
    "Wrth sefyll ar ben Mynydd Margam, wrth Garreg Bodvoc, ac edrych tua’r dwyrain, mae cyfres ryfeddol o wersylloedd "
    "cynhanesyddol ar y gweundir uchel wrth eich traed, â thyddynnod gwasgaredig islaw ar hyd y llethr; ar weundir di-dor "
    "Mynydd Margam a Mynydd Baedan mae grŵp gwych o wersylloedd a ffosydd; ni ellir anwybyddu agosrwydd Carreg Bodvoc; dwg y "
    "mwyaf o’r gwersylloedd yr enw The Bulwarks neu, yn ôl map yr Arolwg Ordnans, y ffurf Gymraeg Bwlwarcau; dengys arwyddion "
    "neu atgofion o wersyllu Rhufeinig, ynghyd â nodweddion eraill nad ydynt yn Rhufeinig yn sicr; yn dactegol ymddengys ei "
    "bod mewn safle gwael, fel petai ystyriaethau milwrol wedi’u haberthu er mwyn gwell cysgod; ar Fynydd Baedan mae ffosydd "
    "wedi’u taflu ar draws y gefnffordd i’w chau.",
    url=_WJ + "Bulwarks+Bodvoc+camps+Margam")

CITES["bwl-farms"] = src(
    "Arch. Camb. 1937, 1948; Radnor. Soc. 1949", "Arch. Camb. 1937, 1948; Cymd. Maesyfed 1949",
    "Dinas Noddfa, Gellygaer Common; ‘Platform’ house-sites of South Wales type in Swydd Buddugre",
    "Archaeologia Cambrensis vol. 92 (1937), p. 307, and vol. 100 (1948), p. 160; Radnorshire Society Transactions vol. 19 (1949), p. 36; Welsh Journals, NLW",
    "Archaeologia Cambrensis cyf. 92 (1937), t. 307, a chyf. 100 (1948), t. 160; Trafodion Cymdeithas Sir Faesyfed cyf. 19 (1949), t. 36; Cylchgronau Cymru, LlGC",
    "1937: platform house-sites on Margam Mountain had been suggested to be ‘farmsteads of the Dark Ages’; ‘In one case the "
    "structures were clearly secondary to a great hill-fort, Y Bwlwarcau, probably itself a late type and possibly of "
    "post-Roman date’. 1948/1949: steadings on Margam Mountain (Y Bwlwarcau, Ty Talwyn A and B) compared, the larger house in "
    "close relation to an embanked field; into the enclosures ‘doubtless, the flocks were herded at night for safety’; citing "
    "C. and A. Fox, ‘Forts and Farms on Margam Mountain, Glamorgan’, Antiquity, 1934, pp. 395–412.",
    "1937: awgrymwyd mai ffermydd yr oesoedd tywyll oedd y llwyfannau tai ar Fynydd Margam; mewn un achos roedd y strwythurau’n "
    "amlwg yn ddiweddarach na bryngaer fawr, Y Bwlwarcau, ei hun o fath hwyr mae’n debyg ac efallai o gyfnod ar ôl y "
    "Rhufeiniaid. 1948/1949: cymharwyd ffermydd ar Fynydd Margam (Y Bwlwarcau, Tŷ Talwyn A a B), y tŷ mwyaf yn agos at gae "
    "wedi’i gloddio; i mewn i’r llociau, yn ddiau, gyrrid y praidd liw nos er diogelwch; gan ddyfynnu C. ac A. Fox, ‘Forts and "
    "Farms on Margam Mountain, Glamorgan’, Antiquity, 1934, tt. 395–412.",
    url=_WJ + "Bwlwarcau")

CITES["bwl-slope"] = src(
    "Morgannwg 1966; Brycheiniog 1955", "Morgannwg 1966; Brycheiniog 1955", "Hill-slope enclosures in south Wales",
    "Morgannwg vol. 10 (1966), pp. 67–68; H. N. Savory, ‘Prehistoric Brecknock’, Brycheiniog 1 (1955), p. 136; Welsh Journals, NLW",
    "Morgannwg cyf. 10 (1966), tt. 67–68; H. N. Savory, ‘Prehistoric Brecknock’, Brycheiniog 1 (1955), t. 136; Cylchgronau Cymru, LlGC",
    "1966: the three hill-slope enclosures on Margam Mountain, Y Bwlwarcau, Caer Blaen y Cwm and a third, are the only good "
    "parallels to Cae Summerhouse; ‘no excavation has taken place on these hill-slope enclosures, although a late Iron Age "
    "dating for these sites is almost a certainty. The large outer enclosure, or enclosures, of the Margam Mountain sites have "
    "been interpreted as corrals for sheep or cattle’. 1955: Lady Fox argued ‘very convincingly’ that concentric and "
    "single-banked hill-slope enclosures in the West Country and on the south Wales sea-board are contemporary with and "
    "complementary to the Early Iron Age hill-forts, ‘their prime function being the protection of cattle from beasts of prey "
    "and inter-tribal cattle raiders’.",
    "1966: tri lloc llethr Mynydd Margam, Y Bwlwarcau, Caer Blaen y Cwm a thrydydd, yw’r unig gymheiriaid da i Gae "
    "Summerhouse; ni fu cloddio ar y llociau llethr hyn, er bod dyddiad yn Oes yr Haearn ddiweddar bron yn sicr; dehonglwyd "
    "llociau allanol mawr safleoedd Mynydd Margam fel corlannau i ddefaid neu wartheg. 1955: dadleuodd y Fonesig Fox yn "
    "argyhoeddiadol iawn fod llociau llethr cydganol ac un-clawdd yng Ngorllewin Lloegr ac ar arfordir de Cymru yn gyfoes â "
    "bryngaerau Oes yr Haearn ac yn eu cyflenwi, a’u prif waith oedd gwarchod gwartheg rhag bwystfilod ac ysbeilwyr gwartheg o "
    "lwythau eraill.",
    url=_WJ + "Margam+Mountain+hill-slope+enclosures")

CITES["bwl-bodvoc"] = src(
    "Arch. Camb. 1939", "Arch. Camb. 1939", "The siting of some inscribed stones of the Dark Ages in Glamorgan and Breconshire",
    "Archaeologia Cambrensis vol. 94 (1939), pp. 74–76 and Plate II (b); Welsh Journals, NLW",
    "Archaeologia Cambrensis cyf. 94 (1939), tt. 74–76 a Phlât II (b); Cylchgronau Cymru, LlGC",
    "The Bodvoc Stone, Margam Mountain: inscription BODVOCI HIC IACIT FILIVS CATOTIGIRNI PRONEPVS ETERNALI VEDOMAVI (the OCR "
    "reads ETERNAU), in Roman capitals, some inverted; ‘This stone stood on the top of Margam Mountain, an extensive outlier of "
    "the Glamorgan uplands overlooking the coastal flats’; near it the remains of three fortified enclosures, Y Bwlwarcau, Rhyd "
    "Blaen-y-Cwm and a third.",
    "Carreg Bodvoc, Mynydd Margam: arysgrif BODVOCI HIC IACIT FILIVS CATOTIGIRNI PRONEPVS ETERNALI VEDOMAVI, mewn priflythrennau "
    "Rhufeinig, rhai â’u pen i lawr; safai’r garreg hon ar ben Mynydd Margam, allgraig eang o ucheldir Morgannwg yn edrych dros "
    "wastadeddau’r glannau; yn agos ati olion tri lloc caerog, Y Bwlwarcau, Rhyd Blaen-y-Cwm a thrydydd.",
    url=_WJ + "Bodvoc+stone+Margam+Mountain+stood")

CITES["bwl-guest"] = src(
    "Britannia, 2022", "Britannia, 2022", "The Forum-Basilica at Caerwent (Venta Silurum): A History of the Roman Silures",
    "Peter Guest, Britannia 53 (2022), pp. 227–267", "Peter Guest, Britannia 53 (2022), tt. 227–267",
    "The Silures, the people of south-east Wales, first met the Roman army as early as 47 or 48 in its pursuit of Caratacus, and "
    "‘resisted repeated efforts to subdue them’; the Romans pushed into Silurian territory by advancing westwards along the "
    "south coast and up the Wye and Usk; soldiers were stationed for up to 20 years before 73 or 74 in forts including Cardiff; "
    "Frontinus ended the war by 77; the evidence for life just before the Romans in south Wales is sparse, with little "
    "independently dateable material.",
    "Daeth y Silwriaid, pobl de-ddwyrain Cymru, ar draws y fyddin Rufeinig mor gynnar â 47 neu 48 wrth iddi ymlid Caradog, a "
    "gwrthsefyll ymdrechion mynych i’w darostwng; gwthiodd y Rhufeiniaid i wlad y Silwriaid drwy symud tua’r gorllewin ar hyd "
    "arfordir y de ac i fyny Gwy ac Wysg; bu milwyr am hyd at 20 mlynedd cyn 73 neu 74 mewn caerau gan gynnwys Caerdydd; daeth "
    "Frontinus â’r rhyfel i ben erbyn 77; mae’r dystiolaeth am fywyd ychydig cyn y Rhufeiniaid yn ne Cymru yn brin, heb fawr "
    "ddim y gellir ei ddyddio ar ei ben ei hun.",
    url="https://doi.org/10.1017/S0068113X21000489")

CITES["bwl-tacitus"] = src(
    "Tacitus, Annals XII", "Tacitus, Annales XII", "The Annals, book XII, chapters 32–40",
    "Tacitus, about AD 116; translated by A. J. Church and W. J. Brodribb; Internet Classics Archive, MIT",
    "Tacitus, tua 116 OC; cyfieithiad A. J. Church a W. J. Brodribb; Internet Classics Archive, MIT",
    "‘On the Silures neither terror nor mercy had the least effect; they persisted in war and could be quelled only by legions "
    "encamped in their country’; after Caratacus was taken, ‘a series of skirmishes, for the most part like raids, in woods and "
    "morasses’; ‘conspicuous above all in stubborn resistance were the Silures’.",
    "Ni chafodd na dychryn na thrugaredd unrhyw effaith ar y Silwriaid; daliasant ati i ryfela ac ni ellid eu tawelu ond gan "
    "lengoedd yn gwersylla yn eu gwlad; wedi dal Caradog, cyfres o ysgarmesoedd, fel cyrchoedd gan amlaf, mewn coedydd a "
    "chorsydd; y Silwriaid oedd amlycaf eu gwrthsafiad ystyfnig.",
    url="https://classics.mit.edu/Tacitus/annals.8.xii.html")

LONG["y-bwlwarcau"] = dict(
    en=[
        "Y Bwlwarcau, the Bulwarks, is one of the great earthworks of the hills of Morgannwg. On the eastern slope of Mynydd "
        "Margam, above Cwm Cerdin and the old parish of Llangynwyd, bank after bank and ditch after ditch ring a small, strong "
        "core, spread across about 10½ acres of mountain within a still larger outer bound.[[cite:bwl-coflein]] Cadw "
        "counts it one of the largest and best preserved forts of its kind in the district, a kind that seems to have been "
        "built above all for herds and flocks.[[cite:bwl-cadw]] It stands on the same mountain as the Bodvoc Stone, among a "
        "whole group of the camps of the Britons, and it has puzzled and drawn the antiquaries of Wales for a hundred years.[[cite:bwl-1928,bwl-bodvoc]]",
        "|| Where | The east-facing slope of Mynydd Margam, above Cwm Cerdin, west of Llangynwyd, Morgannwg (Glamorgan)[[cite:bwl-coflein,bwl-cadw]]",
        "|| The core | A five-sided inner enclosure about 210 feet across, about ¾ acre, inside a ditch up to 6½ feet deep[[cite:bwl-coflein,bwl-cadw]]",
        "|| The whole | An outer enclosure of about 10½ acres, within a weaker bound of about 18 acres[[cite:bwl-coflein]]",
        "|| Its kind | A hill-slope enclosure of many banks, for people and their stock[[cite:bwl-cadw,bwl-slope]]",
        "|| Its people | The Silures, the Britons of south-east Wales, in the Iron Age, 800 BC to AD 74[[cite:bwl-cadw,bwl-guest]]",
        "|| Its neighbour | The Bodvoc Stone, raised on the top of Mynydd Margam[[cite:bwl-bodvoc,bwl-nearby]]",
        "## Where Is Y Bwlwarcau?",
        "Between the Llynfi valley at Maesteg and the sea at Margam rises the broad upland of Mynydd Margam. On its east side a "
        "wide spur slopes down towards Llangynwyd, and on that slope, facing east, lies Y Bwlwarcau. To the north the ground "
        "falls steeply into Cwm Cerdin, and the outer bank of the fort runs along the top of that slope.[[cite:bwl-coflein,bwl-cadw]] "
        "Cadw records it in the community of Llangynwyd Middle, in the county of Bridgend.[[cite:bwl-cadw]]",
        "This is a mountain crowded with the past. Within a short distance lie a Bronze Age round barrow, Twmpath Diwlith; the "
        "site where the Bodvoc Stone stood; a Roman camp; other camps near Tonmawr; and, down in the valley, Llangynwyd Castle "
        "of the Middle Ages.[[cite:bwl-nearby]]",
        "## What Does the Name Mean?",
        "Y Bwlwarcau is the Cymraeg plural of bwlwarc, a bulwark, and the people of the district have long called the place "
        "the Bulwarks. A study of place-names in Glamorgan in 1920 described it as a large camp in Tir Iarll, near Llangynwyd "
        "church, in a district with many entrenchments and camps. The word bulwark, it noted, is traced to the Danish "
        "bulværk and is found in English by 1418; but there is no early record of the name on the mountain, and no saying when "
        "it came there.[[cite:bwl-name]] The name tells what the people who used it saw: great walls of earth on the hillside. "
        "The fort itself is far older than the word.",
        "## A Fort Within a Fort",
        "On the ground Y Bwlwarcau is hard to take in, so wide is it and so many are its low banks.[[cite:bwl-cadw]] From the "
        "air the Royal Commission on the Ancient and Historical Monuments of Wales has made out one clear plan beneath the later "
        "tracks and house sites. At its heart is a strongly defined inner enclosure of about ¾ acre, roughly five-sided and "
        "about 210 feet across, ringed by two or three lines of ramparts and ditches. Around it, at a distance, lies a much "
        "larger outer enclosure of about 10½ acres, roughly concentric, bounded by two widely spaced ramparts.[[cite:bwl-coflein]]",
        "Cadw describes the core in more detail. The small central area is enclosed by a bank and an impressive steep-sided "
        "ditch up to about 6½ feet deep, and this, presumably, was where the people of the fort lived. Outside the ditch are an "
        "outer bank, a second ditch and a low counterscarp bank, which may be earlier than the inner works. The main entrance "
        "is a simple gap on the east.[[cite:bwl-cadw]]",
        "## The Way In",
        "The builders made the approach to the core a feature of the whole design. The inner enclosure’s entrance faces east, "
        "and there its outer ramparts turn outwards to form a funnelling approach way. At the end of the funnel they swing back "
        "to enclose the great outer enclosure, so that the two circuits are tied together by one road in.[[cite:bwl-coflein]] "
        "Cadw records the entrance gap in the middle of the outer banks on the east, with a hollow causeway running from it to "
        "the gate of the inner enclosure.[[cite:bwl-cadw]] Anyone, or any herd, coming into the heart of the Bwlwarcau was led "
        "along a narrowing lane between banks.",
        "The outer banks run as two, and in places three or more, rough rings of smaller banks and ditches. They come together "
        "on the north-west, where an old trackway enters through a simple gap that may be an original entrance. Along the "
        "north side, at the top of the steep valley, the many banks give way to a single scarp, ditch and counterscarp bank, "
        "for there the slope itself does the work.[[cite:bwl-cadw]]",
        "The plan holds two more puzzles that the Royal Commission sets out plainly. Where the outer rampart carries on across "
        "the mouth of the funnel, it may be a later blocking of the old road in; or the funnelled entrance may itself have been "
        "cut into an older circuit. Beyond all of this the air photographs show a still larger and weaker enclosure, about 18 "
        "acres in all, which may be earlier or later than the fort it surrounds.[[cite:bwl-coflein]] Each answer would tell a "
        "different story: a small stronghold that grew outwards over the generations, or a great cattle ground that was later "
        "drawn in around a tighter, stronger core. Either way, the banks on the hill record more than one season of building, "
        "and a people who kept coming back to the same place to shape it again.",
        "## The Square Enclosure",
        "Between the inner and outer circuits, south of the approach way, lies a small enclosure of a different shape: roughly "
        "rectangular, about 164 by 125 feet, defined by a rampart and a fairly broad ditch and attached to the outer rampart. "
        "The Royal Commission considers that it could be of the same date as the rest rather than a later addition.[[cite:bwl-coflein,bwl-cadw]] "
        "Square enclosures are rarer than round ones among the forts of Morgannwg, and this one gave the Bwlwarcau part of its "
        "reputation.",
        "## A Fort for Cattle and Sheep",
        "Why would a people build such a place on a slope, rather than on a summit? The answer that Cadw gives is that Y "
        "Bwlwarcau was built mainly for stock. Its hill-slope position, its small central enclosure and the widely spaced banks "
        "outside are best explained, Cadw says, by stock-raising rather than the defence of a territory.[[cite:bwl-cadw]]",
        "That view has a long history in Wales. Writing in 1955, H. N. Savory of the National Museum of Wales praised Lady "
        "Aileen Fox’s argument that concentric hill-slope enclosures in the West Country and along the south Wales coast belong "
        "to the same age as the hillforts and complement them, their first purpose being to protect cattle from beasts of prey "
        "and from cattle raiders of other tribes.[[cite:bwl-slope]] A writer in Morgannwg in 1966 called the three hill-slope "
        "enclosures of Margam Mountain, Y Bwlwarcau and Caer Blaen y Cwm among them, the best examples of their kind, and noted "
        "that their great outer enclosures have been read as corrals for sheep or cattle.[[cite:bwl-slope]]",
        "Here, then, is the picture: a family or a community living in the strong core, with its deep ditch, and their herds "
        "folded at night inside the wide rings below, safe from wolves and raiders. Wealth in the hills of the Silures was "
        "counted in cattle and sheep, and Y Bwlwarcau was built to keep that wealth.[[cite:bwl-cadw,bwl-slope]]",
        "## Forts and Farms on Margam Mountain",
        "In the 1930s Cyril Fox, Director of the National Museum of Wales, and Aileen Fox studied the forts and the farms of this mountain "
        "together; their work, ‘Forts and Farms on Margam Mountain, Glamorgan’, was published in Antiquity in 1934.[[cite:bwl-farms]] "
        "On the slopes they found the platforms of long houses, cut into the hillside and built out in front, each with its "
        "own embanked field, and at Y Bwlwarcau such houses stood inside the old works.[[cite:bwl-farms]]",
        "Those houses are clearly later than the fort. A paper of 1937 recorded that at Y Bwlwarcau the house sites were "
        "plainly secondary to a great hill-fort, which was itself probably of a late type and possibly even later than the "
        "Romans.[[cite:bwl-farms]] The Royal Commission today records medieval-type house platforms on the site, one of them "
        "set across the mouth of the approach way, and a further house platform and a field of cleared stones to the east.[[cite:bwl-coflein]] "
        "The banks of the Silures became the shelter of the farms of the Cymry.",
        "A later writer, comparing such farms on Margam Mountain with others in Radnorshire, set Y Bwlwarcau among the steadings "
        "where the larger house stood close to an embanked field, and wrote that into the enclosures, doubtless, the flocks "
        "were herded at night for safety.[[cite:bwl-farms]] Across two thousand years the mountain kept its old purpose: "
        "people living beside their flocks behind banks of earth.",
        "## The Mountain of Camps",
        "When the Cambrian Archaeological Association met at Aberafan in August 1928, its president’s address turned to "
        "Mynydd Margam. On the continuous moorland of Mynydd Margam and Mynydd Baidan, he said, is a splendid group of camps "
        "and entrenchments. Standing at the Bodvoc Stone on the top of Mynydd Margam and looking east, one can see at one’s "
        "feet a remarkable series of prehistoric camps on the high moorland, and below them, strewn along the hillside, "
        "scattered homesteads of later times.[[cite:bwl-1928]]",
        "Of all the group, he said, the largest bears the name the Bulwarks, or in the Welsh form of the Ordnance Survey map, "
        "Bwlwarcau. It showed signs, he thought, that recalled the plan of a Roman camp, together with other features certainly "
        "not Roman. And he noticed what Cadw now explains: tactically it seemed placed in a poor position, as if military "
        "needs had been given up for the sake of better shelter.[[cite:bwl-1928]] He saw it rightly. The Bwlwarcau sits where "
        "a herd is sheltered, not where an army is beaten off.",
        "On neighbouring Mynydd Baidan, he noted, other banks were thrown right across the ridgeway to bar the way along it.[[cite:bwl-1928]] "
        "This was a mountain where the old roads ran along the tops, and its people guarded them.",
        "## The Bodvoc Stone",
        "On the summit of Margam Mountain, above the Bwlwarcau, stood one of the most famous inscribed stones of Wales. Its "
        "Latin, cut in Roman capitals, some of them upside down, reads BODVOCI HIC IACIT FILIVS CATOTIGIRNI PRONEPVS ETERNALI "
        "VEDOMAVI: here lies Bodvoc, son of Catotigirnus, great-grandson of Eternalis Vedomavus.[[cite:bwl-bodvoc]] A study of "
        "1939 noted that the stone stood on the top of the mountain, looking over the coastal flats, close to three fortified "
        "enclosures, of which Y Bwlwarcau was the first.[[cite:bwl-bodvoc]] Its place is still guarded by Cadw as the Site of "
        "the Bodvoc Stone.[[cite:bwl-nearby]]",
        "Bodvoc and his forefathers were Britons of the generations after Rome, and their names are written in "
        "stone on this mountain. The president of 1928 thought that the stone’s nearness to the camps could not be "
        "neglected.[[cite:bwl-1928]] Whether or not Bodvoc’s people lived in the Bwlwarcau, the stone and the fort stand on one "
        "mountain, and the mountain was theirs.",
        "## The Silures of Morgannwg",
        "In the Iron Age the people of these hills were the Silures, the Britons of south-east Wales.[[cite:bwl-guest]] They "
        "faced the Roman army from AD 47 or 48 and resisted every effort to subdue them. Rome pushed into their country westward "
        "along the south coast as well as up the river valleys, and it took until the governor Frontinus, about AD 77, to end "
        "the war.[[cite:bwl-guest]] Tacitus wrote that on the Silures neither terror nor mercy had the least effect, and that "
        "after their king Caradog was taken the war went on in raids and skirmishes in the woods and marshes, the Silures "
        "conspicuous above all in their stubborn resistance.[[cite:bwl-tacitus]]",
        "That was the life of a herding people on these hills: their wealth on the hoof, their homes behind banks, their "
        "country of moor and wooded valley that an army could not easily hold. The Bwlwarcau shows how such a people lived "
        "and how they kept what was theirs.",
        "## What Is Still to Learn",
        "Y Bwlwarcau has never been excavated. The writer of 1966 noted that no excavation had taken place on the hill-slope "
        "enclosures of Margam Mountain, though a late Iron Age date for them was almost certain.[[cite:bwl-slope]] The Royal "
        "Commission calls it a complex site of many periods, and Cadw suggests that its layout may be the result of several "
        "phases of building.[[cite:bwl-coflein,bwl-cadw]] Which ring came first, when the square enclosure was made, and how "
        "long the herds were folded inside are questions the ground still holds, and Cadw protects it as a monument of national "
        "importance for the knowledge it will give.[[cite:bwl-cadw]]",
        "## The Bulwarks of the Mountain",
        "Y Bwlwarcau is not a fort on a crag but a great home on a hillside: a small strong core with a deep ditch, a funnelled "
        "road in, a square enclosure beside it, and wide rings of banks to fold the herds, spread across more than ten acres of "
        "Mynydd Margam. The Silures built it for their families and their cattle, the Cymry later set their farms within its "
        "banks, and Bodvoc’s stone stood above it on the mountain top. The name given by the people of the valley, the "
        "Bulwarks, still fits it, two thousand years after the Britons of Morgannwg first raised its rings.",
        "-> story-hillforts.html | The hill forts of Wales",
        "-> story-wales-against-rome.html | Wales against Rome: thirty years of war",
        "-> place-mynydd-y-gaer.html | Mynydd y Gaer, Caer Caradog",
        "-> place-llangynwyd-castle.html | Llangynwyd Castle",
        "-> place-margam.html | Margam",
        "-> place-coed-y-bwnydd.html | Coed y Bwnydd, the largest hillfort in Monmouthshire",
    ],
    cy=[
        "Y Bwlwarcau yw un o wrthgloddiau mawr bryniau Morgannwg. Ar lethr dwyreiniol Mynydd Margam, uwchben Cwm Cerdin a hen "
        "blwyf Llangynwyd, mae clawdd ar ôl clawdd a ffos ar ôl ffos yn amgylchynu craidd bach, cryf, wedi’u taenu dros tua 10½ "
        "erw o fynydd o fewn ffin allanol fwy fyth.[[cite:bwl-coflein]] Mae Cadw yn ei chyfrif yn un o gaerau mwyaf a gorau eu "
        "cadw o’i math yn yr ardal, math sy’n ymddangos iddo gael ei godi’n bennaf ar gyfer gyrroedd a phraidd.[[cite:bwl-cadw]] "
        "Saif ar yr un mynydd â Charreg Bodvoc, ymhlith grŵp cyfan o wersylloedd y Brythoniaid, ac mae wedi peri penbleth i "
        "hynafiaethwyr Cymru a’u denu ers can mlynedd.[[cite:bwl-1928,bwl-bodvoc]]",
        "|| Ble | Llethr dwyreiniol Mynydd Margam, uwchben Cwm Cerdin, i’r gorllewin o Langynwyd, Morgannwg[[cite:bwl-coflein,bwl-cadw]]",
        "|| Y craidd | Lloc mewnol pumochrog tua 210 troedfedd ar draws, tua ¾ erw, o fewn ffos hyd at 6½ troedfedd o ddyfnder[[cite:bwl-coflein,bwl-cadw]]",
        "|| Y cyfan | Lloc allanol tua 10½ erw, o fewn ffin wannach tua 18 erw[[cite:bwl-coflein]]",
        "|| Ei math | Lloc llethr â llawer o gloddiau, i bobl a’u hanifeiliaid[[cite:bwl-cadw,bwl-slope]]",
        "|| Ei phobl | Y Silwriaid, Brythoniaid de-ddwyrain Cymru, yn Oes yr Haearn, 800 CC i 74 OC[[cite:bwl-cadw,bwl-guest]]",
        "|| Ei chymydog | Carreg Bodvoc, a godwyd ar ben Mynydd Margam[[cite:bwl-bodvoc,bwl-nearby]]",
        "## Ble Mae’r Bwlwarcau?",
        "Rhwng cwm Llynfi ym Maesteg a’r môr ym Margam cyfyd ucheldir llydan Mynydd Margam. Ar ei ochr ddwyreiniol mae sbardun "
        "llydan yn llethru i lawr tua Llangynwyd, ac ar y llethr hwnnw, yn wynebu’r dwyrain, mae’r Bwlwarcau. I’r gogledd mae’r tir "
        "yn disgyn yn serth i Gwm Cerdin, ac mae clawdd allanol y gaer yn rhedeg ar hyd pen y llethr hwnnw.[[cite:bwl-coflein,bwl-cadw]] "
        "Mae Cadw yn ei chofnodi yng nghymuned Llangynwyd Ganol, ym mwrdeistref sirol Pen-y-bont ar Ogwr.[[cite:bwl-cadw]]",
        "Mae hwn yn fynydd llawn o’r gorffennol. O fewn pellter byr mae crug crwn o’r Oes Efydd, Twmpath Diwlith; y safle lle "
        "safai Carreg Bodvoc; gwersyll Rhufeinig; gwersylloedd eraill ger Tonmawr; ac, i lawr yn y cwm, Castell Llangynwyd o’r "
        "Oesoedd Canol.[[cite:bwl-nearby]]",
        "## Beth Yw Ystyr yr Enw?",
        "Y Bwlwarcau yw lluosog Cymraeg bwlwarc, gwrthglawdd neu ragfur, ac mae pobl yr ardal wedi galw’r lle yn The Bulwarks ers "
        "tro. Disgrifiodd astudiaeth o enwau lleoedd Morgannwg yn 1920 hi fel gwersyll mawr yn Nhir Iarll, ger eglwys Llangynwyd, "
        "mewn ardal â llawer o ffosydd a gwersylloedd. Olrheinir y gair bulwark, meddai, i’r Daneg bulværk ac fe’i ceir yn "
        "Saesneg erbyn 1418; ond nid oes cofnod cynnar o’r enw ar y mynydd, na modd dweud pryd y daeth yno.[[cite:bwl-name]] Mae’r "
        "enw’n dweud beth a welai’r bobl a’i defnyddiai: muriau mawr o bridd ar y llethr. Mae’r gaer ei hun yn llawer hŷn na’r gair.",
        "## Caer o Fewn Caer",
        "Ar y tir mae’n anodd amgyffred y Bwlwarcau, mor llydan yw a chymaint yw ei chloddiau isel.[[cite:bwl-cadw]] O’r awyr mae "
        "Comisiwn Brenhinol Henebion Cymru wedi canfod un cynllun eglur o dan y llwybrau a’r safleoedd tai diweddarach. Yn ei "
        "chalon mae lloc mewnol cryf tua ¾ erw, pumochrog yn fras a thua 210 troedfedd ar draws, wedi’i amgylchynu gan ddwy neu "
        "dair llinell o ragfuriau a ffosydd. O’i gwmpas, ar bellter, mae lloc allanol llawer mwy, tua 10½ erw, cydganol yn fras, "
        "wedi’i ffinio gan ddau ragfur ymhell oddi wrth ei gilydd.[[cite:bwl-coflein]]",
        "Mae Cadw yn disgrifio’r craidd yn fanylach. Mae’r ardal ganol fach wedi’i hamgáu gan glawdd a ffos drawiadol, serth ei "
        "hochrau, hyd at tua 6½ troedfedd o ddyfnder, a dyma, mae’n debyg, lle roedd pobl y gaer yn byw. Y tu allan i’r ffos mae "
        "clawdd allanol, ail ffos a gwrthglawdd isel, a all fod yn gynharach na’r gwaith mewnol. Bwlch syml ar y dwyrain yw’r brif "
        "fynedfa.[[cite:bwl-cadw]]",
        "## Y Ffordd i Mewn",
        "Gwnaeth yr adeiladwyr y ffordd at y craidd yn rhan o’r cynllun cyfan. Mae mynedfa’r lloc mewnol yn wynebu’r dwyrain, ac "
        "yno mae ei ragfuriau allanol yn troi allan i ffurfio twndis o ffordd ddynesu. Ar ben y twndis maent yn troi’n ôl i amgáu’r "
        "lloc allanol mawr, fel bod y ddau gylch wedi’u clymu ynghyd gan un ffordd i mewn.[[cite:bwl-coflein]] Mae Cadw yn cofnodi’r "
        "bwlch mynedfa yng nghanol y cloddiau allanol ar y dwyrain, â sarn bant yn rhedeg ohono at borth y lloc mewnol.[[cite:bwl-cadw]] "
        "Arweinid unrhyw un, neu unrhyw yr, a ddeuai i galon y Bwlwarcau ar hyd lôn yn culhau rhwng cloddiau.",
        "Mae’r cloddiau allanol yn rhedeg yn ddau, ac mewn mannau dri neu fwy, o gylchoedd bras o gloddiau a ffosydd llai. Deuant "
        "ynghyd ar y gogledd-orllewin, lle mae hen lwybr yn dod i mewn drwy fwlch syml a all fod yn fynedfa wreiddiol. Ar hyd yr "
        "ochr ogleddol, ar ben y cwm serth, mae’r cloddiau niferus yn ildio i un llethr, ffos a gwrthglawdd, oherwydd yno mae’r "
        "llethr ei hun yn gwneud y gwaith.[[cite:bwl-cadw]]",
        "Mae dau bos arall yn y cynllun, ac mae’r Comisiwn Brenhinol yn eu nodi’n blaen. Lle mae’r rhagfur allanol yn parhau ar "
        "draws ceg y twndis, gall fod yn gau diweddarach ar yr hen ffordd i mewn; neu gall y fynedfa dwndis ei hun fod wedi’i "
        "thorri i mewn i gylch hŷn. Y tu hwnt i hyn oll mae’r lluniau o’r awyr yn dangos lloc mwy fyth a gwannach, tua 18 erw i "
        "gyd, a all fod yn gynharach neu’n ddiweddarach na’r gaer y mae’n ei hamgylchynu.[[cite:bwl-coflein]] Byddai pob ateb yn "
        "adrodd stori wahanol: cadarnle bach a dyfodd tuag allan dros y cenedlaethau, neu dir gwartheg mawr a dynnwyd i mewn yn "
        "ddiweddarach o gwmpas craidd tynnach a chryfach. Y naill ffordd neu’r llall, mae’r cloddiau ar y bryn yn cofnodi mwy nag "
        "un cyfnod o adeiladu, a phobl a ddaliai i ddod yn ôl i’r un lle i’w lunio o’r newydd.",
        "## Y Lloc Sgwâr",
        "Rhwng y cylchoedd mewnol ac allanol, i’r de o’r ffordd ddynesu, mae lloc bach o siâp gwahanol: petryal yn fras, tua 164 "
        "wrth 125 troedfedd, wedi’i ffinio gan ragfur a ffos weddol lydan ac ynghlwm wrth y rhagfur allanol. Ystyria’r Comisiwn "
        "Brenhinol y gallai fod o’r un dyddiad â’r gweddill yn hytrach nag yn ychwanegiad diweddarach.[[cite:bwl-coflein,bwl-cadw]] "
        "Mae llociau sgwâr yn brinnach na rhai crwn ymhlith caerau Morgannwg, a rhoddodd hwn ran o’i henw i’r Bwlwarcau.",
        "## Caer i Wartheg a Defaid",
        "Pam y codai pobl le fel hwn ar lethr, yn hytrach nag ar gopa? Yr ateb a rydd Cadw yw i’r Bwlwarcau gael ei chodi’n bennaf "
        "ar gyfer anifeiliaid. Esbonnir ei safle ar lethr, ei lloc canol bach a’r cloddiau ymhell oddi wrth ei gilydd y tu allan "
        "orau, medd Cadw, gan fagu anifeiliaid yn hytrach nag amddiffyn tiriogaeth.[[cite:bwl-cadw]]",
        "Mae hanes hir i’r farn honno yng Nghymru. Wrth ysgrifennu yn 1955, canmolodd H. N. Savory o Amgueddfa Genedlaethol Cymru "
        "ddadl y Fonesig Aileen Fox fod llociau llethr cydganol yng Ngorllewin Lloegr ac ar hyd arfordir de Cymru yn perthyn i’r "
        "un oes â’r bryngaerau ac yn eu cyflenwi, a’u diben cyntaf oedd gwarchod gwartheg rhag bwystfilod ac ysbeilwyr gwartheg "
        "o lwythau eraill.[[cite:bwl-slope]] Galwodd awdur yn Morgannwg yn 1966 dri lloc llethr Mynydd Margam, gan gynnwys y "
        "Bwlwarcau a Chaer Blaen y Cwm, yn enghreifftiau gorau o’u math, a nododd fod eu llociau allanol mawr wedi’u darllen fel "
        "corlannau i ddefaid neu wartheg.[[cite:bwl-slope]]",
        "Dyma, felly, y darlun: teulu neu gymuned yn byw yn y craidd cryf, â’i ffos ddofn, a’u gyrroedd wedi’u corlannu liw nos y "
        "tu mewn i’r cylchoedd llydan islaw, yn ddiogel rhag bleiddiaid ac ysbeilwyr. Cyfrifid cyfoeth ym mryniau’r Silwriaid "
        "mewn gwartheg a defaid, a chodwyd y Bwlwarcau i gadw’r cyfoeth hwnnw.[[cite:bwl-cadw,bwl-slope]]",
        "## Caerau a Ffermydd ar Fynydd Margam",
        "Yn y 1930au astudiodd Cyril Fox, Cyfarwyddwr Amgueddfa Genedlaethol Cymru, ac Aileen Fox gaerau a ffermydd y mynydd hwn gyda’i gilydd; "
        "cyhoeddwyd eu gwaith, ‘Forts and Farms on Margam Mountain, Glamorgan’, yn Antiquity yn 1934.[[cite:bwl-farms]] Ar y "
        "llethrau cawsant lwyfannau tai hir, wedi’u torri i’r llethr a’u codi allan o’u blaen, pob un â’i gae ei hun wedi’i "
        "gloddio, ac yn y Bwlwarcau safai tai o’r fath y tu mewn i’r hen weithfeydd.[[cite:bwl-farms]]",
        "Mae’r tai hynny’n amlwg yn ddiweddarach na’r gaer. Cofnododd papur yn 1937 fod y safleoedd tai yn y Bwlwarcau yn amlwg yn "
        "ddiweddarach na bryngaer fawr, a oedd ei hun o fath hwyr mae’n debyg ac efallai hyd yn oed yn ddiweddarach na’r "
        "Rhufeiniaid.[[cite:bwl-farms]] Mae’r Comisiwn Brenhinol heddiw yn cofnodi llwyfannau tai o fath canoloesol ar y safle, un "
        "ohonynt ar draws ceg y ffordd ddynesu, a llwyfan tŷ arall a charneddfa o gerrig wedi’u clirio i’r dwyrain.[[cite:bwl-coflein]] "
        "Daeth cloddiau’r Silwriaid yn gysgod i ffermydd y Cymry.",
        "Gosododd awdur diweddarach, wrth gymharu ffermydd o’r fath ar Fynydd Margam ag eraill yn Sir Faesyfed, y Bwlwarcau ymhlith "
        "y ffermydd lle safai’r tŷ mwyaf yn agos at gae wedi’i gloddio, ac ysgrifennodd mai i mewn i’r llociau, yn ddiau, y "
        "gyrrid y praidd liw nos er diogelwch.[[cite:bwl-farms]] Ar draws dwy fil o flynyddoedd cadwodd y mynydd ei hen ddiben: "
        "pobl yn byw wrth ymyl eu praidd y tu ôl i gloddiau o bridd.",
        "## Mynydd y Gwersylloedd",
        "Pan gyfarfu Cymdeithas Hynafiaethau Cymru yn Aberafan ym mis Awst 1928, trodd anerchiad ei llywydd at Fynydd Margam. Ar "
        "weundir di-dor Mynydd Margam a Mynydd Baedan, meddai, mae grŵp gwych o wersylloedd a ffosydd. O sefyll wrth Garreg Bodvoc "
        "ar ben Mynydd Margam ac edrych tua’r dwyrain, gellir gweld wrth eich traed gyfres ryfeddol o wersylloedd cynhanesyddol ar "
        "y gweundir uchel, ac islaw iddynt, wedi’u gwasgaru ar hyd y llethr, dyddynnod o oesoedd diweddarach.[[cite:bwl-1928]]",
        "O’r grŵp cyfan, meddai, mae’r mwyaf yn dwyn yr enw The Bulwarks, neu yn ffurf Gymraeg map yr Arolwg Ordnans, Bwlwarcau. "
        "Dangosai arwyddion, tybiai, a ddygai gynllun gwersyll Rhufeinig i gof, ynghyd â nodweddion eraill nad oeddent yn "
        "Rhufeinig yn sicr. A sylwodd ar yr hyn y mae Cadw yn ei esbonio heddiw: yn dactegol ymddangosai ei bod mewn safle gwael, "
        "fel petai anghenion milwrol wedi’u rhoi heibio er mwyn gwell cysgod.[[cite:bwl-1928]] Gwelodd yn gywir. Mae’r Bwlwarcau "
        "lle mae gyr yn cael cysgod, nid lle mae byddin yn cael ei gyrru’n ôl.",
        "Ar Fynydd Baedan gerllaw, nododd, taflwyd cloddiau eraill yn syth ar draws y gefnffordd i’w chau.[[cite:bwl-1928]] Mynydd "
        "oedd hwn lle rhedai’r hen ffyrdd ar hyd y copaon, ac roedd ei bobl yn eu gwarchod.",
        "## Carreg Bodvoc",
        "Ar gopa Mynydd Margam, uwchben y Bwlwarcau, safai un o gerrig arysgrifedig enwocaf Cymru. Mae ei Lladin, wedi’i dorri mewn "
        "priflythrennau Rhufeinig, rhai â’u pen i lawr, yn darllen BODVOCI HIC IACIT FILIVS CATOTIGIRNI PRONEPVS ETERNALI VEDOMAVI: "
        "yma y gorwedd Bodvoc, mab Catotigirnus, gor-ŵyr Eternalis Vedomavus.[[cite:bwl-bodvoc]] Nododd astudiaeth yn 1939 fod y "
        "garreg yn sefyll ar ben y mynydd, yn edrych dros wastadeddau’r glannau, yn agos at dri lloc caerog, a’r Bwlwarcau oedd y "
        "cyntaf ohonynt.[[cite:bwl-bodvoc]] Mae ei lle yn dal i gael ei warchod gan Cadw fel Safle Carreg Bodvoc.[[cite:bwl-nearby]]",
        "Brythoniaid o’r cenedlaethau wedi Rhufain oedd Bodvoc a’i hynafiaid, ac mae eu henwau wedi’u "
        "torri mewn carreg ar y mynydd hwn. Tybiai llywydd 1928 na ellid anwybyddu agosrwydd y garreg at y gwersylloedd.[[cite:bwl-1928]] "
        "Pa un ai a fu pobl Bodvoc yn byw yn y Bwlwarcau ai peidio, saif y garreg a’r gaer ar un mynydd, a’u mynydd hwy ydoedd.",
        "## Silwriaid Morgannwg",
        "Yn Oes yr Haearn pobl y bryniau hyn oedd y Silwriaid, Brythoniaid de-ddwyrain Cymru.[[cite:bwl-guest]] Wynebasant y fyddin "
        "Rufeinig o 47 neu 48 OC a gwrthsefyll pob ymdrech i’w darostwng. Gwthiodd Rhufain i’w gwlad tua’r gorllewin ar hyd "
        "arfordir y de yn ogystal ag i fyny dyffrynnoedd yr afonydd, a bu’n rhaid aros tan y llywodraethwr Frontinus, tua 77 OC, i "
        "ddod â’r rhyfel i ben.[[cite:bwl-guest]] Ysgrifennodd Tacitus na chafodd na dychryn na thrugaredd unrhyw effaith ar y "
        "Silwriaid, ac wedi dal eu brenin Caradog i’r rhyfel barhau mewn cyrchoedd ac ysgarmesoedd yn y coedydd a’r corsydd, a’r "
        "Silwriaid yn amlycaf oll yn eu gwrthsafiad ystyfnig.[[cite:bwl-tacitus]]",
        "Dyna fywyd pobl fugeiliol ar y bryniau hyn: eu cyfoeth ar draed, eu cartrefi y tu ôl i gloddiau, eu gwlad o weundir a "
        "chymoedd coediog na allai byddin ei dal yn hawdd. Mae’r Bwlwarcau yn dangos sut roedd pobl o’r fath yn byw a sut y "
        "cadwent yr hyn oedd yn eiddo iddynt.",
        "## Beth Sydd i’w Ddysgu Eto",
        "Ni chloddiwyd y Bwlwarcau erioed. Nododd awdur 1966 na fu cloddio ar lociau llethr Mynydd Margam, er bod dyddiad yn Oes yr "
        "Haearn ddiweddar iddynt bron yn sicr.[[cite:bwl-slope]] Mae’r Comisiwn Brenhinol yn ei galw’n safle cymhleth o lawer "
        "cyfnod, ac mae Cadw yn awgrymu y gall ei chynllun fod yn ganlyniad sawl cyfnod o adeiladu.[[cite:bwl-coflein,bwl-cadw]] Mae "
        "pa gylch a ddaeth gyntaf, pryd y gwnaed y lloc sgwâr, a pha mor hir y corlannwyd y gyrroedd y tu mewn yn gwestiynau y "
        "mae’r tir yn eu dal o hyd, ac mae Cadw yn ei gwarchod fel heneb o bwys cenedlaethol am yr wybodaeth a rydd.[[cite:bwl-cadw]]",
        "## Bylwarciau’r Mynydd",
        "Nid caer ar graig yw’r Bwlwarcau ond cartref mawr ar lethr: craidd bach cryf â ffos ddofn, ffordd i mewn fel twndis, lloc "
        "sgwâr wrth ei hochr, a chylchoedd llydan o gloddiau i gorlannu’r gyrroedd, wedi’u taenu dros fwy na deg erw o Fynydd "
        "Margam. Fe’i cododd y Silwriaid i’w teuluoedd a’u gwartheg, gosododd y Cymry eu ffermydd o fewn ei chloddiau’n "
        "ddiweddarach, a safai carreg Bodvoc uwch ei phen ar ben y mynydd. Mae’r enw a roddodd pobl y cwm arni, y Bwlwarcau, yn ei "
        "ffitio o hyd, ddwy fil o flynyddoedd wedi i Frythoniaid Morgannwg godi ei chylchoedd gyntaf.",
        "-> story-hillforts.html | Bryngaerau Cymru",
        "-> story-wales-against-rome.html | Cymru yn erbyn Rhufain: deng mlynedd ar hugain o ryfel",
        "-> place-mynydd-y-gaer.html | Mynydd y Gaer, Caer Caradog",
        "-> place-llangynwyd-castle.html | Castell Llangynwyd",
        "-> place-margam.html | Margam",
        "-> place-coed-y-bwnydd.html | Coed y Bwnydd, bryngaer fwyaf Sir Fynwy",
    ],
)
