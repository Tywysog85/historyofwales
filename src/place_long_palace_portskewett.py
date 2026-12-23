"""Portskewett (Porth Ysgewin) and Sudbrook, Gwent: the ten-minute page for "The Royal Palaces of Wales" (30 November
2026). Same format as src/place_long.py; the place id is "portskewett", so the page is place-portskewett.html.

New sources, prefix psk- (all read 30 Nov 2026): the Anglo-Saxon Chronicle, 1065, in Benjamin Thorpe's translation
(1861); J. E. Lloyd, A History of Wales (1911), vol. II, pp. 372-373 with note 44; the Dictionary of Welsh Biography on
Caradog ap Gruffudd ap Rhydderch; Samuel Lewis, A Topographical Dictionary of England (1848), Portskuett (Monmouthshire is
in his England volumes, not his Wales of 1849); William Coxe, An Historical Tour in Monmouthshire (1801), pp. 15-17, which
also quotes Powel's Historie of Cambria for the Welsh telling of 1065; Cadw scheduled monument MM048, Sudbrook Camp and
Sudbrook Chapel; Gerald of Wales, Description of Wales, book I, chapter 1 (Everyman, 1908); the Myvyrian Archaiology
(1870), Trioedd Ynys Prydain, I.5 and III.65; Cadw, Llanmelin Wood Hillfort and Caerwent Roman Town. The Brut y
Tywysogion was searched: it has no entry for Portskewett in 1065, so it is cited only for Caradog in 1070 (the
existing key k3-brut-late11 was not needed). Older key mth-lloyd1-meurig (src/place_long_palace_mathern.py) reused.
House rules (EDITORIAL.md): Caradog is a king (Domesday Book itself calls him "king Caradog"), told as a Welsh king
defending Gwent; Lewis's "chieftain" is not repeated; never "Celts" (Cadw's word is given as Britons)."""  # chieftain-ok
from person_long_common import src

LONG, CITES = {}, {}

CITES["psk-asc-1065"] = src(
    "Anglo-Saxon Chronicle, 1065", "Cronicl yr Eingl-Sacsoniaid, 1065",
    "The Anglo-Saxon Chronicle, according to the several original authorities, vol. II, Translation: the year 1065",
    "ed. and trans. Benjamin Thorpe, London, Longman, 1861", "gol. a chyf. Benjamin Thorpe, Llundain, Longman, 1861",
    "In 1065, before Lammas (1 August), Earl Harold ordered a building to be put up in Wales at Portskewet, when he had "
    "subdued it, gathered much property there and thought to have King Edward there for the sake of hunting; but when it "
    "was all ready, Cradoc, son of Griffith, came with all the band he could get, slew almost all the people who were "
    "building there and took the goods that had been got ready; this was done on St Bartholomew’s day (24 August).",
    "Yn 1065, cyn Gŵyl Awst (1 Awst), gorchmynnodd yr Iarll Harold godi adeilad yng Nghymru ym Mhorth Ysgewin, wedi iddo "
    "ei darostwng, casglodd lawer o eiddo yno a meddwl cael y Brenin Edward yno i hela; ond pan oedd y cyfan yn barod, "
    "daeth Caradog fab Gruffudd gyda’r holl fintai a allai ei chael, lladdodd bron bawb a oedd yn adeiladu yno a chymryd y "
    "nwyddau a baratowyd; gwnaed hyn ar ddydd Gŵyl Bartholomeus (24 Awst).",
    url="https://archive.org/details/anglosaxonchron02thor")

CITES["psk-lloyd2-1065"] = src(
    "J. E. Lloyd, History of Wales", "J. E. Lloyd, History of Wales",
    "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. II, pp. 372–373 and note 44",
    "John Edward Lloyd, London, 1911", "John Edward Lloyd, Llundain, 1911",
    "After the fall of Gruffudd ap Llywelyn the line of Rhydderch ab Iestyn put forth a vigorous shoot in Caradog ap "
    "Gruffudd ap Rhydderch, who held Gwynllwg and Upper Gwent; in 1065 Harold led an expedition into Nether Went and, having "
    "subdued it, ordered a royal residence built for the Confessor at Portskewett, arranging for Edward to visit his new "
    "hunting lodge that summer and seeing it fully provisioned; on 24 August, while the builders were still at work, "
    "Caradog made a sudden descent from the hills, slew the workmen and their few defenders and carried off with much glee "
    "the food and drink got together for the royal household; no vengeance was taken or found possible, and ‘the spirit "
    "of the Welsh was still unbroken’; Lloyd’s note: Portascihð is the Porth Ysgewin of medieval Welsh literature, the "
    "southern limit of Wales in Gerald and the Triads; the Domesday form is Poteschiuet, and in 1086 four vills in Gwent "
    "had still not recovered from the devastation ‘per regem Caraduech’, by King Caradog.",
    "Wedi cwymp Gruffudd ap Llywelyn tyfodd blaguryn egnïol o linach Rhydderch ab Iestyn yng Ngharadog ap Gruffudd ap "
    "Rhydderch, a ddaliai Wynllŵg a Gwent Uwch Coed; yn 1065 arweiniodd Harold ymgyrch i Went Is Coed ac, wedi’i "
    "darostwng, gorchmynnodd godi preswylfa frenhinol i Edward y Cyffeswr ym Mhorth Ysgewin, gan drefnu i Edward ymweld â’i "
    "gaban hela newydd yr haf hwnnw a gofalu ei fod wedi’i lenwi â bwyd; ar 24 Awst, a’r adeiladwyr wrth eu gwaith o hyd, "
    "disgynnodd Caradog yn sydyn o’r bryniau, lladd y gweithwyr a’u hychydig amddiffynwyr a chludo ymaith yn llawen iawn y "
    "bwyd a’r ddiod a gasglwyd i’r llys brenhinol; ni ddialwyd ac nid oedd modd dial, ac ‘roedd ysbryd y Cymry heb ei "
    "dorri o hyd’; nodyn Lloyd: Portascihð yw Porth Ysgewin llenyddiaeth Gymraeg yr Oesoedd Canol, terfyn deheuol Cymru "
    "yng ngwaith Gerallt ac yn y Trioedd; ffurf Llyfr Domesday yw Poteschiuet, ac yn 1086 nid oedd pedair tref yng Ngwent "
    "wedi dod dros y difrod ‘per regem Caraduech’, gan y Brenin Caradog.",
    url="https://archive.org/details/historyofwalesfr02lloyuoft")

CITES["psk-dwb-caradog"] = src(
    "Dictionary of Welsh Biography", "Y Bywgraffiadur Cymreig",
    "CARADOG ap GRUFFYDD ap RHYDDERCH (died 1081)",
    "John Edward Lloyd, Dictionary of Welsh Biography (1959), National Library of Wales",
    "John Edward Lloyd, Y Bywgraffiadur Cymreig (1959), Llyfrgell Genedlaethol Cymru",
    "Grandson of Rhydderch ap Iestyn, powerful in South Wales until 1033, and son of Gruffydd ap Rhydderch, rival of "
    "Gruffudd ap Llywelyn; the family’s home seems to have been Gwynllwg and Upper Gwent, and there Caradog first appears in "
    "1065, when he swooped upon Earl Harold’s new hunting lodge at Portskewet, destroyed it and ravaged the neighbourhood "
    "without apparently suffering any reprisals; bold and adventurous, remembering the deeds of his grandfather and father, "
    "he set himself to win Deheubarth, defeating Maredudd ab Owain on the Rhymney in 1072 and slaying Rhys ab Owain in 1078; "
    "in 1081 Rhys ap Tewdwr, with Gruffudd ap Cynan, defeated him at Mynydd Carn; his son Owain was the ancestor of the "
    "later Welsh lords of Caerleon.",
    "Ŵyr i Rydderch ab Iestyn, grymus yn Ne Cymru hyd 1033, a mab Gruffudd ap Rhydderch, gwrthwynebydd Gruffudd ap "
    "Llywelyn; ymddengys mai Gwynllŵg a Gwent Uwch Coed oedd cartref y teulu, ac yno yr ymddengys Caradog gyntaf yn 1065, "
    "pan ddisgynnodd ar gaban hela newydd yr Iarll Harold ym Mhorth Ysgewin, ei ddinistrio ac anrheithio’r gymdogaeth heb "
    "ddioddef dial, mae’n debyg; yn feiddgar ac anturus, gan gofio campau ei daid a’i dad, rhoes ei fryd ar ennill "
    "Deheubarth, gan drechu Maredudd ab Owain ar lan Rhymni yn 1072 a lladd Rhys ab Owain yn 1078; yn 1081 trechwyd ef ym "
    "Mynydd Carn gan Rys ap Tewdwr a Gruffudd ap Cynan; ei fab Owain oedd hynafiad arglwyddi Cymreig diweddarach Caerllion.",
    url="https://biography.wales/article/s-CARA-APG-1081")

