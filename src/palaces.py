"""The Royal Palaces of Wales, Llysoedd Brenhinol Cymru: the hub page and its ten-minute story (Ifan, 29 November 2026:
"yes and all the other royal palaces in wales", after asking for pages on the royal seats of Glamorgan and Gwent, and
"is there evidence for stone buildings before the romans? what about the stone on the old hill forts"). The page is
royal-palaces.html (/en/royal-palaces, /cy/royal-palaces), in the Menu under Places and Maps.
Hub rule: the cards at the top, a flowing story below. Add each new palace or court page to GROUPS as it goes on.
Every claim in the story carries a [[cite:...]] key that exists in src/cites.py (or the files it gathers); new keys
for this page start rp- and are in CITES below (src/place_long.py gathers them with the palace pages)."""
from person_long_common import src

g = {}
CITES = {}


def setup(glob):
    g.update(glob)


CITES["rp-coflein-ely"] = src(
    "Coflein, Ely Roman Villa", "Coflein, Fila Rufeinig Trelái",
    "Ely Roman Villa (NPRN 301355)",
    "Royal Commission on the Ancient and Historical Monuments of Wales, Coflein, after the Glamorgan Inventory (1976)",
    "Comisiwn Brenhinol Henebion Cymru, Coflein, ar sail Rhestr Morgannwg (1976)",
    "A banked and ditched enclosure about 56 m by 52 m in Ely, Cardiff, partly dug by J. Storrie in 1894 and widely by "
    "R. E. M. Wheeler in 1922; occupation began in the first century AD and the main house was built in the first half of "
    "the second; a house about 21 m by 18 m with wings to the south round a paved courtyard, its walls of rubble faced "
    "with ashlar and limestone, its roofs of tile; a second building to the south-west, and many traces of iron working, "
    "with a foundry found in the first dig.",
    "Clostir â chloddiau a ffosydd tua 56 m wrth 52 m yn Nhrelái, Caerdydd, a gloddiwyd yn rhannol gan J. Storrie yn 1894 "
    "ac yn helaeth gan R. E. M. Wheeler yn 1922; dechreuodd y preswylio yn y ganrif gyntaf OC a chodwyd y prif dŷ yn hanner "
    "cyntaf yr ail; tŷ tua 21 m wrth 18 m ag esgyll i’r de o gwmpas cwrt palmantog, ei furiau o rwbel wedi’i wynebu â nadd "
    "a chalchfaen, a’i do o deils; ail adeilad i’r de-orllewin, a llawer o olion gweithio haearn, gyda ffowndri a gafwyd "
    "yn y cloddio cyntaf.",
    url="https://coflein.gov.uk/en/site/301355/")

CITES["rp-her-seion"] = src(
    "Gwynedd HER, Caer Seion", "CAH Gwynedd, Caer Seion",
    "Caer Seion Hillfort, Conwy Mountain (PRN 2816)",
    "Gwynedd Archaeological Trust, Historic Environment Record (Archwilio)",
    "Ymddiriedolaeth Archaeolegol Gwynedd, Cofnod yr Amgylchedd Hanesyddol (Archwilio)",
    "A single-walled stone hillfort of about six acres on Conwy Mountain, with a smaller walled enclosure of half an acre "
    "at its west end; both hold the circular platforms of stone round houses; dug in June 1951, which showed two periods "
    "of building in the later pre-Roman Iron Age, with saddle querns, spindle whorls and sling stones; Garn Boduan and "
    "Carn Fadryn have the same kind of small walled enclosure beside a larger fort.",
    "Bryngaer garreg ag un mur, tua chwe erw, ar Fynydd y Dref, Conwy, gyda chlostir llai â mur, hanner erw, yn ei phen "
    "gorllewinol; mae llwyfannau crwn tai crynion o garreg yn y ddau; fe’i cloddiwyd ym Mehefin 1951, a ddangosodd ddau "
    "gyfnod o adeiladu yn Oes yr Haearn ddiweddarach cyn y Rhufeiniaid, gyda breuanau cyfrwy, troellau gwerthyd a cherrig "
    "ffon dafl; mae gan Garn Boduan a Charn Fadryn yr un math o glostir bach â mur wrth ymyl caer fwy.",
    url="https://archwilio.org.uk/her/chi3/report/page.php?watprn=GAT2816")

CITES["rp-her-penygaer"] = src(
    "Gwynedd HER, Pen y Gaer", "CAH Gwynedd, Pen y Gaer",
    "Pen y Gaer Hillfort, Llanbedr-y-cennin (PRN 663)",
    "Gwynedd Archaeological Trust, Historic Environment Record (Archwilio)",
    "Ymddiriedolaeth Archaeolegol Gwynedd, Cofnod yr Amgylchedd Hanesyddol (Archwilio)",
    "A strongly walled fort 1,247 feet above the sea; the inner rampart about 15 feet thick, of rubble faced with dry "
    "masonry of large blocks; outside the outer rampart on the south and west two areas set with pointed stones to form a "
    "chevaux-de-frise; the foundations of twelve huts inside.",
    "Caer gref ei muriau 1,247 troedfedd uwchben y môr; y rhagfur mewnol tua 15 troedfedd o drwch, o rwbel wedi’i wynebu "
    "â gwaith maen sych o flociau mawr; y tu allan i’r rhagfur allanol ar y de a’r gorllewin, dwy lain wedi’u gosod â "
    "cherrig pigfain yn chevaux-de-frise; sylfeini deuddeg cwt y tu mewn.",
    url="https://archwilio.org.uk/her/chi3/report/page.php?watprn=GAT663")


