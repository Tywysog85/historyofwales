"""Caer Wrgan and Boverton (Trebeferad), Llanilltud Fawr, Llantwit Major: the ten-minute page for "The Royal Palaces of
Wales" (30 November 2026). Same format as src/place_long.py; the place id is "caerwrgan", so the page is
place-caerwrgan.html. It also answers the question: was there a stone palace for a king in south Wales after the Romans?

New sources, prefix cwg- (all read 30 Nov 2026): Samuel Lewis, A Topographical Dictionary of Wales (1849), Lantwit-Major
(British History Online); the Iolo Manuscripts (1848), chapters 1 and 2 of the history texts (the site's own copy in
src/library_texts/iolo-manuscripts.json, scan on archive.org); "Roman Britain in 1938", Journal of Roman Studies 29
(1939), the record of V. E. Nash-Williams's 1938 work at the villa (Cambridge Core first page); People's Collection
Wales on the Ely villa; J. E. Lloyd, A History of Wales (1911), vol. I, pp. 83 (archive.org).
Older keys reused: g08-coflein-caermead, g08-sal-foxmosaic, sic-lewis-church, g50-dwb-iestyn, g50-lloyd2-iestyn.
House rules (EDITORIAL.md): kings are kings (Lewis's "reguli" given as kings); the Iolo Manuscripts told proudly in
their own words; Arthur named as Lewis names him, a king; never "Celts"."""
from person_long_common import src

LONG, CITES = {}, {}

CITES["cwg-lewis-lantwit"] = src(
    "Lewis, Topographical Dictionary", "Lewis, Topographical Dictionary",
    "Lantwit-Major, or Llanilltydvawr: Caer-Wrgan, Boverton and the manor, in A Topographical Dictionary of Wales",
    "Samuel Lewis, London, 1849; British History Online", "Samuel Lewis, Llundain, 1849; British History Online",
    "The place was ‘originally called by the Welsh Caer-Wrgan’ and appears to have been inhabited from a very remote "
    "period; modern writers placed the Roman station Bovium at the village of Boverton, on the road between Isca "
    "(Caerleon) and Nidum (Neath), with a Roman road traced towards Roman camps near the village; Germanus ‘is supposed "
    "to have been hospitably entertained at Boverton, where the native reguli continued to reside occasionally till the "
    "overthrow of their power by Robert Fitz-Hamon’, and he set up the school at Lantwit, ‘then called Caer-Wrgan’, "
    "greatly helped by the king of the country; it was endowed by Meuric, Arthur and Morgan, successive reguli of this "
    "part of Wales; Boverton, though smaller than Lantwit, was ‘the seat of the ancient reguli of this portion of the "
    "principality’ and the principal place before the schools of Illtud, held the precedence in all ancient documents, "
    "and gave its name to the manor, still styled in the court rolls the ‘Lordship of Boviarton and Lantwit’; after the "
    "Norman conquest the manor was held by Robert FitzHamon and passed to the lords of Glamorgan; the advowson ‘belonged "
    "to Iestyn ab Gwrgan’ and was seized with the rest of his property by FitzHamon, and given by Robert Fitz-Henry to "
    "Tewkesbury; silver Roman coins of Nero, Vespasian, Domitian, Nerva, Trajan, Hadrian and Antoninus Pius were found in "
    "November 1798 near Eglwys Brewis, near Boverton, and Roman coins and skeletons in many gardens at Boverton; two "
    "camps stand on the cliffs about a mile and a half from Boverton, one called the ‘Castle Ditches’; the soil of the parish is, ‘for richness and fertility, almost unequalled in any part of South Wales’.",
    "‘Caer-Wrgan’ oedd enw cyntaf y Cymry ar y lle, ac ymddengys fod pobl yn byw yno o gyfnod pell iawn; gosodai "
    "awduron diweddar orsaf Rufeinig Bovium ym mhentref Trebeferad, ar y ffordd rhwng Isca (Caerllion) a Nidum (Castell-"
    "nedd), gyda ffordd Rufeinig wedi’i holrhain at wersylloedd Rhufeinig ger y pentref; ‘tybir i Garmon gael croeso yn "
    "Nhrebeferad, lle parhaodd y brenhinoedd brodorol i fyw o bryd i’w gilydd hyd nes i Robert Fitz-Hamon ddymchwel eu "
    "grym’, a sefydlodd yr ysgol yn Llanilltud, ‘a elwid bryd hynny yn Gaer-Wrgan’, gyda chymorth mawr brenin y wlad; fe’i "
    "gwaddolwyd gan Feurig, Arthur a Morgan, brenhinoedd y rhan hon o Gymru y naill ar ôl y llall; er bod Trebeferad yn "
    "llai na Llanilltud, hi oedd ‘sedd hen frenhinoedd y rhan hon o’r dywysogaeth’ a’r prif le cyn ysgolion Illtud, cafodd "
    "y flaenoriaeth ym mhob hen ddogfen, a rhoddodd ei henw i’r faenor, a elwir hyd heddiw yn rholiau’r llys yn ‘Arglwyddiaeth "
    "Boviarton a Llanilltud’; wedi’r goresgyniad Normanaidd daliwyd y faenor gan Robert FitzHamon ac aeth i arglwyddi "
    "Morgannwg; roedd yr hawl i benodi i’r eglwys ‘yn eiddo i Iestyn ab Gwrgan’ ac fe’i cipiwyd gyda gweddill ei eiddo gan "
    "FitzHamon, a’i rhoi gan Robert Fitz-Henry i Tewkesbury; cafwyd darnau arian Rhufeinig o Nero, Vespasian, Domitian, "
    "Nerva, Trajan, Hadrian ac Antoninus Pius ym mis Tachwedd 1798 ger Eglwys Brewys, ger Trebeferad, a darnau arian "
    "Rhufeinig ac ysgerbydau mewn llawer gardd yn Nhrebeferad; saif dau wersyll ar y clogwyni tua milltir a hanner o "
    "Drebeferad, a gelwir un ohonynt yn ‘Castle Ditches’; mae pridd y plwyf, ‘o ran cyfoeth a ffrwythlondeb, bron yn ddigymar mewn unrhyw ran o Dde Cymru’.",
    url="https://www.british-history.ac.uk/topographical-dict/wales/pp459-473")

