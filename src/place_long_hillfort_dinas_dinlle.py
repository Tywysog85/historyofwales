"""Dinas Dinlle, Arfon: the coastal hillfort on a hill of glacial drift south-west of Caernarfon, Dinas Dinlleu, the
fort of Lleu Llaw Gyffes in the Fourth Branch of the Mabinogi, being eaten by the sea, with its great roundhouse of
the Roman centuries dug in 2019-22. One of the ten-minute hillfort pages (Ifan said yes on 1 Dec 2026 to a 10+ minute
page for each fort in the hillforts list). Same format as src/place_long_hillfort_mynydd_y_gaer.py; the place id is
"dinas-dinlle", so the page is place-dinas-dinlle.html.

Sources read 14 Dec 2026 (prefix ddl-): Coflein (RCAHMW, CHERISH project) records 95309 the hillfort, 703001 the
roundhouse, 800086 the Roman coins, 703006 the mound, 703005 the Neolithic pit, 270526 the Seagull Trench, 411089 the
Caer Arianrhod reef and 524732 the intertidal peat, read in the browser on Ifan's PC (the cloud is blocked); Current
Archaeology 356 (2019) and the 2022 report on the third season (the-past.com); Lady Charlotte Guest's translation of
Math the son of Mathonwy (Project Gutenberg); the National Gazetteer of Great Britain and Ireland (1868) on Llandwrog,
as transcribed on GENUKI. Not read: the final report (McGuinness et al., Archaeologia Cambrensis 174, 2025), so it is
named only as Coflein names it. Coflein's word for Lleu is not used; the Branch is told in its own words.
House rules (EDITORIAL.md): the Britons, never Celts; the old texts are "stories", never "tales"; no doubt words;
miles and feet; voice "I" with no feelings and no visits."""
from person_long_common import src

LONG, CITES = {}, {}

_COF = "https://coflein.gov.uk/en/site/"
_RC = ("Royal Commission on the Ancient and Historical Monuments of Wales (RCAHMW), for the CHERISH project",
       "Comisiwn Brenhinol Henebion Cymru (CBHC), ar gyfer prosiect CHERISH")

CITES["ddl-coflein-fort"] = src(
    "Coflein 95309", "Coflein 95309", "Dinas Dinlle Hillfort, Llandwrog (NPRN 95309)",
    "RCAHMW: H. Genders Boyd and L. Barker, CHERISH, 2023", "CBHC: H. Genders Boyd a L. Barker, CHERISH, 2023",
    "A coastal hillfort owned by the National Trust on a hill of glacial drift (a thrust-block moraine); the fort and the "
    "Second World War Seagull Trench are Scheduled Monuments and the hill an SSSI for its glacial sediments. A polygonal "
    "enclosure with a high inner rampart and an outer terraced rampart divided by a deep ditch, about 230 m by 145 m, "
    "originally about 4 hectares; about a fifth lost to the sea; 20-40 m of the west side lost since 1900; it could be "
    "completely lost within 500 years, and the 130 m strip above the cliff is under immediate threat. Remains preserved "
    "under a metre of windblown sand which began to bury the site about 1,100 years ago; Iron Age construction with "
    "occupation into the Roman period; finds of Black Burnished ware, Samian, Roman coins and an intaglio. The name from "
    "Lleu Llaw Gyffes, ‘din’ meaning fort. Later a golf course and part of the defences of RAF Llandwrog. CHERISH work "
    "2017-23 (EU funds of about £5 million (over 5.9 million euros), led by RCAHMW): surveys, a laser scan of the cliff, Mesolithic peat to the "
    "west showing the sea over half a mile further west, a rope-access dig on the cliff in 2019; excavations by Gwynedd "
    "Archaeological Trust 2019, 2021 and 2022: a 13-metre roundhouse, one of the largest dug in Wales, with a rectangular "
    "hearth and a doorway paved with slate, Roman coins and quernstones, red Samian perhaps from trade with Segontium; its "
    "footings consolidated by the National Trust. Final report: McGuinness, Hopewell, Barker and Murphy, Archaeologia "
    "Cambrensis 174 (2025).",
    "Bryngaer ar y glannau, eiddo’r Ymddiriedolaeth Genedlaethol, ar fryn o waddod rhewlifol (marian gwthio); mae’r gaer "
    "a Ffos Wylan yr Ail Ryfel Byd yn henebion cofrestredig a’r bryn yn SoDdGA am ei waddodion rhewlifol. Lloc amlochrog â "
    "rhagfur mewnol uchel a rhagfur allanol teras wedi’u rhannu gan ffos ddofn, tua 230 m wrth 145 m, tua 4 hectar yn "
    "wreiddiol; tua phumed wedi’i golli i’r môr; 20-40 m o’r ochr orllewinol wedi’i golli ers 1900; gallai fod wedi "
    "diflannu’n llwyr ymhen 500 mlynedd, ac mae’r llain 130 m uwchben y clogwyn dan fygythiad uniongyrchol. Olion wedi’u "
    "cadw o dan fetr o dywod a chwythwyd gan y gwynt a ddechreuodd gladdu’r safle tua 1,100 o flynyddoedd yn ôl; adeiladu "
    "yn Oes yr Haearn a byw yno i gyfnod Rhufain; darganfuwyd crochenwaith Black Burnished, Samian, darnau arian Rhufeinig "
    "a gem gerfiedig. Daw’r enw o Lleu Llaw Gyffes, ‘din’ yn golygu caer. Wedyn cwrs golff a rhan o amddiffynfeydd RAF "
    "Llandwrog. Gwaith CHERISH 2017-23: arolygon, sgan laser o’r clogwyn, mawn Mesolithig i’r gorllewin yn dangos y môr tua "
    "dros hanner milltir ymhellach i’r gorllewin, cloddio ar raffau ar y clogwyn yn 2019; cloddio gan Ymddiriedolaeth Archaeolegol Gwynedd "
    "2019, 2021 a 2022: tŷ crwn 13 metr, un o’r mwyaf a gloddiwyd yng Nghymru, ag aelwyd betryal a drws wedi’i balmantu â "
    "llechi, darnau arian Rhufeinig a meini malu, Samian coch o fasnach â Segontium efallai; ei sylfeini wedi’u cadarnhau "
    "gan yr Ymddiriedolaeth Genedlaethol.",
    url=_COF + "95309")

CITES["ddl-coflein-roundhouse"] = src(
    "Coflein 703001", "Coflein 703001", "Consolidated roundhouse within Dinas Dinlle hillfort (NPRN 703001)", *_RC,
    "A roundhouse 13.6 m across outside (8 m inside) with walls 2.5 m thick, some of the most substantial known in Wales "
    "or England, with the remains of a slate slab floor, suggesting a high-status building, perhaps the central house of "
    "the hillfort; radiocarbon dates from inside run from the late Iron Age to the late Roman period; Samian ware from "
    "Gaul and Black Burnished ware inside; its walls collapsed to the south and were sealed by windblown sand; storms "
    "caused great sand inundations, for example on Anglesey in 1331; its plan is like a roundhouse at Ty Mawr, Holyhead.",
    "Tŷ crwn 13.6 m ar draws y tu allan (8 m y tu mewn) â muriau 2.5 m o drwch, ymhlith y mwyaf sylweddol a wyddys yng "
    "Nghymru neu Loegr, ag olion llawr o slabiau llechi, sy’n awgrymu adeilad statws uchel, tŷ canolog y fryngaer efallai; "
    "mae dyddiadau radiocarbon o’r tu mewn yn rhedeg o ddiwedd Oes yr Haearn i ddiwedd cyfnod Rhufain; crochenwaith Samian o "
    "Âl a Black Burnished y tu mewn; syrthiodd ei furiau tua’r de a chawsant eu selio gan dywod a chwythwyd gan y gwynt; "
    "achosodd stormydd lifogydd tywod mawr, er enghraifft ym Môn yn 1331; mae ei gynllun fel tŷ crwn yn Nhŷ Mawr, Caergybi.",
    url=_COF + "703001")