CITES["psk-lewis-portskewett"] = src(
    "Lewis, Topographical Dictionary", "Lewis, Topographical Dictionary",
    "Portskuett (St Mary), in A Topographical Dictionary of England, vol. III, pp. 596–602",
    "Samuel Lewis, London, 1848; British History Online", "Samuel Lewis, Llundain, 1848; British History Online",
    "Portskewett, 4½ miles south-west of Chepstow; its name, originally Porth-is-Coed, means ‘the port below the wood’, "
    "and by tradition here was the port or landing place for Venta Silurum, now Caerwent; a magnificent palace was built "
    "here by Harold, son of Earl Godwin, who entertained Edward the Confessor in it, but shortly afterwards Caradog ap "
    "Gruffudd razed the palace and carried away the materials; the parish includes the hamlet of Southbrook (Sudbrook); "
    "at Black Rock is the New Passage ferry across the Severn, by which Charles I was carried over when pursued; the church "
    "is chiefly early English, and the chancel is entered by a Norman arch; near the Severn at Sudbrook are the remains of "
    "a camp, part of it swept away by the river, from which a road ran to Caerwent.",
    "Porth Ysgewin, 4½ milltir i’r de-orllewin o Gas-gwent; ystyr ei enw, Porth-is-Coed yn wreiddiol, yw ‘y porth islaw’r "
    "coed’, ac yn ôl traddodiad yma oedd porthladd neu lanfa Venta Silurum, Caer-went heddiw; codwyd palas gwych yma gan "
    "Harold, mab yr Iarll Godwin, a groesawodd Edward y Cyffeswr ynddo, ond yn fuan wedyn chwalodd Caradog ap Gruffudd y "
    "palas a chludo’r defnyddiau ymaith; mae’r plwyf yn cynnwys pentrefan Southbrook (Sudbrook); yn y Graig Ddu mae fferi’r "
    "New Passage dros Hafren, a gludodd Siarl I drosodd pan oedd ar ffo; mae’r eglwys yn null cynnar Lloegr gan mwyaf, ac "
    "eir i’r gangell drwy fwa Normanaidd; ger Hafren yn Sudbrook mae olion gwersyll, a rhan ohono wedi’i sgubo ymaith gan "
    "yr afon, a ffordd yn rhedeg ohono i Gaer-went.",
    url="https://www.british-history.ac.uk/topographical-dict/england/pp596-602")

CITES["psk-coxe-sudbrook"] = src(
    "Coxe, Historical Tour in Monmouthshire", "Coxe, Historical Tour in Monmouthshire",
    "An Historical Tour in Monmouthshire, chapter 3: ‘Sudbrook encampment, chapel, Portscwit’, pp. 15–17",
    "William Coxe, London, T. Cadell and W. Davies, 1801", "William Coxe, Llundain, T. Cadell a W. Davies, 1801",
    "The Sudbrook entrenchment stands on a flat top at the edge of a sheer cliff, shaped like a stretched bow whose string "
    "is the sea coast, with a triple rampart of earth and two ditches, the inner rampart not less than twenty feet high; "
    "on the seaward ends Coxe saw heaps of stones, the remains of old buildings, among them two or three courses of large "
    "stones laid on each other without mortar; the great entrance was on the north; the place had been a peninsula, and "
    "half of it is thought to have been carried away by the sea; Camden, quoted by Coxe, thought it the port and landing "
    "place for Venta Silurum, two miles away, and Bishop Francis Godwin gave him a coin struck by the city of Elaia for "
    "the Emperor Severus found there; the ruined chapel stands outside the great rampart; Portskewett, a mile from the "
    "shore, was once washed by the sea and probably the port of Caerwent, and its name, Port is Coed, ‘the port under the "
    "wood’, supports this; Coxe quotes Powel’s Historie of Cambria, from Caradog of Llancarfan: Harold built a magnificent "
    "house at Portascyth and entertained the king there, and Caradog ap Gruffudd, coming there shortly afterwards, killed "
    "the workmen and servants and, utterly defacing the building, carried away all the costly materials brought there to "
    "adorn it.",
    "Saif gwrthglawdd Sudbrook ar ben gwastad ar ymyl clogwyn serth, ar ffurf bwa wedi’i dynnu a’r arfordir yn llinyn iddo, "
    "gyda rhagfur triphlyg o bridd a dwy ffos, a’r rhagfur mewnol heb fod yn llai nag ugain troedfedd o uchder; ar y pennau "
    "tua’r môr gwelodd Coxe bentyrrau o gerrig, olion hen adeiladau, ac yn eu plith ddau neu dri chwrs o gerrig mawr wedi’u "
    "gosod ar ei gilydd heb forter; roedd y brif fynedfa yn y gogledd; bu’r lle’n benrhyn, a chredir i’r môr gario hanner "
    "ohono ymaith; tybiai Camden, a ddyfynnir gan Coxe, mai porthladd a glanfa Venta Silurum, ddwy filltir i ffwrdd, ydoedd, "
    "a rhoes yr Esgob Francis Godwin iddo ddarn arian a fathwyd gan ddinas Elaia i’r Ymerawdwr Severus a gafwyd yno; saif "
    "y capel adfeiliedig y tu allan i’r rhagfur mawr; bu Porth Ysgewin, filltir o’r lan, unwaith ar fin y môr ac yn ôl "
    "pob tebyg yn borthladd Caer-went, ac mae ei enw, Porth is Coed, ‘y porth dan y coed’, yn cefnogi hyn; dyfynna Coxe "
    "Historie of Cambria Powel, o waith Caradog o Lancarfan: cododd Harold dŷ gwych ym Mhorth Ysgewin a chroesawu’r brenin "
    "yno, a daeth Caradog ap Gruffudd yno’n fuan wedyn, lladd y gweithwyr a’r gweision ac, wedi difwyno’r adeilad yn llwyr, "
    "cludo ymaith yr holl ddefnyddiau drud a ddygwyd yno i’w harddu.",
    url="https://archive.org/details/historicaltourin00coxe")

CITES["psk-cadw-sudbrook"] = src(
    "Cadw scheduled monument MM048", "Heneb gofrestredig Cadw MM048",
    "Sudbrook Camp and Sudbrook Chapel (scheduled monument MM048)",
    "Cadw, Full Report for Scheduled Monuments", "Cadw, Adroddiad Llawn ar Henebion Cofrestredig",
    "Scheduled in 1934: a multivallate hillfort, probably of the Iron Age, on the shore of the Bristol Channel, its south "
    "side a small sea cliff and multiple ramparts to the north, east and west; the inner rampart, about 6 metres high, "
    "forms an arc round the level interior, now a football pitch; on the north-west two further banks and ditches survive; "
    "the entrance is on the north-east; Nash-Williams, digging in the 1930s, found V-shaped ditches between the ramparts "
    "and that the main inner rampart was built in four phases with revetment walls on its inner edge; finds show the fort "
    "was lived in from the second century BC to the second century AD, with tentative evidence that the Roman army held it "
    "about AD 50, presumably to guard the crossing of the Severn; the ruined Holy Trinity church, of large dressed blocks "
    "of local Sudbrook Triassic sandstone, has a trefoil lancet of the later 1200s or 1300s and a chancel arch of about "
    "1200 with a twin belfry above, much of which fell in a fire in 2016; it served the medieval hamlet of Sudbrook, was "
    "still in use in 1560 and was ‘decayed’ by 1755.",
    "Fe’i cofrestrwyd yn 1934: bryngaer aml-ragfur, o Oes yr Haearn yn ôl pob tebyg, ar lan Môr Hafren, a chlogwyn môr "
    "bach yn ochr ddeheuol iddi a rhagfuriau lluosog i’r gogledd, y dwyrain a’r gorllewin; mae’r rhagfur mewnol, tua 6 "
    "metr o uchder, yn ffurfio bwa o gwmpas y tu mewn gwastad, sy’n gae pêl-droed heddiw; ar y gogledd-orllewin mae dau "
    "glawdd a ffos arall wedi goroesi; mae’r fynedfa ar y gogledd-ddwyrain; cafodd Nash-Williams, wrth gloddio yn y "
    "1930au, ffosydd siâp V rhwng y rhagfuriau a bod y prif ragfur mewnol wedi’i godi mewn pedwar cyfnod gyda waliau "
    "cynnal ar ei ymyl mewnol; dengys y darganfyddiadau fod pobl yn byw yn y gaer o’r ail ganrif CC hyd yr ail ganrif OC, "
    "gydag arwyddion petrus i’r fyddin Rufeinig ei dal tua 50 OC, i warchod croesfan Hafren mae’n debyg; mae eglwys "
    "adfeiliedig y Drindod Sanctaidd, o flociau mawr nadd o dywodfaen Triasig lleol Sudbrook, yn cadw lansed dridalen o "
    "ddiwedd y 1200au neu’r 1300au a bwa cangell o tua 1200 a chlochdy dwbl uwch ei ben, a syrthiodd yn rhannol mewn tân "
    "yn 2016; gwasanaethai bentrefan canoloesol Sudbrook, roedd yn dal i gael ei defnyddio yn 1560 ac yn ‘adfeiliedig’ "
    "erbyn 1755.",
    url="https://cadwpublic-api.azurewebsites.net/reports/sam/FullReport?lang=en&id=3676")

