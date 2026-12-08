"""The Langstone Hoard: a Feast of the Silures Laid in a Bog, a ten-minute long read
(story-langstone-hoard.html, /en/long-reads/langstone-hoard, /cy/erthyglau/celc-langstone).
Two Late Iron Age bronze bowls, a bronze wine-strainer and a whole yew tankard bound in bronze, found by Craig Mills
near Langstone, Newport, on 19 December 2007; the bowls and strainer acquired as treasure by Amgueddfa Cymru (2010),
the tankard bought (2008).

Read for this page: Amgueddfa Cymru's two articles by Adam Gwilt and team (Bowls in the Bog, 23 March 2010; Ancient
Drinking Culture: The Langstone Tankard, 1 April 2010), its Collections Online records of the four finds, Stone Pages
Archaeo News (21 March 2009, after BBC News and WalesOnline), Tacitus (Annals XII; Agricola 11 and 17, Church and
Brodribb), Amgueddfa Cymru on Caerleon and the Caerwent forum-basilica, Cadw on Caerwent and Llanmelin, RIB 311,
Cynon Valley Museum and Fox and Hyde (1939) on Llyn Fawr, and Current Archaeology on Llyn Cerrig Bach.
Facts in my own words.
Not used: no cauldron, bull-head mount or other vessels belong to this find (the hoard is the two bowls and the
strainer; the tankard lay 12.8 m away). The date in Stone Pages ("about 25-60 CE") is left for the museum's own dates.
House rules (EDITORIAL.md): proud; voice "I"; Britons, never the other word; "La Tène" named as a style only;
English place names on English pages; miles.
"""
_O, _B, _W = "p", "b", "w"  # same as refs.P, B, W (no import: refs imports this module)

_C = "https://creativecommons.org/"
_SA2 = ("CC BY-SA 2.0", _C + "licenses/by-sa/2.0/")
_SA4 = ("CC BY-SA 4.0", _C + "licenses/by-sa/4.0/")
_PD = ("Public domain", _C + "publicdomain/mark/1.0/")


def _f(file, by, lic, en, cy, w, h):
    return (file, by, lic[0], lic[1], en, cy, w, h)


FIGS = {
    "lh-church": _f("Langstone Church - geograph.org.uk - 1449688.jpg", "John Lord", _SA2,
        "The church at Langstone, on the eastern edge of Newport: in a low wet field nearby, the Silures laid their bronze bowls, their strainer and a tankard of yew in the peat",
        "Yr eglwys yn Langstone, ar ymyl ddwyreiniol Casnewydd: mewn cae isel gwlyb gerllaw y gosododd y Silwriaid eu dysglau efydd, eu hidlydd a thancard o ywen yn y mawn", 640, 480),
    "lh-bowl": _f("Birdlip bronze bowl.jpg", "Unknown photographer, before 1949", _PD,
        "A bronze bowl of about 50 BC to AD 47 from Birdlip, across the Severn: a cousin of the two Langstone bowls, squat and round-bottomed, made by the Britons in the same years",
        "Dysgl efydd o tua 50 CC hyd 47 OC o Birdlip, dros Afon Hafren: cyfnither i ddwy ddysgl Langstone, isel a chrwn ei gwaelod, a wnaed gan y Brythoniaid yn yr un blynyddoedd", 652, 758),
    "lh-handle": _f("Iron Age Tankard Vessel (FindID 221594).jpg",
        "Portable Antiquities Scheme (Naomi Payne, Somerset County Council)", _SA4,
        "Part of a cast bronze tankard handle of the late Iron Age, set with red enamel, found in England: the Langstone tankard has a cast bronze handle of the same family, riveted to its yew staves",
        "Rhan o ddolen dancard efydd bwrw o ddiwedd Oes yr Haearn, ag enamel coch ynddi, a gafwyd yn Lloegr: mae gan dancard Langstone ddolen efydd fwrw o’r un teulu, wedi’i rhybedu wrth ei estyll ywen", 1303, 2200),
    "lh-llanmelin": _f("Inside Llanmelin hillfort - geograph.org.uk - 3311300.jpg", "Jeremy Bolwell", _SA2,
        "Inside Llanmelin hillfort, above Caerwent: a stronghold of the Silures, left around AD 75 when its people may have moved down to the new town",
        "Y tu mewn i fryngaer Llanmelin, uwchben Caer-went: cadarnle’r Silwriaid, a adawyd tua 75 OC pan symudodd ei phobl efallai i lawr i’r dref newydd", 640, 480),
    "lh-caerleon": _f("Caerleon Amphitheatre (3536172266).jpg", "Alun Salt", _SA2,
        "The amphitheatre at Caerleon, beside the fortress the Second Augustan Legion founded in AD 74 or 75, a few miles west of Langstone",
        "Yr amffitheatr yng Nghaerllion, wrth ymyl y gaer a sefydlodd yr Ail Leng Awgwstaidd yn 74 neu 75 OC, ychydig filltiroedd i’r gorllewin o Langstone", 2848, 2136),
    "lh-caerwent": _f("Roman Walls, Caerwent - geograph.org.uk - 2955840.jpg", "Chris Andrews", _SA2,
        "The walls of Caerwent, Venta Silurum, the town of the Silures, where their own council still met and set up inscriptions in its own name",
        "Muriau Caer-went, Venta Silurum, tref y Silwriaid, lle bu eu cyngor eu hunain yn dal i gyfarfod a chodi arysgrifau yn ei enw ei hun", 1052, 732),
}

_BOG = "https://museum.wales/blog/1207/Bowls-in-the-Bog-the-Langstone-Treasure-Revealed/"
_TANK = "https://museum.wales/blog/1206/Ancient-Drinking-Culture-The-Langstone-Tankard/"
_REC1 = "https://museum.wales/collections/online/object/83c37de3-01f6-397b-99ef-e64c9e8be258"
_REC2 = "https://museum.wales/collections/online/object/b5271a99-df7a-3ed2-94e3-d8f15e3bfd34"
_REC3 = "https://museum.wales/collections/online/object/2521b4cb-4374-3fee-9d1d-7521e3e81b78"
_RECT = "https://museum.wales/collections/online/object/4c2a329f-83d4-351d-919d-cf57b0ba1b35"
_STONE = "https://www.stonepages.com/news/archives/003225.html"
_TAC = "https://classics.mit.edu/Tacitus/annals.8.xii.html"
_AGR = "https://sourcebooks.web.fordham.edu/ancient/tacitus-agricola.asp"
_ISCA = "https://museum.wales/blog/1326/Caerleon---City-of-the-Legion/"
_CWENT = "https://cadw.gov.wales/visit/places-to-visit/caerwent-roman-town"
_FORUM = "https://museum.wales/blog/1394/The-Grand-Forum-basilica-at-Caerwent/"
_RIB = "https://romaninscriptionsofbritain.org/inscriptions/311"
_LLAN = "https://cadw.gov.wales/visit/places-to-visit/llanmelin-wood-hillfort"
_FAWR = "https://cynonvalleymuseum.wales/2021/11/20/the-iron-age-llyn-fawr-hoard/"
_FAWR2 = "https://doi.org/10.1017/S0003581500008015"
_LCB = "https://the-past.com/feature/the-riddle-of-the-lake-llyn-cerrig-bach-and-iron-age-anglesey/"

_K = "lr-lh-"


def _src(key, short_en, short_cy, t, by_en, by_cy, en, cy, url=None, lang="en"):
    return _K + key, dict(short=(short_en, short_cy), t=t, by=(by_en, by_cy), note=(en, cy), url=url, lang=lang)


def _c(*keys):
    return "[[cite:" + ",".join(k if k in _OWN else _K + k for k in keys) + "]]"


_OWN = set()