# (heading EN, heading CY, [page, ...]); a "place-<id>" page takes its name, age and line from src/data.py
GROUPS = [
    # Only royal seats get a card (Ifan, 30 Nov 2026): no tombs or plain hillforts; those stay in the story below.
    ("Before the Romans: Seats of the Chiefs", "Cyn y Rhufeiniaid: Seddau’r Penaethiaid",
     ["place-castellhenllys.html", "place-llanmelin.html"]),
    ("Gwent and Morgannwg", "Gwent a Morgannwg",
     ["place-caerleon.html", "place-caerwent.html", "place-portskewett.html", "place-mathern.html", "place-caerwrgan.html",
      "place-dindryfan.html", "place-mynydd-y-gaer.html", "place-dinaspowys-fort.html", "place-cardiff-castle.html"]),
    ("Gwynedd", "Gwynedd",
     ["place-aberffraw.html", "place-llysrhosyr.html", "place-garthcelyn.html", "place-deganwy.html", "place-dinasemrys.html", "place-llys-nefyn.html", "place-llan-faes.html", "place-ystumgwern.html", "place-bryn-euryn.html", "place-dinorben.html", "place-llanbedrgoch.html", "place-gwynedd-commote-courts.html",
      "place-dolwyddelan.html",
      "place-dolbadarn.html", "place-cricieth.html", "place-ybere.html", "place-caernarfon.html", "place-harlech.html", "place-rhuddlan.html",
      "place-ruthin-castle.html", "place-ewloe.html", "place-carndochan-castle.html", "place-penmynydd.html", "place-pennal.html"]),
    ("Powys", "Powys", ["place-pengwern.html", "place-mathrafal.html", "place-sycharth.html", "place-glyndyfrdwy.html",
      "place-powis.html", "place-dolforwyn.html", "place-dinasbran.html", "place-machynlleth.html"]),
    ("Deheubarth and Brycheiniog", "Deheubarth a Brycheiniog", ["place-dinefwr.html", "place-hendygwyn.html", "place-talgarth.html", "place-southern-royal-seats.html", "place-llangorse-crannog.html",
      "place-dryslwyn.html", "place-carregcennen.html", "place-cardigan.html", "place-nanhyfer.html", "place-narberth-castle.html", "place-castell-dinas-talgarth.html"]),
]