CITES["ddl-coflein-coins"] = src(
    "Coflein 800086", "Coflein 800086", "Roman coins, findspots, Dinas Dinlle Hillfort (NPRN 800086)",
    "RCAHMW: Louise Barker, CHERISH, 2023, after Wheeler (1923) and Griffiths (1949)",
    "CBHC: Louise Barker, CHERISH, 2023, ar ôl Wheeler (1923) a Griffiths (1949)",
    "Around 1800 a quantity of Roman coins, chiefly of Allectus, was found by a shoemaker in a hollow in the mound inside "
    "the fort; one of Allectus (AD 293-296) was found before 1781, and before 1821 coins of Gallienus (AD 253-268), the "
    "Tetrici (AD 270-273), Carausius (AD 287-293) and Allectus; Griffiths suggested some may have come from a single hoard.",
    "Tua 1800 cafodd crydd nifer o ddarnau arian Rhufeinig, rhai Allectus yn bennaf, mewn pant yn y twmpath y tu mewn i’r "
    "gaer; cafwyd un o eiddo Allectus (293-296 OC) cyn 1781, a chyn 1821 ddarnau Gallienus (253-268 OC), y Tetrici (270-273 "
    "OC), Carausius (287-293 OC) ac Allectus; awgrymodd Griffiths y gallai rhai fod o un celc.",
    url=_COF + "800086")

CITES["ddl-mw-rebels"] = src(
    "Amgueddfa Cymru", "Amgueddfa Cymru", "Metal detector discoveries from Monmouthshire: two spectacular treasure finds",
    "National Museum Wales (Amgueddfa Cymru), blog", "Amgueddfa Cymru, blog",
    "The Rogiet hoard holds over 750 coins of the two men who declared themselves Emperor in Britain, Carausius (287-93) "
    "and Allectus (293-96); within a year of about 292 Carausius was murdered by his minister Allectus.",
    "Mae celc Rogiet yn dal dros 750 o ddarnau arian y ddau ddyn a’u cyhoeddodd eu hunain yn Ymerawdwr ym Mhrydain, "
    "Carausius (287-93) ac Allectus (293-96); o fewn blwyddyn i tua 292 llofruddiwyd Carausius gan ei weinidog Allectus.",
    url="https://museum.wales/blog/1375/Metal-detector-discoveries-from-Monmouthshire-Two-spectacular-treasure-finds")

CITES["ddl-coflein-mound"] = src(
    "Coflein 703006", "Coflein 703006", "Dinas Dinlle, mound in northern interior (NPRN 703006)", *_RC,
    "A prominent earthwork mound in the north-east corner of the interior, of unknown origin: a circular mound 22.5 m "
    "across and 1.5 m high with a smaller, squarer mound 11 m across and 0.8 m high on top, and a hole in its centre; it "
    "may be an Early Bronze Age cairn or barrow older than the fort, a Roman watchtower or pharos, a small medieval motte "
    "or a later cottage; resistivity survey on 13 August 2019 found high readings over its southern part.",
    "Twmpath pridd amlwg yng nghornel ogledd-ddwyreiniol y tu mewn, nad oes neb yn gwybod ei darddiad: twmpath crwn 22.5 m "
    "ar draws ac 1.5 m o uchder â thwmpath llai, mwy sgwâr, 11 m ar draws a 0.8 m o uchder ar ei ben, a thwll yn ei ganol; "
    "gall fod yn garnedd neu’n grug o ddechrau Oes yr Efydd yn hŷn na’r gaer, yn wylfa neu’n oleudy Rhufeinig, yn fwnt bach "
    "canoloesol neu’n fwthyn diweddarach; cafodd arolwg gwrthiant ar 13 Awst 2019 ddarlleniadau uchel dros ei ran ddeheuol.",
    url=_COF + "703006")

CITES["ddl-coflein-neolithic"] = src(
    "Coflein 703005", "Coflein 703005", "Neolithic activity at Dinas Dinlle (NPRN 703005)", *_RC,
    "The 2019 evaluation found a large pit just south of the hillfort with hazel charcoal dated 3907-3697 and 3908-3706 "
    "cal BC, and a feature cutting it dated 3923-3702 and 3943-3713 cal BC (Early Neolithic); medieval pottery of the "
    "mid-13th to 14th century in its upper fill.",
    "Cafodd gwerthusiad 2019 bydew mawr ychydig i’r de o’r fryngaer â siarcol cyll wedi’i ddyddio 3907-3697 a 3908-3706 cal "
    "CC, a nodwedd yn ei dorri wedi’i dyddio 3923-3702 a 3943-3713 cal CC (Neolithig Cynnar); crochenwaith canoloesol o "
    "ganol y 13eg i’r 14eg ganrif yn ei lenwad uchaf.",
    url=_COF + "703005")

CITES["ddl-coflein-trench"] = src(
    "Coflein 270526", "Coflein 270526", "Seagull Trench, Dinas Dinlle, Llandwrog (NPRN 270526)",
    "RCAHMW: Louise Barker, CHERISH, 2023", "CBHC: Louise Barker, CHERISH, 2023",
    "A Second World War Seagull Trench set into the north slope of the hillfort, built 1940-41 as part of the perimeter "
    "defences of RAF Llandwrog (now Caernarfon Airport), about 1¼ miles to the north; concrete and brick, 22.4 m long, mostly "
    "underground, with ten embrasures and room for six weapons; named from its plan, shaped like a bird; a Scheduled "
    "Monument.",
    "Ffos Wylan o’r Ail Ryfel Byd wedi’i gosod yn llethr gogleddol y fryngaer, a godwyd yn 1940-41 yn rhan o amddiffynfeydd "
    "ffin RAF Llandwrog (Maes Awyr Caernarfon heddiw), tua milltir a chwarter i’r gogledd; concrit a brics, 22.4 m o hyd, o dan y ddaear "
    "gan mwyaf, â deg agoriad saethu a lle i chwe arf; wedi’i henwi ar ôl ei chynllun, ar siâp aderyn; heneb gofrestredig.",
    url=_COF + "270526")

CITES["ddl-coflein-arianrhod"] = src(
    "Coflein 411089, 524732", "Coflein 411089, 524732", "Caer Arianrhod Reef, Llandwrog (NPRN 411089); intertidal peat (NPRN 524732)",
    "RCAHMW: T. Driver, 2010; Maritime Officer, 2013", "CBHC: T. Driver, 2010; Swyddog Morwrol, 2013",
    "An oval reef about 900 m off the mainland near Llandwrog; Arianrhod, daughter of Dôn, is in the Fourth Branch of the "
    "Mabinogi, and Caer Arianrhod, her palace, is associated with the reef; seen from the air at a low tide on 16 June 2010 "
    "it is oval or pear-shaped, about 450 m by 215 m, its west end briefly bare at the lowest spring tides, joined to the "
    "land by submerged stony ground; no convincing artificial features. Nearby, a layer of peat on the shore, Mesolithic.",
    "Craig hirgrwn tua 900 m oddi ar y tir mawr ger Llandwrog; mae Arianrhod ferch Dôn ym Mhedwaredd Gainc y Mabinogi, a "
    "chysylltir Caer Arianrhod, ei phlas, â’r graig; o’r awyr ar drai isel ar 16 Mehefin 2010 mae’n hirgrwn neu ar siâp "
    "gellygen, tua 450 m wrth 215 m, ei phen gorllewinol yn dod i’r golwg am ychydig ar y llanw isaf, wedi’i chysylltu â’r "
    "tir gan dir caregog dan y dŵr; dim nodweddion o waith dyn sy’n argyhoeddi. Gerllaw, haen o fawn ar y traeth, Mesolithig.",
    url=_COF + "411089")