CITES = dict([
    _src("bog", "Amgueddfa Cymru, Bowls in the Bog (2010)", "Amgueddfa Cymru, Dysglau yn y Gors (2010)",
         "Bowls in the Bog: the Langstone Treasure Revealed",
         "Adam Gwilt, with Evan Chapman, Mary Davis, Mark Lewis, Mark Lodwick, Craig Mills and Nigel Nayling, Amgueddfa Cymru – Museum Wales, 23 March 2010",
         "Adam Gwilt, gydag Evan Chapman, Mary Davis, Mark Lewis, Mark Lodwick, Craig Mills a Nigel Nayling, Amgueddfa Cymru, 23 Mawrth 2010",
         "Craig Mills found two Late Iron Age bronze bowls and a bronze wine-strainer in December 2007 while metal detecting in a low-lying field near Langstone, Newport; one bowl is a little larger than the other and the strainer fits both; each bowl has a decorated ring-handle fitting (escutcheon) below the rim; the strainer has a wide brim and a hanging ring, and its base is pierced with many small round holes making three trumpet-shaped zones around a three-legged triskele; perhaps a set for straining and drinking newly fashionable Mediterranean wine, or for medicine or religious rites; the bowls date to 50 BC – AD 60; strainers of this form, once thought early Roman (AD 75–150), began to be made earlier, probably AD 40–70; similar bowls are known from south-west and south-east England, sometimes in watery places or graves, and similar bowl fittings from Llantilio Crossenny (Monmouthshire); a complete wooden tankard was found a few metres away; two museum test pits found the objects in a peaty layer at the edge of a low bog or shallow lake, with a known Roman villa site on a gravel island in the middle; the burial may have been an offering to the gods, perhaps during the mid-first-century conflict between the Silures and the advancing Roman army; the work was part of a treasure case run by the Portable Antiquities Scheme in Wales and Amgueddfa Cymru.",
         "Cafodd Craig Mills ddwy ddysgl efydd o ddiwedd Oes yr Haearn a hidlydd gwin efydd ym mis Rhagfyr 2007 wrth chwilio â synhwyrydd metel mewn cae isel ger Langstone, Casnewydd; mae un ddysgl ychydig yn fwy na’r llall ac mae’r hidlydd yn ffitio’r ddwy; mae gan bob dysgl ffitiad addurnedig i ddal dolen islaw’r ymyl; mae gan yr hidlydd gantel llydan a dolen grogi, ac mae ei waelod wedi’i dyllu â llawer o dyllau bach crwn yn gwneud tair rhan siâp utgorn o amgylch triscel tair coes; set i hidlo ac yfed gwin y Môr Canoldir, a oedd newydd ddod yn ffasiynol, efallai, neu at feddyginiaeth neu ddefodau crefyddol; mae’r dysglau’n dyddio o 50 CC – 60 OC; dechreuwyd gwneud hidlyddion o’r ffurf hon, y credid gynt eu bod yn Rhufeinig cynnar (75–150 OC), yn gynharach, tua 40–70 OC yn ôl pob tebyg; mae dysglau tebyg yn hysbys o dde-orllewin a de-ddwyrain Lloegr, weithiau mewn mannau dyfrllyd neu feddau, a ffitiadau dysgl tebyg o Landeilo Gresynni (Sir Fynwy); cafwyd tancard pren cyfan ychydig fetrau i ffwrdd; cafodd dau bydew prawf yr amgueddfa y gwrthrychau mewn haen fawnog ar ymyl cors isel neu lyn bas, gyda safle fila Rufeinig hysbys ar ynys o raean yn ei chanol; efallai mai offrwm i’r duwiau oedd y claddu, yn ystod y gwrthdaro yng nghanol y ganrif gyntaf rhwng y Silwriaid a’r fyddin Rufeinig efallai; roedd y gwaith yn rhan o achos trysor dan ofal y Cynllun Henebion Cludadwy yng Nghymru ac Amgueddfa Cymru.",
         _BOG),
    _src("tank", "Amgueddfa Cymru, The Langstone Tankard (2010)", "Amgueddfa Cymru, Tancard Langstone (2010)",
         "Ancient Drinking Culture: The Langstone Tankard",
         "Adam Gwilt and team, Amgueddfa Cymru – Museum Wales, 1 April 2010",
         "Adam Gwilt a’i dîm, Amgueddfa Cymru, 1 Ebrill 2010",
         "Craig Mills found the tankard in December 2007 near Langstone, Newport; full, it held nearly four pints of beer or cider; six wooden staves fitted round a circular base, the wood identified under the microscope as yew, a slow-growing tree chosen on purpose; two bands of bronze sheet round the outside and a cast copper-alloy handle fixed by two pairs of rivets; probably passed round a group as a shared drinking vessel; it survived in waterlogged soil, and conservators replaced the water in the wood with alcohol and then ether, which evaporated, and cleaned and stabilised the metal; one of six complete tankards surviving from Britain and Ireland, the other Welsh one being the Trawsfynydd tankard (Gwynedd), found about 1850 and also kept by peat; loose bronze handles are commoner finds; the handle is like one from the Roman fort at Loughor in a well filled in during the second century AD, and was a later replacement for a lost original; dated to the first or early second century AD (AD 1–150); tankards were popular across western and southern Britain in the Late Iron Age and Roman times; the shared use of the vessels for holding and straining drink suggests the place mattered to the owners who buried their valued drinking gear there.",
         "Cafodd Craig Mills y tancard ym mis Rhagfyr 2007 ger Langstone, Casnewydd; yn llawn, daliai bron i bedwar peint o gwrw neu seidr; chwe estyllen bren wedi’u gosod o amgylch gwaelod crwn, a’r pren, dan y microsgop, yn ywen, coeden sy’n tyfu’n araf ac a ddewiswyd yn fwriadol; dau fand o ddalen efydd o amgylch y tu allan a dolen aloi copr fwrw wedi’i sicrhau â dau bâr o rybedion; mae’n debyg y’i pasiwyd o amgylch criw fel llestr yfed a rennid; goroesodd mewn pridd dwrlawn, a disodlodd cadwraethwyr y dŵr yn y pren ag alcohol ac yna ether, a anweddodd, a glanhau a sefydlogi’r metel; un o chwe thancard cyflawn sydd wedi goroesi o Brydain ac Iwerddon, a’r llall o Gymru yw tancard Trawsfynydd (Gwynedd), a gafwyd tua 1850 ac a gadwyd hefyd gan fawn; mae dolenni efydd ar eu pen eu hunain yn fwy cyffredin; mae’r ddolen yn debyg i un o’r gaer Rufeinig yng Nghasllwchwr mewn ffynnon a lanwyd yn yr ail ganrif OC, ac roedd yn ddolen newydd yn lle un wreiddiol a gollwyd; fe’i dyddir i’r ganrif gyntaf neu ddechrau’r ail ganrif OC (1–150 OC); roedd tancardiau’n boblogaidd ar draws gorllewin a de Prydain ar ddiwedd Oes yr Haearn ac yn oes Rhufain; mae defnydd cyffredin y llestri i ddal a hidlo diod yn awgrymu bod y lle’n bwysig i’r perchnogion a gladdodd eu llestri yfed gwerthfawr yno.",
         _TANK),
    _src("rec1", "Amgueddfa Cymru, bowl 2010.23H/1", "Amgueddfa Cymru, dysgl 2010.23H/1",
         "Iron Age copper alloy bowl (2010.23H/1)", "Amgueddfa Cymru – Museum Wales, Collections Online",
         "Amgueddfa Cymru, Casgliadau Arlein",
         "Found by metal detector at Langstone on 19 December 2007; Late Iron Age bronze bowl in the La Tène style, Rose Ash type, squat with a rounded base; a decorated cast escutcheon with red glass insets, pierced for a suspension ring; rim diameter 174 mm, height 99.5 mm; found in a low-lying, periodically waterlogged field under rough pasture; the finds had been carefully deposited in a peaty waterlogged layer 0.30–0.70 m below the surface; acquired as Treasure under the Treasure Act 1996, 20 May 2010.",
         "Cafwyd â synhwyrydd metel yn Langstone ar 19 Rhagfyr 2007; dysgl efydd o ddiwedd Oes yr Haearn yn arddull La Tène, math Rose Ash, isel â gwaelod crwn; ffitiad bwrw addurnedig â mewnosodiadau o wydr coch, wedi’i dyllu i ddal dolen grogi; diamedr yr ymyl 174 mm, uchder 99.5 mm; cafwyd mewn cae isel, dwrlawn o bryd i’w gilydd, dan borfa arw; roedd y gwrthrychau wedi’u gosod yn ofalus mewn haen fawnog ddwrlawn 0.30–0.70 m dan yr wyneb; caffaelwyd fel Trysor dan Ddeddf Trysor 1996, 20 Mai 2010.",
         _REC1),
    _src("rec2", "Amgueddfa Cymru, bowl 2010.23H/2", "Amgueddfa Cymru, dysgl 2010.23H/2",
         "Iron Age copper alloy bowl (2010.23H/2)", "Amgueddfa Cymru – Museum Wales, Collections Online",
         "Amgueddfa Cymru, Casgliadau Arlein",
         "Found at Langstone on 19 December 2007; Late Iron Age bronze bowl in the La Tène style, Rose Ash type, squat with a rounded base; a cast, lipped escutcheon pierced for a suspension ring; internal rim diameter 164 mm, height 86.5 mm; carefully deposited in a peaty waterlogged layer; acquired as Treasure under the Treasure Act 1996, 20 May 2010.",
         "Cafwyd yn Langstone ar 19 Rhagfyr 2007; dysgl efydd o ddiwedd Oes yr Haearn yn arddull La Tène, math Rose Ash, isel â gwaelod crwn; ffitiad bwrw â gwefus, wedi’i dyllu i ddal dolen grogi; diamedr mewnol yr ymyl 164 mm, uchder 86.5 mm; wedi’i gosod yn ofalus mewn haen fawnog ddwrlawn; caffaelwyd fel Trysor dan Ddeddf Trysor 1996, 20 Mai 2010.",
         _REC2),
    _src("rec3", "Amgueddfa Cymru, strainer 2010.23H/3", "Amgueddfa Cymru, hidlydd 2010.23H/3",
         "Iron Age copper alloy strainer (2010.23H/3)", "Amgueddfa Cymru – Museum Wales, Collections Online",
         "Amgueddfa Cymru, Casgliadau Arlein",
         "A Late Iron Age bronze wine-strainer in the La Tène style, with a flanged rim and no handles; its base decorated with a pattern of round perforations making a triskele; found by metal detector on 19 December 2007 and carefully deposited in a peaty waterlogged layer 0.30–0.70 m down; height 113 mm, external rim 178–179 mm; acquired as Treasure under the Treasure Act 1996, 20 May 2010.",
         "Hidlydd gwin efydd o ddiwedd Oes yr Haearn yn arddull La Tène, ag ymyl fflans a heb ddolenni; ei waelod wedi’i addurno â phatrwm o dyllau crwn yn gwneud triscel; cafwyd â synhwyrydd metel ar 19 Rhagfyr 2007 ac roedd wedi’i osod yn ofalus mewn haen fawnog ddwrlawn 0.30–0.70 m i lawr; uchder 113 mm, yr ymyl allanol 178–179 mm; caffaelwyd fel Trysor dan Ddeddf Trysor 1996, 20 Mai 2010.",
         _REC3),
    _src("rect", "Amgueddfa Cymru, tankard 2008.15H", "Amgueddfa Cymru, tancard 2008.15H",
         "Late Iron Age / Roman wooden tankard (2008.15H)", "Amgueddfa Cymru – Museum Wales, Collections Online",
         "Amgueddfa Cymru, Casgliadau Arlein",
         "Site: Ford Farm, Langstone; found by metal detector; 50 BC – AD 300; wood with copper-alloy sheet bindings and a copper-alloy handle; height 149–150 mm, external diameter 158–160 mm; found about 12.8 m from two bronze vessels and a wine strainer; first reported as a possible treasure case (07.24); after survey and two test pits it was judged not treasure under the Treasure Act 1996, HM Coroner for Gwent disclaimed it, and the museum bought it on 6 June 2008.",
         "Safle: Ford Farm, Langstone; cafwyd â synhwyrydd metel; 50 CC – 300 OC; pren â rhwymiadau dalen aloi copr a dolen aloi copr; uchder 149–150 mm, diamedr allanol 158–160 mm; cafwyd tua 12.8 m o ddau lestr efydd a hidlydd gwin; rhoddwyd gwybod amdano gyntaf fel achos trysor posibl (07.24); wedi arolwg a dau bydew prawf penderfynwyd nad oedd yn drysor dan Ddeddf Trysor 1996, ymwrthododd Crwner EF Gwent ag ef, a phrynodd yr amgueddfa ef ar 6 Mehefin 2008.",
         _RECT),
    _src("stone", "Stone Pages, Langstone (2009)", "Stone Pages, Langstone (2009)",
         "Ancient bronze bowls found in Wales", "Stone Pages Archaeo News, 21 March 2009, after BBC News and WalesOnline, 19 March 2009",
         "Stone Pages Archaeo News, 21 Mawrth 2009, yn dilyn BBC News a WalesOnline, 19 Mawrth 2009",
         "Craig Mills found two bronze bowls and a bronze wine strainer at Langstone, Newport, in December 2007, about nine months after he took up metal detecting; buried whole as an offering, during the Roman army’s campaign against the Silures, AD 47 to 75; the bowls have rounded bases, formed rims and decorated fittings with rings for hanging; the strainer has a wide flat rim and a hanging ring; Adam Gwilt, curator of the Iron Age collections at the National Museum of Wales, called the find ‘of great importance for Wales and the UK’.",
         "Cafodd Craig Mills ddwy ddysgl efydd a hidlydd gwin efydd yn Langstone, Casnewydd, ym mis Rhagfyr 2007, tua naw mis wedi iddo ddechrau chwilio â synhwyrydd metel; fe’u claddwyd yn gyfan fel offrwm, yn ystod ymgyrch y fyddin Rufeinig yn erbyn y Silwriaid, 47 hyd 75 OC; mae gan y dysglau waelodion crwn, ymylon ffurfiedig a ffitiadau addurnedig â dolenni i’w crogi; mae gan yr hidlydd ymyl lydan wastad a dolen grogi; galwodd Adam Gwilt, curadur casgliadau Oes yr Haearn yr Amgueddfa Genedlaethol, y darganfyddiad ‘of great importance for Wales and the UK’.",
         _STONE),
    _src("tac", "Tacitus, Annals XII", "Tacitus, Annals XII",
         "The Annals, Book XII", "Tacitus, translated by Alfred John Church and William Jackson Brodribb (MIT Internet Classics Archive)",
         "Tacitus, cyfieithiad Alfred John Church a William Jackson Brodribb (MIT Internet Classics Archive)",
         "The army marched against the Silures, ‘a naturally fierce people’, who trusted in the strength of Caratacus, raised by many battles above all the other leaders of the Britons; after his capture legionary cohorts were left to build forts among the Silures; it was rumoured that Ostorius had said the name of the Silures should be blotted out; a legion under Manlius Valens was defeated; the Silures cut off two auxiliary cohorts; Ostorius, worn out by his cares, died ‘to the joy of the enemy’.",
         "Gorymdeithiodd y fyddin yn erbyn y Silwriaid, ‘a naturally fierce people’, a ymddiriedai yng nghryfder Caradog, a godwyd gan lawer brwydr uwchlaw holl arweinwyr eraill y Brythoniaid; wedi ei ddal ef gadawyd mintai’r llengoedd i godi caerau ymhlith y Silwriaid; dywedid bod Ostorius wedi dweud y dylid dileu enw’r Silwriaid; trechwyd lleng dan Manlius Valens; torrodd y Silwriaid ddwy fintai gynorthwyol i ffwrdd; bu farw Ostorius, wedi blino dan ei ofalon, ‘to the joy of the enemy’.",
         _TAC),
    _src("agr", "Tacitus, Agricola", "Tacitus, Agricola",
         "Agricola", "Tacitus, translated by Alfred John Church and William Jackson Brodribb (Fordham Ancient History Sourcebook)",
         "Tacitus, cyfieithiad Alfred John Church a William Jackson Brodribb (Fordham Ancient History Sourcebook)",
         "Chapter 11: the dark complexion and usually curly hair of the Silures, and Spain lying opposite them, led Tacitus to think that Iberians had once crossed over and settled there. Chapter 17: Julius Frontinus (spelt ‘Frontus’ in this edition) subdued by arms ‘the powerful and warlike tribe of the Silures’, overcoming the difficulties of the country as well as the courage of the enemy.",
         "Pennod 11: arweiniodd pryd tywyll a gwallt cyrliog y Silwriaid, a Sbaen yn gorwedd gyferbyn â hwy, i Tacitus feddwl bod Iberiaid wedi croesi drosodd a setlo yno gynt. Pennod 17: darostyngodd Julius Frontinus (‘Frontus’ yn yr argraffiad hwn) ‘the powerful and warlike tribe of the Silures’ drwy rym arfau, gan oresgyn anawsterau’r wlad yn ogystal â dewrder y gelyn.",
         _AGR),
    _src("isca", "Amgueddfa Cymru, Caerleon (2007)", "Amgueddfa Cymru, Caerllion (2007)",
         "Caerleon – City of the Legion", "Amgueddfa Cymru – Museum Wales, article, 9 May 2007",
         "Amgueddfa Cymru, erthygl, 9 Mai 2007",
         "The fortress at Caerleon, Isca, named after the River Usk, was founded in AD 74 or 75 by the Second Augustan Legion, in Britain since the invasion of AD 43, and was its headquarters for more than two hundred years; it covered about 50 acres, and over 5,000 soldiers lived in its barracks.",
         "Sefydlwyd y gaer yng Nghaerllion, Isca, a enwyd ar ôl Afon Wysg, yn 74 neu 75 OC gan yr Ail Leng Awgwstaidd, a fuasai ym Mhrydain er goresgyniad 43 OC, a bu’n bencadlys iddi am fwy na dau gan mlynedd; roedd yn ymestyn dros tua 50 erw, ac roedd dros 5,000 o filwyr yn byw yn ei barics.",
         _ISCA),
    _src("cwent", "Cadw, Caerwent Roman Town", "Cadw, Tref Rufeinig Caer-went",
         "Caerwent Roman Town", "Cadw, Welsh Government", "Cadw, Llywodraeth Cymru",
         "Caerwent, Venta Silurum, was founded about AD 75–80 as the market town of the Silures, who became Romanised after the conquest; its walls still stand up to 5 metres high; remains include a Romano-British temple, public baths, houses and a market-place on a grid plan; Llanmelin Wood hillfort is about 1.2 miles away.",
         "Sefydlwyd Caer-went, Venta Silurum, tua 75–80 OC fel tref farchnad y Silwriaid, a ddaeth yn Rhufeinig eu ffordd wedi’r goncwest; mae ei muriau’n dal i sefyll hyd at 5 metr o uchder; ymhlith yr olion mae teml Rufeinig-Brydeinig, baddonau cyhoeddus, tai a marchnadfa ar gynllun grid; mae bryngaer Coed Llanmelin tua 1.2 milltir i ffwrdd.",
         _CWENT),
    _src("forum", "Amgueddfa Cymru, Caerwent forum (2007)", "Amgueddfa Cymru, fforwm Caer-went (2007)",
         "The Grand Forum-basilica at Caerwent", "Amgueddfa Cymru – Museum Wales, article, 30 March 2007",
         "Amgueddfa Cymru, erthygl, 30 Mawrth 2007",
         "The forum-basilica at Caerwent was built in the earlier second century AD, with columns of local sandstone about 9 metres high and a basilica over 20 metres high; it was rebuilt in the late third century and stayed the centre of government until the 330s.",
         "Codwyd fforwm-basilica Caer-went yn gynnar yn yr ail ganrif OC, â cholofnau o dywodfaen lleol tua 9 metr o uchder a basilica dros 20 metr o uchder; fe’i hailadeiladwyd ddiwedd y drydedd ganrif a pharhaodd yn ganolfan llywodraeth hyd y 330au.",
         _FORUM),
    _src("rib", "RIB 311, Caerwent", "RIB 311, Caer-went",
         "RIB 311. Honorific inscription for Tiberius Claudius Paulinus", "Roman Inscriptions of Britain online",
         "Roman Inscriptions of Britain ar-lein",
         "Found at Caerwent in 1903, reused upside down as a base; set up for Tiberius Claudius Paulinus, legate of the Second Augustan Legion, proconsul of Narbonensis and imperial legate of Lugdunensis, ‘ex decreto ordinis respublica civitatis Silurum’, by decree of the council of the community of the Silures; dated shortly before AD 220.",
         "Cafwyd yng Nghaer-went yn 1903, wedi’i hailddefnyddio â’i phen i lawr fel sylfaen; codwyd i Tiberius Claudius Paulinus, cadlywydd yr Ail Leng Awgwstaidd, proconswl Narbonensis a chynrychiolydd yr ymerawdwr yn Lugdunensis, ‘ex decreto ordinis respublica civitatis Silurum’, drwy ddyfarniad cyngor cymuned y Silwriaid; dyddiedig ychydig cyn 220 OC.",
         _RIB),
    _src("llan", "Cadw, Llanmelin Wood Hillfort", "Cadw, Bryngaer Coed Llanmelin",
         "Llanmelin Wood Hillfort", "Cadw, Welsh Government", "Cadw, Llywodraeth Cymru",
         "One of the hillforts the Britons built before the Romans came; a main camp, an annexe of rectangular enclosures and an outpost in the woods; excavations found round houses of timber and mud, cattle, sheep and pigs, pottery, copper smelting and carved red deer antler; it seems to have been abandoned around AD 75, and its people may have moved down to Caerwent, founded about AD 75–80, the market town of the Silures.",
         "Un o’r bryngaerau a gododd y Brythoniaid cyn i’r Rhufeiniaid ddod; prif wersyll, atodiad o gaeau petryal a gwylfa yn y coed; cafodd cloddiadau dai crwn o bren a llaid, gwartheg, defaid a moch, crochenwaith, mwyndoddi copr a chorn carw coch wedi’i gerfio; mae’n debyg iddi gael ei gadael tua 75 OC, ac efallai i’w phobl symud i lawr i Gaer-went, a sefydlwyd tua 75–80 OC, tref farchnad y Silwriaid.",
         _LLAN),
    _src("fawr", "Cynon Valley Museum, Llyn Fawr hoard", "Amgueddfa Cwm Cynon, celc Llyn Fawr",
         "The Iron Age Llyn Fawr Hoard", "Robert Glare, Cynon Valley Museum, 20 November 2021",
         "Robert Glare, Amgueddfa Cwm Cynon, 20 Tachwedd 2021",
         "The hoard came to light when Llyn Fawr was deepened after a decision of 1909 to make it a reservoir; twenty-one objects of bronze and iron, among them two large bronze cauldrons of hammered sheet bronze held by bronze rivets, an early iron sword with parts of its bone handle, a spearhead, horse harness, chisels, axe heads and a sickle head of about 650 BC; 800–600 BC is called the Llyn Fawr Phase, the official name for the beginning of the Iron Age in Britain.",
         "Daeth y celc i’r golwg pan ddyfnhawyd Llyn Fawr wedi penderfyniad yn 1909 i’w wneud yn gronfa ddŵr; un ar hugain o wrthrychau efydd a haearn, yn eu plith ddau grochan efydd mawr o ddalennau efydd wedi’u morthwylio a’u dal â rhybedion efydd, cleddyf haearn cynnar â rhannau o’i garn asgwrn, pen gwaywffon, harnais ceffyl, cynion, pennau bwyeill a phen cryman o tua 650 CC; gelwir 800–600 CC yn Gyfnod Llyn Fawr, yr enw swyddogol ar ddechrau Oes yr Haearn ym Mhrydain.",
         _FAWR),
    _src("fawr2", "Fox and Hyde, Llyn Fawr (1939)", "Fox a Hyde, Llyn Fawr (1939)",
         "A Second Cauldron and an Iron Sword from the Llyn Fawr Hoard, Rhigos, Glamorganshire",
         "Cyril Fox and H. A. Hyde, The Antiquaries Journal 19 (4), October 1939, pp. 369–404",
         "Cyril Fox a H. A. Hyde, The Antiquaries Journal 19 (4), Hydref 1939, tt. 369–404",
         "The hoard of twenty-one objects of the time between bronze and iron came from a peaty mountain lake at Llyn Fawr, Rhigos, 1,200 feet up, found when the lake was drained for a reservoir; it was given to the National Museum of Wales by the Rhondda Urban District Council.",
         "Daeth y celc o un ar hugain o wrthrychau o’r cyfnod rhwng efydd a haearn o lyn mynydd mawnog yn Llyn Fawr, y Rhigos, 1,200 troedfedd i fyny, a gafwyd pan ddraeniwyd y llyn ar gyfer cronfa ddŵr; rhoddwyd ef i Amgueddfa Genedlaethol Cymru gan Gyngor Dosbarth Trefol y Rhondda.",
         _FAWR2),
    _src("lcb", "Current Archaeology, Llyn Cerrig Bach (2016)", "Current Archaeology, Llyn Cerrig Bach (2016)",
         "The riddle of the lake: Llyn Cerrig Bach and Iron Age Anglesey", "Chris Catling, Current Archaeology 273 (the-past.com), 6 October 2016",
         "Chris Catling, Current Archaeology 273 (the-past.com), 6 Hydref 2016",
         "Over several weeks in 1942 and 1943 peat was dredged from Llyn Cerrig Bach, a small lake on Anglesey, to steady the dunes by a wartime airfield; about 180 pieces of Iron Age and Roman metalwork came out, with animal bones: bronze swords, spears, a shield boss, bronze horns, cauldrons, gang chains, iron currency bars and chariot parts; a discovery of great importance for Iron Age Wales.",
         "Dros sawl wythnos yn 1942 a 1943 carthwyd mawn o Lyn Cerrig Bach, llyn bach ym Môn, i sefydlogi’r twyni ger maes awyr y rhyfel; daeth tua 180 o ddarnau o waith metel o Oes yr Haearn a chyfnod Rhufain allan, gydag esgyrn anifeiliaid: cleddyfau efydd, gwaywffyn, both tarian, cyrn efydd, crochanau, cadwyni caethweision, barrau arian haearn a rhannau o gerbydau rhyfel; darganfyddiad o bwys mawr i Gymru Oes yr Haearn.",
         _LCB),
])