STORY_EN = [
    "## Three Royal Seats",
    "When Gerald of Wales described his country in the 1190s, he named the three royal seats of Wales: Dinefwr in the "
    "south, Aberffraw in the north and Pengwern in Powys.[[cite:gerald-desc-4]] A later Welsh account, kept in a poem of "
    "Dafydd Nanmor, tells how Rhodri Mawr shared his realm between his sons, giving Deheubarth to Cadell at Dinefwr, the "
    "north to Anarawd at Aberffraw and Powys to Merfyn at Mathrafal.[[cite:b3b-wcd-rhodri-sons]] These were the great "
    "courts, but they were never the only ones. Every kingdom of Wales had its llys, its royal court, and every commote "
    "within it had a llys of its own, where the king or prince sat in turn, heard cases and gathered his dues.[[cite:g25-bbc-llysrhosyr,g25-cadw-sam-llysrhosyr]] "
    "This page gathers them all, from the stone forts of the Britons to the last court of Owain Glyndŵr, and it begins "
    "with a question a reader asked me: were there stone buildings in Wales before the Romans came?",
    "## Stone Before the Romans",
    "The answer is yes, and some of the finest in Britain. Long before any king, the first farmers of Wales were raising "
    "chambers of great stones for their dead. At Pentre Ifan in the Preseli country a capstone five metres long, about "
    "sixteen tonnes, has rested on the tips of three uprights for some six thousand years.[[cite:g40-cadw-pentreifan,g03-coflein-pentreifan]] "
    "At Tinkinswood in the Vale of Glamorgan the capstone weighs about forty tons, one of the largest in Britain, and some "
    "two hundred people would have been needed to raise it, while the mound behind it was edged with walls of dry "
    "stone.[[cite:g40-cadw-tinkinswood,pl-cadw-tinkinswood]] At Bryn Celli Ddu on Môn a passage lined with stone leads to "
    "a chamber set so that the sun of the longest day shines down it.[[cite:g30-coflein-bcd,bcd-cadw]] These are not "
    "houses, but they show that the people of this land could quarry, shape and lift stone on a grand scale three "
    "thousand years before Rome was founded.",
    "!! anci-tinkinswood",
    "In the Iron Age the Britons built in stone again, this time for the living. On the eastern peak of Yr Eifl, high "
    "above Llŷn, stands Tre’r Ceiri, one of the best preserved hillforts in Britain. A great stone rampart, still higher "
    "than a man in places, rings the summit with a walk along its top, and inside are the walls of some 150 stone houses, "
    "round at first and later D-shaped.[[cite:lp-trerceiri-coflein,g40-cadw-trerceiri]] Thomas Pennant, who climbed it in "
    "the eighteenth century, called it the most perfect and magnificent British post he had ever seen.[[cite:lp-trerceiri-coflein]] "
    "Across the bay, Garn Boduan above Nefyn holds about 170 round huts inside its two stone ramparts, and on Carn Fadryn "
    "the walls of an Iron Age fort crown the summit.[[cite:hf-inv-boduan,hf-coflein-boduan,hf-coflein-fadryn]]",
    "!! place-trerceiri",
    "The same skill runs right along the north. On Holyhead Mountain the wall of Caer y Twr is more than four metres thick "
    "at its base, with a walkway for its defenders, and on the slopes below lie the stone round houses of Tŷ Mawr, once "
    "perhaps fifty buildings.[[cite:lp-caerytwr-coflein,pl-cadw-caerytwr,lp-tymawr-coflein]] Above the Conwy, Caer Seion "
    "on Conwy Mountain is a walled fort of some six acres whose round houses stood on stone platforms, with a smaller "
    "walled stronghold at its west end, and digging in 1951 dated both to the Iron Age before the Romans.[[cite:rp-her-seion]] "
    "Up the valley, Pen y Gaer at Llanbedr-y-cennin has an inner wall about fifteen feet thick, of rubble faced with great "
    "blocks of dry masonry, and outside it fields of pointed stones set upright in the ground to break a charge, the "
    "chevaux-de-frise that are rare anywhere in Britain.[[cite:rp-her-penygaer,hf-her-penygaer]] Caer Drewyn above Corwen "
    "is a great oval of stone whose wall had a rubble core faced on both sides with dry masonry and may once have stood "
    "more than four metres high.[[cite:lp-caerdrewyn-coflein,g75-cpat-caerdrewyn]] Most stone-walled round houses of the "
    "north-west belong to the Iron Age and carried on in use through the Roman years.[[cite:rr-roundhouse]]",
    "## Did the Chiefs of the South Build in Stone?",
    "In the south the Britons built with stone too, though more often as the face of a bank than as a free-standing wall. "
    "At Castell Henllys in north Pembrokeshire, where the Demetae lived, the main gateway of the fifth century BC was a "
    "long passage walled with stone between pairs of great timber posts, with guard chambers in its sides, and the very "
    "name of the place means the old court.[[cite:lp-henllys-coflein]] In Gwent, at Llanmelin above Caerwent, the "
    "stronghold of the Silures had its inner bank faced with stone, its ditches cut deep into the limestone and its "
    "entrance rebuilt and strengthened about 50 BC.[[cite:lp-llanmelin-cadwdig]] On the Severn shore the great promontory "
    "fort at Sudbrook guarded the crossing, its inner rampart held up by walls of stone, and it was lived in from the second century BC to the second century AD.[[cite:psk-cadw-sudbrook]]",
    "The houses of the southern chiefs, as far as the digging has found, were mostly round houses of timber, wattle and "
    "thatch inside these stone-faced ramparts, like the great round houses that stand again at Castell Henllys on the very "
    "spots where they stood.[[cite:lp-henllys-coflein,rr-roundhouse]] So the best answer to the question is this: the "
    "Britons of Wales built splendidly in stone before Rome, in their tombs, their forts and, in the north-west, their "
    "houses; but a king’s hall of dressed stone, with mortar, glass and a tiled roof, came to south Wales with the Romans.",
    "## The Stone Palaces of the Romans",
    "When the legions came, the Silures fought them for a generation, and Rome answered by building in stone on a scale "
    "never seen in the south before. At Caerllion on the Usk rose Isca, one of only three permanent fortresses of the "
    "legions in Britain, with its great baths and an amphitheatre for about 6,000.[[cite:pl-cadw-caerleon,g43-lloyd-isca]] "
    "Gerald of Wales, who saw its ruins in 1188, wrote with pride of its palaces, its baths and temples and its fine walls, "
    "and of the court of the great King Arthur where the Roman ambassadors were received.[[cite:g09-gerald-caerleon]]",
    "!! place-caerleon",
    "Ten miles to the east, the Silures were given a town of their own, Venta Silurum at Caerwent, the seat of their own "
    "council, with a forum, baths and stone houses, one of them floored with a mosaic of the Four Seasons.[[cite:pl-cadw-caerwent,g43-guest-caerwent,g09-pcw-fourseasons]] "
    "From Venta came the name of Gwent, and the Life of Saint Tathan tells how Caradog, king of the two Gwents, gave the "
    "saint land at Caerwent for his school, and later left the city to build a palace on the banks of the Severn.[[cite:g37-lloyd-gwent,g79-lbs-tathan-palace]]",
    "Out in the countryside the richest families built villas. The largest in Glamorgan stood at Caermead, on the edge of "
    "Llanilltud Fawr: a house built round two courtyards, about 78 metres by 73, with painted walls, a patterned mosaic "
    "floor and a suite of baths, its coins and pottery running from the second century to the fourth.[[cite:g08-coflein-caermead]] "
    "At Ely, in what is now Cardiff, a villa begun in the first century had by the second a main house about 21 metres by "
    "18, with wings round a paved courtyard, walls of rubble faced with dressed stone and a roof of tile, and beside it a "
    "foundry for working iron.[[cite:rp-coflein-ely]] If a king of south Wales lived in a stone palace in the years after "
    "Rome, these are the kind of houses he would have known, and the tradition that the land at Llanilltud was first "
    "called Caer Wrgan keeps the memory of a royal seat beside the villa there.[[cite:sic-lewis-church]]",
    "-> place-caerwrgan.html | Caer Wrgan and the Caermead villa",
    "## The Courts of the Age of the Saints",
    "After Rome the kings of the Britons ruled from strong places on hilltops and headlands, and the finest of them in the "
    "south is Dinas Powys, on a wooded spur above the Vale of Glamorgan. Leslie Alcock dug it between 1953 and 1958 and "
    "found the largest collection of things of the fifth to the seventh centuries ever found in Wales: wine jars and fine "
    "red tableware from the Mediterranean, glass from the Continent and the signs of skilled metalworking.[[cite:g82-antiquity-dinaspowys,dv-dinaspowys]] "
    "Its inner rampart was faced with stone.[[cite:g70-coflein-dinaspowys]] This was a prince’s court, where wine from the "
    "far end of the Roman world was poured for the lord of Morgannwg’s household.",
    "-> place-dinaspowys-fort.html | Dinas Powys, the court on the hill",
    "In the same centuries the kings of Gwent and Glywysing gave their lands to the church, and the Book of Llandaf keeps "
    "their names. King Tewdrig left his hermitage at Tintern to lead his son’s army against the Saxons, won, and died of "
    "his wounds at Mathern, Merthyr Tewdrig, where a church was raised over his grave.[[cite:mth-llandaf-tewdrig]] Further west, on the cliffs of "
    "Dunraven, Welsh tradition places Dindryfan, the court of the family of Brân and Caradog.[[cite:ddf-lewis-stbrides,ddf-iolo-courts]]",
    "-> place-mathern.html | Mathern, where King Tewdrig fell",
    "-> place-dindryfan.html | Dindryfan, Dunraven",
    "In the north, Maelgwn Gwynedd, the greatest king of his day, held his court on the twin rock of Degannwy at the mouth "
    "of the Conwy, and digging there has found pottery from the Mediterranean of his own century.[[cite:ps-maelgwn,lp-deganwy-coflein,dv-alcock-deg]] "
    "In Eryri, Dinas Emrys is the hill where the History of the Britons, gathered about 829, places the fortress of King "
    "Gwrtheyrn and the red dragon of Wales; the diggers found that people lived there in the Iron Age, in Roman times and "
    "on into the early Middle Ages.[[cite:pl-historia-brittonum,lp-dinasemrys-coflein]] In Powys, the court of Cynddylan "
    "at Pengwern was mourned by his sister Heledd in englynion that are still among the most moving poems in Cymraeg "
    "(Welsh): ‘The court of Pengwern is a raging fire’.[[cite:g76-wcd-pengwern,g83-wcd-cynddylan]]",
    "-> place-pengwern.html | Pengwern, the court of Cynddylan",
    "## The Courts of the Kings",
    "From the ninth century the royal houses of Wales came into the full light of the chronicles. Aberffraw on Môn was "
    "already the royal seat of Gwynedd when Merfyn Frych took the throne in 825, and his son Rhodri Mawr’s line, the House "
    "of Aberffraw, ruled Gwynedd until 1282.[[cite:g29-lloyd-merfyn,g3c-ll1-825,pk-rhodri-dwb]] Mathrafal, on the Banwy "
    "above Meifod, was the principal seat of Powys, with the fertile plain before it to feed the royal kitchen and the "
    "hills of Caereinion behind; its banks still enclose a square of about a hundred metres.[[cite:g10-lloyd-tribal,lp-mathrafal-coflein,g06-castlewales-mathrafal]] "
    "Dinefwr, on its rock above the Tywi, was the seat of the south.[[cite:lp-dinefwr-coflein,gerald-desc-4]]",
    "!! place-aberffraw",
    "At Hendy-gwyn ar Daf, Whitland, the White House on the Taf, Hywel Dda gathered six men from every commote of his "
    "kingdom to set the law of Wales in order.[[cite:g76-dwb-hywel,laws-jenkins]] That law tells us what a royal court "
    "was: a hall with the king at its head, the edling facing him across the fire, the judge of the court by the pillar, "
    "the priest and the pencerdd beside them, and the household troop at the far end, twenty-four officers in all.[[cite:ct-laws]] "
    "In Brycheiniog the kings built something found nowhere else in Wales, a royal island. The crannog on Llyn Syfaddan, "
    "Llangorse Lake, was raised of brushwood, sandstone boulders and oak planks from timbers felled between AD 889 and "
    "893, a place where the ruler held court, received tribute, hunted and fished.[[cite:g1b-br-crannog,f22c-mw-crannog]]",
    "In Gwent the kings kept their halls by the Severn, and in 1065, when Harold Godwinson built a great house at "
    "Portskewett to feast King Edward, Caradog ap Gruffudd of Gwent came down and destroyed it before it could be used.[[cite:psk-asc-1065,psk-lloyd2-1065]]",
    "-> place-portskewett.html | Portskewett and Sudbrook",
    "The last Welsh king of Morgannwg, Iestyn ap Gwrgant, seems to have had his seat at Cardiff, within the old Roman walls, "
    "before Robert Fitzhamon took the lowlands of Glamorgan in the 1090s and built his castle there.[[cite:g50-dwb-iestyn,g50-lloyd2-iestyn]]",
    "-> person-iestyn-ap-gwrgant.html | Iestyn ap Gwrgant, last king of Morgannwg",
    "## The Courts of the Princes",
    "The thirteenth century is the age we know best, for the princes of Gwynedd left charters, letters and the stones of "
    "their courts. Llys Rhosyr, near Niwbwrch on Môn, was buried by a sandstorm about 1330 and found again in 1992: a stone "
    "wall about 85 by 65 metres enclosing a great hall with a hearth in the middle of its floor, the prince’s own chambers "
    "and storage barns. Llywelyn the Great witnessed a charter there on 10 April 1237, and its hall has been rebuilt at St "
    "Fagans.[[cite:g25-bbc-llysrhosyr,g25-cadw-sam-llysrhosyr,g25-coflein-caellys]]",
    "!! anci-llys-rhosyr",
    "At Garth Celyn, Abergwyngregyn, between the mountains and the Menai, Siwan died in 1237 and Prince Dafydd in 1246, "
    "and there in June 1282 Princess Gwenllian was born.[[cite:ct-coflein-aber-llys,g07-bbc-gwenllian]] From Garth Celyn in "
    "November 1282 the people of Eryri gave their answer to the Archbishop of Canterbury, that they would do homage to no "
    "stranger whose language, customs and laws they did not know.[[cite:senedd-peckham-1282,ct-peckham]] Beside the mound of "
    "Y Mŵd the diggers have found a high-status hall with large wings, which may date from the last princes.[[cite:ct-coflein-aber-llys,g05-bbc-aber2010]]",
    "The princes built in stone as well as timber. Llywelyn the Great rebuilt Degannwy in stone from about 1213, and a "
    "carved crowned head found there may show the prince himself.[[cite:g05-cadw-deganwy,g05-museum-deganwyhead]] He raised "
    "the keep of Dolwyddelan above the Lledr, and in the south the Lord Rhys and his sons made Dinefwr a stone castle "
    "strong enough to stand a siege.[[cite:g05-cadw-dolwyddelan,lp-dinefwr-coflein,ct-castlewales-dinefwr]]",
    "## The Courts of Owain Glyndŵr",
    "The last great llys of Wales was Sycharth, in the valley of the Cynllaith. Iolo Goch sang of it about 1390 as nine "
    "fair wooden buildings on a green hill, with a tiled roof and a chimney on every house, a mill, fishponds and a deer "
    "park, a court where there was never hunger, shame nor thirst.[[cite:cw-sycharth-ws,ct-coflein-sycharth]] Owain’s "
    "second court was at Glyndyfrdwy in the Dee valley, a mount and a square moated house, and there on 16 September 1400 "
    "he was proclaimed Prince of Wales.[[cite:ct-castlewales-glyn,ct-am-glyn]] In May 1403 Prince Henry burned them both, "
    "and wrote to his father that Sycharth had been Owain’s ‘principal mansion’, well built.[[cite:g19-bradley-1403]]",
    "-> court-sycharth.html | Walk through Sycharth in 3D",
    "-> court-glyndyfrdwy.html | Walk through Glyndyfrdwy in 3D",
    "-> place-glyndyfrdwy.html | Glyndyfrdwy: the full story",
    "## Seeing Them Today",
    "Most of the old courts are now green banks, a field name or a line in a poem, but they can still be found. The stone "
    "walls of Tre’r Ceiri and Caer y Twr stand on their summits, the walls of Caerwent rise up to five metres around the "
    "village, and the foundations of Llys Rhosyr lie open beside the dunes of Niwbwrch.[[cite:lp-trerceiri-coflein,pl-cadw-caerwent,g25-bbc-llysrhosyr]] "
    "I have also built several of the courts in 3D on this site, so that you can walk through them as they stood.",
    "-> llys-rhosyr.html | Walk through Llys Rhosyr in 3D",
    "-> court-aber.html | Walk through Garth Celyn in 3D",
    "-> court-aberffraw.html | Walk through Aberffraw in 3D",
    "From the stone houses of Tre’r Ceiri to the timber hall of Sycharth, the courts of Wales span more than two thousand "
    "years. Each was the heart of a kingdom, where the poets sang, the law was given and the guests were fed, and each "
    "card above tells one of their stories in full.",
]