CITES["ddl-ca-356"] = src(
    "Current Archaeology 356", "Current Archaeology 356", "Buried secrets revealed at Dinas Dinlle coastal fort",
    "Current Archaeology, issue 356 (2019)", "Current Archaeology, rhifyn 356 (2019)",
    "August 2019 saw the first ever excavation at Dinas Dinlle, owned by the National Trust and named in the Mabinogi; "
    "between 20 m and 40 m of the west side lost since 1900; a three-week dig by Gwynedd Archaeological Trust with 50 "
    "local volunteers; tonnes of sand over the archaeology, in places about 1.5 m deep; a monumental stone roundhouse a "
    "few metres from the cliff edge, 13 m across with walls over 2.4 m thick; Toby Driver: the roundhouse buried under "
    "clean windblown sand ‘seems to confirm that climate change has always been a feature of life at Dinas Dinlle’.",
    "Ym mis Awst 2019 cafwyd y cloddio cyntaf erioed yn Ninas Dinlle, eiddo’r Ymddiriedolaeth Genedlaethol ac a enwir yn y "
    "Mabinogi; rhwng 20 m a 40 m o’r ochr orllewinol wedi’i golli ers 1900; tair wythnos o gloddio gan Ymddiriedolaeth "
    "Archaeolegol Gwynedd gyda 50 o wirfoddolwyr lleol; tunelli o dywod dros yr archaeoleg, mewn mannau tua 1.5 m o ddyfnder; "
    "tŷ crwn cerrig anferth ychydig fetrau o ymyl y clogwyn, 13 m ar draws â muriau dros 2.4 m o drwch; Toby Driver: mae’r tŷ "
    "crwn a gladdwyd o dan dywod glân a chwythwyd gan y gwynt ‘fel petai’n cadarnhau bod newid hinsawdd wedi bod yn rhan o "
    "fywyd yn Ninas Dinlle erioed’.",
    url="https://archaeology.co.uk/articles/buried-secrets-revealed-at-dinas-dinlle-coastal-fort.htm")

CITES["ddl-past-2022"] = src(
    "The Past, 2022", "The Past, 2022", "Excavating Dinas Dinlle before it falls into the sea",
    "Current Archaeology / The Past, 2022", "Current Archaeology / The Past, 2022",
    "A third season by Gwynedd Archaeological Trust with Cadw, the National Trust, the AONB Sustainable Development Fund "
    "and CHERISH; in 2021 two quadrants of the roundhouse dug, showing an entrance in the east wall, with the corner of "
    "another roundhouse, Iron Age, and a possible industrial area with a metalled surface and burnt Roman pottery; in July "
    "and August 2022 the roundhouse was dug in full: one main phase in the 2nd to 3rd centuries AD, followed soon by a "
    "brief second one; Roman coins, Black Burnished ware and Samian, perhaps from Segontium; an exceptionally grand "
    "entrance, its walls flaring to over 2.9 m on each side, the floor paved with slate, which was mostly used for roofs "
    "in Roman times; perhaps a communal building; to be preserved and left open to show the erosion.",
    "Trydydd tymor gan Ymddiriedolaeth Archaeolegol Gwynedd gyda Cadw, yr Ymddiriedolaeth Genedlaethol, Cronfa Datblygu "
    "Cynaliadwy’r AHNE a CHERISH; yn 2021 cloddiwyd dau chwarter o’r tŷ crwn, gan ddangos mynedfa yn y mur dwyreiniol, gyda "
    "chornel tŷ crwn arall, o Oes yr Haearn, a man diwydiannol posibl ag wyneb o gerrig a chrochenwaith Rhufeinig wedi’i "
    "losgi; yng Ngorffennaf ac Awst 2022 cloddiwyd y tŷ crwn yn llawn: un prif gyfnod yn yr 2il i’r 3edd ganrif OC, a "
    "chyfnod byr arall yn fuan wedyn; darnau arian Rhufeinig, Black Burnished a Samian, o Segontium efallai; mynedfa "
    "eithriadol o fawreddog, ei muriau’n lledu i dros 2.9 m bob ochr, y llawr wedi’i balmantu â llechi, a ddefnyddid i "
    "doeau gan mwyaf yn oes Rhufain; adeilad cymunedol efallai; i’w gadw a’i adael ar agor i ddangos yr erydu.",
    url="https://the-past.com/news/excavating-dinas-dinlle-before-it-falls-into-the-sea/")

CITES["ddl-guest-math"] = src(
    "Guest, Math the son of Mathonwy", "Guest, Math fab Mathonwy", "The Mabinogion: Math the son of Mathonwy",
    "translated by Lady Charlotte Guest (1849); Project Gutenberg text",
    "cyfieithiad y Fonesig Charlotte Guest (1849); testun Project Gutenberg",
    "Math dwelt at Caer Dathyl in Arfon; Arianrhod’s son was taken by Gwydion; she laid on him a destiny that he should "
    "have no name until she gave it; Gwydion, disguised as a shoemaker, sailed in a magic boat to the port of her castle, "
    "and when the boy struck a wren she said ‘with a steady hand did the lion aim at it’, and he was called Llew Llaw "
    "Gyffes; ‘Then they went towards Dinas Dinllev, and there he brought up Llew Llaw Gyffes, until he could manage any "
    "horse, and he was perfect in features, and strength, and stature’; then, from there, along the sea coast towards "
    "Bryn Aryen, Gwydion won him arms at Arianrhod’s castle, and Math and Gwydion made him a wife of flowers.",
    "Trigai Math yng Nghaer Dathyl yn Arfon; cymerodd Gwydion fab Arianrhod; tynghedodd hi na fyddai enw arno nes iddi hi "
    "ei roi; hwyliodd Gwydion, yn rhith crydd, mewn cwch hud i borthladd ei chaer, a phan drawodd y bachgen ddryw dywedodd "
    "hi mai â llaw gyffes y trawodd y llew ef, a’i alw’n Lleu Llaw Gyffes; aethant wedyn tua Dinas Dinlleu, ac yno y "
    "magodd Gwydion Leu Llaw Gyffes nes y gallai farchogaeth unrhyw farch, ac roedd yn berffaith o bryd, nerth a maint; yna, "
    "oddi yno, ar hyd glan y môr tua Bryn Aryen, enillodd Gwydion arfau iddo yng nghaer Arianrhod, a gwnaeth Math a Gwydion "
    "wraig iddo o flodau.",
    url="https://www.gutenberg.org/ebooks/5160")

CITES["ddl-gazetteer"] = src(
    "National Gazetteer, 1868", "National Gazetteer, 1868", "The National Gazetteer of Great Britain and Ireland (1868): Llandwrog",
    "transcribed by Colin Hinson for GENUKI", "wedi’i drawsgrifio gan Colin Hinson i GENUKI",
    "‘Overlooking the sea is Dinas Dinlle, a strongly fortified camp with a double range of escarpments, said to have been "
    "connected with Segontium. Lord Newborough is lord of the manor, and sole proprietor.’",
    "‘Uwchben y môr mae Dinas Dinlle, gwersyll cryf ei amddiffynfeydd â dwy res o lethrau serth, y dywedir iddo fod yn "
    "gysylltiedig â Segontium. Arglwydd Niwbwrch yw arglwydd y faenor, a’r unig berchennog.’",
    url="https://www.genuki.org.uk/big/wal/CAE/Llandwrog")