TITLE = "The Langstone Hoard: a Feast of the Silures Laid in a Bog"
TITLE_CY = "Celc Langstone: Gwledd y Silwriaid a Osodwyd mewn Cors"

P_EN = [
    "Just before Christmas 2007, a man walking a wet field on the eastern edge of Newport with a metal detector found bronze in the ground. What came up had lain in the peat for nearly two thousand years: two bronze bowls and a bronze strainer, made in the generation when the legions of Rome were marching into the country of the Britons of Gwent. A few metres away lay something rarer still, a whole wooden tankard of yew, bound in bronze, that once went round a circle of drinkers hand to hand." + _c("bog", "tank", "rec1"),
    "This is the story of the Langstone hoard, of the people who made and used these lovely things, the Silures, and of why they may have laid them in a bog. I tell it from the reports of Amgueddfa Cymru – Museum Wales, which now keeps the finds for the nation, from the museum’s own catalogue, and from the Roman writer Tacitus, who knew the Silures as some of the hardest fighters Rome ever met in Britain." + _c("tac"),
    "|| What | Two bronze bowls, a bronze wine-strainer and a wooden tankard of yew bound in bronze",
    "|| When made | The bowls and strainer about 50 BC to AD 70; the tankard about AD 1 to 150",
    "|| Where | A low-lying field at Ford Farm, Langstone, on the eastern edge of Newport",
    "|| Found | By Craig Mills, metal detectorist, on 19 December 2007",
    "|| Now | Amgueddfa Cymru – Museum Wales: the bowls and strainer as treasure (2010), the tankard bought in 2008",
    "|| How we know | Archaeology: the finds and the museum’s dig; recorded: Tacitus",
    "!! lh-church",
    "## A Signal in a Wet Field",
    "Craig Mills had only been metal detecting for about nine months when he went out in December 2007 to a field near Langstone." + _c("stone") + " It is a low field of rough pasture, wet for much of the year." + _c("rec1") + " On 19 December his detector led him to the first of the bronze vessels, and before he was done he had found two bowls and a strainer." + _c("rec1", "bog"),
    "He did exactly what a good detectorist should. He reported the find, and the Portable Antiquities Scheme in Wales and Amgueddfa Cymru took it up as a possible treasure case." + _c("bog", "rect") + " Museum archaeologists came to the field and dug two small test pits to see how the things had lain in the ground." + _c("bog") + " What they learned was as precious as the bronze. The vessels had not been dropped or lost. They had been laid down with care in a layer of peat, between 0.3 and 0.7 metres below the grass, at the edge of what had once been a low bog or a shallow lake." + _c("bog", "rec1"),
    "And they had not been alone. About 12.8 metres from the bowls and the strainer lay a complete wooden tankard, kept whole by the wet peat that had wrapped it for two thousand years." + _c("rect", "tank") + " In the middle of that ancient bog, on an island of gravel, is the site of a Roman villa, already known to archaeologists." + _c("bog") + " The field at Langstone looks like nothing much today, but it was once a place that mattered.",
    "## Two Bowls and a Strainer",
    "The two bowls are a pair, one a little larger than the other, and the strainer fits both of them." + _c("bog") + " The larger is about 174 millimetres across the rim and the smaller about 164. Both are squat, with round bottoms, of the kind archaeologists call the Rose Ash type." + _c("rec1", "rec2") + " They were made by smiths who knew their metal well, and they were made to be seen and handled.",
    "Below the rim of each bowl is a cast bronze fitting, which archaeologists call an escutcheon, holding a ring so that the bowl could be hung up when it was not in use. On the larger bowl the fitting is decorated and set with insets of red glass, a bright touch of colour against the gold of new-polished bronze." + _c("rec1", "bog") + " The fitting on the smaller bowl has a moulded lip and is pierced for its ring." + _c("rec2") + " Both are made in the La Tène style, the curling, flowing art of the Iron Age Britons, which could turn every handle and mount into a small work of art." + _c("rec1", "rec2"),
    "The strainer is the most remarkable of the three. It is a round bronze bowl with a wide, flat brim and a ring for hanging." + _c("bog", "stone") + " Its base is pierced with a great many small round holes, and the holes are not set at random. They make a pattern: three trumpet-shaped zones turning around a three-legged triskele, the whirling sign loved by the craftsmen of Iron Age Britain." + _c("bog", "rec3") + " Pour wine or ale through it, and the drink ran through a pattern made as art. It stands 113 millimetres high, and nearly 180 millimetres across the brim." + _c("rec3"),
    "!! lh-bowl",
    "Until Langstone, strainers of this kind were thought to be Roman, made between about AD 75 and 150, after the conquest. The Langstone strainer changed that. Found with a set of Iron Age bowls, it shows that such strainers were being made and used a little earlier, probably between AD 40 and 70, while the Silures were still free and still fighting." + _c("bog") + " The bowls themselves belong to the Late Iron Age, between about 50 BC and AD 60." + _c("bog") + " These are the drinking things of free Britons, and the strainer shows that the Britons had the taste and the skill for such things before Rome ever ruled them.",
    "## The Tankard of Yew",
    "The tankard is rarer still. It is one of only six complete tankards of its kind that survive from Britain and Ireland, and one of two from Wales: the other is the Trawsfynydd tankard from Gwynedd, found about 1850 and also kept safe by peat." + _c("tank") + " Bronze tankard handles turn up quite often on their own; whole tankards, with their wood, almost never." + _c("tank"),
    "It was made with real skill. Six wooden staves were fitted together around a round base, like a little barrel, and the wood, looked at under a microscope, proved to be yew, a slow-growing tree chosen on purpose." + _c("tank") + " Two bands of bronze sheet go round the outside, and a cast bronze handle is fixed on with two pairs of rivets." + _c("tank") + " It stands about 150 millimetres high and nearly 160 across, and full to the brim it held nearly four pints of beer or cider." + _c("tank", "rect"),
    "!! lh-handle",
    "Its handle tells a story of its own. It is like a handle found at the Roman fort at Loughor, near Swansea, in a well that was filled in during the second century AD, and close study shows that the Langstone handle was itself a later replacement for an earlier one that is now missing." + _c("tank") + " The tankard was used, mended, and used again: a treasured thing, kept going for years. The museum dates it to the first or early second century AD, between about AD 1 and 150." + _c("tank"),
    "Saving it was a delicate task. Wood that has lain wet for two thousand years begins to shrink, crack and twist as soon as it dries out. The museum’s conservators replaced the water in the wood first with alcohol and then with ether, which evaporated and left the wood dry and whole, and they cleaned and steadied the bronze." + _c("tank") + " Thanks to them, the tankard can be seen today much as it was when it was last filled.",
    "## Drinking Together",
    "What were these things for? The bowls and strainer make a set for pouring and straining drink, and Amgueddfa Cymru suggests they may have been used for wine, the new fashion from the Mediterranean, though they may also have served for medicine or for holy rites." + _c("bog") + " The tankard was probably passed around a group, a shared cup from which friends and kin drank in turn." + _c("tank"),
    "I like to picture it: a round house of the Silures on a winter night, the fire burning, the bronze bowls shining in its light, the strainer catching the lees of the wine, and the yew tankard going round the circle. To share a cup is to share trust, and a set like this was made for sharing. These vessels are not the belongings of a poor people at the edge of the world. They speak of wealth, of tastes that reached as far as the Mediterranean, and of a love of fine things beautifully made.",
    "The Silures were not alone in this. Tankards were popular across western and southern Britain in the Late Iron Age and in Roman times, and bowls like the Langstone pair are known from south-west and south-east England, sometimes found in watery places or in graves, and fittings from a bowl of the same kind come from Llantilio Crossenny, also in Gwent." + _c("tank", "bog") + " The people of Langstone belonged to a wide world of Britons who feasted, traded and made beautiful things.",
    "## The Silures, the Hardest Foes of Rome",
    "The people who laid these things in the bog were the Silures, the Britons of south-east Wales. Under Rome their town was Caerwent, Venta Silurum, and Langstone lies in the heart of their country, between the fortress at Caerleon and the town at Caerwent." + _c("cwent", "llan"),
    "When the Roman army came west in the years after AD 47, the Silures met it head on." + _c("stone") + " Tacitus calls them ‘a naturally fierce people’, and tells how they trusted in the strength of Caratacus, the king who by many battles, some undecided and some won, had raised himself above all the other leaders of the Britons." + _c("tac"),
    "Even after Caratacus was taken, the Silures fought on. Tacitus tells of a legion under Manlius Valens defeated, of two auxiliary cohorts cut off, and of the Roman governor Ostorius, worn out by the struggle, dying ‘to the joy of the enemy’. The rumour ran that Ostorius had said the very name of the Silures should be blotted out." + _c("tac") + " It never was. Nearly two thousand years later we still speak it, and on the stones of Caerwent the Silures wrote it themselves.",
    "It took Rome about a generation to win, from AD 47 into the middle of the 70s." + _c("stone") + " Tacitus, in his life of Agricola, says it was the governor Julius Frontinus who at last subdued ‘the powerful and warlike tribe of the Silures’, overcoming the hard country as well as the courage of its people." + _c("agr") + " In the same book Tacitus wondered at their dark complexions and curly hair, and guessed that their forebears had come over from Spain." + _c("agr") + " Whatever the truth of that, he knew them as a people apart, and not to be taken lightly.",
    "!! lh-llanmelin",
    "Their strongholds stood on the hills of Gwent. Llanmelin, in the woods above Caerwent, is one of the hillforts the Britons built before the Romans came: a main camp, an annexe of square enclosures, and an outpost in the woods. Its people lived in round houses of timber and mud, kept cattle, sheep and pigs, smelted copper and carved red deer antler. Llanmelin seems to have been left around AD 75, and its people may have moved down the hill to the new town of Caerwent, little more than a mile away." + _c("llan", "cwent"),
    "## An Offering in a Time of War",
    "Why would anyone bury such precious things in a bog? Wet peat is a poor place to hide something you mean to fetch again. The care with which the Langstone vessels were laid, and the watery place chosen for them, point to an offering, a gift to the gods." + _c("bog", "stone"),
    "Amgueddfa Cymru suggests that the offering may have been made during the conflict between the Silures and the advancing Roman army in the middle of the first century AD." + _c("bog") + " It is a moving thought. With the legions on the march and the future dark, the people of this place may have given their finest drinking things to the powers of the waters, asking for help, for victory, or for peace. The museum also notes that these were all vessels for holding and straining drink, which suggests the place held a special meaning for the people who chose to bury their valued drinking gear there." + _c("tank"),
    "They were keeping a very old custom of their land. At the very start of the Iron Age, the people of the Glamorgan hills laid twenty-one objects of bronze and iron in the mountain lake of Llyn Fawr, above Rhigos, among them two great bronze cauldrons, an early iron sword, a spearhead, horse harness, chisels, axes and a sickle of about 650 BC." + _c("fawr", "fawr2") + " The find is so important that it gave its name to the beginning of the Iron Age in all Britain: the Llyn Fawr Phase, from about 800 to 600 BC." + _c("fawr"),
    "And far to the north, on Anglesey, the little lake of Llyn Cerrig Bach received some 180 pieces of fine metalwork in the Iron Age and Roman times: swords, spears, a shield boss, bronze horns, cauldrons, chariot fittings, iron currency bars and gang chains. They came to light in 1942 and 1943, when peat was dredged from the lake to steady the dunes beside a wartime airfield." + _c("lcb") + " From Llyn Fawr to Llyn Cerrig Bach to Langstone, the Britons of Wales gave their best to the waters, and the waters kept it safe for us.",
    "## Caerleon and Caerwent",
    "When the fighting ended, Rome built on the Silures’ doorstep. In AD 74 or 75 the Second Augustan Legion founded its fortress at Caerleon, called Isca after the River Usk, a few miles west of Langstone. It covered about 50 acres, and more than five thousand soldiers lived in its barracks. It would be the legion’s home for more than two hundred years." + _c("isca"),
    "!! lh-caerleon",
    "Yet the Silures were not swept away. Around AD 75 to 80 Caerwent, Venta Silurum, was founded as their own market town, with walls that still stand up to five metres high, a temple, public baths and houses laid out on a grid." + _c("cwent") + " In the early second century a great forum and basilica rose at its heart, with columns of local sandstone about nine metres tall, and it remained the seat of local government until the 330s." + _c("forum"),
    "The proudest proof of all was found at Caerwent in 1903. It is a stone of shortly before AD 220 in honour of Tiberius Claudius Paulinus, once commander of the Second Augustan Legion, and it was set up, in its own words, by decree of the council of the community of the Silures: respublica civitatis Silurum." + _c("rib") + " More than a century after the conquest, the Silures still had their council, their name and their town, and they ran their own affairs.",
    "!! lh-caerwent",
    "## Saved for Wales",
    "The tankard was judged not to be treasure under the Treasure Act 1996; HM Coroner for Gwent let it go, and Amgueddfa Cymru bought it on 6 June 2008." + _c("rect") + " The bowls and the strainer were declared treasure, and the museum acquired them on 20 May 2010." + _c("rec1", "rec2", "rec3") + " So the whole Langstone find, every piece of it, is kept together in Wales.",
    "Adam Gwilt, the curator of the Iron Age collections at the National Museum, said the find was ‘of great importance for Wales and the UK’." + _c("stone") + " He was right. The strainer moved the date of a whole kind of object back by a generation, the tankard is one of a handful left in these islands, and the dig in the field showed how and where the vessels were laid. In 2010 Adam Gwilt and a team that included Craig Mills himself wrote up the finds for the museum, a fine example of a finder and archaeologists working together." + _c("bog", "tank"),
    "Langstone is a busy place now, with houses and the traffic of the A48. But under one quiet field at Ford Farm lay the drinking set of a family of the Silures, laid down with care in a time of war. The bowls, the strainer and the tankard are in the national collection of Amgueddfa Cymru, kept for all of Wales." + _c("rec1", "rect") + " They show that long before Caerleon was built, the Britons of Gwent were a people of craft, wealth and pride, who drank from bronze and yew and stood up to Rome for a generation.",
    "## Reading More",
    "Amgueddfa Cymru’s two articles of 2010 by Adam Gwilt and his team, Bowls in the Bog: the Langstone Treasure Revealed and Ancient Drinking Culture: The Langstone Tankard, are free to read online, and so are the museum’s catalogue records of the four finds. For the Silures, read Tacitus, Annals, book 12, and Agricola, chapters 11 and 17. Cadw’s pages on Caerwent Roman Town and Llanmelin Wood Hillfort will guide a visit to the land of the Silures.",
]