CITES["cwg-iolo-kings"] = src(
    "Iolo Manuscripts, 1848", "Llawysgrifau Iolo, 1848",
    "Iolo Manuscripts: the genealogy of Iestyn ab Gwrgan and the kings of Glamorgan, with Taliesin Williams’s notes",
    "From the collection of Edward Williams (Iolo Morganwg), edited and translated by Taliesin Williams (ab Iolo); "
    "Llandovery, Welsh MSS. Society, 1848",
    "O gasgliad Edward Williams (Iolo Morganwg), golygwyd a chyfieithwyd gan Taliesin Williams (ab Iolo); "
    "Llanymddyfri, Cymdeithas y Llawysgrifau Cymreig, 1848",
    "The roll of the kings of Glamorgan: Gwrgan the Freckled, son of Arthfael, ‘a puissant sovereign’, who made a law "
    "that no man should bear a shield but only a sword and bow; his son Meirchion built many towns, divided the country "
    "into cantreds and set up rules for learning; Meirchion’s son Meyryg, ‘a brave far-famed king’, drove out the Irish "
    "raiders and was killed by an Irishman hidden in a wood, since called Ystrad Meyryg; ‘He built a palace at a place "
    "called Boverton, which has ever since been considered one of the chief royal residences of the country’ (in the "
    "Cymraeg, ‘efe a wnaeth Lys yn y lle a elwir Tref Beferad’); a note on the Samson pillar says the ancient princes of "
    "the country were generally buried at Lantwit, ‘their chief residence being at Boverton in the same parish’; after "
    "the Norman conquest Sir Robert FitzHamon kept for himself Iestyn’s share, the sovereignty of Glamorgan, with the "
    "manors of Boverton and Lantwit Major, which served ‘the splendid mansion that he had at Boverton, where he usually "
    "resided and held his courts in summer’; Richard, Earl of Clare and Gloucester, lord of all Glamorgan, was born at "
    "Boverton.",
    "Rhestr brenhinoedd Morgannwg: Gwrgan Frych ab Arthfael, ‘brenin nerthol’, a wnaeth gyfraith na ddygai neb darian, "
    "dim ond cleddyf a bwa; adeiladodd ei fab Meirchion lawer o drefi, rhannodd y wlad yn gantrefi a gosododd reolau i "
    "ddysg; roedd Meyryg ab Meirchion yn ‘frenin gwych a chlodfawr’, a yrrodd yr herwyr Gwyddelig ymaith ac a laddwyd gan "
    "Wyddel a fu’n cuddio yn y coed, yn y lle a elwir Ystrad Meyryg; ‘efe a wnaeth Lys yn y lle a elwir Tref Beferad, a’r "
    "lle a fu fyth wedyn yn un o Brif lysoedd y wlad’; dywed nodyn ar biler Samson mai yn Llanilltud y cleddid hen "
    "dywysogion y wlad gan amlaf, ‘a’u prif breswylfa yn Nhrebeferad yn yr un plwyf’; wedi’r goresgyniad Normanaidd "
    "cadwodd Syr Robert FitzHamon ran Iestyn iddo’i hun, sef pennaduriaeth a brenhiniaeth Morgannwg, gyda maenorau "
    "Trebeferad a Llanilltud Fawr, at ‘blasdy gwych oedd gantho yn nhref Beferad lle arferai aros yn yr haf a chynnal yno "
    "ei lys’; ganed Rhisiart, Iarll Clare a Chaerloyw, arglwydd Morgannwg gyfan, yn Nhrebeferad.",
    url="https://archive.org/details/iolomanuscriptss00will")

CITES["cwg-iolo-courts"] = src(
    "Iolo Manuscripts, 1848", "Llawysgrifau Iolo, 1848",
    "Iolo Manuscripts: Glywysyg, Iestyn’s lands, the Four Principal Courts of Glamorgan, and the history of Glamorgan",
    "From the collection of Edward Williams (Iolo Morganwg), edited and translated by Taliesin Williams (ab Iolo); "
    "Llandovery, Welsh MSS. Society, 1848",
    "O gasgliad Edward Williams (Iolo Morganwg), golygwyd a chyfieithwyd gan Taliesin Williams (ab Iolo); "
    "Llanymddyfri, Cymdeithas y Llawysgrifau Cymreig, 1848",
    "‘The Four Principal Courts of Glamorgan’: 1. Caerlleon upon Usk; 2. Cardiff, ‘where Iestyn, the son of Gwrgan, "
    "built a new castle, with strong fortifications’; 3. Boverton; 4. the Castle of Dunraven; in 1070 Caradog ap Gruffudd "
    "came with Norman help against Maredudd ab Owain, king of South Wales, supported by Iestyn ap Gwrgan with the men of "
    "Glamorgan, and Maredudd was slain on the Rhymney; Caradog died soon after, ‘and his son Rhydderch ruled in "
    "succession; his court being at Boverton’ (‘ai Lys oedd yn Nhref Beferad’); in 1216 Isabella, daughter of William, "
    "Earl of Gloucester, kept King John in disguise for half a year at Boverton Place.",
    "‘Pedwar Prif Lys Morgannwg’: 1. Caerllion ar Wysg; 2. Caerdydd, ‘lle gwnaeth Iestyn ab Gwrgan gastell newydd â "
    "chadernid mawr’; 3. Trebeferad; 4. Castell Dwnrhefn; yn 1070 daeth Caradog ap Gruffudd gyda chymorth Normaniaid yn "
    "erbyn Maredudd ab Owain, brenin y De, gyda Iestyn ab Gwrgan a gwŷr Morgannwg o’i blaid, a lladdwyd Maredudd ar lan "
    "Rhymni; bu Caradog farw’n fuan wedyn, ‘ai fab Rhydderch ab Caradoc a wladychodd ar ei ol ai Lys oedd yn Nhref "
    "Beferad’; yn 1216 cadwodd Isabella, merch William, Iarll Caerloyw, y Brenin John mewn cuddwisg am hanner blwyddyn ym "
    "Mhlas Trebeferad.",
    url="https://archive.org/details/iolomanuscriptss00will")

CITES["cwg-jrs-1938"] = src(
    "Journal of Roman Studies, 1939", "Journal of Roman Studies, 1939",
    "Roman Britain in 1938: Llantwit Major villa (Journal of Roman Studies, vol. 29, 1939)",
    "Journal of Roman Studies, Cambridge University Press, reporting the work of V. E. Nash-Williams",
    "Journal of Roman Studies, Gwasg Prifysgol Caergrawnt, yn adrodd gwaith V. E. Nash-Williams",
    "The house, partly dug in 1888, was found by trial cuttings to cover about 2 acres, in a roughly square enclosure "
    "about 300 feet a side, with the main buildings on the north, south and west and outbuildings on the east; in its "
    "last stage it was a winged-corridor house, its main range on the west; a front colonnade of imported freestone "
    "faced a cobbled courtyard; walls of local limestone and sandstone stood up to 6 feet high and were decorated with "
    "coloured plaster; two rooms of the north wing were cleared and much of their geometric pavement survived; a "
    "massively built outbuilding 80 by 26 feet stood inside a ditch; a hypocaust in the west range was filled with refuse "
    "after long use and a small iron-smelting furnace was later built over it; three or four more skeletons lay in rough "
    "cists cut into the pavement or through the walls, buried after the house was no longer lived in.",
    "Cafwyd drwy ffosydd prawf fod y tŷ, a gloddiwyd yn rhannol yn 1888, yn ymestyn dros tua 2 erw, mewn lloc tua 300 "
    "troedfedd sgwâr, gyda’r prif adeiladau i’r gogledd, y de a’r gorllewin a thai allan i’r dwyrain; yn ei gyfnod olaf "
    "roedd yn dŷ coridor ag adenydd, a’i brif res i’r gorllewin; wynebai colonâd o garreg nadd a fewnforiwyd gwrt "
    "coblog; safai muriau o galchfaen a thywodfaen lleol hyd at 6 troedfedd o uchder, wedi’u haddurno â phlastr lliw; "
    "cliriwyd dwy ystafell yn yr adain ogleddol a goroesodd llawer o’u palmant geometrig; safai tŷ allan cadarn 80 wrth "
    "26 troedfedd y tu mewn i ffos; llanwyd hypocawst yn y rhes orllewinol â sbwriel wedi defnydd hir, a chodwyd ffwrnais "
    "fechan i doddi haearn drosto yn ddiweddarach; gorweddai tri neu bedwar ysgerbwd arall mewn cistiau garw wedi’u torri i’r "
    "palmant neu drwy’r muriau, a gladdwyd wedi i’r tŷ beidio â bod yn gartref.",
    url="https://www.cambridge.org/core/journals/journal-of-roman-studies/article/roman-britain-in-1938/78455CE89D8110B24E139011C8570475")