LONG["dinas-dinlle"] = dict(
    en=[
        "Dinas Dinlle is the round green hill that stands on the shore of Arfon, south-west of Caernarfon, looking out "
        "over Caernarfon Bay to Anglesey and Llŷn. Its crown is ringed by the banks and ditch of a hillfort of the "
        "Britons, and its name keeps the memory of one of the great figures of the Mabinogi: it is Dinas Dinlleu, the fort "
        "of Lleu Llaw Gyffes.[[cite:ddl-coflein-fort,ddl-guest-math]] It is also a fort that the sea is taking. The cliff on "
        "its western side is soft glacial drift, and every winter more of it falls to the beach.[[cite:ddl-coflein-fort]] "
        "On this page I set out the story of the hill, from the Fourth Branch to the great roundhouse dug from the sand "
        "between 2019 and 2022, and the race to record it before it is gone.",
        "|| Where | The shore of Arfon at Llandwrog, south-west of Caernarfon, Gwynedd[[cite:ddl-coflein-fort,ddl-gazetteer]]",
        "|| The fort | About 755 feet by 475 feet; once about 10 acres inside[[cite:ddl-coflein-fort]]",
        "|| The name | Dinas Dinlleu, the fort of Lleu Llaw Gyffes[[cite:ddl-coflein-fort,ddl-guest-math]]",
        "|| Lost to the sea | About a fifth of the fort; 65 to 130 feet of the west side since 1900[[cite:ddl-coflein-fort]]",
        "|| Dug | By the Gwynedd Archaeological Trust, 2019, 2021 and 2022[[cite:ddl-coflein-fort]]",
        "|| Great find | A roundhouse about 45 feet across, lived in during the Roman centuries[[cite:ddl-coflein-roundhouse,ddl-past-2022]]",
        "|| Owner | The National Trust[[cite:ddl-coflein-fort]]",
        "## Lleu’s Fort in the Fourth Branch",
        "The Fourth Branch of the Mabinogi, the story of Math son of Mathonwy, is the story of Gwynedd. Math, lord of "
        "Gwynedd, kept his court at Caer Dathyl in Arfon, and his nephew Gwydion was a master teller of "
        "stories.[[cite:ddl-guest-math]] When Arianrhod, daughter of Dôn, stepped over Math’s rod, she bore two sons. "
        "One was Dylan, who went straight to the sea and took its nature. The other Gwydion hid in a chest at the foot "
        "of his bed, and raised as his own.[[cite:ddl-guest-math]]",
        "Arianrhod would not own the boy. She laid on him a destiny that he should have no name until he had one from "
        "her. So Gwydion made a boat out of seaweed and sedge on the shore, and sailed with the boy to the port of her "
        "castle, disguised as a shoemaker. When Arianrhod came down to the boat to be measured for shoes, a wren settled "
        "on the deck, and the boy struck it in the leg between the sinew and the bone. She smiled and said that the lion "
        "had aimed at it with a steady hand, and Gwydion answered that now the boy had a name, and a good one: Lleu Llaw "
        "Gyffes, Lleu of the steady hand.[[cite:ddl-guest-math]]",
        "Then comes the line that ties the story to this hill. In Lady Charlotte Guest’s English: ‘Then they went "
        "towards Dinas Dinllev, and there he brought up Llew Llaw Gyffes, until he could manage any horse, and he was "
        "perfect in features, and strength, and stature.’[[cite:ddl-guest-math]] Dinas Dinlle was the place where Lleu "
        "grew to manhood. From here Gwydion and the youth rode along the sea coast to Arianrhod’s castle to win him arms, "
        "and after that Math and Gwydion made him a wife of flowers, Blodeuwedd, whose story is the last and greatest "
        "part of the Branch.[[cite:ddl-guest-math]]",
        "The Royal Commission records the name as the fort’s own: Dinas Dinlle takes its name from Lleu Llaw Gyffes, ‘din’ "
        "being the old Welsh for a fort and ‘lle’ the short form of Lleu, and it notes that people may well have lived "
        "on the hill in the early Middle Ages.[[cite:ddl-coflein-fort]]",
        "## Caer Arianrhod Under the Sea",
        "Arianrhod’s castle has a place on this coast too. Just over half a mile off the shore near Llandwrog, to the "
        "south-west of the fort, lies an oval reef that bears the name Caer Arianrhod, and it is told that her court stood "
        "there. When the Royal Commission flew over it at a low tide on 16 June 2010, in clear water, the reef showed "
        "as an oval or pear shape about 1,475 feet by 700 feet, rising at its west end to a low top that is laid bare only "
        "at the lowest spring tides, and joined to the land by a stretch of stony ground under the water.[[cite:ddl-coflein-arianrhod]] "
        "The aerial survey found no certain walls on the reef.[[cite:ddl-coflein-arianrhod]]",
        "The sea along this shore has moved a long way. On the beach near the reef a layer of ancient peat shows where "
        "land once lay, and the Commission’s survey of 2018 found more peat west of the fort, from the Mesolithic, the "
        "age of the hunters. It showed a land of brackish and fresh water there, with the sea more than half a mile "
        "further west than it is today.[[cite:ddl-coflein-arianrhod,ddl-coflein-fort]] A coast where the sea has swallowed "
        "land is the very coast on which the Fourth Branch places Arianrhod’s court.",
        "## A Hill Made by Ice",
        "Dinas Dinlle is not a hill of rock. It is a great heap of sand, gravel and clay left behind by the ice at the end "
        "of the last Ice Age, a thrust-block moraine, standing over the sea and the flat coastal plain of Caernarfonshire. "
        "Its layers of till, sand and gravel can be seen plainly in the cliff, and the hill is a Site of Special Scientific "
        "Interest for them.[[cite:ddl-coflein-fort]] The same softness that makes the cliff so clear to read is what lets "
        "the sea eat it so fast.",
        "## The Shape of the Fort",
        "The fort is a many-sided enclosure with a high inner rampart and an outer terraced rampart, with a deep ditch "
        "between them. It measures about 755 feet from north to south and 475 feet from east to west, and when it was "
        "whole it closed in about 10 acres.[[cite:ddl-coflein-fort]] Writers of the nineteenth century admired it: the "
        "National Gazetteer of 1868 called it a strongly fortified camp with a double range of escarpments, overlooking "
        "the sea, and said it was linked with the Roman fort of Segontium.[[cite:ddl-gazetteer]]",
        "In the north-east corner of the inside stands a prominent mound whose purpose nobody yet knows. It is a round "
        "mound about 74 feet across and 5 feet high, with a smaller, squarer mound about 36 feet across on top of it, and "
        "a hollow in its centre where someone once dug. It might be a burial cairn of the early Bronze Age older than the "
        "fort, a Roman watchtower or lighthouse, a small medieval castle mound or a later cottage. A resistivity survey on "
        "13 August 2019 found high readings over its southern part that may be stone.[[cite:ddl-coflein-mound]]",
        "## The Roman Coins",
        "That hollow in the mound has a story of its own. Around 1800 a shoemaker found a quantity of Roman coins in it, "
        "most of them of Allectus.[[cite:ddl-coflein-coins]] It is a curious echo of the Fourth Branch, where Gwydion came "
        "to this shore disguised as a shoemaker. Other coins had come to light before: one of Allectus, who ruled Britain "
        "as emperor from AD 293 to 296, was found some time before 1781, and before 1821 coins of Gallienus (AD 253 to 268), the "
        "Tetrici (AD 270 to 273), Carausius (AD 287 to 293) and Allectus. W. E. Griffiths suggested in 1949 that some of "
        "them came from a single hoard.[[cite:ddl-coflein-coins,ddl-mw-rebels]]",
        "The coins of Carausius and Allectus, who declared themselves emperors in Britain in the last years of the third "
        "century, show that people on this hill were using Roman money in those years.[[cite:ddl-coflein-coins,ddl-mw-rebels]] "
        "A stray find of an intaglio, a carved gem from a ring, has also come from the fort.[[cite:ddl-coflein-fort]]",
        "## The Sea Eating the Fort",
        "The western side of Dinas Dinlle has gone. Early maps and the curve of the banks that remain show that the fort "
        "was once closed in all round, but today most of its western defences have fallen into the sea, and about a fifth "
        "of the whole monument is lost. By measuring the line of the cliff top on Ordnance Survey maps, the Royal "
        "Commission found that between 65 and 130 feet of the western side has gone since 1900 alone.[[cite:ddl-coflein-fort,ddl-ca-356]] "
        "If the sea eats faster in years to come, as the warming climate makes likely, the whole fort could be gone within "
        "500 years, and the strip of the inside along the cliff, about 425 feet long, is under threat now.[[cite:ddl-coflein-fort]]",
        "Concern for the fort is not new. A survey of the coast for Wales in 1993 warned how much of it had been lost and "
        "asked for work to be done before more went. The National Trust had the earthworks surveyed in 2004, the Gwynedd "
        "Archaeological Trust studied it for Cadw in 2004, 2005 and 2008, and in December 2012 a Royal Commission flight "
        "in low winter light picked out very low earthworks inside the fort that cannot be seen from the ground.[[cite:ddl-coflein-fort]]",
        "## The CHERISH Project",
        "In 2017 the fort became one of the chief sites of CHERISH, a project on climate, heritage and the coast shared "
        "between Wales and Ireland, led by the Royal Commission and paid for with about £5 million (more than 5.9 million euros) of European "
        "funds. Over six years its teams surveyed every bank of the fort with satellite instruments, flew drones over it "
        "again and again, scanned the cliff face with a laser to measure each fall, and took cores from the wetlands "
        "around it to read the past of the landscape.[[cite:ddl-coflein-fort,money-boe-eur]] In June 2019 archaeologists hung on ropes "
        "from the cliff to record the layers exposed in its face, and in October 2019 they cut twelve trenches through the "
        "ridges of shingle at Morfa Dinlle to learn how and when they formed.[[cite:ddl-coflein-fort]]",
        "## The First Dig",
        "In August 2019 came the first excavation ever made at Dinas Dinlle. For three weeks the Gwynedd Archaeological "
        "Trust and fifty volunteers from the district dug inside the fort and in the fields to the south.[[cite:ddl-ca-356,ddl-coflein-fort]] "
        "As they lifted the turf they met tonnes of clean sand lying over everything, in places about 5 feet deep. Under "
        "it lay stone buildings, and the greatest of them, a few yards from the cliff edge, was a round house about 43 "
        "feet across with walls more than 8 feet thick.[[cite:ddl-ca-356]] Toby Driver of the CHERISH project said that "
        "this well-preserved house, buried under windblown sand, ‘seems to confirm that climate change has always been a "
        "feature of life at Dinas Dinlle’.[[cite:ddl-ca-356]]",
        "The fields to the south held something far older. A large pit there held hazel charcoal dated to between about "
        "3900 and 3700 BC, in the early Neolithic, the time of the first farmers, and a feature cut into it gave dates "
        "from the same centuries.[[cite:ddl-coflein-neolithic]] People were working on this hill some three and a half "
        "thousand years before the fort was built. In the top of the same pit lay pottery of the thirteenth and "
        "fourteenth centuries, a sign that the hill was farmed in the age of the princes as well.[[cite:ddl-coflein-neolithic]]",
        "## The Great Roundhouse",
        "In 2021 the Trust came back with Cadw, CHERISH, the National Trust, Bangor University and the fund for Wales’s "
        "Areas of Outstanding Natural Beauty, and dug two quarters of the great house. They found its entrance in the "
        "eastern wall, the corner of a second round house that belongs firmly to the Iron Age, and an area with a "
        "metalled surface and burnt Roman pottery that may have been a place of work.[[cite:ddl-past-2022,ddl-coflein-roundhouse]] "
        "In July and August 2022 they uncovered the whole house.[[cite:ddl-past-2022]]",
        "It is one of the largest round houses ever dug in Wales. Measured outside it is about 45 feet across, about 26 "
        "feet inside, and its walls are about 8 feet thick, among the most massive known in Wales or England.[[cite:ddl-coflein-roundhouse,ddl-coflein-fort]] "
        "Its doorway is exceptionally grand, the walls flaring out to more than 9 feet on either side, and the floor of "
        "the entrance was paved with slate. That is unusual, for in Roman times slate in this part of Wales was mostly "
        "used for roofs. Inside lay a rectangular hearth.[[cite:ddl-past-2022,ddl-coflein-fort]] The size of the house and "
        "its slate floor point to a building of high standing, perhaps the chief house of the fort, or a place where the "
        "community gathered.[[cite:ddl-coflein-roundhouse,ddl-past-2022]]",
        "The finds were few but telling: Roman coins, quernstones for grinding corn, Black Burnished ware and red Samian "
        "ware made in Gaul. The Samian may have come by trade with the Roman fort at Segontium in Caernarfon, a few miles "
        "up the coast.[[cite:ddl-coflein-fort,ddl-past-2022]] Radiocarbon dates from inside the house run from the late "
        "Iron Age to the late Roman period, and the diggers found one main time of living there, in the second and third "
        "centuries AD, followed soon after by a second, shorter one.[[cite:ddl-coflein-roundhouse,ddl-past-2022]] Its plan "
        "is much like a round house dug at Ty Mawr on Holyhead Mountain.[[cite:ddl-coflein-roundhouse]] The family who "
        "lived in it were Britons of Arfon, keeping their own kind of house and their own hill while Rome held Segontium "
        "nearby.",
        "## Buried by the Sand",
        "After the house was left, its walls fell inwards towards the south, and then sand blown in from the shore sealed "
        "them. The Royal Commission records that the fort began to be buried under about a yard of windblown sand some "
        "1,100 years ago, and it is that sand which has kept its round houses so well.[[cite:ddl-coflein-roundhouse,ddl-coflein-fort]] "
        "The great storms of the Middle Ages drove sand far inland on this coast, as on Anglesey in 1331, and studies of "
        "the dunes nearby show that the hill was buried by sand more than once in great storms.[[cite:ddl-coflein-roundhouse]]",
        "The National Trust has made the walls of the great house safe and left them open, so that its plan can be seen "
        "on the hill, close to the cliff that threatens it.[[cite:ddl-coflein-fort,ddl-past-2022]] The full report of all "
        "the work from 2019 to 2022 was published in Archaeologia Cambrensis in 2025.[[cite:ddl-coflein-fort]]",
        "## Golf, Airfield and War",
        "The hill has had later lives. Early in the twentieth century the fort was taken into a golf course. In 1940 and "
        "1941, when RAF Llandwrog was built on the flat land about a mile and a quarter to the north, the hill became part "
        "of its defences.[[cite:ddl-coflein-fort,ddl-coflein-trench]] Set into its northern slope is a Seagull Trench, a "
        "concrete and brick strongpoint about 73 feet long, mostly underground, named from its plan, which is shaped like a "
        "bird. Ten long slits for guns face west, north and east, and it had room for six weapons. It is now a Scheduled "
        "Monument like the fort itself, and the airfield it guarded is Caernarfon Airport.[[cite:ddl-coflein-trench]]",
        "## Dinas Dinlle Today",
        "The National Trust owns the hill, and a path climbs from the shore to the ramparts and the consolidated round "
        "house. The Royal Commission has put a model of the fort online from its drone survey, and CHERISH made new "
        "drawings of the fort and the house as they once stood, and a film, 20,000 Years and Counting, on the changing "
        "land of Dinas Dinlle.[[cite:ddl-coflein-fort]] In December 2021 CHERISH set two survey markers in boulders on the "
        "hill, so that every future fall of the cliff can be measured from the same points.[[cite:ddl-coflein-fort]]",
        "Dinas Dinlle holds more of the story of Gwynedd than its size would suggest. Hunters walked the land that is now "
        "under the sea; the first farmers dug their pit on the hill; the Britons raised the fort and built one of the "
        "greatest round houses in Wales, trading with Segontium; the Fourth Branch made it the place where Lleu grew to "
        "manhood, with Arianrhod’s court in the waves beyond. Now the sea that shaped the story is taking the hill, and "
        "the work of the last few years has made sure that what it holds is written down before it goes.",
        "-> person-lleu.html | Lleu Llaw Gyffes, who grew up at Dinas Dinlle",
        "-> place-standing-stones-of-glynllifon.html | The standing stones of Glynllifon and Llanllyfni",
        "-> person-arianrhod.html | Arianrhod, daughter of Dôn",
        "-> person-gwydion.html | Gwydion, who raised Lleu",
        "-> mabinogi-math.html | Math son of Mathonwy, the Fourth Branch",
        "-> legend-blodeuwedd.html | Blodeuwedd, the wife made of flowers",
        "-> place-segontium.html | Segontium, the Roman fort at Caernarfon",
        "-> story-hillforts.html | The hill forts of Wales",
    ],
    cy=[
        "Dinas Dinlle yw’r bryn gwyrdd crwn sy’n sefyll ar lan Arfon, i’r de-orllewin o Gaernarfon, yn edrych allan dros Fae "
        "Caernarfon at Fôn a Llŷn. Mae cloddiau a ffos bryngaer y Brythoniaid yn amgylchynu ei gopa, ac mae ei enw’n cadw cof "
        "un o ffigurau mawr y Mabinogi: Dinas Dinlleu ydyw, caer Lleu Llaw Gyffes.[[cite:ddl-coflein-fort,ddl-guest-math]] Mae "
        "hefyd yn gaer y mae’r môr yn ei chymryd. Gwaddod rhewlifol meddal yw’r clogwyn ar ei ochr orllewinol, a phob gaeaf mae "
        "mwy ohono’n syrthio i’r traeth.[[cite:ddl-coflein-fort]] Ar y dudalen hon rwy’n gosod allan stori’r bryn, o’r Bedwaredd "
        "Gainc at y tŷ crwn mawr a gloddiwyd o’r tywod rhwng 2019 a 2022, a’r ras i’w gofnodi cyn iddo fynd.",
        "|| Ble | Glan Arfon yn Llandwrog, i’r de-orllewin o Gaernarfon, Gwynedd[[cite:ddl-coflein-fort,ddl-gazetteer]]",
        "|| Y gaer | Tua 755 troedfedd wrth 475 troedfedd; tua 10 erw y tu mewn unwaith[[cite:ddl-coflein-fort]]",
        "|| Yr enw | Dinas Dinlleu, caer Lleu Llaw Gyffes[[cite:ddl-coflein-fort,ddl-guest-math]]",
        "|| Wedi’i golli i’r môr | Tua phumed o’r gaer; 65 i 130 troedfedd o’r ochr orllewinol ers 1900[[cite:ddl-coflein-fort]]",
        "|| Cloddio | Gan Ymddiriedolaeth Archaeolegol Gwynedd, 2019, 2021 a 2022[[cite:ddl-coflein-fort]]",
        "|| Darganfyddiad mawr | Tŷ crwn tua 45 troedfedd ar draws, y bu pobl yn byw ynddo yn y canrifoedd Rhufeinig[[cite:ddl-coflein-roundhouse,ddl-past-2022]]",
        "|| Perchennog | Yr Ymddiriedolaeth Genedlaethol[[cite:ddl-coflein-fort]]",
        "## Caer Lleu yn y Bedwaredd Gainc",
        "Pedwaredd Gainc y Mabinogi, stori Math fab Mathonwy, yw stori Gwynedd. Cadwai Math, arglwydd Gwynedd, ei lys yng Nghaer "
        "Dathyl yn Arfon, a’i nai Gwydion yn gyfarwydd heb ei ail.[[cite:ddl-guest-math]] Pan gamodd Arianrhod ferch Dôn "
        "dros hudlath Math, esgorodd ar ddau fab. Un oedd Dylan, a aeth yn syth i’r môr a chymryd ei natur. Cuddiodd Gwydion y "
        "llall mewn cist wrth droed ei wely, a’i fagu fel ei fab ei hun.[[cite:ddl-guest-math]]",
        "Ni fynnai Arianrhod arddel y bachgen. Tynghedodd na châi enw nes iddo gael un ganddi hi. Felly gwnaeth Gwydion gwch o "
        "wymon a hesg ar y traeth, a hwylio gyda’r bachgen i borthladd ei chaer, yn rhith crydd. Pan ddaeth Arianrhod i lawr at y "
        "cwch i’w mesur am esgidiau, disgynnodd dryw ar y bwrdd, a thrawodd y bachgen ef yn ei goes rhwng y gewyn a’r asgwrn. "
        "Gwenodd hi a dweud mai â llaw gyffes y trawodd y llew ef, ac atebodd Gwydion fod gan y bachgen enw yn awr, ac un da: "
        "Lleu Llaw Gyffes, Lleu â’r llaw sicr.[[cite:ddl-guest-math]]",
        "Yna daw’r frawddeg sy’n clymu’r stori wrth y bryn hwn. Yn Saesneg y Fonesig Charlotte Guest: ‘Then they went towards "
        "Dinas Dinllev, and there he brought up Llew Llaw Gyffes, until he could manage any horse, and he was perfect in "
        "features, and strength, and stature.’[[cite:ddl-guest-math]] Dinas Dinlle oedd y lle y tyfodd Lleu yn ddyn. Oddi yma "
        "marchogodd Gwydion a’r llanc ar hyd glan y môr at gaer Arianrhod i ennill arfau iddo, ac wedi hynny gwnaeth Math a "
        "Gwydion wraig iddo o flodau, Blodeuwedd, y mae ei stori’n rhan olaf a mwyaf y Gainc.[[cite:ddl-guest-math]]",
        "Mae’r Comisiwn Brenhinol yn cofnodi’r enw fel enw’r gaer ei hun: daw Dinas Dinlle ei enw o Lleu Llaw Gyffes, ‘din’ "
        "yn hen Gymraeg am gaer a ‘lle’ yn ffurf fer ar Lleu, ac mae’n nodi y gallai pobl fod wedi byw ar y bryn yn yr Oesoedd "
        "Canol cynnar.[[cite:ddl-coflein-fort]]",
        "## Caer Arianrhod o Dan y Môr",
        "Mae gan gaer Arianrhod le ar yr arfordir hwn hefyd. Ychydig dros hanner milltir oddi ar y lan ger Llandwrog, i’r de-orllewin o’r "
        "gaer, mae craig hirgrwn sy’n dwyn yr enw Caer Arianrhod, ac adroddir mai yno y safai ei llys. Pan hedfanodd y Comisiwn "
        "Brenhinol drosti ar drai isel ar 16 Mehefin 2010, mewn dŵr clir, dangosodd y graig yn hirgrwn neu ar siâp gellygen tua "
        "1,475 troedfedd wrth 700 troedfedd, yn codi ar ei phen gorllewinol at gopa isel sy’n dod i’r golwg ar y llanw isaf yn "
        "unig, ac wedi’i chysylltu â’r tir gan lain o dir caregog dan y dŵr.[[cite:ddl-coflein-arianrhod]] Ni chafodd yr arolwg "
        "o’r awyr furiau sicr ar y graig.[[cite:ddl-coflein-arianrhod]]",
        "Mae’r môr ar hyd y lan hon wedi symud yn bell. Ar y traeth ger y graig mae haen o hen fawn yn dangos lle bu tir unwaith, "
        "a chafodd arolwg y Comisiwn yn 2018 ragor o fawn i’r gorllewin o’r gaer, o’r cyfnod Mesolithig, oes yr helwyr. Dangosai "
        "wlad o ddŵr hallt a dŵr croyw yno, a’r môr dros hanner milltir ymhellach i’r gorllewin nag y mae heddiw.[[cite:ddl-coflein-arianrhod,ddl-coflein-fort]] "
        "Arfordir lle llyncodd y môr dir yw’r union arfordir y mae’r Bedwaredd Gainc yn gosod llys Arianrhod arno.",
        "## Bryn a Wnaed gan Iâ",
        "Nid bryn o graig yw Dinas Dinlle. Pentwr mawr o dywod, graean a chlai ydyw a adawyd gan yr iâ ar ddiwedd yr Oes Iâ "
        "olaf, marian gwthio, yn sefyll uwchben y môr a gwastadedd arfordirol Sir Gaernarfon. Gellir gweld ei haenau o glog-glai, "
        "tywod a graean yn eglur yn y clogwyn, ac mae’r bryn yn Safle o Ddiddordeb Gwyddonol Arbennig o’u herwydd.[[cite:ddl-coflein-fort]] "
        "Yr un meddalwch sy’n gwneud y clogwyn mor hawdd i’w ddarllen yw’r hyn sy’n gadael i’r môr ei fwyta mor gyflym.",
        "## Siâp y Gaer",
        "Lloc amlochrog yw’r gaer â rhagfur mewnol uchel a rhagfur allanol teras, a ffos ddofn rhyngddynt. Mae’n mesur tua 755 "
        "troedfedd o’r gogledd i’r de a 475 troedfedd o’r dwyrain i’r gorllewin, a phan oedd yn gyfan roedd yn amgáu tua 10 "
        "erw.[[cite:ddl-coflein-fort]] Edmygai awduron y bedwaredd ganrif ar bymtheg hi: galwodd National Gazetteer 1868 hi’n "
        "wersyll cryf ei amddiffynfeydd â dwy res o lethrau serth, uwchben y môr, a dweud ei bod yn gysylltiedig â chaer Rufeinig "
        "Segontium.[[cite:ddl-gazetteer]]",
        "Yng nghornel ogledd-ddwyreiniol y tu mewn saif twmpath amlwg nad oes neb yn gwybod eto beth oedd ei bwrpas. Twmpath "
        "crwn ydyw tua 74 troedfedd ar draws a 5 troedfedd o uchder, â thwmpath llai, mwy sgwâr, tua 36 troedfedd ar draws ar ei "
        "ben, a phant yn ei ganol lle bu rhywun yn cloddio unwaith. Gall fod yn garnedd gladdu o ddechrau Oes yr Efydd yn hŷn na’r "
        "gaer, yn wylfa neu’n oleudy Rhufeinig, yn fwnt castell bach canoloesol neu’n fwthyn diweddarach. Cafodd arolwg gwrthiant "
        "ar 13 Awst 2019 ddarlleniadau uchel dros ei ran ddeheuol a all fod yn gerrig.[[cite:ddl-coflein-mound]]",
        "## Y Darnau Arian Rhufeinig",
        "Mae gan y pant hwnnw yn y twmpath ei stori ei hun. Tua 1800 cafodd crydd nifer o ddarnau arian Rhufeinig ynddo, y rhan "
        "fwyaf o eiddo Allectus.[[cite:ddl-coflein-coins]] Mae’n adlais rhyfedd o’r Bedwaredd Gainc, lle daeth Gwydion i’r lan "
        "hon yn rhith crydd. Daethai darnau eraill i’r golwg o’r blaen: cafwyd un o eiddo Allectus, a deyrnasodd ar Brydain yn ymerawdwr o 293 "
        "i 296 OC, beth amser cyn 1781, a chyn 1821 ddarnau Gallienus (253 i 268 OC), y Tetrici (270 i 273 OC), Carausius (287 i "
        "293 OC) ac Allectus. Awgrymodd W. E. Griffiths yn 1949 fod rhai ohonynt o un celc.[[cite:ddl-coflein-coins,ddl-mw-rebels]]",
        "Mae darnau arian Carausius ac Allectus, a’u cyhoeddodd eu hunain yn ymerawdwyr ym Mhrydain ym mlynyddoedd olaf y "
        "drydedd ganrif, yn dangos bod pobl ar y bryn hwn yn defnyddio arian Rhufeinig yn "
        "y blynyddoedd hynny.[[cite:ddl-coflein-coins,ddl-mw-rebels]] Cafwyd hefyd gem gerfiedig o fodrwy, ar ei phen ei hun, "
        "yn y gaer.[[cite:ddl-coflein-fort]]",
        "## Y Môr yn Bwyta’r Gaer",
        "Mae ochr orllewinol Dinas Dinlle wedi mynd. Dengys hen fapiau a chromlin y cloddiau sy’n weddill fod y gaer wedi’i chau "
        "o’i chwmpas i gyd unwaith, ond heddiw mae’r rhan fwyaf o’i hamddiffynfeydd gorllewinol wedi syrthio i’r môr, a thua "
        "phumed o’r heneb gyfan wedi’i golli. Drwy fesur llinell pen y clogwyn ar fapiau’r Arolwg Ordnans, cafodd y Comisiwn "
        "Brenhinol fod rhwng 65 a 130 troedfedd o’r ochr orllewinol wedi mynd ers 1900 yn unig.[[cite:ddl-coflein-fort,ddl-ca-356]] "
        "Os bydd y môr yn bwyta’n gyflymach yn y blynyddoedd i ddod, fel y mae’r hinsawdd gynhesach yn debyg o’i beri, gallai’r "
        "gaer gyfan fod wedi mynd ymhen 500 mlynedd, ac mae’r llain o’r tu mewn ar hyd y clogwyn, tua 425 troedfedd o hyd, dan "
        "fygythiad yn awr.[[cite:ddl-coflein-fort]]",
        "Nid yw’r pryder am y gaer yn newydd. Rhybuddiodd arolwg o arfordir Cymru yn 1993 faint ohoni a gollwyd a gofyn am waith "
        "cyn i ragor fynd. Cafodd yr Ymddiriedolaeth Genedlaethol arolwg o’r cloddiau yn 2004, astudiodd Ymddiriedolaeth "
        "Archaeolegol Gwynedd hi i Cadw yn 2004, 2005 a 2008, ac ym mis Rhagfyr 2012 dangosodd hediad gan y Comisiwn Brenhinol "
        "yng ngolau isel y gaeaf gloddiau isel iawn y tu mewn i’r gaer na ellir eu gweld o’r ddaear.[[cite:ddl-coflein-fort]]",
        "## Prosiect CHERISH",
        "Yn 2017 daeth y gaer yn un o brif safleoedd CHERISH, prosiect ar hinsawdd, treftadaeth a’r arfordir a rannwyd rhwng "
        "Cymru ac Iwerddon, dan arweiniad y Comisiwn Brenhinol ac wedi’i ariannu â thua £5 miliwn (dros 5.9 miliwn ewro) o gronfeydd Ewropeaidd. "
        "Dros chwe blynedd bu ei dimau’n arolygu pob clawdd o’r gaer ag offerynnau lloeren, yn hedfan dronau drosti dro ar ôl "
        "tro, yn sganio wyneb y clogwyn â laser i fesur pob cwymp, ac yn codi creiddiau o’r gwlyptiroedd o’i chwmpas i ddarllen "
        "gorffennol y tirlun.[[cite:ddl-coflein-fort,money-boe-eur]] Ym mis Mehefin 2019 bu archaeolegwyr yn hongian ar raffau o’r clogwyn i "
        "gofnodi’r haenau yn ei wyneb, ac ym mis Hydref 2019 torasant ddeuddeg ffos drwy gribau graean Morfa Dinlle i ddysgu sut "
        "a phryd y ffurfiwyd hwy.[[cite:ddl-coflein-fort]]",
        "## Y Cloddio Cyntaf",
        "Ym mis Awst 2019 daeth y cloddio cyntaf erioed yn Ninas Dinlle. Am dair wythnos bu Ymddiriedolaeth Archaeolegol Gwynedd "
        "a hanner cant o wirfoddolwyr o’r ardal yn cloddio y tu mewn i’r gaer ac yn y caeau i’r de.[[cite:ddl-ca-356,ddl-coflein-fort]] "
        "Wrth godi’r dywarchen cawsant dunelli o dywod glân dros bopeth, mewn mannau tua 5 troedfedd o ddyfnder. O dano roedd "
        "adeiladau cerrig, a’r mwyaf ohonynt, ychydig lathenni o ymyl y clogwyn, oedd tŷ crwn tua 43 troedfedd ar draws â "
        "muriau dros 8 troedfedd o drwch.[[cite:ddl-ca-356]] Dywedodd Toby Driver o brosiect CHERISH fod y tŷ hwn sydd wedi’i "
        "gadw mor dda, wedi’i gladdu o dan dywod a chwythwyd gan y gwynt, ‘fel petai’n cadarnhau bod newid hinsawdd wedi bod yn "
        "rhan o fywyd yn Ninas Dinlle erioed’.[[cite:ddl-ca-356]]",
        "Roedd y caeau i’r de’n dal rhywbeth llawer hŷn. Roedd pydew mawr yno’n dal siarcol cyll wedi’i ddyddio i rhwng tua 3900 "
        "a 3700 CC, yn y cyfnod Neolithig cynnar, oes y ffermwyr cyntaf, a rhoddodd nodwedd a dorrwyd iddo ddyddiadau o’r un "
        "canrifoedd.[[cite:ddl-coflein-neolithic]] Roedd pobl yn gweithio ar y bryn hwn ryw dair mil a hanner o flynyddoedd cyn "
        "codi’r gaer. Ym mhen uchaf yr un pydew roedd crochenwaith o’r drydedd a’r bedwaredd ganrif ar ddeg, arwydd bod y bryn "
        "yn cael ei ffermio yn oes y tywysogion hefyd.[[cite:ddl-coflein-neolithic]]",
        "## Y Tŷ Crwn Mawr",
        "Yn 2021 daeth yr Ymddiriedolaeth yn ôl gyda Cadw, CHERISH, yr Ymddiriedolaeth Genedlaethol, Prifysgol Bangor a chronfa "
        "Ardaloedd o Harddwch Naturiol Eithriadol Cymru, a chloddio dau chwarter o’r tŷ mawr. Cawsant ei fynedfa yn y mur "
        "dwyreiniol, cornel ail dŷ crwn sy’n perthyn yn bendant i Oes yr Haearn, a man ag wyneb o gerrig a chrochenwaith "
        "Rhufeinig wedi’i losgi a all fod yn lle gwaith.[[cite:ddl-past-2022,ddl-coflein-roundhouse]] Yng Ngorffennaf ac Awst 2022 "
        "dadorchuddiwyd y tŷ cyfan.[[cite:ddl-past-2022]]",
        "Mae’n un o’r tai crwn mwyaf a gloddiwyd erioed yng Nghymru. O’i fesur y tu allan mae tua 45 troedfedd ar draws, tua 26 "
        "troedfedd y tu mewn, ac mae ei furiau tua 8 troedfedd o drwch, ymhlith y mwyaf anferth a wyddys yng Nghymru neu "
        "Loegr.[[cite:ddl-coflein-roundhouse,ddl-coflein-fort]] Mae ei ddrws yn eithriadol o fawreddog, y muriau’n lledu i dros 9 "
        "troedfedd bob ochr, ac roedd llawr y fynedfa wedi’i balmantu â llechi. Mae hynny’n anarferol, oherwydd yn oes Rhufain "
        "defnyddid llechi yn y rhan hon o Gymru i doeau gan mwyaf. Y tu mewn roedd aelwyd betryal.[[cite:ddl-past-2022,ddl-coflein-fort]] "
        "Mae maint y tŷ a’i lawr llechi yn dynodi adeilad o statws uchel, prif dŷ’r gaer efallai, neu le y casglai’r gymuned.[[cite:ddl-coflein-roundhouse,ddl-past-2022]]",
        "Ychydig oedd y darganfyddiadau ond roeddent yn dweud llawer: darnau arian Rhufeinig, meini malu i falu ŷd, crochenwaith "
        "Black Burnished a chrochenwaith Samian coch a wnaed yng Ngâl. Efallai i’r Samian ddod drwy fasnach â’r gaer Rufeinig yn "
        "Segontium yng Nghaernarfon, ychydig filltiroedd i fyny’r arfordir.[[cite:ddl-coflein-fort,ddl-past-2022]] Mae dyddiadau "
        "radiocarbon o’r tu mewn i’r tŷ yn rhedeg o ddiwedd Oes yr Haearn i ddiwedd cyfnod Rhufain, a chafodd y cloddwyr un prif "
        "gyfnod o fyw yno, yn yr ail a’r drydedd ganrif OC, a chyfnod arall byrrach yn fuan wedyn.[[cite:ddl-coflein-roundhouse,ddl-past-2022]] "
        "Mae ei gynllun yn debyg iawn i dŷ crwn a gloddiwyd yn Nhŷ Mawr ar Fynydd Caergybi.[[cite:ddl-coflein-roundhouse]] "
        "Brythoniaid Arfon oedd y teulu a oedd yn byw ynddo, yn cadw eu math eu hunain o dŷ a’u bryn eu hunain tra daliai Rhufain "
        "Segontium gerllaw.",
        "## Wedi’i Gladdu gan y Tywod",
        "Wedi gadael y tŷ, syrthiodd ei furiau tua’r de, ac yna seliodd tywod a chwythwyd o’r traeth hwy. Mae’r Comisiwn Brenhinol "
        "yn cofnodi i’r gaer ddechrau cael ei chladdu o dan tua llathen o dywod a chwythwyd gan y gwynt ryw 1,100 o flynyddoedd yn "
        "ôl, ac mai’r tywod hwnnw sydd wedi cadw ei thai crwn mor dda.[[cite:ddl-coflein-roundhouse,ddl-coflein-fort]] Gyrrodd "
        "stormydd mawr yr Oesoedd Canol dywod ymhell i mewn i’r tir ar yr arfordir hwn, fel ym Môn yn 1331, a dengys astudiaethau "
        "o’r twyni gerllaw i’r bryn gael ei gladdu gan dywod fwy nag unwaith mewn stormydd mawr.[[cite:ddl-coflein-roundhouse]]",
        "Mae’r Ymddiriedolaeth Genedlaethol wedi gwneud muriau’r tŷ mawr yn ddiogel a’u gadael ar agor, fel y gellir gweld ei "
        "gynllun ar y bryn, yn agos at y clogwyn sy’n ei fygwth.[[cite:ddl-coflein-fort,ddl-past-2022]] Cyhoeddwyd adroddiad llawn "
        "yr holl waith o 2019 i 2022 yn Archaeologia Cambrensis yn 2025.[[cite:ddl-coflein-fort]]",
        "## Golff, Maes Awyr a Rhyfel",
        "Mae’r bryn wedi cael bywydau diweddarach. Yn gynnar yn yr ugeinfed ganrif cymerwyd y gaer i mewn i gwrs golff. Yn 1940 a "
        "1941, pan godwyd RAF Llandwrog ar y tir gwastad tua milltir a chwarter i’r gogledd, daeth y bryn yn rhan o’i "
        "amddiffynfeydd.[[cite:ddl-coflein-fort,ddl-coflein-trench]] Wedi’i gosod yn ei lethr gogleddol mae Ffos Wylan, cadarnle o "
        "goncrit a brics tua 73 troedfedd o hyd, o dan y ddaear gan mwyaf, wedi’i henwi ar ôl ei chynllun, sydd ar siâp aderyn. "
        "Mae deg hollt hir i ynnau’n wynebu’r gorllewin, y gogledd a’r dwyrain, ac roedd lle ynddi i chwe arf. Mae’n heneb "
        "gofrestredig bellach fel y gaer ei hun, a Maes Awyr Caernarfon yw’r maes awyr a warchodai.[[cite:ddl-coflein-trench]]",
        "## Dinas Dinlle Heddiw",
        "Yr Ymddiriedolaeth Genedlaethol sy’n berchen ar y bryn, ac mae llwybr yn dringo o’r traeth at y rhagfuriau a’r tŷ crwn a "
        "gadarnhawyd. Mae’r Comisiwn Brenhinol wedi rhoi model o’r gaer ar-lein o’i arolwg drôn, a gwnaeth CHERISH luniau newydd "
        "o’r gaer a’r tŷ fel y safent unwaith, a ffilm, 20,000 Years and Counting, am dir newidiol Dinas Dinlle.[[cite:ddl-coflein-fort]] "
        "Ym mis Rhagfyr 2021 gosododd CHERISH ddau nod arolwg mewn clogfeini ar y bryn, fel y gellir mesur pob cwymp o’r clogwyn "
        "yn y dyfodol o’r un pwyntiau.[[cite:ddl-coflein-fort]]",
        "Mae Dinas Dinlle yn dal mwy o stori Gwynedd nag y byddai ei faint yn ei awgrymu. Cerddodd helwyr y tir sydd bellach o "
        "dan y môr; cloddiodd y ffermwyr cyntaf eu pydew ar y bryn; cododd y Brythoniaid y gaer ac adeiladu un o dai crwn mwyaf "
        "Cymru, gan fasnachu â Segontium; gwnaeth y Bedwaredd Gainc hi’n lle y tyfodd Lleu yn ddyn, a llys Arianrhod yn y tonnau "
        "y tu hwnt. Yn awr mae’r môr a luniodd y stori’n cymryd y bryn, ac mae gwaith y blynyddoedd diwethaf wedi sicrhau bod yr "
        "hyn y mae’n ei ddal wedi’i ysgrifennu cyn iddo fynd.",
        "-> person-lleu.html | Lleu Llaw Gyffes, a dyfodd yn Ninas Dinlle",
        "-> place-standing-stones-of-glynllifon.html | Meini hirion Glynllifon a Llanllyfni",
        "-> person-arianrhod.html | Arianrhod ferch Dôn",
        "-> person-gwydion.html | Gwydion, a fagodd Leu",
        "-> mabinogi-math.html | Math fab Mathonwy, y Bedwaredd Gainc",
        "-> legend-blodeuwedd.html | Blodeuwedd, y wraig a wnaed o flodau",
        "-> place-segontium.html | Segontium, y gaer Rufeinig yng Nghaernarfon",
        "-> story-hillforts.html | Bryngaerau Cymru",
    ],
)