P_CY = [
    "Ychydig cyn y Nadolig 2007, cafodd dyn a gerddai gae gwlyb ar ymyl ddwyreiniol Casnewydd â synhwyrydd metel efydd yn y ddaear. Bu’r hyn a ddaeth i fyny yn gorwedd yn y mawn am bron i ddwy fil o flynyddoedd: dwy ddysgl efydd a hidlydd efydd, a wnaed yn y genhedlaeth pan oedd llengoedd Rhufain yn gorymdeithio i mewn i wlad Brythoniaid Gwent. Ychydig fetrau i ffwrdd gorweddai rhywbeth prinnach fyth, tancard pren cyfan o ywen, wedi’i rwymo ag efydd, a fu unwaith yn mynd o law i law o amgylch cylch o yfwyr." + _c("bog", "tank", "rec1"),
    "Dyma hanes celc Langstone, hanes y bobl a wnaeth ac a ddefnyddiodd y pethau hyfryd hyn, y Silwriaid, a pham efallai y gosodasant hwy mewn cors. Rwy’n ei adrodd o adroddiadau Amgueddfa Cymru, sy’n cadw’r darganfyddiadau i’r genedl heddiw, o gatalog yr amgueddfa ei hun, ac o’r awdur Rhufeinig Tacitus, a adwaenai’r Silwriaid fel rhai o’r ymladdwyr caletaf a gyfarfu Rhufain erioed ym Mhrydain." + _c("tac"),
    "|| Beth | Dwy ddysgl efydd, hidlydd gwin efydd a thancard pren o ywen wedi’i rwymo ag efydd",
    "|| Pryd y’u gwnaed | Y dysglau a’r hidlydd tua 50 CC hyd 70 OC; y tancard tua 1 hyd 150 OC",
    "|| Ble | Cae isel yn Ford Farm, Langstone, ar ymyl ddwyreiniol Casnewydd",
    "|| Darganfuwyd | Gan Craig Mills, chwiliwr â synhwyrydd metel, ar 19 Rhagfyr 2007",
    "|| Heddiw | Amgueddfa Cymru: y dysglau a’r hidlydd fel trysor (2010), y tancard wedi’i brynu yn 2008",
    "|| Sut y gwyddom | Archaeoleg: y darganfyddiadau a chloddio’r amgueddfa; wedi’i gofnodi: Tacitus",
    "!! lh-church",
    "## Signal mewn Cae Gwlyb",
    "Dim ond ers tua naw mis y buasai Craig Mills yn chwilio â synhwyrydd metel pan aeth allan ym mis Rhagfyr 2007 i gae ger Langstone." + _c("stone") + " Cae isel o borfa arw ydyw, yn wlyb am ran helaeth o’r flwyddyn." + _c("rec1") + " Ar 19 Rhagfyr arweiniodd ei synhwyrydd ef at y cyntaf o’r llestri efydd, a chyn gorffen roedd wedi cael dwy ddysgl a hidlydd." + _c("rec1", "bog"),
    "Gwnaeth yn union yr hyn a ddylai chwiliwr da ei wneud. Rhoddodd wybod am y darganfyddiad, a chymerodd y Cynllun Henebion Cludadwy yng Nghymru ac Amgueddfa Cymru ef dan eu gofal fel achos trysor posibl." + _c("bog", "rect") + " Daeth archaeolegwyr yr amgueddfa i’r cae a chloddio dau bydew prawf bach i weld sut y gorweddai’r pethau yn y ddaear." + _c("bog") + " Roedd yr hyn a ddysgasant mor werthfawr â’r efydd. Nid oedd y llestri wedi’u gollwng na’u colli. Roeddent wedi’u gosod yn ofalus mewn haen o fawn, rhwng 0.3 a 0.7 metr dan y glaswellt, ar ymyl yr hyn a fu unwaith yn gors isel neu’n llyn bas." + _c("bog", "rec1"),
    "Ac nid oeddent ar eu pennau eu hunain. Tua 12.8 metr o’r dysglau a’r hidlydd gorweddai tancard pren cyflawn, wedi’i gadw’n gyfan gan y mawn gwlyb a’i lapiodd am ddwy fil o flynyddoedd." + _c("rect", "tank") + " Yng nghanol yr hen gors honno, ar ynys o raean, mae safle fila Rufeinig, a oedd eisoes yn hysbys i archaeolegwyr." + _c("bog") + " Nid yw’r cae yn Langstone yn edrych yn fawr o ddim heddiw, ond bu unwaith yn lle o bwys.",
    "## Dwy Ddysgl a Hidlydd",
    "Pâr yw’r ddwy ddysgl, un ychydig yn fwy na’r llall, ac mae’r hidlydd yn ffitio’r ddwy." + _c("bog") + " Mae’r fwyaf tua 174 milimetr ar draws yr ymyl a’r lleiaf tua 164. Mae’r ddwy yn isel, â gwaelodion crwn, o’r math a eilw archaeolegwyr yn fath Rose Ash." + _c("rec1", "rec2") + " Fe’u gwnaed gan ofaint a adwaenai eu metel yn dda, ac fe’u gwnaed i’w gweld a’u trin.",
    "Islaw ymyl pob dysgl mae ffitiad efydd bwrw, a eilw archaeolegwyr yn escutcheon, yn dal dolen fel y gellid crogi’r ddysgl pan nad oedd ar waith. Ar y ddysgl fwyaf mae’r ffitiad wedi’i addurno ac mae mewnosodiadau o wydr coch ynddo, cyffyrddiad llachar o liw yn erbyn aur yr efydd newydd ei loywi." + _c("rec1", "bog") + " Mae gan y ffitiad ar y ddysgl leiaf wefus fowldiedig ac mae wedi’i dyllu ar gyfer ei ddolen." + _c("rec2") + " Mae’r ddau wedi’u gwneud yn arddull La Tène, celfyddyd droellog, lifeiriol Brythoniaid Oes yr Haearn, a allai droi pob dolen a phob addurn yn waith celf bach." + _c("rec1", "rec2"),
    "Yr hidlydd yw’r rhyfeddaf o’r tri. Dysgl efydd gron ydyw â chantel llydan, gwastad a dolen i’w grogi." + _c("bog", "stone") + " Mae ei waelod wedi’i dyllu â llu o dyllau bach crwn, ac nid ar hap y gosodwyd y tyllau. Maent yn gwneud patrwm: tair rhan siâp utgorn yn troi o amgylch triscel tair coes, yr arwydd chwyrlïol a garai crefftwyr Prydain Oes yr Haearn." + _c("bog", "rec3") + " Arllwyswch win neu gwrw drwyddo, ac fe redai’r ddiod drwy batrwm a wnaed yn gelfyddyd. Saif 113 milimetr o uchder, a bron i 180 milimetr ar draws y cantel." + _c("rec3"),
    "!! lh-bowl",
    "Hyd at Langstone, credid mai Rhufeinig oedd hidlyddion o’r math hwn, a wnaed rhwng tua 75 a 150 OC, wedi’r goncwest. Newidiodd hidlydd Langstone hynny. Wedi’i gael gyda set o ddysglau Oes yr Haearn, mae’n dangos bod hidlyddion o’r fath yn cael eu gwneud a’u defnyddio ychydig yn gynharach, rhwng 40 a 70 OC yn ôl pob tebyg, tra oedd y Silwriaid yn rhydd o hyd ac yn dal i ymladd." + _c("bog") + " Perthyn y dysglau eu hunain i ddiwedd Oes yr Haearn, rhwng tua 50 CC a 60 OC." + _c("bog") + " Llestri yfed Brythoniaid rhydd yw’r rhain, ac mae’r hidlydd yn dangos bod gan y Brythoniaid y chwaeth a’r medr ar gyfer pethau o’r fath cyn i Rufain erioed eu rheoli.",
    "## Y Tancard Ywen",
    "Mae’r tancard yn brinnach fyth. Mae’n un o ddim ond chwe thancard cyflawn o’i fath sydd wedi goroesi o Brydain ac Iwerddon, ac yn un o ddau o Gymru: y llall yw tancard Trawsfynydd yng Ngwynedd, a gafwyd tua 1850 ac a gadwyd yn ddiogel gan fawn hefyd." + _c("tank") + " Daw dolenni tancard efydd i’r golwg yn eithaf aml ar eu pennau eu hunain; tancardiau cyfan, gyda’u pren, bron byth." + _c("tank"),
    "Fe’i gwnaed â medr gwirioneddol. Gosodwyd chwe estyllen bren ynghyd o amgylch gwaelod crwn, fel baril bach, a phrofodd y pren, o edrych arno dan ficrosgop, yn ywen, coeden sy’n tyfu’n araf ac a ddewiswyd yn fwriadol." + _c("tank") + " Mae dau fand o ddalen efydd yn mynd o amgylch y tu allan, ac mae dolen efydd fwrw wedi’i sicrhau â dau bâr o rybedion." + _c("tank") + " Saif tua 150 milimetr o uchder a bron i 160 ar draws, ac yn llawn i’r ymyl daliai bron i bedwar peint o gwrw neu seidr." + _c("tank", "rect"),
    "!! lh-handle",
    "Mae gan ei ddolen stori ei hun. Mae’n debyg i ddolen a gafwyd yn y gaer Rufeinig yng Nghasllwchwr, ger Abertawe, mewn ffynnon a lanwyd yn yr ail ganrif OC, ac mae astudiaeth fanwl yn dangos mai dolen ddiweddarach oedd dolen Langstone ei hun, yn lle un gynharach sydd bellach ar goll." + _c("tank") + " Defnyddiwyd y tancard, ei drwsio, a’i ddefnyddio eto: peth annwyl, a gadwyd ar waith am flynyddoedd. Mae’r amgueddfa’n ei ddyddio i’r ganrif gyntaf neu ddechrau’r ail ganrif OC, rhwng tua 1 a 150 OC." + _c("tank"),
    "Roedd ei achub yn dasg fregus. Mae pren a fu’n gorwedd yn wlyb am ddwy fil o flynyddoedd yn dechrau crebachu, cracio a chamu cyn gynted ag y mae’n sychu. Disodlodd cadwraethwyr yr amgueddfa y dŵr yn y pren yn gyntaf ag alcohol ac yna ag ether, a anweddodd gan adael y pren yn sych ac yn gyfan, a glanhau a sefydlogi’r efydd." + _c("tank") + " Diolch iddynt hwy, gellir gweld y tancard heddiw yn debyg iawn i’r hyn ydoedd pan lanwyd ef ddiwethaf.",
    "## Yfed Ynghyd",
    "I beth y defnyddid y pethau hyn? Mae’r dysglau a’r hidlydd yn set i arllwys a hidlo diod, ac mae Amgueddfa Cymru yn awgrymu y gallent fod wedi’u defnyddio ar gyfer gwin, y ffasiwn newydd o’r Môr Canoldir, er y gallent hefyd fod wedi gwasanaethu at feddyginiaeth neu at ddefodau sanctaidd." + _c("bog") + " Mae’n debyg y pasiwyd y tancard o amgylch criw, cwpan a rennid y câi ffrindiau a theulu yfed ohono bob yn ail." + _c("tank"),
    "Hoffaf ei ddychmygu: tŷ crwn y Silwriaid ar noson o aeaf, y tân yn llosgi, y dysglau efydd yn disgleirio yn ei olau, yr hidlydd yn dal gwaddod y gwin, a’r tancard ywen yn mynd o amgylch y cylch. Rhannu cwpan yw rhannu ymddiriedaeth, ac i’w rannu y gwnaed set fel hon. Nid eiddo pobl dlawd ar ymyl y byd yw’r llestri hyn. Soniant am gyfoeth, am chwaeth a gyrhaeddai cyn belled â’r Môr Canoldir, ac am gariad at bethau cain wedi’u gwneud yn hardd.",
    "Nid oedd y Silwriaid ar eu pennau eu hunain yn hyn. Roedd tancardiau’n boblogaidd ar draws gorllewin a de Prydain ar ddiwedd Oes yr Haearn ac yn oes Rhufain, ac mae dysglau fel pâr Langstone yn hysbys o dde-orllewin a de-ddwyrain Lloegr, weithiau mewn mannau dyfrllyd neu mewn beddau, a daw ffitiadau o ddysgl o’r un math o Landeilo Gresynni, yng Ngwent hefyd." + _c("tank", "bog") + " Perthynai pobl Langstone i fyd eang o Frythoniaid a wleddai, a fasnachai ac a wnâi bethau hardd.",
    "## Y Silwriaid, Gelynion Caletaf Rhufain",
    "Y Silwriaid, Brythoniaid de-ddwyrain Cymru, oedd y bobl a osododd y pethau hyn yn y gors. Dan Rufain eu tref oedd Caer-went, Venta Silurum, ac mae Langstone yng nghanol eu gwlad, rhwng y gaer yng Nghaerllion a’r dref yng Nghaer-went." + _c("cwent", "llan"),
    "Pan ddaeth y fyddin Rufeinig tua’r gorllewin yn y blynyddoedd wedi 47 OC, wynebodd y Silwriaid hi’n ddi-ofn." + _c("stone") + " Geilw Tacitus hwy yn bobl ffyrnig wrth natur, a dywed sut yr ymddiriedent yng nghryfder Caradog, y brenin a godasai ei hun, drwy lawer brwydr, rhai heb eu penderfynu a rhai wedi’u hennill, uwchlaw holl arweinwyr eraill y Brythoniaid." + _c("tac"),
    "Hyd yn oed wedi dal Caradog, ymladdodd y Silwriaid ymlaen. Sonia Tacitus am leng dan Manlius Valens a drechwyd, am ddwy fintai gynorthwyol a dorrwyd i ffwrdd, ac am y llywodraethwr Rhufeinig Ostorius, wedi blino’n lân gan yr ymdrech, yn marw ‘er llawenydd i’r gelyn’. Aeth y si ar led fod Ostorius wedi dweud y dylid dileu union enw’r Silwriaid." + _c("tac") + " Ni ddilëwyd mohono erioed. Bron i ddwy fil o flynyddoedd yn ddiweddarach rydym yn ei ddweud o hyd, ac ar feini Caer-went ysgrifennodd y Silwriaid ef eu hunain.",
    "Cymerodd tua chenhedlaeth i Rufain ennill, o 47 OC hyd ganol y 70au." + _c("stone") + " Dywed Tacitus, yn ei fuchedd Agricola, mai’r llywodraethwr Julius Frontinus a ddarostyngodd o’r diwedd lwyth nerthol a rhyfelgar y Silwriaid, gan oresgyn y wlad galed yn ogystal â dewrder ei phobl." + _c("agr") + " Yn yr un llyfr rhyfeddai Tacitus at eu pryd tywyll a’u gwallt cyrliog, a dyfalai fod eu hynafiaid wedi dod drosodd o Sbaen." + _c("agr") + " Beth bynnag oedd y gwir am hynny, adwaenai hwy fel pobl ar wahân, ac nid pobl i’w cymryd yn ysgafn.",
    "!! lh-llanmelin",
    "Safai eu cadarnleoedd ar fryniau Gwent. Mae Llanmelin, yn y coed uwchben Caer-went, yn un o’r bryngaerau a gododd y Brythoniaid cyn i’r Rhufeiniaid ddod: prif wersyll, atodiad o gaeau sgwâr, a gwylfa yn y coed. Roedd ei phobl yn byw mewn tai crwn o bren a llaid, yn cadw gwartheg, defaid a moch, yn mwyndoddi copr ac yn cerfio corn carw coch. Mae’n debyg i Lanmelin gael ei gadael tua 75 OC, ac efallai i’w phobl symud i lawr y bryn i dref newydd Caer-went, fawr mwy na milltir i ffwrdd." + _c("llan", "cwent"),
    "## Offrwm mewn Cyfnod o Ryfel",
    "Pam y claddai unrhyw un bethau mor werthfawr mewn cors? Lle gwael yw mawn gwlyb i guddio rhywbeth y bwriedir ei nôl eto. Mae’r gofal y gosodwyd llestri Langstone ag ef, a’r lle dyfrllyd a ddewiswyd iddynt, yn awgrymu offrwm, rhodd i’r duwiau." + _c("bog", "stone"),
    "Mae Amgueddfa Cymru yn awgrymu efallai i’r offrwm gael ei wneud yn ystod y gwrthdaro rhwng y Silwriaid a’r fyddin Rufeinig a oedd yn symud ymlaen yng nghanol y ganrif gyntaf OC." + _c("bog") + " Mae’n syniad sy’n cyffwrdd â rhywun. A’r llengoedd ar gerdded a’r dyfodol yn dywyll, efallai i bobl y lle hwn roi eu llestri yfed gorau i bwerau’r dyfroedd, gan ofyn am gymorth, am fuddugoliaeth, neu am heddwch. Noda’r amgueddfa hefyd mai llestri i ddal a hidlo diod oedd y rhain i gyd, sy’n awgrymu bod i’r lle ystyr arbennig i’r bobl a ddewisodd gladdu eu llestri yfed gwerthfawr yno." + _c("tank"),
    "Roeddent yn cadw hen arfer iawn yn eu gwlad. Ar union ddechrau Oes yr Haearn, gosododd pobl bryniau Morgannwg un ar hugain o wrthrychau efydd a haearn yn llyn mynydd Llyn Fawr, uwchben y Rhigos, yn eu plith ddau grochan efydd mawr, cleddyf haearn cynnar, pen gwaywffon, harnais ceffyl, cynion, bwyeill a chryman o tua 650 CC." + _c("fawr", "fawr2") + " Mae’r darganfyddiad mor bwysig fel y rhoddodd ei enw i ddechrau Oes yr Haearn ym Mhrydain gyfan: Cyfnod Llyn Fawr, o tua 800 hyd 600 CC." + _c("fawr"),
    "Ac ymhell i’r gogledd, ym Môn, derbyniodd llyn bach Llyn Cerrig Bach ryw 180 o ddarnau o waith metel cain yn Oes yr Haearn ac oes Rhufain: cleddyfau, gwaywffyn, both tarian, cyrn efydd, crochanau, ffitiadau cerbydau rhyfel, barrau arian haearn a chadwyni caethweision. Daethant i’r golwg yn 1942 a 1943, pan garthwyd mawn o’r llyn i sefydlogi’r twyni wrth ymyl maes awyr y rhyfel." + _c("lcb") + " O Lyn Fawr i Lyn Cerrig Bach i Langstone, rhoddodd Brythoniaid Cymru eu gorau i’r dyfroedd, a chadwodd y dyfroedd ef yn ddiogel i ni.",
    "## Caerllion a Chaer-went",
    "Pan ddaeth yr ymladd i ben, adeiladodd Rhufain ar stepen drws y Silwriaid. Yn 74 neu 75 OC sefydlodd yr Ail Leng Awgwstaidd ei chaer yng Nghaerllion, a elwid yn Isca ar ôl Afon Wysg, ychydig filltiroedd i’r gorllewin o Langstone. Ymestynnai dros tua 50 erw, ac roedd mwy na phum mil o filwyr yn byw yn ei barics. Hi fyddai cartref y lleng am fwy na dau gan mlynedd." + _c("isca"),
    "!! lh-caerleon",
    "Eto ni sgubwyd y Silwriaid ymaith. Tua 75 hyd 80 OC sefydlwyd Caer-went, Venta Silurum, yn dref farchnad iddynt hwy eu hunain, â muriau sy’n dal i sefyll hyd at bum metr o uchder, teml, baddonau cyhoeddus a thai wedi’u gosod ar grid." + _c("cwent") + " Ar ddechrau’r ail ganrif cododd fforwm a basilica mawr yn ei chanol, â cholofnau o dywodfaen lleol tua naw metr o uchder, a pharhaodd yn sedd llywodraeth leol hyd y 330au." + _c("forum"),
    "Cafwyd y prawf balchaf oll yng Nghaer-went yn 1903. Carreg ydyw o ychydig cyn 220 OC er anrhydedd i Tiberius Claudius Paulinus, a fu unwaith yn gadlywydd yr Ail Leng Awgwstaidd, ac fe’i codwyd, yn ei geiriau ei hun, drwy ddyfarniad cyngor cymuned y Silwriaid: respublica civitatis Silurum." + _c("rib") + " Fwy na chanrif wedi’r goncwest, roedd gan y Silwriaid eu cyngor, eu henw a’u tref o hyd, ac roeddent yn rhedeg eu materion eu hunain.",
    "!! lh-caerwent",
    "## Wedi’i Achub i Gymru",
    "Barnwyd nad oedd y tancard yn drysor dan Ddeddf Trysor 1996; ymwrthododd Crwner EF Gwent ag ef, a phrynodd Amgueddfa Cymru ef ar 6 Mehefin 2008." + _c("rect") + " Cyhoeddwyd y dysglau a’r hidlydd yn drysor, a chaffaelodd yr amgueddfa hwy ar 20 Mai 2010." + _c("rec1", "rec2", "rec3") + " Felly cedwir darganfyddiad Langstone cyfan, pob darn ohono, ynghyd yng Nghymru.",
    "Dywedodd Adam Gwilt, curadur casgliadau Oes yr Haearn yr Amgueddfa Genedlaethol, fod y darganfyddiad ‘o bwys mawr i Gymru a’r Deyrnas Unedig’." + _c("stone") + " Roedd yn llygad ei le. Symudodd yr hidlydd ddyddiad math cyfan o wrthrych yn ôl genhedlaeth, mae’r tancard yn un o lond llaw sydd ar ôl yn yr ynysoedd hyn, a dangosodd y cloddio yn y cae sut a ble y gosodwyd y llestri. Yn 2010 ysgrifennodd Adam Gwilt a thîm a oedd yn cynnwys Craig Mills ei hun hanes y darganfyddiadau i’r amgueddfa, enghraifft wych o ddarganfyddwr ac archaeolegwyr yn cydweithio." + _c("bog", "tank"),
    "Mae Langstone yn lle prysur heddiw, â thai a thraffig yr A48. Ond dan un cae tawel yn Ford Farm gorweddai set yfed teulu o’r Silwriaid, wedi’i gosod yn ofalus mewn cyfnod o ryfel. Mae’r dysglau, yr hidlydd a’r tancard yng nghasgliad cenedlaethol Amgueddfa Cymru, wedi’u cadw i Gymru gyfan." + _c("rec1", "rect") + " Dangosant fod Brythoniaid Gwent, ymhell cyn codi Caerllion, yn bobl o grefft, cyfoeth a balchder, a yfai o efydd ac ywen ac a safodd yn erbyn Rhufain am genhedlaeth.",
    "## Darllen Rhagor",
    "Mae dwy erthygl Amgueddfa Cymru o 2010 gan Adam Gwilt a’i dîm, Bowls in the Bog: the Langstone Treasure Revealed ac Ancient Drinking Culture: The Langstone Tankard (yn Gymraeg: Dysglau yn y Gors a Diwylliant Yfed Hynafol), i’w darllen am ddim ar-lein, ac felly hefyd gofnodion catalog yr amgueddfa am y pedwar darganfyddiad. Am y Silwriaid, darllenwch Tacitus, yr Annals, llyfr 12, ac Agricola, penodau 11 a 17. Bydd tudalennau Cadw am Dref Rufeinig Caer-went a Bryngaer Coed Llanmelin yn arwain ymweliad â gwlad y Silwriaid.",
]