CITES["cwg-pcw-ely"] = src(
    "People’s Collection Wales", "Casgliad y Werin Cymru",
    "Ely Roman villa",
    "People’s Collection Wales; uploaded by the CAER Heritage Project, record by RCAHMW",
    "Casgliad y Werin Cymru; uwchlwythwyd gan Brosiect Treftadaeth CAER, cofnod gan CBHC",
    "In 1887–88 John Storrie, Curator of Cardiff Museum, led a small excavation for the Cardiff Naturalists’ Society "
    "and found wall foundations some 2 m deep, mosaic floors and coloured wall plaster, and concluded that this was a "
    "large, richly furnished Roman house or villa; in the 1920s Mortimer Wheeler dug the site more thoroughly, finding "
    "a bath house added to the villa, traces of iron working, a burial, amphorae, fine pottery and window glass; he "
    "dated the building to about AD 120 and its use to about AD 325; a Cardiff University geophysical survey later "
    "found banks and ditches, perhaps of an earlier Iron Age settlement, and a line that may be a Roman road towards "
    "Ely Bridge.",
    "Yn 1887–88 arweiniodd John Storrie, Curadur Amgueddfa Caerdydd, gloddiad bychan ar ran Cymdeithas Naturiaethwyr "
    "Caerdydd a chafodd sylfeini muriau tua 2 m o ddyfnder, lloriau mosaig a phlastr lliw ar y muriau, a daeth i’r "
    "casgliad mai tŷ neu fila Rufeinig fawr, wedi’i dodrefnu’n gyfoethog, oedd yma; yn yr 1920au cloddiodd Mortimer "
    "Wheeler y safle’n llawnach, a chael baddondy a ychwanegwyd at y fila, olion gwaith haearn, claddedigaeth, amfforâu, "
    "crochenwaith cain a gwydr ffenestr; dyddiodd yr adeilad i tua 120 OC a’i ddefnydd hyd tua 325 OC; cafodd arolwg "
    "geoffisegol gan Brifysgol Caerdydd gloddiau a ffosydd, efallai o anheddiad cynharach o Oes yr Haearn, a llinell a "
    "allai fod yn ffordd Rufeinig tua Phont Trelái.",
    url="https://www.peoplescollection.wales/node/382921")

CITES["cwg-lloyd-villas"] = src(
    "Lloyd, History of Wales", "Lloyd, History of Wales",
    "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. I, chapter III, p. 83",
    "J. E. Lloyd, London, Longmans, Green, 1911; Internet Archive full text",
    "J. E. Lloyd, Llundain, Longmans, Green, 1911; testun llawn yr Internet Archive",
    "The ‘villa’ or Roman country house, a feature of the orderly south-east of the province, is notable by its absence "
    "in Wales, ‘save in the district nearest Caerleon’; the foundations of what seems to have been a villa were dug up at "
    "Llanfrynach in Brecknockshire at the end of the eighteenth century, and ‘the discovery of a villa at Llantwit Major "
    "was also recorded in 1888’.",
    "Mae’r ‘fila’, neu dŷ gwledig Rhufeinig, un o nodweddion de-ddwyrain trefnus y dalaith, yn amlwg yn ei absenoldeb yng "
    "Nghymru, ‘ac eithrio’r ardal agosaf at Gaerllion’; codwyd sylfeini’r hyn a ymddengys yn fila yn Llanfrynach, "
    "Brycheiniog, ar ddiwedd y ddeunawfed ganrif, a ‘chofnodwyd darganfod fila yn Llanilltud Fawr hefyd yn 1888’.",
    url="https://archive.org/stream/historyofwalesfr01lloyuoft/historyofwalesfr01lloyuoft_djvu.txt")