CITES["psk-gerald-descr"] = src(
    "Gerald of Wales, Description of Wales", "Gerallt Gymro, Disgrifiad o Gymru",
    "The Description of Wales, book I, chapter 1, in The Itinerary through Wales and The Description of Wales",
    "Giraldus Cambrensis, trans. Sir Richard Colt Hoare, Everyman’s Library, London, J. M. Dent, 1908",
    "Gerallt Gymro, cyf. Syr Richard Colt Hoare, Everyman’s Library, Llundain, J. M. Dent, 1908",
    "Wales is about two hundred miles long and one hundred broad; its length from Port Gordber in Anglesey to Port Eskewin "
    "in Monmouthshire is eight days’ journey; the editor’s note says this harbour, now called Portscwit, is recorded in "
    "the Triads as one of the three passages or ferries of the Isle of Britain, and lies on the Welsh side of the Bristol "
    "Channel near the lower passage.",
    "Mae Cymru tua dau gan milltir o hyd a chan milltir o led; ei hyd o Borth Gordber ym Môn i Borth Ysgewin yn Sir "
    "Fynwy yw taith wyth diwrnod; dywed nodyn y golygydd fod yr harbwr hwn, a elwir yn awr yn Portscwit, wedi’i gofnodi yn "
    "y Trioedd yn un o dair fferi Ynys Prydain, a’i fod ar ochr Cymru i Fôr Hafren ger y fferi isaf.",
    url="https://archive.org/details/itinerarythroug00girauoft")

CITES["psk-myv-triads"] = src(
    "The Myvyrian Archaiology", "Y Myvyrian Archaiology",
    "The Myvyrian Archaiology of Wales: Trioedd Ynys Prydain, triads I.5 and III.65, and the court poets",
    "ed. Owen Jones, Edward Williams (Iolo Morganwg) and William Owen Pughe; new edition, Denbigh, Thomas Gee, 1870",
    "gol. Owain Myfyr, Iolo Morganwg a William Owen Pughe; argraffiad newydd, Dinbych, Thomas Gee, 1870",
    "The first series of triads names the ‘three chief harbours of the Isle of Britain’ (Teir prif borthfa ynys Brydein): "
    "Porth Ysgewin in Gwent, Porth Wygyr in Môn and Porth Wyddno in Ceredigion; the third series names the same three as "
    "the ‘three privileged harbours of the Isle of Britain’ (Tair Porthladd Freiniawl ynys Prydain); the court poets use "
    "Porth Ysgewin as the far southern bound of Wales, one praising Llywelyn as ‘Llywiawdr berth hyd borth ysgewin’, ruler "
    "as far as Porth Ysgewin.",
    "Mae’r gyfres gyntaf o drioedd yn enwi ‘Teir prif borthfa ynys Brydein’: Porth Ysgewin yng Ngwent, Porth Wygyr ym Môn "
    "a Phorth Wyddno yng Ngheredigion; mae’r drydedd gyfres yn enwi’r un tri fel ‘Tair Porthladd Freiniawl ynys Prydain’; "
    "defnyddia beirdd y tywysogion Borth Ysgewin yn ffin ddeheuol bellaf Cymru, ac un yn moli Llywelyn fel ‘Llywiawdr berth "
    "hyd borth ysgewin’, rheolwr hyd at Borth Ysgewin.",
    url="https://archive.org/details/myvyrianarchaiol00joneuoft")

CITES["psk-cadw-llanmelin"] = src(
    "Cadw", "Cadw", "Llanmelin Wood Hillfort",
    "Cadw, Welsh Government", "Cadw, Llywodraeth Cymru",
    "Hillforts built by the native Britons in the Iron Age, before the Romans came, are thick on the ground in Wales; "
    "Llanmelin may well have been home to the people who moved down to nearby Caerwent, set up about AD 75–80 as the "
    "‘market town of the Silures’, and it seems to have been abandoned about AD 75; its people lived in round houses of "
    "timber and mud, kept cows, sheep and pigs, used pottery, smelted copper and carved red-deer antler; its earthworks show "
    "a main camp, an annexe of rectangular enclosures and an outpost in the woods 250 metres away.",
    "Mae bryngaerau a godwyd gan y Brythoniaid brodorol yn Oes yr Haearn, cyn dyfodiad y Rhufeiniaid, yn niferus yng "
    "Nghymru; mae’n ddigon posibl mai Llanmelin oedd cartref y bobl a symudodd i lawr i Gaer-went gerllaw, a sefydlwyd tua "
    "75–80 OC fel ‘tref farchnad y Silwriaid’, ac ymddengys iddi gael ei gadael tua 75 OC; roedd ei phobl yn byw mewn tai "
    "crwn o bren a llaid, yn cadw gwartheg, defaid a moch, yn defnyddio crochenwaith, yn mwyndoddi copr ac yn cerfio cyrn "
    "carw coch; dengys ei gwrthgloddiau brif wersyll, atodiad o lociau petryal a gwylfa yn y coed 250 metr i ffwrdd.",
    url="https://cadw.gov.wales/visit/places-to-visit/llanmelin-wood-hillfort")

CITES["psk-cadw-caerwent"] = src(
    "Cadw", "Cadw", "Caerwent Roman Town",
    "Cadw, Welsh Government", "Cadw, Llywodraeth Cymru",
    "Caerwent, Venta Silurum to the Romans, was set up about AD 75–80 as a settlement of the Silures; it was a busy town "
    "with public baths, laid out on a well-ordered grid, and its remains include walls still standing up to 17 feet (5 "
    "metres) high, excavated houses, the market-place and a Romano-British temple.",
    "Sefydlwyd Caer-went, Venta Silurum i’r Rhufeiniaid, tua 75–80 OC fel anheddiad i’r Silwriaid; roedd yn dref brysur "
    "gyda baddonau cyhoeddus, wedi’i gosod ar batrwm grid trefnus, ac mae ei holion yn cynnwys muriau sy’n dal i sefyll hyd "
    "at 17 troedfedd (5 metr) o uchder, tai a gloddiwyd, y farchnadfa a theml Rufeinig-Brydeinig.",
    url="https://cadw.gov.wales/visit/places-to-visit/caerwent-roman-town")

CITES["psk-lloyd1-iscoed"] = src(
    "J. E. Lloyd, History of Wales", "J. E. Lloyd, History of Wales",
    "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. I, pp. 278–279 and notes 279–283",
    "John Edward Lloyd, London, 1911", "John Edward Lloyd, Llundain, 1911",
    "The two cantrefs of Gwent lay between the Usk, the Wye, the Monnow and the sea; a great forest, much of it still "
    "called Wentwood, divided the low land along the Bristol Channel from the northern uplands and so parted the realm "
    "into Gwent Iscoed and Gwent Uchcoed; the seaboard part, though much the smaller, was the more important and famed "
    "for its fertility; here the rulers of Gwent held court, and here was Caerwent, from which the region took its name; "
    "note 281: the royal court of ‘Lisarcors’ was somewhere in lower Gwent, and so was the ‘palacium’ to which King "
    "Caradog ab Ynyr moved when he gave Caerwent to St Tathan, for it lay between that city and the Severn, perhaps at "
    "Caldicot; the bishop of Llandaf drew much of his income from the manors of Gwent, Merthyr Tewdrig or Mathern among them.",
    "Gorweddai dau gantref Gwent rhwng Wysg, Gwy, Mynwy a’r môr; rhannai fforest fawr, a gelwir llawer ohoni’n Goed Gwent "
    "o hyd, y tir isel ar hyd Môr Hafren oddi wrth yr ucheldir gogleddol, a thrwy hynny rannu’r deyrnas yn Went Is Coed a "
    "Gwent Uwch Coed; y rhan ar lan y môr, er ei bod yn llawer llai, oedd y bwysicaf ac roedd yn enwog am ei ffrwythlondeb; "
    "yma y cynhaliai rheolwyr Gwent eu llys, ac yma roedd Caer-went, a roes ei henw i’r fro; nodyn 281: roedd llys "
    "brenhinol ‘Lisarcors’ rywle yng Ngwent Isaf, ac felly hefyd y ‘palacium’ y symudodd y Brenin Caradog ab Ynyr iddo pan "
    "roes Gaer-went i Sant Tathan, oherwydd roedd rhwng y ddinas honno a Hafren, efallai yng Nghil-y-coed; cawsai esgob "
    "Llandaf lawer o’i incwm o faenorau Gwent, Merthyr Tewdrig neu Fatharn yn eu plith.",
    url="https://archive.org/details/historyofwalesfr01lloyuoft")