STORY = dict(id="langstone-hoard", era="britons", art="book", mins=11, figs=FIGS,
  people=["caratacus"],
  places=["caerleon", "caerwent", "llanmelin", "cerrigbach"],
  links=[("place-caerwent.html", "Caerwent", "Caer-went"),
         ("place-caerleon.html", "Caerleon", "Caerllion"),
         ("place-llanmelin.html", "Llanmelin Hillfort", "Bryngaer Llanmelin"),
         ("place-cerrigbach.html", "Llyn Cerrig Bach", "Llyn Cerrig Bach"),
         ("town-newport.html", "Newport", "Casnewydd"),
         ("town-caerleon.html", "Caerleon", "Caerllion"),
         ("town-caerwent.html", "Caerwent", "Caer-went")],
  en=TITLE, cy=TITLE_CY,
  sumEn="Just before Christmas 2007 a metal detectorist at Langstone, on the edge of Newport, found two bronze bowls and a bronze wine-strainer laid with care in a bog by the Silures, and a whole yew tankard beside them: the drinking set of a free people of Gwent, perhaps offered to the waters while Rome marched on their land.",
  sumCy="Ychydig cyn y Nadolig 2007 cafodd chwiliwr â synhwyrydd metel yn Langstone, ar ymyl Casnewydd, ddwy ddysgl efydd a hidlydd gwin efydd a osodwyd yn ofalus mewn cors gan y Silwriaid, a thancard ywen cyfan wrth eu hymyl: set yfed pobl rydd Gwent, a offrymwyd i’r dyfroedd efallai tra oedd Rhufain yn gorymdeithio ar eu tir.",
  pEn=P_EN, pCy=P_CY)