STORY_CY = [
    "## Tair Prif Lys",
    "Pan ddisgrifiodd Gerallt Gymro ei wlad yn y 1190au, enwodd dair prif lys Cymru: Dinefwr yn y de, Aberffraw yn y "
    "gogledd a Phengwern ym Mhowys.[[cite:gerald-desc-4]] Mae hanes Cymreig diweddarach, a gadwyd mewn cerdd gan Ddafydd "
    "Nanmor, yn dweud sut y rhannodd Rhodri Mawr ei deyrnas rhwng ei feibion, gan roi Deheubarth i Gadell yn Ninefwr, y "
    "gogledd i Anarawd yn Aberffraw a Phowys i Ferfyn ym Mathrafal.[[cite:b3b-wcd-rhodri-sons]] Dyma’r llysoedd mawr, ond nid "
    "y rhain oedd yr unig rai. Roedd gan bob teyrnas yng Nghymru ei llys, a chan bob cwmwd ynddi ei lys ei hun, lle "
    "eisteddai’r brenin neu’r tywysog yn ei dro, i wrando achosion a chasglu ei ddyledion.[[cite:g25-bbc-llysrhosyr,g25-cadw-sam-llysrhosyr]] "
    "Mae’r dudalen hon yn eu casglu i gyd, o gaerau carreg y Brythoniaid hyd lys olaf Owain Glyndŵr, ac mae’n dechrau â "
    "chwestiwn a ofynnodd darllenydd i mi: a oedd adeiladau carreg yng Nghymru cyn i’r Rhufeiniaid ddod?",
    "## Carreg Cyn y Rhufeiniaid",
    "Oedd, a rhai o’r rhai gorau ym Mhrydain. Ymhell cyn unrhyw frenin, roedd ffermwyr cyntaf Cymru yn codi siambrau o "
    "feini mawr i’w meirw. Ym Mhentre Ifan yng ngwlad y Preselau mae maen capan pum metr o hyd, tua un dunnell ar bymtheg, "
    "wedi gorffwys ar flaenau tri maen unionsyth ers rhyw chwe mil o flynyddoedd.[[cite:g40-cadw-pentreifan,g03-coflein-pentreifan]] "
    "Yn Tinkinswood ym Mro Morgannwg mae’r maen capan yn pwyso tua deugain tunnell, un o’r mwyaf ym Mhrydain, a byddai "
    "angen rhyw ddau gant o bobl i’w godi, a chafodd y twmpath y tu ôl iddo ymyl o furiau cerrig sych.[[cite:g40-cadw-tinkinswood,pl-cadw-tinkinswood]] "
    "Ym Mryn Celli Ddu ym Môn mae coridor wedi’i leinio â cherrig yn arwain at siambr a osodwyd fel bod haul y dydd hiraf "
    "yn tywynnu ar ei hyd.[[cite:g30-coflein-bcd,bcd-cadw]] Nid tai mo’r rhain, ond maent yn dangos bod pobl y wlad hon "
    "yn gallu cloddio, naddu a chodi carreg ar raddfa fawr dair mil o flynyddoedd cyn sefydlu Rhufain.",
    "!! anci-tinkinswood",
    "Yn Oes yr Haearn adeiladodd y Brythoniaid mewn carreg eto, y tro hwn i’r byw. Ar gopa dwyreiniol yr Eifl, ymhell "
    "uwchben Llŷn, saif Tre’r Ceiri, un o’r bryngaerau sydd wedi’u cadw orau ym Mhrydain. Mae rhagfur mawr o garreg, sy’n "
    "dal yn uwch na dyn mewn mannau, yn amgylchynu’r copa gyda llwybr ar ei ben, ac y tu mewn mae muriau rhyw 150 o dai "
    "carreg, yn grwn i ddechrau ac wedyn ar ffurf D.[[cite:lp-trerceiri-coflein,g40-cadw-trerceiri]] Galwodd Thomas Pennant, "
    "a’i dringodd yn y ddeunawfed ganrif, hi’n amddiffynfa Frythonig fwyaf perffaith a godidog a welodd erioed.[[cite:lp-trerceiri-coflein]] "
    "Ar draws y bae, mae Garn Boduan uwchben Nefyn yn dal tua 170 o gytiau crwn o fewn ei dau ragfur carreg, ac ar Garn "
    "Fadryn mae muriau caer o Oes yr Haearn yn coroni’r copa.[[cite:hf-inv-boduan,hf-coflein-boduan,hf-coflein-fadryn]]",
    "!! place-trerceiri",
    "Mae’r un gallu i’w weld ar hyd y gogledd i gyd. Ar Fynydd Caergybi mae mur Caer y Twr dros bedwar metr o drwch wrth "
    "ei sail, gyda llwybr i’w amddiffynwyr, ac ar y llethrau islaw mae tai crwn carreg Tŷ Mawr, hanner cant o adeiladau "
    "efallai ar un adeg.[[cite:lp-caerytwr-coflein,pl-cadw-caerytwr,lp-tymawr-coflein]] Uwchben afon Conwy, mae Caer Seion "
    "ar Fynydd y Dref yn gaer furiog o ryw chwe erw, a’i thai crwn yn sefyll ar lwyfannau carreg, gyda chadarnle llai â "
    "mur yn ei phen gorllewinol, a dangosodd cloddio yn 1951 fod y ddwy o Oes yr Haearn cyn y Rhufeiniaid.[[cite:rp-her-seion]] "
    "I fyny’r dyffryn, mae gan Ben y Gaer yn Llanbedr-y-cennin fur mewnol tua phymtheg troedfedd o drwch, o rwbel wedi’i "
    "wynebu â blociau mawr o waith maen sych, a thu allan iddo leiniau o gerrig pigfain wedi’u gosod ar eu sefyll yn y "
    "ddaear i dorri rhuthr, y chevaux-de-frise sy’n brin ym mhob rhan o Brydain.[[cite:rp-her-penygaer,hf-her-penygaer]] "
    "Mae Caer Drewyn uwchben Corwen yn hirgrwn mawr o garreg, a chraidd o rwbel i’w mur, wedi’i wynebu ar y ddwy ochr â "
    "gwaith maen sych, ac efallai iddo sefyll dros bedwar metr o uchder ar un adeg.[[cite:lp-caerdrewyn-coflein,g75-cpat-caerdrewyn]] "
    "Mae’r rhan fwyaf o dai crwn â muriau carreg yn y gogledd-orllewin yn perthyn i Oes yr Haearn, a buont yn cael eu "
    "defnyddio drwy’r blynyddoedd Rhufeinig.[[cite:rr-roundhouse]]",
    "## A Adeiladodd Penaethiaid y De Mewn Carreg?",
    "Yn y de hefyd adeiladodd y Brythoniaid â charreg, er mai fel wyneb clawdd yn amlach nag fel mur ar ei ben ei hun. Yng "
    "Nghastell Henllys yng ngogledd Sir Benfro, lle roedd y Demetae’n byw, roedd prif borth y bumed ganrif CC yn dramwyfa "
    "hir â muriau carreg rhwng parau o byst pren mawr, gyda siambrau gwylwyr yn ei hochrau, ac mae enw’r lle ei hun yn "
    "golygu’r hen lys.[[cite:lp-henllys-coflein]] Yng Ngwent, yn Llanmelin uwchben Caer-went, roedd gan gadarnle’r Silwriaid "
    "glawdd mewnol wedi’i wynebu â charreg, ffosydd wedi’u torri’n ddwfn i’r calchfaen, a mynedfa a ailadeiladwyd ac a "
    "gryfhawyd tua 50 CC.[[cite:lp-llanmelin-cadwdig]] Ar lan Hafren roedd y gaer bentir fawr yn Sudbrook yn gwarchod y "
    "groesfan, a muriau carreg yn dal ei rhagfur mewnol, a bu pobl yn byw ynddi o’r ail ganrif CC hyd yr ail ganrif OC.[[cite:psk-cadw-sudbrook]]",
    "Tai crwn o bren, plethwaith a gwellt oedd tai penaethiaid y de gan mwyaf, hyd y gwyddom o’r cloddio, o fewn y "
    "rhagfuriau hyn â’u hwynebau carreg, fel y tai crwn mawr sy’n sefyll eto yng Nghastell Henllys ar yr union fannau lle "
    "safent.[[cite:lp-henllys-coflein,rr-roundhouse]] Felly dyma’r ateb gorau i’r cwestiwn: adeiladodd Brythoniaid Cymru’n "
    "odidog mewn carreg cyn Rhufain, yn eu beddau, eu caerau ac, yn y gogledd-orllewin, eu tai; ond gyda’r Rhufeiniaid y "
    "daeth neuadd brenin o garreg nadd, gyda morter, gwydr a tho o deils, i dde Cymru.",
    "## Palasau Carreg y Rhufeiniaid",
    "Pan ddaeth y llengoedd, ymladdodd y Silwriaid yn eu herbyn am genhedlaeth, ac atebodd Rhufain drwy adeiladu mewn "
    "carreg ar raddfa na welwyd erioed o’r blaen yn y de. Yng Nghaerllion ar Wysg cododd Isca, un o ddim ond tair caer "
    "barhaol i’r llengoedd ym Mhrydain, gyda’i baddonau mawr ac amffitheatr i tua 6,000.[[cite:pl-cadw-caerleon,g43-lloyd-isca]] "
    "Ysgrifennodd Gerallt Gymro, a welodd ei hadfeilion yn 1188, yn falch am ei phalasau, ei baddonau a’i themlau a’i "
    "muriau gwych, ac am lys y Brenin Arthur mawr lle derbyniwyd llysgenhadon Rhufain.[[cite:g09-gerald-caerleon]]",
    "!! place-caerleon",
    "Ddeng milltir i’r dwyrain, cafodd y Silwriaid dref eu hunain, Venta Silurum yng Nghaer-went, sedd eu cyngor eu hunain, "
    "gyda fforwm, baddonau a thai carreg, ac un ohonynt â llawr mosaig o’r Pedwar Tymor.[[cite:pl-cadw-caerwent,g43-guest-caerwent,g09-pcw-fourseasons]] "
    "O Venta y daeth enw Gwent, ac mae Buchedd Sant Tathan yn dweud sut y rhoddodd Caradog, brenin y ddau Went, dir i’r sant "
    "yng Nghaer-went ar gyfer ei ysgol, ac yn ddiweddarach gadael y ddinas i godi palas ar lannau Hafren.[[cite:g37-lloyd-gwent,g79-lbs-tathan-palace]]",
    "Allan yn y wlad cododd y teuluoedd cyfoethocaf filâu. Safai’r fwyaf ym Morgannwg yng Nghaermead, ar gyrion Llanilltud "
    "Fawr: tŷ wedi’i godi o gwmpas dau gwrt, tua 78 metr wrth 73, gyda muriau wedi’u peintio, llawr mosaig patrymog a "
    "chyfres o faddonau, a’i ddarnau arian a’i grochenwaith yn rhedeg o’r ail ganrif i’r bedwaredd.[[cite:g08-coflein-caermead]] "
    "Yn Nhrelái, yng Nghaerdydd heddiw, roedd gan fila a ddechreuwyd yn y ganrif gyntaf erbyn yr ail brif dŷ tua 21 metr wrth "
    "18, ag esgyll o gwmpas cwrt palmantog, muriau o rwbel wedi’u hwynebu â charreg nadd a tho o deils, a ffowndri i weithio "
    "haearn wrth ei ymyl.[[cite:rp-coflein-ely]] Os bu brenin yn ne Cymru’n byw mewn palas carreg yn y blynyddoedd wedi "
    "Rhufain, dyma’r math o dai a fyddai’n gyfarwydd iddo, ac mae’r traddodiad mai Caer Wrgan oedd enw cyntaf y tir yn "
    "Llanilltud yn cadw’r cof am sedd frenhinol wrth ymyl y fila yno.[[cite:sic-lewis-church]]",
    "-> place-caerwrgan.html | Caer Wrgan a fila Caermead",
    "## Llysoedd Oes y Saint",
    "Wedi Rhufain teyrnasodd brenhinoedd y Brythoniaid o fannau cadarn ar fryniau a phentiroedd, a’r gorau ohonynt yn y "
    "de yw Dinas Powys, ar drwyn coediog uwchben Bro Morgannwg. Cloddiodd Leslie Alcock yno rhwng 1953 a 1958 a chael y "
    "casgliad mwyaf o bethau’r bumed i’r seithfed ganrif a gafwyd erioed yng Nghymru: jariau gwin a llestri bwrdd coch cain "
    "o Fôr y Canoldir, gwydr o’r Cyfandir ac olion gwaith metel medrus.[[cite:g82-antiquity-dinaspowys,dv-dinaspowys]] "
    "Roedd wyneb carreg i’w ragfur mewnol.[[cite:g70-coflein-dinaspowys]] Llys tywysog oedd hwn, lle tywelltid gwin o ben "
    "draw’r byd Rhufeinig i deulu arglwydd Morgannwg.",
    "-> place-dinaspowys-fort.html | Dinas Powys, y llys ar y bryn",
    "Yn yr un canrifoedd rhoddodd brenhinoedd Gwent a Glywysing eu tiroedd i’r eglwys, ac mae Llyfr Llandaf yn cadw eu "
    "henwau. Gadawodd y Brenin Tewdrig ei feudwyfa yn Nhyndyrn i arwain byddin ei fab yn erbyn y Saeson, enillodd, a bu "
    "farw o’i glwyfau ym Merthyr Tewdrig, Mathern, lle codwyd eglwys dros ei fedd.[[cite:mth-llandaf-tewdrig]] Ymhellach i’r gorllewin, ar glogwyni "
    "Dunraven, mae traddodiad Cymreig yn gosod Dindryfan, llys teulu Brân a Charadog.[[cite:ddf-lewis-stbrides,ddf-iolo-courts]]",
    "-> place-mathern.html | Mathern, lle syrthiodd y Brenin Tewdrig",
    "-> place-dindryfan.html | Dindryfan, Dunraven",
    "Yn y gogledd, cadwai Maelgwn Gwynedd, brenin mwyaf ei ddydd, ei lys ar graig ddeuben Degannwy wrth aber afon Conwy, ac "
    "mae cloddio yno wedi cael crochenwaith o Fôr y Canoldir o’i ganrif ei hun.[[cite:ps-maelgwn,lp-deganwy-coflein,dv-alcock-deg]] "
    "Yn Eryri, Dinas Emrys yw’r bryn lle mae Hanes y Brytaniaid, a gasglwyd tua 829, yn gosod caer y Brenin Gwrtheyrn a "
    "draig goch Cymru; cafodd y cloddwyr fod pobl wedi byw yno yn Oes yr Haearn, yn oes y Rhufeiniaid ac ymlaen i’r Oesoedd "
    "Canol cynnar.[[cite:pl-historia-brittonum,lp-dinasemrys-coflein]] Ym Mhowys, galarodd Heledd am lys ei brawd Cynddylan "
    "ym Mhengwern mewn englynion sydd ymhlith cerddi mwyaf teimladwy’r Gymraeg o hyd: ‘Llys Pengwern sy’n dân "
    "gwyllt’.[[cite:g76-wcd-pengwern,g83-wcd-cynddylan]]",
    "-> place-pengwern.html | Pengwern, llys Cynddylan",
    "## Llysoedd y Brenhinoedd",
    "O’r nawfed ganrif daeth teuluoedd brenhinol Cymru i olau llawn y croniclau. Roedd Aberffraw ym Môn eisoes yn sedd "
    "frenhinol Gwynedd pan gipiodd Merfyn Frych yr orsedd yn 825, a theyrnasodd llinach ei fab Rhodri Mawr, Tŷ Aberffraw, "
    "dros Wynedd hyd 1282.[[cite:g29-lloyd-merfyn,g3c-ll1-825,pk-rhodri-dwb]] Mathrafal, ar lan Banwy uwchben Meifod, oedd "
    "prif sedd Powys, gyda’r gwastadedd ffrwythlon o’i blaen i fwydo’r gegin frenhinol a bryniau Caereinion y tu ôl iddi; "
    "mae ei chloddiau’n dal i amgáu sgwâr o ryw gan metr.[[cite:g10-lloyd-tribal,lp-mathrafal-coflein,g06-castlewales-mathrafal]] "
    "Dinefwr, ar ei chraig uwchben Tywi, oedd sedd y de.[[cite:lp-dinefwr-coflein,gerald-desc-4]]",
    "!! place-aberffraw",
    "Yn Hendy-gwyn ar Daf, y Tŷ Gwyn ar Daf, casglodd Hywel Dda chwe gŵr o bob cwmwd yn ei deyrnas i roi trefn ar gyfraith "
    "Cymru.[[cite:g76-dwb-hywel,laws-jenkins]] Mae’r gyfraith honno’n dweud wrthym beth oedd llys brenhinol: neuadd a’r "
    "brenin yn ei phen, yr edling yn ei wynebu ar draws y tân, ynad y llys wrth y golofn, yr offeiriad a’r pencerdd wrth eu "
    "hymyl, a’r osgordd ym mhen pellaf y neuadd, pedwar swyddog ar hugain i gyd.[[cite:ct-laws]] Ym Mrycheiniog cododd y "
    "brenhinoedd rywbeth na cheir yn unman arall yng Nghymru, ynys frenhinol. Codwyd y crannog ar Lyn Syfaddan o frigau, "
    "clogfeini tywodfaen a phlanciau derw o goed a gwympwyd rhwng 889 a 893 OC, lle cynhaliai’r brenin ei lys, derbyn "
    "teyrnged, hela a physgota.[[cite:g1b-br-crannog,f22c-mw-crannog]]",
    "Yng Ngwent cadwai’r brenhinoedd eu neuaddau ger Hafren, ac yn 1065, pan gododd Harold Godwinson dŷ mawr ym Mhorthsgiwed "
    "i wledda’r Brenin Edward, daeth Caradog ap Gruffudd o Went i lawr a’i ddinistrio cyn y gellid ei ddefnyddio.[[cite:psk-asc-1065,psk-lloyd2-1065]]",
    "-> place-portskewett.html | Porth Ysgewin a Sudbrook",
    "Mae’n ymddangos mai yng Nghaerdydd, o fewn yr hen furiau Rhufeinig, yr oedd sedd brenin Cymreig olaf Morgannwg, "
    "Iestyn ap Gwrgant, cyn i Robert Fitzhamon gipio iseldir Morgannwg yn y 1090au a chodi ei gastell yno.[[cite:g50-dwb-iestyn,g50-lloyd2-iestyn]]",
    "-> person-iestyn-ap-gwrgant.html | Iestyn ap Gwrgant, brenin olaf Morgannwg",
    "## Llysoedd y Tywysogion",
    "Y drydedd ganrif ar ddeg yw’r oes a adwaenwn orau, oherwydd gadawodd tywysogion Gwynedd siarteri, llythyrau a cherrig "
    "eu llysoedd. Claddwyd Llys Rhosyr, ger Niwbwrch ym Môn, gan storm dywod tua 1330, a’i gael eto yn 1992: mur carreg tua "
    "85 wrth 65 metr yn amgáu neuadd fawr ag aelwyd yng nghanol ei llawr, siambrau’r tywysog ei hun ac ysguboriau. Tystiodd "
    "Llywelyn Fawr i siarter yno ar 10 Ebrill 1237, ac ailgodwyd ei neuadd yn Sain Ffagan.[[cite:g25-bbc-llysrhosyr,g25-cadw-sam-llysrhosyr,g25-coflein-caellys]]",
    "!! anci-llys-rhosyr",
    "Yng Ngarth Celyn, Abergwyngregyn, rhwng y mynyddoedd a’r Fenai, bu farw Siwan yn 1237 a’r Tywysog Dafydd yn 1246, ac "
    "yno ym Mehefin 1282 y ganwyd y Dywysoges Gwenllian.[[cite:ct-coflein-aber-llys,g07-bbc-gwenllian]] O Arth Celyn ym mis "
    "Tachwedd 1282 rhoddodd pobl Eryri eu hateb i Archesgob Caergaint, na wnaent wrogaeth i unrhyw ddieithryn nad "
    "adwaenent ei iaith, ei arferion na’i gyfreithiau.[[cite:senedd-peckham-1282,ct-peckham]] Wrth ymyl twmpath y Mŵd mae’r "
    "cloddwyr wedi cael neuadd o statws uchel ag esgyll mawr, a allai berthyn i oes y tywysogion olaf.[[cite:ct-coflein-aber-llys,g05-bbc-aber2010]]",
    "Adeiladodd y tywysogion mewn carreg yn ogystal â phren. Ailgododd Llywelyn Fawr Ddegannwy mewn carreg o tua 1213, ac "
    "efallai fod pen coronog cerfiedig a gafwyd yno’n dangos y tywysog ei hun.[[cite:g05-cadw-deganwy,g05-museum-deganwyhead]] "
    "Cododd orthwr Dolwyddelan uwchben Lledr, ac yn y de gwnaeth yr Arglwydd Rhys a’i feibion Ddinefwr yn gastell carreg "
    "digon cryf i ddal gwarchae.[[cite:g05-cadw-dolwyddelan,lp-dinefwr-coflein,ct-castlewales-dinefwr]]",
    "## Llysoedd Owain Glyndŵr",
    "Llys mawr olaf Cymru oedd Sycharth, yn nyffryn Cynllaith. Canodd Iolo Goch iddo tua 1390 fel naw adeilad pren teg ar "
    "fryn gwyrdd, â tho teils a simnai ar bob tŷ, melin, pysgodlynnoedd a pharc ceirw, llys lle na bu erioed newyn, gwarth "
    "na syched.[[cite:cw-sycharth-ws,ct-coflein-sycharth]] Roedd ail lys Owain yng Nglyndyfrdwy yn nyffryn Dyfrdwy, tomen a "
    "thŷ sgwâr o fewn ffos, ac yno ar 16 Medi 1400 y cyhoeddwyd ef yn Dywysog Cymru.[[cite:ct-castlewales-glyn,ct-am-glyn]] "
    "Ym Mai 1403 llosgodd y Tywysog Harri’r ddau, ac ysgrifennu at ei dad mai Sycharth oedd ‘prif blasty’ Owain, wedi’i "
    "adeiladu’n dda.[[cite:g19-bradley-1403]]",
    "-> court-sycharth.html | Cerddwch drwy Sycharth mewn 3D",
    "-> court-glyndyfrdwy.html | Cerddwch drwy Lyndyfrdwy mewn 3D",
    "-> place-glyndyfrdwy.html | Glyndyfrdwy: yr hanes yn llawn",
    "## Eu Gweld Heddiw",
    "Cloddiau gwyrdd, enw cae neu linell mewn cerdd yw’r rhan fwyaf o’r hen lysoedd erbyn hyn, ond gellir eu cael o hyd. "
    "Mae muriau carreg Tre’r Ceiri a Chaer y Twr yn sefyll ar eu copaon, mae muriau Caer-went yn codi hyd at bum metr o "
    "gwmpas y pentref, ac mae sylfeini Llys Rhosyr yn agored wrth ymyl twyni Niwbwrch.[[cite:lp-trerceiri-coflein,pl-cadw-caerwent,g25-bbc-llysrhosyr]] "
    "Rwyf hefyd wedi codi nifer o’r llysoedd mewn 3D ar y wefan hon, fel y gallwch gerdded drwyddynt fel y safent.",
    "-> llys-rhosyr.html | Cerddwch drwy Lys Rhosyr mewn 3D",
    "-> court-aber.html | Cerddwch drwy Arth Celyn mewn 3D",
    "-> court-aberffraw.html | Cerddwch drwy Aberffraw mewn 3D",
    "O dai carreg Tre’r Ceiri hyd neuadd bren Sycharth, mae llysoedd Cymru’n rhychwantu dros ddwy fil o flynyddoedd. Bu pob "
    "un yn galon teyrnas, lle canai’r beirdd, lle rhoddid y gyfraith a lle bwydid y gwesteion, ac mae pob cerdyn uchod yn "
    "adrodd un o’u hanesion yn llawn.",
]