LONG["caerwrgan"] = dict(
    en=[
        "On the edge of Llanilltud Fawr, Llantwit Major, in the Vale of Glamorgan, two old names lie side by side. The "
        "first is Caer Wrgan, which Samuel Lewis gave in 1849 as the name the Cymry (the Welsh) first gave to the place, "
        "before it was the llan of Illtud. The second is Trebeferad, Boverton, the little village beside it, which the "
        "old writers called the seat of the kings of this part of Wales.[[cite:cwg-lewis-lantwit]] Between them, in a "
        "field called Caermead, lie the walls of the largest Roman villa in Glamorgan.[[cite:g08-coflein-caermead]]",
        "|| The villa | Caermead, the largest Roman villa in Glamorgan, lived in from the 2nd to the 4th century AD[[cite:g08-coflein-caermead]]",
        "|| Excavated | 1887–88 by John Storrie; 1938–39 and 1948 by V. E. Nash-Williams[[cite:g08-coflein-caermead]]",
        "|| The llys | Trebeferad, Boverton, ‘one of the chief royal residences of the country’[[cite:cwg-iolo-kings]]",
        "|| Last Welsh king | Iestyn ap Gwrgant, whose lands and church were taken by about 1093[[cite:cwg-lewis-lantwit,g50-lloyd2-iestyn]]",
        "## Was There a Stone Palace?",
        "People often ask whether a king in south Wales ever lived in a palace of stone, before or after the Romans. The "
        "plain answer starts here. The grandest stone houses that this land had seen were the Roman villas, and they were "
        "few. J. E. Lloyd, the great historian of early Wales, wrote in 1911 that the villa, the Roman country house, was "
        "hardly to be found in Wales, ‘save in the district nearest Caerleon’, and the one he could name in Glamorgan was "
        "the villa at Llantwit Major, first recorded in 1888.[[cite:cwg-lloyd-villas]] Caermead, and the villa at Ely in "
        "Cardiff, were stone houses with mosaic floors, painted walls and baths, and nothing in the land after them was "
        "built on that scale for many centuries.[[cite:g08-coflein-caermead,cwg-pcw-ely]] Beside Caermead stands the "
        "village that the old books call the home of kings, and that is why this page belongs to the royal palaces of Wales.",
        "## Caer Wrgan, the First Name",
        "Lewis opened his account of the parish with the old name: the place was ‘originally called by the Welsh "
        "Caer-Wrgan’, and only later Llan-Illtyd, from the church of Illtud, with Fawr, Major, added for its greatness. He "
        "wrote that the parish ‘appears to have been inhabited from a very remote period’.[[cite:cwg-lewis-lantwit]] In "
        "Cymraeg (Welsh) the name reads as the caer, the stronghold, of Gwrgan, and Gwrgan was a royal name in Glamorgan. "
        "The Iolo Manuscripts, printed in 1848 from the collection of Iolo Morganwg, list among the kings of Glamorgan "
        "Gwrgan Frych, Gwrgan the Freckled, son of Arthfael, ‘a puissant sovereign’, who made a law that no man should "
        "carry a shield, only a sword and a bow, so that his people grew brave.[[cite:cwg-iolo-kings]] Five centuries "
        "later the last Welsh king of the land was another Gwrgan’s son, Iestyn ap Gwrgant.[[cite:g50-dwb-iestyn]] The "
        "old name of Llanilltud keeps that royal name in its very first word.",
        "When Germanus came to Britain, Lewis wrote, he chose the site at Lantwit, ‘then called Caer-Wrgan’, for one of "
        "his schools for the clergy of the Britons, and the king of the country gave him great help.[[cite:cwg-lewis-lantwit]] "
        "So the story of the caer and the story of Illtud’s school are one story, told in one place.",
        "-> place-llanilltud.html | Llanilltud Fawr, the monastery and town of Illtud",
        "## The Villa at Caermead",
        "A short walk from the town, under the fields of Caermead, lies the house that shows how rich this coast already "
        "was in Roman times. It was found and partly dug in 1887 and 1888 by John Storrie, and examined more fully by "
        "V. E. Nash-Williams of the National Museum of Wales in 1938 and 1939, and again in 1948. It was the largest villa "
        "in Glamorgan, a house built round two courtyards, about 78 metres by 73.[[cite:g08-coflein-caermead]] In its north "
        "range was a suite of rooms with painted walls and a patterned mosaic floor, and in its west range a suite of "
        "baths. Almost all of its coins and pottery belong between the middle of the second century AD and the fourth.[[cite:g08-coflein-caermead]]",
        "The mosaic made a stir when it came out of the ground. The architect and antiquary George Edward Fox drew it in "
        "watercolour in September 1888, and his drawing is kept by the Society of Antiquaries of London.[[cite:g08-sal-foxmosaic]] "
        "For the first time in centuries, people in the Vale could see the coloured floors on which the Britons of this "
        "coast had walked.",
        "## What Nash-Williams Found",
        "The record of Nash-Williams’s work, printed in the Journal of Roman Studies in 1939, tells what kind of building "
        "this was. Trial trenches showed that the remains covered about two acres, inside a roughly square enclosure about "
        "three hundred feet a side. In its last form it was a winged-corridor house, its main range on the west, and a "
        "colonnade of fine stone brought from elsewhere faced a cobbled courtyard.[[cite:cwg-jrs-1938]] Its walls were of "
        "the local limestone and sandstone, and they still stood up to six feet high, with coloured plaster on them. Two "
        "rooms of the north wing were cleared, and much of their geometric pavement was still in place. Inside a ditch "
        "stood a massive outbuilding, eighty feet long and twenty-six wide.[[cite:cwg-jrs-1938]]",
        "This was a house of stone in the full sense: stone walls, stone columns, stone and tile floors, and heated rooms "
        "below them. It was not a fort, nor a town house, but the home of a family that farmed the rich soil of the "
        "Vale, the soil that Lewis called almost unequalled in all south Wales for richness.[[cite:cwg-jrs-1938,cwg-lewis-lantwit]]",
        "## After the Romans",
        "The same record tells what came next, and it shows that the house was still in use after the Romans. A hypocaust, the "
        "heating chamber below the floors, had been filled with rubbish after long use, and later a small furnace for "
        "smelting iron was built over it. Three or four skeletons lay in rough stone cists cut into the pavement or through "
        "the walls, buried after the house was no longer a home.[[cite:cwg-jrs-1938]] The villa did not simply vanish. "
        "People went on using its rooms, working iron in them and burying their dead within its walls.",
        "Lewis writes that the whole neighbourhood was full of such remains. Silver coins of the emperors from Nero to "
        "Antoninus Pius were turned up in November 1798 near Eglwys Brewis, close to Boverton, and Roman coins and human "
        "skeletons were found in many gardens at Boverton itself.[[cite:cwg-lewis-lantwit]] Writers of his day thought "
        "that Boverton was the Roman station of Bovium, on the road from Caerleon to Neath, and they pointed to a Roman road "
        "traced towards camps near the village.[[cite:cwg-lewis-lantwit]]",
        "## Ely, the Villa by the River",
        "The second great stone house of the Vale stood in what is now Trelai Park, in Ely, on the western side of "
        "Cardiff. In 1887–88 John Storrie, curator of Cardiff Museum, dug there for the Cardiff Naturalists’ Society and "
        "found wall foundations some two metres deep, mosaic floors and coloured wall plaster, and he judged it ‘a large, "
        "richly furnished Roman house’.[[cite:cwg-pcw-ely]] In the 1920s Mortimer Wheeler, then of the National Museum, "
        "dug it more thoroughly. He found that a bath house had been added, with traces of iron working, wine jars, fine "
        "pottery and window glass, and he dated the house to about AD 120, lived in until about AD 325.[[cite:cwg-pcw-ely]] "
        "Window glass in the Vale of Glamorgan in the second century: that alone says how fine these houses were.",
        "Ely is now part of Cardiff, where, the Dictionary of Welsh Biography says, Iestyn ap Gwrgant seems to have had his "
        "seat of government, and the Iolo Manuscripts tell that Iestyn built a new castle at Cardiff with strong walls.[[cite:g50-dwb-iestyn,cwg-iolo-courts]] "
        "The two villas of the Vale and the two courts of its last king lie in the same small country.",
        "## The Llys at Trebeferad",
        "Now to the kings. The Iolo Manuscripts give the roll of the kings of Glamorgan, father to son. After Gwrgan "
        "Frych came his son Meirchion, who built many towns, divided the land into cantrefi and set rules for learning and "
        "the arts. After Meirchion came Meurig, ‘a brave far-famed king’, who drove out raiders from Ireland and was killed "
        "at last by an Irishman hidden in a wood, at the place since called Ystrad Meurig.[[cite:cwg-iolo-kings]] Of this "
        "Meurig the manuscript says in its own Cymraeg, ‘efe a wnaeth Lys yn y lle a elwir Tref Beferad, a’r lle a fu fyth "
        "wedyn yn un o Brif lysoedd y wlad’: he made a court at the place called Trebeferad, and the place was ever after "
        "one of the chief courts of the land.[[cite:cwg-iolo-kings]]",
        "> He built a palace at a place called Boverton, which has ever since been considered one of the chief royal residences of the country. | The Iolo Manuscripts (1848), the kings of Glamorgan",
        "Another list in the same book names ‘The Four Principal Courts of Glamorgan’: Caerleon on Usk, Cardiff, Boverton "
        "and the castle of Dunraven.[[cite:cwg-iolo-courts]] And Taliesin Williams, Iolo’s son, writing a note on the "
        "carved pillar of Samson in Illtud’s church, set down that the ancient princes of the country were mostly buried at "
        "Llanilltud, ‘their chief residence being at Boverton in the same parish’.[[cite:cwg-iolo-kings]] The church of "
        "the saints and the court of the kings stood within sight of each other.",
        "## Germanus at Boverton",
        "Lewis had the same tradition from the older writers. When Germanus came to Britain, he wrote, he ‘is supposed to "
        "have been hospitably entertained at Boverton, where the native reguli continued to reside occasionally till the "
        "overthrow of their power by Robert Fitz-Hamon’.[[cite:cwg-lewis-lantwit]] Reguli was the Latin word the old books "
        "used for the kings of the Welsh lands. Boverton, Lewis went on, was ‘the seat of the ancient reguli of this "
        "portion of the principality’, and the chief place of the parish before ever Illtud’s schools were founded, so "
        "that in all ancient documents it came first. The manor was still called in the court rolls of his own day the "
        "‘Lordship of Boviarton and Lantwit’.[[cite:cwg-lewis-lantwit]] The little village kept its precedence over the "
        "famous town for more than a thousand years, because it had been the home of kings.",
        "## The Kings Who Gave to Illtud",
        "From the llys at Boverton the kings gave to the school down the road. Lewis wrote that Illtud’s school was "
        "endowed by Meurig, Arthur and Morgan, ‘successive reguli of this part of Wales’, and that scholars came to it "
        "from all over Christendom, at one time more than two thousand, with four hundred lodgings and seven halls.[[cite:cwg-lewis-lantwit,sic-lewis-church]] "
        "The carved stones in the church still name kings of Glamorgan. The pillar that Iolo Morganwg raised out of the "
        "ground in 1789 records that Samson the abbot set up the cross for his own soul and for the souls of Juthahel the "
        "king and Artmal, and the old register of Llandaf shows that Juthahel, king of Glamorgan, gave lands and "
        "privileges to Illtud’s churches.[[cite:sic-lewis-church]] A king who lived at Boverton and was buried at "
        "Llanilltud had only a short ride between his hall and his grave.",
        "-> place-stilltud-church.html | St Illtud’s Church and its carved stones",
        "## Rhydderch’s Court",
        "The tradition of the llys runs right up to the last years of Welsh rule. The Iolo Manuscripts tell that in 1070 "
        "Caradog ap Gruffudd came against Maredudd ab Owain, king of South Wales, with Iestyn ap Gwrgant and the men of "
        "Glamorgan on his side, and that Maredudd fell on the banks of the Rhymney near Cardiff. Caradog died soon after, "
        "‘and his son Rhydderch ruled in succession; his court being at Boverton’.[[cite:cwg-iolo-courts]] In the "
        "manuscript’s Cymraeg it is plainer still: ‘ai Lys oedd yn Nhref Beferad’, his llys was at Trebeferad.[[cite:cwg-iolo-courts]]",
        "## Iestyn ap Gwrgant, the Last King",
        "Then came Iestyn. The Dictionary of Welsh Biography writes that he was the son of Gwrgant ab Ithel, that he became "
        "supreme in Glamorgan after Caradog ap Gruffudd was slain in 1081, and that he founded the fifth royal tribe of "
        "Wales, from whom most of the noble families of Glamorgan claimed descent.[[cite:g50-dwb-iestyn]] Lloyd called him "
        "the last Welsh ruler of the country. When Robert FitzHamon and his knights swept across Glamorgan, by about 1093, "
        "FitzHamon kept the rich coast from the Rhymney to the Afan in his own hands, and Boverton lies in the middle of "
        "that coast.[[cite:g50-lloyd2-iestyn]] Lewis recorded the result in a single line: the church of Llanilltud "
        "‘belonged to Iestyn ab Gwrgan, and, together with the rest of his property, was seized by Robert Fitz-Hamon’, and "
        "was then handed to the new abbey of Tewkesbury.[[cite:cwg-lewis-lantwit]]",
        "Welsh tradition holds that Iestyn ended his days in religious seclusion, and his son Caradog went on to hold the "
        "lordship between the Neath and the Afan, with his castle at Aberafan.[[cite:g50-lloyd2-iestyn]] The royal line "
        "of Morgannwg did not end in 1093. It went up into the hills, and its families still lived there when Lewis wrote.",
        "-> person-iestyn-ap-gwrgant.html | Iestyn ap Gwrgant, the last Welsh king of Morgannwg",
        "## The Lords at Boverton",
        "The new lords knew a royal seat when they saw one. The Iolo Manuscripts tell that FitzHamon took for himself "
        "Iestyn’s share, the sovereignty of Glamorgan, and with it the manors of Boverton and Llantwit Major, which fed "
        "‘the splendid mansion that he had at Boverton, where he usually resided and held his courts in summer’.[[cite:cwg-iolo-kings]] "
        "Richard de Clare, Earl of Gloucester and lord of all Glamorgan, was born at Boverton, and in 1216, the same book "
        "tells, King John of England was kept hidden in disguise for half a year at Boverton Place.[[cite:cwg-iolo-kings,cwg-iolo-courts]] "
        "The court that Meurig made was still a court of lords more than a hundred years after the last Welsh king "
        "who held it.",
        "## From Villa to Llys",
        "How did a land of Roman villas become a land of Welsh kings? No writer of the time tells us in so many words, "
        "and here I give my own reading of the evidence. At Caermead the stone house was still in use after its Roman "
        "owners had gone: someone worked iron over its heating chamber and buried the dead in its floors.[[cite:cwg-jrs-1938]] "
        "Beside it, by the old account, lay Boverton, the seat of kings before Illtud came, and Caer Wrgan, the caer of a "
        "royal name, which Germanus was given for a school with the king’s help.[[cite:cwg-lewis-lantwit]] It seems to me "
        "most likely that the best land of the Roman estate passed into the hands of the kings of Glywysing and "
        "Morgannwg, and that they in turn gave part of it to Illtud and his church, as the register of Llandaf shows "
        "Juthahel giving land to Illtud’s churches.[[cite:sic-lewis-church]] The villa’s fields fed the king’s llys and "
        "the saint’s school alike.",
        "That is the honest answer to the question of a stone palace. The finest stone houses of south Wales after the "
        "Romans were the Roman houses themselves, at Caermead and at Ely, and the kings who came after them chose to live "
        "beside them, on the same good land.[[cite:g08-coflein-caermead,cwg-pcw-ely,cwg-lewis-lantwit]] What Meurig’s own "
        "llys at Trebeferad looked like, the manuscripts do not say; they say only that it was one of the chief royal "
        "courts of the land.[[cite:cwg-iolo-kings]]",
        "## Visiting Caer Wrgan",
        "Today the villa lies under the grass at Caermead, and Boverton is still a village beside the town, the "
        "Boviarton that gave its name to the old lordship.[[cite:g08-coflein-caermead,cwg-lewis-lantwit]] "
        "Walk from one to the other, and then down into the hollow where Illtud’s church stands. In the space of a "
        "morning you cross the whole story: the Roman house of the Britons, the llys of the kings of Glamorgan, and the "
        "school that Lewis called ‘for many generations the university of Britain’.[[cite:sic-lewis-church]]",
        "Caer Wrgan is the place where the long line of the kings of Morgannwg can be traced on the ground, from the "
        "stone villa that came before them, through Meurig’s llys and Rhydderch’s court, to Iestyn ap Gwrgant, the last of "
        "them, whose church was taken in 1093. The kings of Wales did not live only in poems. Here, in the rich fields of "
        "the Vale, they had their home, gave land to the saints and were buried beside them, and the old name of the town "
        "still carries the name of Gwrgan.[[cite:cwg-lewis-lantwit,cwg-iolo-kings,g50-dwb-iestyn]]",
        "-> event-the-school-of-illtud.html | The school of Illtud",
        "-> town-llantwit-major.html | Llantwit Major today",
        "-> royal-palaces.html | The Royal Palaces of Wales",
    ],
    cy=[
        "Ar gyrion Llanilltud Fawr ym Mro Morgannwg mae dau hen enw yn gorwedd ochr yn ochr. Y cyntaf yw Caer Wrgan, a "
        "roddodd Samuel Lewis yn 1849 fel yr enw cyntaf a roddodd y Cymry ar y lle, cyn iddo fod yn llan Illtud. Yr ail yw "
        "Trebeferad, y pentref bach wrth ei ymyl, a alwai’r hen awduron yn sedd brenhinoedd y rhan hon o Gymru.[[cite:cwg-lewis-lantwit]] "
        "Rhyngddynt, mewn cae o’r enw Caermead, mae muriau’r fila Rufeinig fwyaf ym Morgannwg.[[cite:g08-coflein-caermead]]",
        "|| Y fila | Caermead, y fila Rufeinig fwyaf ym Morgannwg, yn gartref o’r 2il ganrif i’r 4edd OC[[cite:g08-coflein-caermead]]",
        "|| Cloddio | 1887–88 gan John Storrie; 1938–39 a 1948 gan V. E. Nash-Williams[[cite:g08-coflein-caermead]]",
        "|| Y llys | Trebeferad, ‘un o Brif lysoedd y wlad’[[cite:cwg-iolo-kings]]",
        "|| Y brenin Cymreig olaf | Iestyn ap Gwrgant, y cipiwyd ei diroedd a’i eglwys erbyn tua 1093[[cite:cwg-lewis-lantwit,g50-lloyd2-iestyn]]",
        "## A oedd yna balas o garreg?",
        "Mae pobl yn gofyn yn aml a fu brenin yn ne Cymru erioed yn byw mewn palas o garreg, cyn neu ar ôl y Rhufeiniaid. "
        "Mae’r ateb plaen yn dechrau yma. Y tai carreg mwyaf mawreddog a welodd y wlad hon oedd y filâu Rhufeinig, ac ychydig "
        "oeddent. Ysgrifennodd J. E. Lloyd, hanesydd mawr Cymru gynnar, yn 1911 mai prin y ceid y fila, y tŷ gwledig "
        "Rhufeinig, yng Nghymru, ‘ac eithrio’r ardal agosaf at Gaerllion’, a’r un a allai ei henwi ym Morgannwg oedd y fila "
        "yn Llanilltud Fawr, a gofnodwyd gyntaf yn 1888.[[cite:cwg-lloyd-villas]] Roedd Caermead, a’r fila yn Nhrelái yng "
        "Nghaerdydd, yn dai carreg â lloriau mosaig, muriau wedi’u peintio a baddonau, ac ni chodwyd dim yn y wlad ar y raddfa "
        "honno am ganrifoedd lawer ar eu hôl.[[cite:g08-coflein-caermead,cwg-pcw-ely]] Wrth ymyl Caermead saif y pentref y "
        "geilw’r hen lyfrau yn gartref brenhinoedd, a dyna pam mae’r dudalen hon yn perthyn i lysoedd brenhinol Cymru.",
        "## Caer Wrgan, yr enw cyntaf",
        "Agorodd Lewis ei hanes am y plwyf gyda’r hen enw: ‘Caer-Wrgan’ oedd enw gwreiddiol y Cymry ar y lle, a dim ond yn "
        "ddiweddarach Llanilltud, o eglwys Illtud, gyda Fawr wedi’i ychwanegu am ei mawredd. Ysgrifennodd ei bod yn ymddangos "
        "‘fod pobl yn byw yn y plwyf o gyfnod pell iawn’.[[cite:cwg-lewis-lantwit]] Yn Gymraeg mae’r enw’n darllen fel caer, "
        "amddiffynfa, Gwrgan, ac roedd Gwrgan yn enw brenhinol ym Morgannwg. Mae Llawysgrifau Iolo, a argraffwyd yn 1848 o "
        "gasgliad Iolo Morganwg, yn rhestru ymhlith brenhinoedd Morgannwg Wrgan Frych ab Arthfael, ‘brenin nerthol’, a wnaeth "
        "gyfraith na ddygai neb darian, dim ond cleddyf a bwa, fel y tyfodd ei bobl yn wrol.[[cite:cwg-iolo-kings]] Bum canrif "
        "yn ddiweddarach roedd brenin Cymreig olaf y wlad yn fab i Wrgant arall, sef Iestyn ap Gwrgant.[[cite:g50-dwb-iestyn]] "
        "Mae hen enw Llanilltud yn cadw’r enw brenhinol hwnnw yn ei air cyntaf un.",
        "Pan ddaeth Garmon i Brydain, ysgrifennodd Lewis, dewisodd y safle yn Llanilltud, ‘a elwid bryd hynny yn Gaer-Wrgan’, "
        "ar gyfer un o’i ysgolion i glerigwyr y Brythoniaid, a rhoddodd brenin y wlad gymorth mawr iddo.[[cite:cwg-lewis-lantwit]] "
        "Felly un stori yw stori’r gaer a stori ysgol Illtud, wedi’i hadrodd mewn un lle.",
        "-> place-llanilltud.html | Llanilltud Fawr, mynachlog a thref Illtud",
        "## Y fila yng Nghaermead",
        "Daith fer o’r dref, dan gaeau Caermead, mae’r tŷ sy’n dangos mor gyfoethog oedd yr arfordir hwn eisoes yn oes y "
        "Rhufeiniaid. Fe’i darganfuwyd a’i gloddio’n rhannol yn 1887 a 1888 gan John Storrie, a’i archwilio’n llawnach gan V. E. "
        "Nash-Williams o Amgueddfa Genedlaethol Cymru yn 1938 a 1939, ac eto yn 1948. Hon oedd y fila fwyaf ym Morgannwg, tŷ "
        "wedi’i godi o gwmpas dau gwrt, tua 78 metr wrth 73.[[cite:g08-coflein-caermead]] Yn ei rhes ogleddol roedd cyfres o "
        "ystafelloedd â muriau wedi’u peintio a llawr mosaig patrymog, ac yn ei rhes orllewinol gyfres o faddonau. Mae bron y "
        "cyfan o’i darnau arian a’i chrochenwaith yn perthyn i’r cyfnod rhwng canol yr ail ganrif OC a’r bedwaredd.[[cite:g08-coflein-caermead]]",
        "Bu cryn gyffro pan ddaeth y mosaig o’r ddaear. Tynnodd y pensaer a’r hynafiaethydd George Edward Fox lun dyfrlliw "
        "ohono ym mis Medi 1888, a chedwir ei lun gan Gymdeithas Hynafiaethwyr Llundain.[[cite:g08-sal-foxmosaic]] Am y tro "
        "cyntaf ers canrifoedd gallai pobl y Fro weld y lloriau lliw y cerddodd Brythoniaid yr arfordir hwn arnynt.",
        "## Yr hyn a gafodd Nash-Williams",
        "Mae’r cofnod o waith Nash-Williams, a argraffwyd yn y Journal of Roman Studies yn 1939, yn dweud pa fath o adeilad "
        "oedd hwn. Dangosodd ffosydd prawf fod yr olion yn ymestyn dros tua dwy erw, y tu mewn i loc bron yn sgwâr tua thri "
        "chan troedfedd bob ochr. Yn ei ffurf olaf roedd yn dŷ coridor ag adenydd, a’i brif res i’r gorllewin, ac roedd "
        "colonâd o garreg gain a ddaeth o bell yn wynebu cwrt coblog.[[cite:cwg-jrs-1938]] Roedd ei furiau o galchfaen a "
        "thywodfaen lleol, ac roeddent yn dal i sefyll hyd at chwe throedfedd o uchder, gyda phlastr lliw arnynt. Cliriwyd dwy "
        "ystafell yn yr adain ogleddol, ac roedd llawer o’u palmant geometrig yn dal yn ei le. Y tu mewn i ffos safai tŷ allan "
        "cadarn, pedwar ugain troedfedd o hyd a chwech ar hugain o led.[[cite:cwg-jrs-1938]]",
        "Roedd hwn yn dŷ carreg yn ystyr lawn y gair: muriau carreg, colofnau carreg, lloriau carreg a theils, ac ystafelloedd "
        "wedi’u gwresogi oddi tanynt. Nid caer mohono, na thŷ tref, ond cartref teulu a ffermiai bridd cyfoethog y Fro, "
        "y pridd a alwodd Lewis bron yn ddigymar drwy dde Cymru gyfan am ei gyfoeth.[[cite:cwg-jrs-1938,cwg-lewis-lantwit]]",
        "## Wedi’r Rhufeiniaid",
        "Mae’r un cofnod yn dweud beth a ddaeth wedyn, ac mae’n dangos bod y tŷ yn dal i gael ei ddefnyddio ar ôl y Rhufeiniaid. Roedd hypocawst, y "
        "siambr wresogi dan y lloriau, wedi’i llenwi â sbwriel wedi defnydd hir, ac yn ddiweddarach codwyd ffwrnais fechan i "
        "doddi haearn drosti. Gorweddai tri neu bedwar ysgerbwd mewn cistiau carreg garw wedi’u torri i’r palmant neu drwy’r "
        "muriau, a gladdwyd wedi i’r tŷ beidio â bod yn gartref.[[cite:cwg-jrs-1938]] Ni ddiflannodd y fila yn syml. Aeth pobl "
        "ymlaen i ddefnyddio’i hystafelloedd, gan weithio haearn ynddynt a chladdu eu meirw o fewn ei muriau.",
        "Dywed Lewis fod y gymdogaeth gyfan yn llawn olion o’r fath. Codwyd darnau arian o’r ymerawdwyr o Nero hyd Antoninus "
        "Pius ym mis Tachwedd 1798 ger Eglwys Brewys, yn agos at Drebeferad, a chafwyd darnau arian Rhufeinig ac ysgerbydau "
        "dynol mewn llawer gardd yn Nhrebeferad ei hun.[[cite:cwg-lewis-lantwit]] Credai awduron ei oes mai Trebeferad oedd "
        "gorsaf Rufeinig Bovium, ar y ffordd o Gaerllion i Gastell-nedd, a chyfeirient at ffordd Rufeinig a olrheiniwyd tua "
        "gwersylloedd ger y pentref.[[cite:cwg-lewis-lantwit]]",
        "## Trelái, y fila ger yr afon",
        "Safai ail dŷ carreg mawr y Fro yn yr hyn sydd heddiw’n Barc Trelái, ar ochr orllewinol Caerdydd. Yn 1887–88 "
        "cloddiodd John Storrie, curadur Amgueddfa Caerdydd, yno ar ran Cymdeithas Naturiaethwyr Caerdydd a chafodd sylfeini "
        "muriau tua dau fetr o ddyfnder, lloriau mosaig a phlastr lliw, a barnodd mai ‘tŷ Rhufeinig mawr, wedi’i ddodrefnu’n "
        "gyfoethog’ ydoedd.[[cite:cwg-pcw-ely]] Yn yr 1920au cloddiodd Mortimer Wheeler, o’r Amgueddfa Genedlaethol ar y pryd, "
        "yn llawnach. Cafodd fod baddondy wedi’i ychwanegu, gydag olion gwaith haearn, jariau gwin, crochenwaith cain a gwydr "
        "ffenestr, a dyddiodd y tŷ i tua 120 OC, yn gartref hyd tua 325 OC.[[cite:cwg-pcw-ely]] Gwydr ffenestr ym Mro "
        "Morgannwg yn yr ail ganrif: mae hynny ar ei ben ei hun yn dweud mor gain oedd y tai hyn.",
        "Mae Trelái heddiw’n rhan o Gaerdydd, lle, medd y Bywgraffiadur Cymreig, yr ymddengys fod canolfan lywodraeth Iestyn ap "
        "Gwrgant, a dywed Llawysgrifau Iolo i Iestyn godi castell newydd yng Nghaerdydd â muriau cadarn.[[cite:g50-dwb-iestyn,cwg-iolo-courts]] "
        "Mae dwy fila’r Fro a dau lys ei brenin olaf yn yr un wlad fechan.",
        "## Y llys yn Nhrebeferad",
        "Yn awr at y brenhinoedd. Mae Llawysgrifau Iolo yn rhoi rhestr brenhinoedd Morgannwg, o dad i fab. Ar ôl Gwrgan Frych "
        "daeth ei fab Meirchion, a adeiladodd lawer o drefi, a rannodd y wlad yn gantrefi ac a osododd reolau i ddysg a "
        "chelfyddyd. Ar ôl Meirchion daeth Meurig, ‘brenin gwych a chlodfawr’, a yrrodd herwyr o Iwerddon ymaith ac a laddwyd "
        "o’r diwedd gan Wyddel a fu’n cuddio yn y coed, yn y lle a elwir byth wedyn yn Ystrad Meurig.[[cite:cwg-iolo-kings]] Am "
        "y Meurig hwn dywed y llawysgrif yn ei Chymraeg ei hun, ‘efe a wnaeth Lys yn y lle a elwir Tref Beferad, a’r lle a fu "
        "fyth wedyn yn un o Brif lysoedd y wlad’: gwnaeth lys yn y lle a elwir Trebeferad, a bu’r lle byth wedyn yn un o brif "
        "lysoedd y wlad.[[cite:cwg-iolo-kings]]",
        "> efe a wnaeth Lys yn y lle a elwir Tref Beferad, a’r lle a fu fyth wedyn yn un o Brif lysoedd y wlad. | Llawysgrifau Iolo (1848), brenhinoedd Morgannwg",
        "Mae rhestr arall yn yr un llyfr yn enwi ‘Pedwar Prif Lys Morgannwg’: Caerllion ar Wysg, Caerdydd, Trebeferad a "
        "chastell Dwnrhefn.[[cite:cwg-iolo-courts]] A nododd Taliesin Williams, mab Iolo, mewn nodyn ar biler cerfiedig Samson "
        "yn eglwys Illtud, mai yn Llanilltud y cleddid hen dywysogion y wlad gan amlaf, ‘a’u prif breswylfa yn Nhrebeferad yn yr "
        "un plwyf’.[[cite:cwg-iolo-kings]] Safai eglwys y saint a llys y brenhinoedd yng ngolwg ei gilydd.",
        "## Garmon yn Nhrebeferad",
        "Roedd gan Lewis yr un traddodiad gan yr awduron hŷn. Pan ddaeth Garmon i Brydain, ysgrifennodd, ‘tybir iddo gael "
        "croeso yn Nhrebeferad, lle parhaodd y brenhinoedd brodorol i fyw o bryd i’w gilydd hyd nes i Robert Fitz-Hamon "
        "ddymchwel eu grym’.[[cite:cwg-lewis-lantwit]] Reguli oedd y gair Lladin a ddefnyddiai’r hen lyfrau am frenhinoedd "
        "gwledydd Cymru. Trebeferad, aeth Lewis ymlaen, oedd ‘sedd hen frenhinoedd y rhan hon o’r dywysogaeth’, a phrif le’r "
        "plwyf cyn sefydlu ysgolion Illtud erioed, fel mai hi a ddeuai gyntaf ym mhob hen ddogfen. Gelwid y faenor yn rholiau "
        "llys ei oes ei hun yn ‘Arglwyddiaeth Boviarton a Llanilltud’ o hyd.[[cite:cwg-lewis-lantwit]] Cadwodd y pentref bach "
        "ei flaenoriaeth dros y dref enwog am fwy na mil o flynyddoedd, am mai yno y bu cartref brenhinoedd.",
        "## Y brenhinoedd a roddodd i Illtud",
        "O’r llys yn Nhrebeferad rhoddodd y brenhinoedd i’r ysgol i lawr y ffordd. Ysgrifennodd Lewis i ysgol Illtud gael ei "
        "gwaddoli gan Feurig, Arthur a Morgan, ‘brenhinoedd y rhan hon o Gymru y naill ar ôl y llall’, ac i ysgolheigion ddod "
        "iddi o bob rhan o’r byd Cristnogol, ar un adeg fwy na dwy fil, gyda phedwar cant o letyau a saith neuadd.[[cite:cwg-lewis-lantwit,sic-lewis-church]] "
        "Mae’r meini cerfiedig yn yr eglwys yn dal i enwi brenhinoedd Morgannwg. Mae’r piler a gododd Iolo Morganwg o’r ddaear "
        "yn 1789 yn cofnodi i Samson yr abad osod y groes er mwyn ei enaid ei hun ac eneidiau Juthahel y brenin ac Artmal, a "
        "dengys hen gofrestr Llandaf i Juthahel, brenin Morgannwg, roi tiroedd a breintiau i eglwysi Illtud.[[cite:sic-lewis-church]] "
        "I frenin a drigai yn Nhrebeferad ac a gladdwyd yn Llanilltud, taith fer ar gefn ceffyl oedd hi rhwng ei neuadd a’i fedd.",
        "-> place-stilltud-church.html | Eglwys Sant Illtud a’i meini cerfiedig",
        "## Llys Rhydderch",
        "Mae traddodiad y llys yn rhedeg hyd at flynyddoedd olaf rheolaeth y Cymry. Dywed Llawysgrifau Iolo i Garadog ap "
        "Gruffudd ddod yn 1070 yn erbyn Maredudd ab Owain, brenin y De, gyda Iestyn ap Gwrgant a gwŷr Morgannwg o’i blaid, ac i "
        "Faredudd syrthio ar lan Rhymni ger Caerdydd. Bu Caradog farw’n fuan wedyn, ‘ai fab Rhydderch ab Caradoc a wladychodd ar "
        "ei ol’.[[cite:cwg-iolo-courts]] Ac mae Cymraeg y llawysgrif yn blaenach fyth: ‘ai Lys oedd yn Nhref Beferad’, roedd ei "
        "lys yn Nhrebeferad.[[cite:cwg-iolo-courts]]",
        "## Iestyn ap Gwrgant, y brenin olaf",
        "Yna daeth Iestyn. Dywed y Bywgraffiadur Cymreig mai mab Gwrgant ab Ithel ydoedd, iddo ddod yn ben ym Morgannwg wedi "
        "lladd Caradog ap Gruffudd yn 1081, ac iddo sefydlu pumed llwyth brenhinol Cymru, yr hawliai’r rhan fwyaf o deuluoedd "
        "bonheddig Morgannwg eu bod yn disgyn ohono.[[cite:g50-dwb-iestyn]] Galwodd Lloyd ef yn rheolwr Cymreig olaf y wlad. Pan "
        "ysgubodd Robert FitzHamon a’i farchogion ar draws Morgannwg, erbyn tua 1093, cadwodd FitzHamon yr arfordir cyfoethog o "
        "afon Rhymni i afon Afan yn ei law ei hun, ac mae Trebeferad yng nghanol yr arfordir hwnnw.[[cite:g50-lloyd2-iestyn]] "
        "Cofnododd Lewis y canlyniad mewn un llinell: roedd eglwys Llanilltud ‘yn eiddo i Iestyn ab Gwrgan, ac fe’i cipiwyd, "
        "gyda gweddill ei eiddo, gan Robert Fitz-Hamon’, ac yna’i rhoi i abaty newydd Tewkesbury.[[cite:cwg-lewis-lantwit]]",
        "Mae traddodiad Cymru’n dweud i Iestyn dreulio’i ddyddiau olaf mewn encil crefyddol, ac aeth ei fab Caradog ymlaen i "
        "ddal yr arglwyddiaeth rhwng Nedd ac Afan, gyda’i gastell yn Aberafan.[[cite:g50-lloyd2-iestyn]] Ni ddaeth llinach "
        "frenhinol Morgannwg i ben yn 1093. Aeth i fyny i’r bryniau, ac roedd ei theuluoedd yn dal i fyw yno pan ysgrifennodd Lewis.",
        "-> person-iestyn-ap-gwrgant.html | Iestyn ap Gwrgant, brenin Cymreig olaf Morgannwg",
        "## Yr arglwyddi yn Nhrebeferad",
        "Gwyddai’r arglwyddi newydd beth oedd sedd frenhinol pan welent un. Dywed Llawysgrifau Iolo i FitzHamon gymryd rhan "
        "Iestyn iddo’i hun, sef pennaduriaeth Morgannwg, a chyda hi faenorau Trebeferad a Llanilltud Fawr, a fwydai’r ‘plasdy "
        "gwych oedd gantho yn nhref Beferad lle arferai aros yn yr haf a chynnal yno ei lys’.[[cite:cwg-iolo-kings]] Ganed "
        "Rhisiart de Clare, Iarll Caerloyw ac arglwydd Morgannwg gyfan, yn Nhrebeferad, ac yn 1216, medd yr un llyfr, cadwyd y "
        "Brenin John o Loegr ynghudd mewn cuddwisg am hanner blwyddyn ym Mhlas Trebeferad.[[cite:cwg-iolo-kings,cwg-iolo-courts]] "
        "Roedd y llys a wnaeth Meurig yn dal yn llys arglwyddi fwy na chan mlynedd wedi’r brenin Cymreig olaf a’i daliodd.",
        "## O fila i lys",
        "Sut y daeth gwlad o filâu Rhufeinig yn wlad o frenhinoedd Cymreig? Nid oes awdur o’r oes yn dweud wrthym yn blaen, "
        "ac yma rhoddaf fy narlleniad fy hun o’r dystiolaeth. Yng Nghaermead roedd y tŷ carreg yn dal i gael ei ddefnyddio wedi "
        "i’w berchnogion Rhufeinig fynd: gweithiodd rhywun haearn dros ei siambr wresogi a chladdu’r meirw yn ei loriau.[[cite:cwg-jrs-1938]] "
        "Wrth ei ymyl, yn ôl yr hen hanes, roedd Trebeferad, sedd brenhinoedd cyn i Illtud ddod, a Chaer Wrgan, caer enw "
        "brenhinol, a roddwyd i Garmon ar gyfer ysgol gyda chymorth y brenin.[[cite:cwg-lewis-lantwit]] Ymddengys i mi yn fwyaf "
        "tebygol i dir gorau’r ystad Rufeinig ddod i ddwylo brenhinoedd Glywysing a Morgannwg, ac iddynt hwythau roi rhan ohono "
        "i Illtud a’i eglwys, fel y dengys cofrestr Llandaf Juthahel yn rhoi tir i eglwysi Illtud.[[cite:sic-lewis-church]] "
        "Bwydai caeau’r fila lys y brenin ac ysgol y sant fel ei gilydd.",
        "Dyna’r ateb gonest i gwestiwn y palas carreg. Y tai carreg gorau yn ne Cymru wedi’r Rhufeiniaid oedd y tai Rhufeinig "
        "eu hunain, yng Nghaermead ac yn Nhrelái, a dewisodd y brenhinoedd a ddaeth ar eu hôl fyw wrth eu hymyl, ar yr un tir "
        "da.[[cite:g08-coflein-caermead,cwg-pcw-ely,cwg-lewis-lantwit]] Sut olwg oedd ar lys Meurig ei hun yn Nhrebeferad, nid "
        "yw’r llawysgrifau’n dweud; dywedant yn unig ei fod yn un o brif lysoedd brenhinol y wlad.[[cite:cwg-iolo-kings]]",
        "## Ymweld â Chaer Wrgan",
        "Heddiw mae’r fila dan y glaswellt yng Nghaermead, ac mae Trebeferad yn dal yn bentref wrth ymyl y dref, y Boviarton "
        "a roddodd ei henw i’r hen arglwyddiaeth.[[cite:g08-coflein-caermead,cwg-lewis-lantwit]] "
        "Cerddwch o’r naill i’r llall, ac yna i lawr i’r pant lle saif eglwys Illtud. Mewn un bore byddwch yn croesi’r stori "
        "gyfan: tŷ Rhufeinig y Brythoniaid, llys brenhinoedd Morgannwg, a’r ysgol a alwodd Lewis ‘am genedlaethau lawer yn "
        "brifysgol Prydain’.[[cite:sic-lewis-church]]",
        "Caer Wrgan yw’r lle y gellir olrhain llinach hir brenhinoedd Morgannwg ar y ddaear, o’r fila garreg a ddaeth o’u "
        "blaen, drwy lys Meurig a llys Rhydderch, hyd at Iestyn ap Gwrgant, yr olaf ohonynt, y cipiwyd ei eglwys yn 1093. Nid "
        "mewn cerddi yn unig y bu brenhinoedd Cymru’n byw. Yma, ym meysydd cyfoethog y Fro, roedd eu cartref; rhoesant dir i’r "
        "saint a chawsant eu claddu wrth eu hymyl, ac mae hen enw’r dref yn dal i gario enw Gwrgan.[[cite:cwg-lewis-lantwit,cwg-iolo-kings,g50-dwb-iestyn]]",
        "-> event-the-school-of-illtud.html | Ysgol Illtud",
        "-> town-llantwit-major.html | Llanilltud Fawr heddiw",
        "-> royal-palaces.html | Llysoedd Brenhinol Cymru",
    ],
)