WIRE = {
    "langstone-hoard": dict(cy_slug="celc-langstone", picture="c:Langstone Church - geograph.org.uk - 1449688.jpg",
        related=["wales-against-rome", "caradog", "wealth-of-the-west", "druids"],
        subjects=["britons"], dwb=[],
        refs=[(_W, "Adam Gwilt and team, Amgueddfa Cymru", "Bowls in the Bog: the Langstone Treasure Revealed", "article, 2010",
               "The bowls, the strainer and the dig in the field.", "Y dysglau, yr hidlydd a’r cloddio yn y cae.", _BOG),
              (_W, "Adam Gwilt and team, Amgueddfa Cymru", "Ancient Drinking Culture: The Langstone Tankard", "article, 2010",
               "The yew tankard, its making and its saving.", "Y tancard ywen, ei wneuthuriad a’i achub.", _TANK),
              (_W, "Tacitus", "The Annals, Book XII", "trans. Church and Brodribb",
               "The Silures against Rome.", "Y Silwriaid yn erbyn Rhufain.", _TAC),
              (_W, "Cadw", "Caerwent Roman Town", "Welsh Government",
               "The town of the Silures.", "Tref y Silwriaid.", _CWENT),
              (_W, "Chris Catling", "The riddle of the lake: Llyn Cerrig Bach and Iron Age Anglesey", "Current Archaeology, 2016",
               "Another Iron Age offering to the waters of Wales.", "Offrwm arall o Oes yr Haearn i ddyfroedd Cymru.", _LCB)]),
}