CITES["psk-brut-1070"] = src(
    "Brut y Tywysogion", "Brut y Tywysogion",
    "Brut y Tywysogion, or The Chronicle of the Princes: the years 1068 to 1073",
    "ed. and trans. John Williams ab Ithel, Rolls Series, London, 1860",
    "gol. a chyf. John Williams ab Ithel, Cyfres y Rolls, Llundain, 1860",
    "In 1070 (Lloyd and the Dictionary of Welsh Biography give 1072) Maredudd son of Owain, who had held South Wales since "
    "1068, was killed by Caradog son of Gruffudd son of Rhydderch on the banks of the Rhymney.",
    "Yn 1070 (rhydd Lloyd a’r Bywgraffiadur 1072) lladdwyd Maredudd fab Owain, a ddaliai Ddeheubarth er 1068, gan Garadog "
    "fab Gruffudd fab Rhydderch ar lan afon Rhymni.",
    url="https://archive.org/details/brutytywysogiono00cara")

LONG["portskewett"] = dict(
    en=[
        "Portskewett, Porth Ysgewin, and its neighbour Sudbrook stand on the Gwent shore of the Severn, a few miles south-west "
        "of Chepstow. Here the Silures built a great fort "
        "on the cliff, the old poets set the southern bound of Wales, and in 1065 a king of Gwent came down from the hills "
        "and pulled down the hunting hall that Earl Harold had built for the king of England.[[cite:psk-cadw-sudbrook,psk-lloyd2-1065,psk-asc-1065]]",
        "|| The name | Porth Ysgewin; also Porth Is Coed, ‘the port below the wood’[[cite:psk-lloyd2-1065,psk-lewis-portskewett]]",
        "|| Sudbrook Camp | Fort of the Britons on the Severn cliff, lived in from the 2nd century BC[[cite:psk-cadw-sudbrook]]",
        "|| In the Triads | One of the three chief harbours of the Isle of Britain[[cite:psk-myv-triads]]",
        "|| 24 August 1065 | Caradog ap Gruffudd destroys Harold’s new hall[[cite:psk-asc-1065,psk-lloyd2-1065]]",
        "## The Port Below the Wood",
        "In medieval Cymraeg (Welsh) this place was Porth Ysgewin, and J. E. Lloyd, the historian of early Wales, showed that "
        "the ‘Portascihð’ of the Anglo-Saxon Chronicle is the same Porth Ysgewin that the poets and storytellers knew. Domesday "
        "Book, in 1086, wrote it Poteschiuet.[[cite:psk-lloyd2-1065]] Another old form of the name was remembered locally. "
        "Samuel Lewis wrote in 1848 that the name was originally Porth-is-Coed, ‘the port below the wood’, and that by "
        "tradition this was the port or landing place for Venta Silurum, the town we call Caerwent.[[cite:psk-lewis-portskewett]]",
        "William Coxe, who explored the shore for his Historical Tour in Monmouthshire of 1801, agreed. The village, he "
        "wrote, now stood a mile from the shore but had once been washed by the sea and was probably the port of Caerwent, "
        "and he could see plainly that the tide had once come up as far as the houses.[[cite:psk-coxe-sudbrook]] The wood "
        "of the name may well be Wentwood, the great forest that, Lloyd wrote, divided Gwent Is Coed, Gwent below the wood, "
        "from Gwent Uwch Coed, Gwent above it.[[cite:psk-lloyd1-iscoed]] Caradog ap Gruffudd’s family held Upper Gwent, and "
        "Harold came into Nether Went, the lower land by the sea.[[cite:psk-lloyd2-1065]]",
        "## The Edge of Wales",
        "For the Welsh writers of the Middle Ages, Porth Ysgewin was one end of the country. Gerald of Wales, in his "
        "Description of Wales, measured the whole land from it: ‘The length from Port Gordber in Anglesey to "
        "Port Eskewin in Monmouthshire is eight days’ journey in extent.’[[cite:psk-gerald-descr]] Lloyd called Porth Ysgewin "
        "‘the southern limit of Wales’ in medieval Welsh literature.[[cite:psk-lloyd2-1065]]",
        "The court poets of the princes used it in the same way. When they wanted to say that a prince ruled the whole of "
        "Wales, from one end to the other, they reached for this harbour. One poem praises Llywelyn as ‘Llywiawdr berth hyd "
        "borth ysgewin’, ruler as far as Porth Ysgewin, and another runs ‘o byrth Caer hyd borth "
        "ysgewin’, from the gates of Caer to Porth Ysgewin.[[cite:psk-myv-triads]] To stand here was to stand at the very "
        "door of Wales.",
        "## One of the Three Privileged Harbours",
        "The Triads of the Isle of Britain, the old Welsh way of remembering history in groups of three, gave Porth Ysgewin "
        "a place of honour. The Myvyrian Archaiology, the great collection of Welsh texts gathered by Owain Myfyr, Iolo "
        "Morganwg and William Owen Pughe, prints two versions.[[cite:psk-myv-triads]]",
        "> Tair Porthladd Freiniawl ynys Prydain: Porth Ysgewin yng Ngwent, Porth Wygyr ym Môn, a Phorth Wyddnaw yng "
        "Ngheredigiawn. (The three privileged harbours of the Isle of Britain: Porth Ysgewin in Gwent, Porth Wygyr in Môn, "
        "and Porth Wyddno in Ceredigion.) | Trioedd Ynys Prydain, third series, triad 65, in the Myvyrian Archaiology",
        "The first series of triads calls the same three ‘Teir prif borthfa ynys Brydein’, the three chief harbours of the "
        "Isle of Britain.[[cite:psk-myv-triads]] Sir Richard Colt Hoare, who translated Gerald, added that Porth Ysgewin is "
        "‘recorded in the Triads as one of the three passages or ferries in the Isle of Britain’.[[cite:psk-gerald-descr]] "
        "Freiniawl means privileged, holding rights that other harbours did not, and the three of them stand at the "
        "corners of Wales: Môn in the north, Ceredigion in the west, and Gwent in the south-east, here on the Severn.",
        "## Sudbrook Camp: the Fort of the Britons",
        "On the shore below Portskewett is Sudbrook Camp. Cadw, which "
        "scheduled it as an ancient monument in 1934, describes a hillfort with several lines of ramparts, probably of the "
        "Iron Age, set on the shore of the Severn with a small sea cliff for its southern side. The inner rampart is the "
        "largest, about 6 metres high, and sweeps round in an arc to enclose a level interior that is now a football pitch; "
        "on the north-west two more banks and ditches still survive, and the entrance was on the north-east.[[cite:psk-cadw-sudbrook]]",
        "Coxe saw it more than two hundred years ago and drew the same picture in words. The camp, he wrote, sat on a flat "
        "top at the edge of a sheer cliff, shaped like a bow drawn tight, with the sea coast for its string, and its triple "
        "rampart of earth had an inner bank not less than twenty feet high. The ground towards the Caldicot Level had once "
        "been the shore, so the fort had stood on a peninsula, and many believed the sea had already carried away half of "
        "it.[[cite:psk-coxe-sudbrook]]",
        "## Stone in the Ramparts",
        "Sudbrook was not only a fort of earth. When the archaeologist Nash-Williams dug here in the 1930s, he "
        "found that the great inner rampart had been built up in four phases, with revetment walls along its inner edge to "
        "hold it firm, and that V-shaped ditches lay between the outer banks.[[cite:psk-cadw-sudbrook]] Coxe had already "
        "noticed stone at the seaward ends of the rampart: heaps of stones that seemed to be the remains of old buildings, "
        "and among them two or three courses of large stones laid one upon another without any mortar.[[cite:psk-coxe-sudbrook]] "
        "So the great bank of this fort of the Britons was faced with walling, and stone stood on its seaward ends.[[cite:psk-cadw-sudbrook,psk-coxe-sudbrook]]",
        "The finds from the fort show that it was lived in from the second century BC to the second century AD. Cadw adds "
        "that there is tentative evidence that the Roman army held it about AD 50, presumably to guard the crossing of the "
        "Severn.[[cite:psk-cadw-sudbrook]] Camden, whom Coxe quoted, thought it had been the port and landing place for "
        "Venta Silurum, two miles away, and he was shown a coin found there, struck by the city of Elaia in Asia Minor in "
        "honour of the Emperor Severus.[[cite:psk-coxe-sudbrook]] So the fort on the cliff watched over the water for "
        "centuries, first for the Britons of this shore and then, for a time, for those who came after.",
        "## The Silures and Their Strongholds",
        "Sudbrook was not alone on this coast. "
        "Cadw notes that hillforts built by the native Britons in the Iron Age are thick on the ground in Wales. A few miles "
        "inland stands Llanmelin Wood hillfort, whose people lived in round houses of timber and mud, kept cows, sheep and "
        "pigs, used pottery, smelted copper and carved red-deer antler.[[cite:psk-cadw-llanmelin]] Llanmelin may well have "
        "been home to the people who moved down to Caerwent, Venta Silurum, the ‘market town of the Silures’, founded about "
        "AD 75 to 80, and the hillfort seems to have been left about AD 75.[[cite:psk-cadw-llanmelin]]",
        "Caerwent grew into a busy town with public baths and a well-ordered grid of streets, and its walls still stand up to "
        "17 feet high today.[[cite:psk-cadw-caerwent]] It was from this old centre of the Silures, Venta, that Lloyd believed "
        "the whole kingdom of Gwent took its name.[[cite:mth-lloyd1-meurig]] Porth Ysgewin, by tradition, was its harbour, and "
        "Sudbrook was the fort at the harbour mouth.[[cite:psk-lewis-portskewett,psk-coxe-sudbrook]]",
        "-> place-llanmelin.html | Llanmelin, the hillfort of the Silures",
        "-> town-caerwent.html | Caerwent, the town of the Silures",
        "-> place-heston-brake-and-thornwell-long-barrows.html | Heston Brake and Thornwell, the long barrows by the Severn",
        "## Holy Trinity Chapel",
        "Just outside the great rampart, near the sea, stand the ruins of the little church of Holy Trinity, which Cadw "
        "scheduled with the fort. Its lower walls of nave, chancel and porch are built of large, well-dressed blocks of the "
        "local Sudbrook sandstone. The west wall keeps a fine trefoil-headed lancet window of the later 1200s or the 1300s, "
        "and a pointed chancel arch of about 1200 once carried a twin belfry, much of which fell in a fire in 2016.[[cite:psk-cadw-sudbrook]] "
        "The church served the medieval hamlet of Sudbrook, was still in use in 1560 and was ‘decayed’ by 1755.[[cite:psk-cadw-sudbrook]] "
        "Coxe met a labourer on the spot who had helped carry a coffin to a burial there forty years before.[[cite:psk-coxe-sudbrook]]",
        "## The Kings of Gwent",
        "Long before 1065 this shore belonged to the kings of Gwent. Lloyd wrote that the low land along the Severn, though much the smaller part of Gwent, was the more important, famed for its fertility, and that here the rulers of Gwent held court. A royal court called Lisarcors stood somewhere in lower Gwent, and when King Caradog ab Ynyr gave Caerwent to Saint Tathan he moved to a palace between that city and the Severn, perhaps at Caldicot, close to this shore.[[cite:psk-lloyd1-iscoed]] Lloyd wrote that about 630 Meurig ap Tewdrig held both "
        "Glywysing and Gwent, the land between the Usk and the Wye, and that later Ffernfael ab Ithel, who died in 775, was "
        "king of Gwent, where his line ruled until 848.[[cite:mth-lloyd1-meurig]] A few miles up the coast at Mathern, the "
        "Book of Llandaf tells, Meurig’s father King Tewdrig died after his victory over the Saxons at Tintern, and Meurig "
        "gave the land there to the church along with its fishing weirs and ‘ship landing places’ on the Wye and the "
        "Severn.[[cite:mth-llandaf-tewdrig]] Meurig’s gift shows the landing places of this coast in a king’s hands, his to give.",
        "-> place-mathern.html | Mathern, where King Tewdrig lies",
        "## Harold Comes to Gwent",
        "Lloyd tells how, two years after the fall of the great king Gruffudd ap Llywelyn, in 1065, Harold led an expedition "
        "into Nether Went and, having subdued it, ordered a royal residence to be built for King Edward the Confessor at "
        "Portskewett.[[cite:psk-lloyd2-1065]] The Anglo-Saxon Chronicle, the English year-book, records it in plain words:",
        "> In this year, before Lammas, earl Harold ordered a building to be erected in Brytland (Wales) at Portskewet, when "
        "he had subdued it; and had thereto gathered much property, and thought to have king Eadward there for the sake of "
        "hunting. | The Anglo-Saxon Chronicle, 1065, trans. Benjamin Thorpe, 1861",
        "So confident was Harold, Lloyd wrote, that he arranged for Edward to visit his new hunting lodge that summer and saw "
        "to it that the place was fully stocked with food and drink for the royal household.[[cite:psk-lloyd2-1065]] Lewis, "
        "following the old accounts, called it ‘a magnificent palace’.[[cite:psk-lewis-portskewett]] It was a bold claim: a king of England "
        "hunting on the Welsh shore of the Severn as if it were his own.[[cite:psk-lloyd2-1065]]",
        "## Caradog Strikes",
        "It was not his own. On St Bartholomew’s day, 24 August 1065, while the builders were still at work, Caradog ap "
        "Gruffudd came down on them. The Anglo-Saxon Chronicle says that when it was all ready, ‘then went Cradoc, the son of "
        "Griffith, with all the gang which he could get, and slew almost all the people who were there building, and took "
        "the property which was there prepared’.[[cite:psk-asc-1065]] Lloyd tells it as a sudden descent from the hills: "
        "Caradog cut down the workmen and their few defenders and carried off with much glee the stores of food and drink "
        "that had been got together for the king of England’s table.[[cite:psk-lloyd2-1065]]",
        "The Welsh telling, printed by David Powel in his Historie of Cambria from the chronicle of Caradog of Llancarfan and "
        "quoted by Coxe, gives the end of the hall in full: Caradog ap Gruffudd ‘gave a finishing stroke to Harold’s house, "
        "and the king’s entertainment at Portascyth’, killed the workmen and labourers, and ‘utterly defacing the building, "
        "carried away all the costly materials, which with great charges and expence, had been brought thither to beautify "
        "and adorn the structure’.[[cite:psk-coxe-sudbrook]] Lewis, too, says he razed the palace and carried away the "
        "materials.[[cite:psk-lewis-portskewett]]",
        "Nobody came to punish him. Lloyd wrote that the chronicler does not suggest any vengeance was taken or even found "
        "possible: ‘notwithstanding the great campaign of 1063, the spirit of the Welsh was still unbroken and their "
        "independence was scarcely less ample than before’.[[cite:psk-lloyd2-1065]] The Dictionary of Welsh Biography says "
        "the same: Caradog swooped on Harold’s new hunting lodge and destroyed it, ‘without "
        "apparently suffering any reprisals’.[[cite:psk-dwb-caradog]] The Welsh still held their own, "
        "Lloyd wrote, when the events of 1066 changed everything.[[cite:psk-lloyd2-1065]]",
        "## King Caradog ap Gruffudd",
        "Who was the man who stopped a king of England from hunting in Gwent? Caradog was the grandson of Rhydderch ab Iestyn, "
        "who had been powerful in South Wales until his death in 1033, and the son of Gruffudd ap Rhydderch, the great "
        "rival of Gruffudd ap Llywelyn. The family’s home seems to have been Gwynllŵg and "
        "Upper Gwent, and it is here, at Porth Ysgewin in 1065, that Caradog first steps into the record.[[cite:psk-dwb-caradog]]",
        "He was, in the words of the Dictionary of Welsh Biography, ‘of a bold and adventurous temper’, and, remembering the "
        "deeds of his grandfather and father, he set himself to win the realm of Deheubarth.[[cite:psk-dwb-caradog]] Brut y "
        "Tywysogion records that he overcame Maredudd ab Owain, who held South Wales, on the banks of the Rhymney, and in 1078 "
        "he defeated Rhys ab Owain as well.[[cite:psk-brut-1070,psk-dwb-caradog]] In 1081 he met Rhys ap Tewdwr and Gruffudd "
        "ap Cynan in the famous battle of Mynydd Carn, and there his story ends. His son Owain lived on to become the "
        "ancestor of the later Welsh lords of Caerleon.[[cite:psk-dwb-caradog]]",
        "Even Domesday Book, the great Norman survey of 1086, gave him his true title. It noted that "
        "four settlements in Gwent had still not recovered from what had been done ‘per regem Caraduech’, by King Caradog.[[cite:psk-lloyd2-1065]] "
        "The Normans’ own record called him a king.",
        "-> battle-mynydd-carn.html | Mynydd Carn, 1081",
        "-> person-gruffudd-ap-llywelyn.html | Gruffudd ap Llywelyn, king of all Wales",
        "## Visiting Portskewett and Sudbrook",
        "The parish church of St Mary at Portskewett is mostly early English in style, and its chancel is entered through a "
        "Norman arch.[[cite:psk-lewis-portskewett]] Down at Sudbrook the great inner rampart of the fort still curves round "
        "the playing field, and the ruined walls of Holy Trinity stand beside it near the edge of the sea.[[cite:psk-cadw-sudbrook]] "
        "Along the shore at Black Rock was the old New Passage ferry across the Severn, by which, Lewis says, King Charles I "
        "was carried over when he was being pursued.[[cite:psk-lewis-portskewett]] Stand on the rampart and look out over "
        "the water: this is the shore where Gerald began his measuring of Wales, and where the poets said the land of the "
        "princes ended.[[cite:psk-gerald-descr,psk-myv-triads]]",
        "Porth Ysgewin holds the whole long story of the kings of Wales in one small stretch of shore. The Britons built their "
        "stone-walled fort on its cliff, the kings of Gwent kept its harbours, the Triads named it a royal port of the Isle "
        "of Britain, and when the greatest earl in England built a hall here for his king, a king of Gwent came down "
        "from the hills and took it away stone by stone. The palace of Porth Ysgewin was never Harold’s for long: it was "
        "Caradog’s shore, and Gwent’s.[[cite:psk-asc-1065,psk-lloyd2-1065,psk-cadw-sudbrook]]",
        "-> place-caerwent.html | Caerwent and Venta Silurum",
        "-> royal-palaces.html | The Royal Palaces of Wales",
    ],
    cy=[
        "Saif Porth Ysgewin a’i gymydog Sudbrook ar lan Gwent i Hafren, ychydig filltiroedd i’r de-orllewin o Gas-gwent. "
        "Yma cododd y Silwriaid gaer fawr ar y clogwyn, yma y gosododd yr hen "
        "feirdd derfyn deheuol Cymru, ac yn 1065 daeth brenin Gwent i lawr o’r bryniau a chwalu’r neuadd hela a gododd yr "
        "Iarll Harold i frenin Lloegr.[[cite:psk-cadw-sudbrook,psk-lloyd2-1065,psk-asc-1065]]",
        "|| Yr enw | Porth Ysgewin; hefyd Porth Is Coed, ‘y porth islaw’r coed’[[cite:psk-lloyd2-1065,psk-lewis-portskewett]]",
        "|| Caer Sudbrook | Caer y Brythoniaid ar glogwyn Hafren, a’i phobl yno o’r 2il ganrif CC[[cite:psk-cadw-sudbrook]]",
        "|| Yn y Trioedd | Un o dri phrif borthladd Ynys Prydain[[cite:psk-myv-triads]]",
        "|| 24 Awst 1065 | Caradog ap Gruffudd yn dinistrio neuadd newydd Harold[[cite:psk-asc-1065,psk-lloyd2-1065]]",
        "## Y Porth Islaw’r Coed",
        "Yng Nghymraeg yr Oesoedd Canol Porth Ysgewin oedd y lle hwn, a dangosodd J. E. Lloyd, hanesydd Cymru gynnar, mai "
        "‘Portascihð’ Cronicl yr Eingl-Sacsoniaid yw’r un Porth Ysgewin ag a adwaenai’r beirdd a’r cyfarwyddiaid. Ysgrifennodd "
        "Llyfr Domesday, yn 1086, Poteschiuet.[[cite:psk-lloyd2-1065]] Cofid ffurf hen arall ar yr enw yn lleol. Ysgrifennodd "
        "Samuel Lewis yn 1848 mai Porth-is-Coed oedd yr enw’n wreiddiol, ‘y porth islaw’r coed’, ac mai yma, yn ôl traddodiad, "
        "oedd porthladd neu lanfa Venta Silurum, y dref a alwn ni yn Gaer-went.[[cite:psk-lewis-portskewett]]",
        "Cytunai William Coxe, a archwiliodd y lan ar gyfer ei Historical Tour in Monmouthshire yn 1801. Safai’r pentref, "
        "ysgrifennodd, filltir o’r lan bellach, ond bu unwaith ar fin y môr ac yn ôl pob tebyg yn borthladd Caer-went, a gallai "
        "weld yn eglur fod y llanw unwaith wedi dod cyn belled â’r tai.[[cite:psk-coxe-sudbrook]] Mae’n ddigon posibl mai Coed "
        "Gwent yw coed yr enw, y fforest fawr a rannai, yn ôl Lloyd, Went Is Coed, Gwent islaw’r coed, a Gwent Uwch Coed, "
        "Gwent uwch ei ben.[[cite:psk-lloyd1-iscoed]] Gwent Uwch Coed a ddaliai teulu Caradog ap Gruffudd, ac i Went Is Coed, "
        "y tir isel ger y môr, y daeth Harold.[[cite:psk-lloyd2-1065]]",
        "## Ffin Cymru",
        "I awduron Cymreig yr Oesoedd Canol, Porth Ysgewin oedd un pen i’r wlad. Mesurodd Gerallt Gymro, yn ei "
        "Ddisgrifiad o Gymru, yr holl dir ohono: ‘Mae’r hyd o Borth Gordber ym Môn i Borth Ysgewin yn Sir Fynwy "
        "yn daith wyth diwrnod.’[[cite:psk-gerald-descr]] Galwodd Lloyd Borth Ysgewin yn ‘derfyn deheuol Cymru’ yn llenyddiaeth "
        "Gymraeg yr Oesoedd Canol.[[cite:psk-lloyd2-1065]]",
        "Defnyddiai beirdd y tywysogion ef yn yr un modd. Pan fynnent ddweud bod tywysog yn rheoli Cymru gyfan, o un pen i’r "
        "llall, at yr harbwr hwn yr estynnent. Mae un gerdd yn moli Llywelyn fel ‘Llywiawdr berth hyd borth ysgewin’, "
        "rheolwr hyd at Borth Ysgewin, ac mae un arall yn sôn ‘o byrth Caer hyd borth ysgewin’, o byrth Caer "
        "hyd at Borth Ysgewin.[[cite:psk-myv-triads]] Sefyll yma oedd sefyll wrth union ddrws Cymru.",
        "## Un o’r Tri Phorthladd Breiniol",
        "Rhoes Trioedd Ynys Prydain, yr hen ffordd Gymreig o gofio hanes fesul tri, le o anrhydedd i Borth Ysgewin. Mae’r "
        "Myvyrian Archaiology, y casgliad mawr o destunau Cymraeg a gasglwyd gan Owain Myfyr, Iolo Morganwg a William Owen "
        "Pughe, yn argraffu dau fersiwn.[[cite:psk-myv-triads]]",
        "> Tair Porthladd Freiniawl ynys Prydain: Porth Ysgewin yng Ngwent, Porth Wygyr ym Môn, a Phorth Wyddnaw yng "
        "Ngheredigiawn. (Tri phorthladd breiniol Ynys Prydain: Porth Ysgewin yng Ngwent, Porth Wygyr ym Môn, a Phorth Wyddno "
        "yng Ngheredigion.) | Trioedd Ynys Prydain, y drydedd gyfres, triawd 65, yn y Myvyrian Archaiology",
        "Mae’r gyfres gyntaf o drioedd yn galw’r un tri yn ‘Teir prif borthfa ynys Brydein’, tri phrif borthladd Ynys "
        "Prydain.[[cite:psk-myv-triads]] Ychwanegodd Syr Richard Colt Hoare, a gyfieithodd Gerallt, fod Porth Ysgewin ‘wedi’i "
        "gofnodi yn y Trioedd yn un o dair fferi Ynys Prydain’.[[cite:psk-gerald-descr]] Ystyr breiniol yw bod gan "
        "borthladd hawliau nad oedd gan eraill, ac mae’r tri yn sefyll ar gonglau Cymru: Môn yn y gogledd, Ceredigion yn y gorllewin, a Gwent yn "
        "y de-ddwyrain, yma ar Hafren.",
        "## Caer Sudbrook: Caer y Brythoniaid",
        "Ar y lan islaw Porth Ysgewin mae Caer Sudbrook. Mae Cadw, "
        "a’i cofrestrodd yn heneb yn 1934, yn disgrifio bryngaer â sawl llinell o ragfuriau, o Oes yr Haearn yn ôl pob tebyg, "
        "ar lan Hafren a chlogwyn môr bach yn ochr ddeheuol iddi. Y rhagfur mewnol yw’r mwyaf, tua 6 metr o uchder, ac mae’n "
        "ysgubo o gwmpas mewn bwa i amgáu tu mewn gwastad sy’n gae pêl-droed heddiw; ar y gogledd-orllewin mae dau glawdd a "
        "ffos arall wedi goroesi o hyd, ac roedd y fynedfa ar y gogledd-ddwyrain.[[cite:psk-cadw-sudbrook]]",
        "Gwelodd Coxe hi fwy na dau gan mlynedd yn ôl a thynnu’r un darlun mewn geiriau. Eisteddai’r gaer, ysgrifennodd, ar "
        "ben gwastad ar ymyl clogwyn serth, ar ffurf bwa wedi’i dynnu’n dynn a’r arfordir yn llinyn iddo, ac roedd gan ei "
        "rhagfur triphlyg o bridd glawdd mewnol heb fod yn llai nag ugain troedfedd o uchder. Bu’r tir tua Gwastadedd "
        "Cil-y-coed unwaith yn lan y môr, felly safai’r gaer ar benrhyn, a chredai llawer fod y môr eisoes wedi cario hanner "
        "ohoni ymaith.[[cite:psk-coxe-sudbrook]]",
        "## Carreg yn y Rhagfuriau",
        "Nid caer o bridd yn unig oedd Sudbrook. Pan gloddiodd yr archaeolegydd Nash-Williams yma yn y 1930au, "
        "cafodd fod y rhagfur mewnol mawr wedi’i godi mewn pedwar cyfnod, gyda waliau cynnal ar hyd ei ymyl mewnol i’w ddal yn "
        "gadarn, a bod ffosydd siâp V rhwng y cloddiau allanol.[[cite:psk-cadw-sudbrook]] Roedd Coxe eisoes wedi sylwi ar garreg "
        "ym mhennau’r rhagfur tua’r môr: pentyrrau o gerrig a edrychai fel olion hen adeiladau, ac yn eu plith ddau neu dri "
        "chwrs o gerrig mawr wedi’u gosod y naill ar y llall heb ddim morter.[[cite:psk-coxe-sudbrook]] Felly roedd "
        "clawdd mawr y gaer Frythonig hon wedi’i wynebu â muriau, a safai carreg ar ei phennau tua’r môr.[[cite:psk-cadw-sudbrook,psk-coxe-sudbrook]]",
        "Dengys y darganfyddiadau o’r gaer fod pobl yn byw ynddi o’r ail ganrif CC hyd yr ail ganrif OC. Ychwanega Cadw fod "
        "arwyddion petrus i’r fyddin Rufeinig ei dal tua 50 OC, i warchod croesfan Hafren mae’n debyg.[[cite:psk-cadw-sudbrook]] "
        "Tybiai Camden, a ddyfynnodd Coxe, mai porthladd a glanfa Venta Silurum, ddwy filltir i ffwrdd, ydoedd, a dangoswyd "
        "iddo ddarn arian a gafwyd yno, a fathwyd gan ddinas Elaia yn Asia Leiaf i anrhydeddu’r Ymerawdwr Severus.[[cite:psk-coxe-sudbrook]] "
        "Felly bu’r gaer ar y clogwyn yn gwylio dros y dŵr am ganrifoedd, yn gyntaf i Frythoniaid y lan hon ac yna, am gyfnod, i’r rhai "
        "a ddaeth ar eu hôl.",
        "## Y Silwriaid a’u Ceyrydd",
        "Nid oedd Sudbrook ar ei phen ei hun ar yr arfordir hwn. "
        "Noda Cadw fod bryngaerau a godwyd gan y Brythoniaid brodorol yn Oes yr Haearn yn niferus yng Nghymru. Ychydig "
        "filltiroedd i mewn i’r tir saif bryngaer Coed Llanmelin, lle roedd y bobl yn byw mewn tai crwn o bren a llaid, yn "
        "cadw gwartheg, defaid a moch, yn defnyddio crochenwaith, yn mwyndoddi copr ac yn cerfio cyrn carw coch.[[cite:psk-cadw-llanmelin]] "
        "Mae’n ddigon posibl mai Llanmelin oedd cartref y bobl a symudodd i lawr i Gaer-went, Venta Silurum, ‘tref farchnad "
        "y Silwriaid’, a sefydlwyd tua 75 i 80 OC, ac ymddengys i’r fryngaer gael ei gadael tua 75 OC.[[cite:psk-cadw-llanmelin]]",
        "Tyfodd Caer-went yn dref brysur gyda baddonau cyhoeddus a grid trefnus o strydoedd, ac mae ei muriau’n dal i sefyll "
        "hyd at 17 troedfedd o uchder heddiw.[[cite:psk-cadw-caerwent]] O’r hen ganolfan hon i’r Silwriaid, Venta, y credai "
        "Lloyd i holl deyrnas Gwent gael ei henw.[[cite:mth-lloyd1-meurig]] Porth Ysgewin, yn ôl traddodiad, oedd ei "
        "harbwr, a Sudbrook oedd y gaer wrth geg yr harbwr.[[cite:psk-lewis-portskewett,psk-coxe-sudbrook]]",
        "-> place-llanmelin.html | Llanmelin, bryngaer y Silwriaid",
        "-> town-caerwent.html | Caer-went, tref y Silwriaid",
        "-> place-heston-brake-and-thornwell-long-barrows.html | Heston Brake a Thornwell, hirgrugau glan Hafren",
        "## Capel y Drindod",
        "Y tu allan i’r rhagfur mawr, ger y môr, saif adfeilion eglwys fach y Drindod Sanctaidd, a gofrestrodd Cadw gyda’r "
        "gaer. Mae muriau isaf ei chorff, ei changell a’i phorth wedi’u codi o flociau mawr nadd o dywodfaen lleol Sudbrook. "
        "Mae’r mur gorllewinol yn cadw ffenestr lansed dridalen gain o ddiwedd y 1200au neu’r 1300au, ac roedd bwa cangell "
        "pigfain o tua 1200 unwaith yn cynnal clochdy dwbl, a syrthiodd yn rhannol mewn tân yn 2016.[[cite:psk-cadw-sudbrook]] "
        "Gwasanaethai’r eglwys bentrefan canoloesol Sudbrook, roedd yn dal i gael ei defnyddio yn 1560 ac yn ‘adfeiliedig’ "
        "erbyn 1755.[[cite:psk-cadw-sudbrook]] Cyfarfu Coxe â labrwr yn y fan a oedd wedi helpu i gario arch i angladd yno "
        "ddeugain mlynedd ynghynt.[[cite:psk-coxe-sudbrook]]",
        "## Brenhinoedd Gwent",
        "Ymhell cyn 1065 roedd y lan hon yn eiddo i frenhinoedd Gwent. Ysgrifennodd Lloyd mai’r tir isel ar hyd Hafren, er mai hi oedd y rhan leiaf o Went o lawer, oedd y bwysicaf, yn enwog am ei ffrwythlondeb, ac mai yma y cynhaliai rheolwyr Gwent eu llys. Safai llys brenhinol o’r enw Lisarcors rywle yng Ngwent Isaf, a phan roes y Brenin Caradog ab Ynyr Gaer-went i Sant Tathan symudodd i balas rhwng y ddinas honno a Hafren, efallai yng Nghil-y-coed, yn agos at y lan hon.[[cite:psk-lloyd1-iscoed]] Ysgrifennodd Lloyd fod Meurig ap Tewdrig tua 630 yn "
        "dal Glywysing a Gwent, y tir rhwng Wysg a Gwy, a bod Ffernfael ab Ithel, a fu farw yn 775, yn frenin Gwent yn "
        "ddiweddarach, lle bu ei linach yn rheoli hyd 848.[[cite:mth-lloyd1-meurig]] Ychydig filltiroedd i fyny’r arfordir ym "
        "Matharn, medd Llyfr Llandaf, bu farw tad Meurig, y Brenin Tewdrig, wedi ei fuddugoliaeth dros y Saeson yn Nhyndyrn, "
        "a rhoes Meurig y tir yno i’r eglwys ynghyd â’i choredau pysgota a’i ‘glanfeydd llongau’ ar Wy a Hafren.[[cite:mth-llandaf-tewdrig]] "
        "Dengys rhodd Meurig lanfeydd yr arfordir hwn yn nwylo brenin, iddo ef eu rhoi.",
        "-> place-mathern.html | Matharn, lle gorwedd y Brenin Tewdrig",
        "## Harold yn Dod i Went",
        "Adrodda Lloyd sut, ddwy flynedd wedi cwymp y brenin mawr Gruffudd ap Llywelyn, yn 1065, yr arweiniodd Harold ymgyrch i "
        "Went Is Coed ac, wedi’i darostwng, gorchymyn codi preswylfa frenhinol i’r Brenin Edward y Cyffeswr ym Mhorth "
        "Ysgewin.[[cite:psk-lloyd2-1065]] Mae Cronicl yr Eingl-Sacsoniaid, blwyddiadur y Saeson, yn ei gofnodi mewn geiriau plaen:",
        "> Yn y flwyddyn hon, cyn Gŵyl Awst, gorchmynnodd yr iarll Harold godi adeilad ym Mrytland (Cymru) ym Mhorth Ysgewin, "
        "wedi iddo ei darostwng; a chasglodd lawer o eiddo yno, a meddwl cael y brenin Edward yno er mwyn hela. | Cronicl yr "
        "Eingl-Sacsoniaid, 1065, cyf. Benjamin Thorpe, 1861",
        "Roedd Harold mor hyderus, ysgrifennodd Lloyd, nes iddo drefnu i Edward ymweld â’i gaban hela newydd yr haf hwnnw a "
        "gofalu bod y lle’n llawn bwyd a diod i’r llys brenhinol.[[cite:psk-lloyd2-1065]] Galwodd Lewis, gan ddilyn yr hen "
        "adroddiadau, ef yn ‘balas gwych’.[[cite:psk-lewis-portskewett]] Roedd yn honiad beiddgar: brenin Lloegr "
        "yn hela ar lan Gymreig Hafren fel pe bai’n eiddo iddo.[[cite:psk-lloyd2-1065]]",
        "## Caradog yn Taro",
        "Nid oedd yn eiddo iddo. Ar ddydd Gŵyl Bartholomeus, 24 Awst 1065, a’r adeiladwyr wrth eu gwaith o hyd, disgynnodd "
        "Caradog ap Gruffudd arnynt. Dywed Cronicl yr Eingl-Sacsoniaid, pan oedd y cyfan yn barod, ‘yna aeth Caradog, mab "
        "Gruffudd, gyda’r holl fintai a allai ei chael, a lladd bron bawb a oedd yno’n adeiladu, a chymryd yr eiddo a "
        "baratowyd yno’.[[cite:psk-asc-1065]] Adrodda Lloyd yr hanes fel disgyn sydyn o’r bryniau: torrodd Caradog y "
        "gweithwyr a’u hychydig amddiffynwyr i lawr a chludo ymaith yn llawen iawn y storfeydd bwyd a diod a gasglwyd ar "
        "gyfer bwrdd brenin Lloegr.[[cite:psk-lloyd2-1065]]",
        "Mae’r adroddiad Cymreig, a argraffodd David Powel yn ei Historie of Cambria o gronicl Caradog o Lancarfan ac a "
        "ddyfynnodd Coxe, yn rhoi diwedd y neuadd yn llawn: rhoes Caradog ap Gruffudd ‘yr ergyd olaf i dŷ Harold, ac i "
        "groeso’r brenin ym Mhorth Ysgewin’, lladdodd y gweithwyr a’r labrwyr, ac ‘wedi difwyno’r adeilad yn llwyr, cludodd "
        "ymaith yr holl ddefnyddiau drud a ddygwyd yno ar gost a thraul fawr i harddu ac addurno’r adeilad’.[[cite:psk-coxe-sudbrook]] "
        "Dywed Lewis yntau iddo chwalu’r palas a chludo’r defnyddiau ymaith.[[cite:psk-lewis-portskewett]]",
        "Ni ddaeth neb i’w gosbi. Ysgrifennodd Lloyd nad yw’r croniclydd yn awgrymu i neb ddial na hyd yn oed gael modd i "
        "ddial: ‘er gwaethaf ymgyrch fawr 1063, roedd ysbryd y Cymry heb ei dorri o hyd a’u hannibyniaeth prin yn llai helaeth "
        "nag o’r blaen’.[[cite:psk-lloyd2-1065]] Dywed y Bywgraffiadur yr un peth: disgynnodd Caradog ar gaban hela newydd "
        "Harold a’i ddinistrio, ‘heb ddioddef dial, mae’n debyg’.[[cite:psk-dwb-caradog]] Roedd y Cymry’n dal eu tir o hyd, "
        "ysgrifennodd Lloyd, pan newidiodd digwyddiadau 1066 bopeth.[[cite:psk-lloyd2-1065]]",
        "## Y Brenin Caradog ap Gruffudd",
        "Pwy oedd y gŵr a rwystrodd frenin Lloegr rhag hela yng Ngwent? Roedd Caradog yn ŵyr i Rydderch ab Iestyn, a fu’n "
        "rymus yn Ne Cymru hyd ei farw yn 1033, ac yn fab i Ruffudd ap Rhydderch, gwrthwynebydd mawr "
        "Gruffudd ap Llywelyn. Ymddengys mai Gwynllŵg a Gwent Uwch Coed oedd cartref y teulu, ac yma, ym Mhorth Ysgewin yn "
        "1065, y daw Caradog gyntaf i’r cofnodion.[[cite:psk-dwb-caradog]]",
        "Roedd, yng ngeiriau’r Bywgraffiadur, ‘o anian feiddgar ac anturus’, a chan gofio campau ei daid a’i dad, rhoes ei "
        "fryd ar ennill teyrnas Deheubarth.[[cite:psk-dwb-caradog]] Cofnoda Brut y Tywysogion iddo orchfygu Maredudd ab "
        "Owain, a ddaliai Ddeheubarth, ar lan afon Rhymni, ac yn 1078 trechodd Rys ab Owain hefyd.[[cite:psk-brut-1070,psk-dwb-caradog]] "
        "Yn 1081 cyfarfu â Rhys ap Tewdwr a Gruffudd ap Cynan ym mrwydr enwog Mynydd Carn, ac yno y daw ei hanes i ben. Bu "
        "ei fab Owain fyw i fod yn hynafiad arglwyddi Cymreig diweddarach Caerllion.[[cite:psk-dwb-caradog]]",
        "Rhoes hyd yn oed Llyfr Domesday, arolwg mawr y Normaniaid yn 1086, ei deitl cywir iddo. Nododd nad "
        "oedd pedwar anheddiad yng Ngwent wedi dod dros yr hyn a wnaed ‘per regem Caraduech’, gan y Brenin Caradog.[[cite:psk-lloyd2-1065]] "
        "Galwodd cofnod y Normaniaid eu hunain ef yn frenin.",
        "-> battle-mynydd-carn.html | Mynydd Carn, 1081",
        "-> person-gruffudd-ap-llywelyn.html | Gruffudd ap Llywelyn, brenin Cymru gyfan",
        "## Ymweld â Phorth Ysgewin a Sudbrook",
        "Mae eglwys blwyf y Santes Fair ym Mhorth Ysgewin yn null cynnar Lloegr gan mwyaf, ac eir i’w changell drwy fwa "
        "Normanaidd.[[cite:psk-lewis-portskewett]] I lawr yn Sudbrook mae rhagfur mewnol mawr y gaer yn dal i grymu o gwmpas "
        "y cae chwarae, a muriau adfeiliedig y Drindod yn sefyll wrth ei ymyl ger ymyl y môr.[[cite:psk-cadw-sudbrook]] Ar "
        "hyd y lan yn y Graig Ddu roedd hen fferi’r New Passage dros Hafren, a gludodd, medd Lewis, y Brenin Siarl I drosodd "
        "pan oedd ar ffo.[[cite:psk-lewis-portskewett]] Safwch ar y rhagfur ac edrychwch allan dros y dŵr: dyma’r lan lle "
        "dechreuodd Gerallt fesur Cymru, a lle dywedai’r beirdd fod gwlad y tywysogion yn gorffen.[[cite:psk-gerald-descr,psk-myv-triads]]",
        "Mae Porth Ysgewin yn dal holl hanes hir brenhinoedd Cymru mewn un darn bach o lan. Cododd y Brythoniaid eu caer "
        "â’i waliau cerrig ar ei glogwyn, cadwodd brenhinoedd Gwent ei harbwrs, enwodd y Trioedd ef yn borthladd brenhinol "
        "Ynys Prydain, a phan gododd iarll mwyaf Lloegr neuadd yma i’w frenin, daeth brenin Gwent i lawr o’r bryniau a’i "
        "chludo ymaith fesul carreg. Ni fu palas Porth Ysgewin yn eiddo i Harold yn hir: glan Caradog oedd hi, a glan Gwent.[[cite:psk-asc-1065,psk-lloyd2-1065,psk-cadw-sudbrook]]",
        "-> place-caerwent.html | Caer-went a Venta Silurum",
        "-> royal-palaces.html | Llysoedd Brenhinol Cymru",
    ],
)