def _card(href):
    bi, PX = g["bi"], g["PX"]
    p = g["PLACE"][href[6:-5]]
    t, d, era = (p["en"], p["cy"]), (p.get("dEn", ""), p.get("dCy", "")), p["era"]
    return (f'<a class="s-card rv" href="{href}" data-era="{era}"><span class="art">{PX.card_img(href, era) or ""}</span>'
            f'<div class="txt"><h3>{bi(*t)}</h3><p>{bi(*d)}</p></div></a>')


def page():
    bi, section = g["bi"], g["section"]
    main = g["hero"]("kings", f'<a href="index.html">{g["SITE"]}</a> / <a href="explore-places.html">{bi("Places", "Lleoedd")}</a>', "crown",
                     "Places and Maps", "Lleoedd a Mapiau",
                     "The Royal Palaces of Wales", "Llysoedd Brenhinol Cymru",
                     "The courts of the kings and princes of Wales, from the stone forts of the Britons and the Roman villas to Aberffraw, Dinefwr, Mathrafal and Sycharth.",
                     "Llysoedd brenhinoedd a thywysogion Cymru, o gaerau carreg y Brythoniaid a’r filâu Rhufeinig hyd Aberffraw, Dinefwr, Mathrafal a Sycharth.", art="fort")
    for i, (hen, hcy, hrefs) in enumerate(GROUPS):
        hrefs = [h for h in hrefs if h[6:-5] in g["PLACE"]]
        main += section(f'<div class="s-grid">{"".join(_card(h) for h in hrefs)}</div>', hen, hcy, top=(i == 0))
    main += section(f'<div class="hub-read" id="read">{g["prose_bi"](STORY_EN, STORY_CY, "story prose")}</div>', "The Story", "Yr Hanes")
    return g["page"]("royal-palaces.html", "The Royal Palaces of Wales: Courts of the Welsh Kings · History of Wales",
                     "The royal palaces and courts of the Welsh kings and princes: Aberffraw, Dinefwr, Mathrafal, Llys Rhosyr, Dinas Powys, Caerleon and more, and the stone forts built before the Romans.",
                     main, era="kings", og_type="website",
                     ld=g["RP"].ld_article("The Royal Palaces of Wales", "The royal palaces and courts of the kings and princes of Wales"),
                     track="page:royal-palaces")
