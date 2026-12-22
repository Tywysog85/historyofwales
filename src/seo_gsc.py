"""Google titles and descriptions for the pages Google shows (Search Console), written to be clicked.

Ifan, 23 Nov 2026: "give all the queries that come up on google better site titles, i want people clicking them".
The name people type comes first, then why the page is worth opening. Titles under about 60 characters,
descriptions under 160. seo.py merges these into TITLES / DESCS (English) and TITLES_CY / DESCS_CY (Welsh).
Batch 1: every page seen 5+ times in the week to 22 Nov 2026 (notes/searchconsole-latest.json).
"""

T = {   # English search titles
    "story-the-cymry.html": "The Cymry: Wales and the Welsh, Who They Are and Their Name",
    "story-the-leek.html": "The Leek, Emblem of Wales: St David, the Welsh Archers and St David's Day",
    "story-the-welsh-harp.html": "The Welsh Harp: History of the Triple Harp and the Harpers of Wales",
    "story-lovespoons.html": "Welsh Lovespoons: History, Meaning and Symbols of the Llwy Garu",
    "story-mari-lwyd.html": "The Mari Lwyd: the Welsh New Year Horse Skull Tradition and the Pwnco",
    "story-welsh-costume.html": "Welsh National Costume: the Tall Hat, Shawl, Lady Llanover and Salem",
    "story-latin-lawbooks.html": "The Latin Lawbooks of Wales: the Laws of Hywel Dda in Latin, Peniarth 28",
    "story-llywelyn-and-the-conquest.html": "Llywelyn ap Gruffudd and the Fight for Wales (1258–1284)",
    "story-golden-age.html": "Wales in the Dark Ages: the Golden Age of the Saints, AD 400–1000",
    "story-laws-in-wales-acts.html": "The Laws in Wales Acts 1535 and 1542: How Wales Lost Its Law",
    "event-tonypandy-riots.html": "Tonypandy Riots 1910: the Rhondda Miners Who Stood Firm",
    "event-wales-beat-the-all-blacks-1953.html": "Wales 13–8 All Blacks, 1953: the Last Win at Cardiff Arms Park",
    "town-milford-haven.html": "Milford Haven History: Harri Tudur, Whalers and the Haven",
    "event-the-welsh-tract.html": "The Welsh Tract, Pennsylvania: Welsh Quakers and Bryn Mawr",
    "story-longbow.html": "The Welsh Longbow: the Bow of Gwent That Won Agincourt",
    "town-bridgend.html": "Bridgend History: Pen-y-bont ar Ogwr and Its Castles",
    "town-chepstow.html": "Chepstow History: Britain’s Oldest Surviving Stone Castle",
    "town-aberdare.html": "Aberdare History: the Athens of Wales",
    "town-pontypool.html": "Pontypool History: Japanned Tinware and the Front Row",
    "town-blaenau-ffestiniog.html": "Blaenau Ffestiniog History: the Town That Roofed the World",
    "town-rhayader.html": "Rhayader History: the Lord Rhys’s Castle and Rebecca",
    "event-owain-gwynedd-dies.html": "Owain Gwynedd (1170): the First Prince of the Welsh",
    "event-the-britannia-bridge.html": "Britannia Bridge History: Stephenson’s Tubes over the Menai",
    "place-stadiwm.html": "Principality Stadium History: the Home of Welsh Rugby",
    "town-pontypridd.html": "Pontypridd History: the Old Bridge and the Welsh Anthem",
    "town-barry.html": "Barry History: the World’s Greatest Coal Port",
    "place-chirk.html": "Chirk Castle History: the Border Castle of 1295",
    "legend-dragons.html": "The Red Dragon of Wales: Dinas Emrys and the Two Dragons",
    "text-maelgwn.html": "How Maelgwn Gwynedd Became Chief King: the Chair on the Sands",
    "legend-manawydan.html": "Manawydan Son of Llŷr: the Third Branch of the Mabinogi",
    "person-yr-arglwydd-rhys.html": "The Lord Rhys (Rhys ap Gruffudd): Prince of Deheubarth",
    "battle-woodbury-hill.html": "Woodbury Hill 1405: Owain Glyndŵr’s Army Deep in England",
    "event-protest-at-trefechan-bridge.html": "Trefechan Bridge Protest 1963: Cymdeithas yr Iaith’s First Stand",
    "event-swansea-lift-the-league-cup.html": "Swansea City Win the League Cup, 2013: the Centenary Trophy",
    "person-patrick.html": "Saint Patrick Was a Briton: the Welshman Who Won Ireland",
    "event-cardiff-named-capital.html": "When Did Cardiff Become the Capital of Wales? 1955",
    "place-bethlehem.html": "Bethlehem, Carmarthenshire: the Village of Christmas Cards",
    "place-llangollen.html": "Llangollen History: the Dee, the Bridge and the Eisteddfod",
    "town-burry-port.html": "Burry Port History: Where Amelia Earhart Landed in 1928",
    "text-llywelyn-fardd-cadfan.html": "Llywelyn Fardd’s Poem to Saint Cadfan of Tywyn",
    "town-pembroke.html": "Pembroke History: Birthplace of Henry VII in 1457",
    "event-cardiff-city-win-the-cup.html": "Cardiff City Win the FA Cup, 1927: the Cup Leaves England",
    "event-the-urdd-is-founded.html": "The Urdd Founded 1922: Ifan ab Owen Edwards’s Gift to Wales",
    "event-under-milk-wood.html": "Under Milk Wood 1954: Dylan Thomas and Richard Burton",
    "event-y-gododdin.html": "Y Gododdin: Aneirin’s Poem, the Oldest in Welsh",
    "place-library.html": "National Library of Wales, Aberystwyth: Its Treasures",
    "town-llantrisant.html": "Llantrisant History: Dr William Price and Cremation",
    "town-llanwrtyd-wells.html": "Llanwrtyd Wells History: the Smallest Town in Britain",
    "kings-ergyng.html": "Kings of Ergyng: the Welsh Kingdom of Archenfield",
    "event-the-rising-of-rhys-ap-maredudd.html": "Rhys ap Maredudd’s Rising of 1287: Dryslwyn and the South",
    "event-welsh-in-the-census.html": "Welsh in the 1891 Census: Half of Wales Spoke Welsh",
    "event-the-fuel-cell.html": "William Grove Invents the Fuel Cell (1842): a Swansea First",
    "legend-gelert.html": "Gelert the Faithful Hound: Beddgelert and Prince Llywelyn",
    "town-cardigan.html": "Cardigan History: Home of the First Eisteddfod, 1176",
    "town-gorseinon.html": "Gorseinon History: Coal, Tinplate and the 1904 Revival",
    "town-harlech.html": "Harlech History: Owain Glyndŵr’s Castle and Capital",
    "event-the-king-who-became-prince.html": "The First Prince of Wales: Owain Gwynedd’s Letter, c. 1165",
    "story-castles.html": "Why Does Wales Have So Many Castles? 800 Sites Explained",
    "town-buckley.html": "Buckley History: the Potteries and Brickworks of Flintshire",
    "town-merthyr-tydfil.html": "Merthyr Tydfil History: Iron Capital and the 1831 Rising",
    "battle-irfon-bridge-cilmeri.html": "Cilmeri 1282: Llywelyn ap Gruffudd and the Battle of Irfon Bridge",
    "event-silex-scintillans.html": "Henry Vaughan’s Silex Scintillans (1650): the Silurist’s Poems",
    "event-the-book-of-aneirin.html": "The Book of Aneirin: How Y Gododdin Was Saved",
    "event-the-llangollen-international-eisteddfod.html": "Llangollen International Eisteddfod: Singing for Peace Since 1947",
    "event-wales-women-at-the-euros.html": "Wales Women at Euro 2025: Their First Major Tournament",
    "kings-deheubarth.html": "Kings of Deheubarth: Hywel Dda, the Lord Rhys and More",
    "story-coal.html": "Welsh Coal History: How the Valleys Powered the World",
    "place-penrhyn.html": "Penrhyn Castle History: Slate, Sugar and the Quarrymen",
    "topic-science.html": "Welsh Inventors and Scientists: the Equals Sign, π and More",
    "town-holt.html": "Holt History: Roman Tile Works and a Castle on the Dee",
    "town-llanfihangel-yng-ngwynfa.html": "Llanfihangel-yng-Ngwynfa: Ann Griffiths’s Parish",
    "town-llanover.html": "Llanover History: Lady Llanover and Her Welsh Household",
    "place-caernarfon.html": "Caernarfon Castle History: Its Story and World Heritage Walls",
    "book-yny.html": "Yny Lhyvyr Hwnn (1546): the First Book Printed in Welsh",
    "event-owain-writes-to-scotland-and-ireland.html": "Owain Glyndŵr’s Letters to Scotland and Ireland (1401)",
    "event-the-black-death.html": "The Black Death in Wales, 1349: a Third of the People Lost",
    "kings-gododdin.html": "Kings of Gododdin: Din Eidyn and the Men of the North",
    "battle-dyfed-raided.html": "Dyfed Raided by the Norse, c. 1001",
    "event-the-laws-in-wales-acts.html": "The Laws in Wales Acts 1535–1542 (Acts of Union) Explained",
    "event-the-methodist-revival.html": "The Welsh Methodist Revival (1735): Howell Harris",
    "event-the-senedd-building-opens.html": "The Senedd Building Opens, 2006: Slate and Timber in Cardiff Bay",
    "kings-efrog.html": "Kings of Efrog (Ebrauc): the British Kingdom of York",
    "legend-afanc.html": "The Afanc: the River Monster of the Conwy Valley",
    "place-ewloe.html": "Ewloe Castle History: the Welsh Castle in the Woods",
    "text-annales-glyndwr.html": "Annales Owain Glyndŵr: the Chronicle of His Rising",
    "text-sages.html": "The Seven Sages of Rome in Welsh: Chwedleu Seith Doethon",
    "town-llanrhaeadr-ym-mochnant.html": "Llanrhaeadr-ym-Mochnant: Where the Welsh Bible Was Made",
    "town-trawsfynydd.html": "Trawsfynydd History: Hedd Wyn and the Black Chair",
    "book-aneirin.html": "The Book of Aneirin: the Manuscript of Y Gododdin",
    "library-dagrau-yr-awen.html": "Dagrau yr Awen: Iolo’s Elegy for Lewis Hopcyn, Welsh and English",   # under 65 characters (site check, 7 Dec 2026)
    "library-myvyrian-archaiology-poems-10.html": "Cynddelw, the Hirlas of Owain Cyfeiliog and Gwynfardd Brycheiniog",   # under 65 characters (site check, 7 Dec 2026)
    "library-myvyrian-archaiology-prose-03.html": "Bonedd y Saint: The Descent of the Saints of Britain",   # under 65 characters (site check, 7 Dec 2026)
    "library-purdan-padric.html": "Patrick’s Purgatory and Other Holy Stories, Welsh and English",   # under 65 characters (site check, 7 Dec 2026)
    "person-mark-williams-snooker.html": "Mark Williams (Snooker): Three-Time World Champion from Cwm",   # under 65 characters (site check, 7 Dec 2026)
    "person-mwrog.html": "Saint Mwrog: Patron of the Llanfwrogs by Ruthin and in Anglesey",   # under 65 characters (site check, 7 Dec 2026)
    "person-nidan.html": "Saint Nidan: Confessor of Penmon, Founder of Llanidan",   # under 65 characters (site check, 7 Dec 2026)
    "person-serigi.html": "Saint Serigi of Anglesey, Whose Shrine Stood at Holyhead",   # under 65 characters (site check, 7 Dec 2026)
    "story-arthurs-battles.html": "King Arthur’s Battles: Badon, Llongborth and Camlann in Wales",   # under 65 characters (site check, 7 Dec 2026)
    "story-brut-chronicles-of-england.html": "The Brut, or Chronicles of England: A History Begun With Brutus",   # under 65 characters (site check, 7 Dec 2026)
    "story-calennig.html": "Calennig: The New Year Tradition and Hen Galan in Cwm Gwaun",   # under 65 characters (site check, 7 Dec 2026)
    "story-daily-life-early-medieval-wales.html": "Daily Life in Early Medieval Wales: Homes, Crafts and Trade",   # under 65 characters (site check, 7 Dec 2026)
    "story-earlier-madoc.html": "The Earlier Madoc: Arthur’s Brother Who Sailed to America",   # under 65 characters (site check, 7 Dec 2026)
    "story-gerald-description-of-wales.html": "Gerald’s Description of Wales: The Welsh at Their Best",   # under 65 characters (site check, 7 Dec 2026)
    "story-hu-gadarn.html": "Hu Gadarn: Hu the Mighty, Who Led the Welsh to Britain",   # under 65 characters (site check, 7 Dec 2026)
    "story-llyr-and-his-daughters.html": "Llŷr and His Daughters: Cordelia, First Queen of the Britons",   # under 65 characters (site check, 7 Dec 2026)
    "story-male-voice-choirs.html": "Welsh Male Voice Choirs: From Caradog’s Côr Mawr to Treorchy",   # under 65 characters (site check, 7 Dec 2026)
    "story-neglected-british-history.html": "Neglected British History: Petrie and the Brut of Tysilio",   # under 65 characters (site check, 7 Dec 2026)
    "story-revolution-1688-william-lloyd.html": "Wales and the Revolution of 1688: Bishop William Lloyd",   # under 65 characters (site check, 7 Dec 2026)
    "story-star-map-of-west-wales.html": "The Star Map of West Wales: Stones and Cairns That Mirror the Sky",   # under 65 characters (site check, 7 Dec 2026)
    "story-the-daffodil.html": "The Daffodil, National Flower of Wales, and St David’s Day",   # under 65 characters (site check, 7 Dec 2026)
    "story-wealth-of-the-west.html": "Wealth of the West: Gold, Copper and Learning in Ancient Wales",   # under 65 characters (site check, 7 Dec 2026)
    "story-welsh-and-hebrew.html": "Welsh and Hebrew: John Davies, Charles Edwards, Henry Rowlands",   # under 65 characters (site check, 7 Dec 2026)
    "story-welsh-names-return.html": "Yr Wyddfa, Eryri and Bannau Brycheiniog: The Names Come Home",   # under 65 characters (site check, 7 Dec 2026)
    "text-ann-griffiths-myrtles.html": "Ann Griffiths’s Hymns: ‘Wele’n Sefyll’ and ‘Rhyfedd, Rhyfedd’",   # under 65 characters (site check, 7 Dec 2026)
    "text-lewys-glyn-cothi-chester-outlaw.html": "Lewys Glyn Cothi the Outlaw: Poems of Chester and Flint",   # under 65 characters (site check, 7 Dec 2026)
    "text-pantycelyn-long-poems.html": "Pantycelyn’s Long Poems: Golwg ar Deyrnas Crist and Theomemphus",   # under 65 characters (site check, 7 Dec 2026)
    "text-prydydd-moch-englynion-llywelyn.html": "Prydydd y Moch’s Englynion to Llywelyn, King of Aberffraw",   # under 65 characters (site check, 7 Dec 2026)
}

D = {   # English search descriptions
    "story-the-cymry.html": "Who are the Cymry? The people of Wales and the Welsh: their name from combrogi, fellow countrymen, their language, laws, flag and anthem, and Wales today.",
    "story-laws-in-wales-acts.html": "How the Laws in Wales Acts of 1535 and 1542 swept away the Law of Hywel, made English the language of the courts and of office, and how the Cymry kept their language.",
    "event-tonypandy-riots.html": "November 1910: Rhondda miners on strike for a fair wage faced police and troops at Tonypandy. What happened, why, and how the valleys remember it.",
    "event-wales-beat-the-all-blacks-1953.html": "Wales beat New Zealand 13–8 at Cardiff Arms Park in December 1953, their third win in four games against the All Blacks. The match and the men.",
    "town-milford-haven.html": "Harri Tudur landed near Milford Haven in 1485 on his way to Bosworth; Quaker whalers from Nantucket built the town in the 1790s. Its full history.",
    "event-the-welsh-tract.html": "In 1682 Welsh Quakers bought 40,000 acres in Pennsylvania. Bryn Mawr, Merion and Radnor still carry their names. The story of the Welsh Tract.",
    "story-longbow.html": "Gwent was famed for its archers and their bows long before Crécy and Agincourt. How Welsh archers made the longbow famous, from Gerald of Wales to the Hundred Years War.",
    "town-bridgend.html": "Bridgend, Pen-y-bont ar Ogwr: the market town on the Ogmore between the castles of Newcastle and Coity. Its history and what its name means.",
    "town-chepstow.html": "Chepstow castle, begun in 1067, is the oldest surviving stone castle in Britain. The history of Chepstow (Cas-gwent) on the Wye, and what its name means.",
    "town-pontypool.html": "Pontypool became famous for japanned tinware in the 18th century and for its international rugby forwards in the 20th. The history of Pont-y-pŵl, Torfaen.",
    "town-blaenau-ffestiniog.html": "The slate town that roofed the world in the 1800s, and still speaks Welsh. Blaenau Ffestiniog’s quarries, people and World Heritage story.",
    "town-rhayader.html": "The Lord Rhys built a castle at Rhayader in 1177 and Rebecca broke its toll gates in 1843. The history of Rhaeadr Gwy, the first town on the Wye.",
    "event-the-britannia-bridge.html": "Robert Stephenson’s tubular iron bridge of 1850 carried the railway over the Menai Strait to Môn. How it was built, the fire of 1970, and today.",
    "town-pontypridd.html": "William Edwards’s bridge of 1756 was the longest single-arch stone bridge in Britain, and Hen Wlad Fy Nhadau was written here in 1856. Pontypridd’s history.",
    "town-barry.html": "Barry Docks, opened in 1889, were for a time the greatest coal-exporting port in the world. The history of Barry (Y Barri) in the Vale of Glamorgan.",
    "place-chirk.html": "Chirk Castle, Castell y Waun: a border castle of the 1290s above the Ceiriog valley, home of the Myddeltons since 1595. Its history and what to see.",
    "person-yr-arglwydd-rhys.html": "Rhys ap Gruffudd, the Lord Rhys, ruled Deheubarth for forty years, built castles and held the first recorded eisteddfod at Cardigan in 1176. His life.",
    "event-protest-at-trefechan-bridge.html": "In February 1963 members of Cymdeithas yr Iaith sat down on Trefechan Bridge in Aberystwyth: the first protest for the Welsh language.",
    "person-patrick.html": "Saint Patrick was a Briton, taken from his home by Irish raiders as a boy. He escaped, then went back as a bishop to bring the faith to Ireland.",
    "event-cardiff-named-capital.html": "On 20 December 1955 the government recognised Cardiff as the capital city of Wales. How Wales got its capital city, and what it meant.",
    "place-bethlehem.html": "A small village in the Tywi valley named after its chapel. Every December thousands of Christmas cards are posted here for the Bethlehem postmark.",
    "town-burry-port.html": "A coal port of the 1830s where Amelia Earhart landed in June 1928, the first woman to cross the Atlantic by air. The history of Burry Port, Porth Tywyn.",
    "town-pembroke.html": "Harri Tudur, who became Henry VII, was born in Pembroke Castle in 1457. The history of Pembroke (Penfro), its castle and its town walls.",
    "event-under-milk-wood.html": "In January 1954 the BBC broadcast Dylan Thomas’s play for voices, Under Milk Wood, with Richard Burton as First Voice. The story of Llareggub.",
    "town-llantrisant.html": "The hilltop town where Dr William Price tried to cremate his infant son in 1884. He was found not guilty, and cremation was confirmed lawful. Llantrisant’s history.",
    "town-llanwrtyd-wells.html": "Llanwrtyd Wells claims to be the smallest town in Britain. William Williams Pantycelyn was curate here. Its spa, its people and its history.",
    "legend-gelert.html": "Prince Llywelyn’s faithful hound Gelert, a cradle, a wolf, and a mistake that could not be undone. The story behind the grave at Beddgelert.",
    "town-harlech.html": "Edward I’s castle on its rock was taken by Owain Glyndŵr in 1404 and became his court and capital. Harlech’s history, from the Mabinogi to today.",
    "story-castles.html": "More than 800 castle sites in a country you can cross in an afternoon. Why Wales has so many castles for its size, and who built them.",
    "town-merthyr-tydfil.html": "The iron capital of the world in the early 1800s, where the red flag was raised in the Merthyr Rising of 1831. The history of Merthyr Tudful.",
    "battle-irfon-bridge-cilmeri.html": "On 11 December 1282 Llywelyn ap Gruffudd, Prince of Wales, was killed near Cilmeri by the river Irfon. The battle, the day and the memorial stone.",
    "place-caernarfon.html": "Edward I’s great castle on the Menai, with banded walls like Constantinople, now a World Heritage Site. Caernarfon Castle’s history and what to see.",
    "event-the-laws-in-wales-acts.html": "The Laws in Wales Acts of 1535 and 1542, often called the Acts of Union: what they said, what they did to the Welsh language, and how Wales endured.",
    "place-ewloe.html": "A Welsh castle hidden in a wooded hollow in Flintshire, near where Owain Gwynedd ambushed Henry II’s army in 1157. Ewloe Castle’s history.",
}

TC = {   # Welsh search titles (the name people type first)
    "story-the-cymry.html": "Y Cymry: Cymru a’r Cymry, Pwy Ydyn Nhw a’u Henw",
    "story-the-leek.html": "Y Genhinen, Arwyddlun Cymru: Dewi Sant, y Saethwyr a Gŵyl Ddewi",
    "story-the-daffodil.html": "Y Genhinen Bedr, Blodyn Cenedlaethol Cymru",
    "story-the-welsh-harp.html": "Y Delyn Gymreig: Hanes y Delyn Deires a Thelynorion Cymru",
    "story-lovespoons.html": "Llwyau Caru Cymru: Hanes ac Ystyr y Llwy Garu",
    "story-mari-lwyd.html": "Y Fari Lwyd: Hen Draddodiad y Calan a’r Pwnco",
    "story-welsh-costume.html": "Y Wisg Gymreig: yr Het Dal, y Siôl, Arglwyddes Llanofer a Salem",
    "story-male-voice-choirs.html": "Corau Meibion Cymru: Hanes o Gôr Mawr Caradog i Dreorci",
    "story-latin-lawbooks.html": "Llyfrau Cyfraith Lladin Cymru: Cyfraith Hywel Dda yn Lladin",
    "story-llywelyn-and-the-conquest.html": "Llywelyn ap Gruffudd a’r Frwydr dros Gymru (1258–1284)",
    "story-golden-age.html": "Cymru yn yr Oesoedd Tywyll: Oes Aur y Seintiau, 400–1000 OC",
    "story-laws-in-wales-acts.html": "Y Deddfau Uno 1535 a 1542: sut collodd Cymru ei chyfraith",
    "town-port-eynon.html": "Port Eynon (Porth Einon), Gŵyr: hanes y pentref",
    "town-aberdare.html": "Hanes Aberdâr (Aberdare): Athen Cymru",
    "event-owain-gwynedd-dies.html": "Owain Gwynedd (1170): Tywysog cyntaf y Cymry",
    "person-waldo-williams.html": "Waldo Williams: bywyd bardd Dail Pren a’r Preselau",
    "person-catherine-zeta-jones.html": "Catherine Zeta-Jones: o Abertawe i’r Oscar",
    "person-cerys-matthews.html": "Cerys Matthews: Catatonia a ‘International Velvet’",
    "town-port-talbot.html": "Hanes Port Talbot: y gwaith dur, Burton a Hopkins",
    "town-llanfair-caereinion.html": "Hanes Llanfair Caereinion a’i rheilffordd fach",
    "place-caernarfon.html": "Castell Caernarfon: hanes y castell a’r muriau",
    "place-menai.html": "Pont y Borth (Menai Bridge): hanes pont Telford",
    "person-phil-bennett.html": "Phil Bennett: maswr Felinfoel a’r cais enwocaf erioed",
    "town-gorseinon.html": "Hanes Gorseinon: glo, tunplat a Diwygiad 1904",
    "event-cardiff-named-capital.html": "Pryd daeth Caerdydd yn brifddinas Cymru? 1955",
    "place-aberfan.html": "Trychineb Aberfan 1966: yr ysgol a’r ardd goffa",
    "event-protest-at-trefechan-bridge.html": "Protest Pont Trefechan 1963: Cymdeithas yr Iaith",
    "library-enwogion-cymru.html": "Enwogion Cymru (1852): geiriadur bywgraffiadol Robert Williams",
    "era-kings.html": "Oes y Brenhinoedd yng Nghymru: Rhodri, Hywel a Gruffudd",
    "person-gwyn-thomas.html": "Gwyn Thomas: nofelydd doniol y Rhondda",
    "person-iolo-morganwg.html": "Iolo Morganwg: sylfaenydd Gorsedd y Beirdd",
    "person-ray-milland.html": "Ray Milland: yr actor Cymreig cyntaf i ennill Oscar",
    "person-hywel-dda.html": "Hywel Dda: brenin a chyfreithiau Cymru",
    "person-madog.html": "Madog ab Owain Gwynedd: y tywysog a hwyliodd i America",
    "person-rob-brydon.html": "Rob Brydon: Wncwl Bryn, Gavin & Stacey a mwy",
    "town-brymbo.html": "Hanes Brymbo: John Wilkinson a’r gwaith haearn",
    "town-tonypandy.html": "Hanes Tonypandy: terfysgoedd 1910 a’r Rhondda",
    "kings-gwy-a-hafren.html": "Brenhinoedd Buellt, Gwrtheyrnion a Rhwng Gwy a Hafren",   # under 65 characters (site check, 7 Dec 2026)
    "library-giles-documents-inscr.html": "Arysgrifau ar ddarnau arian a meini: nodiadau Giles",   # under 65 characters (site check, 7 Dec 2026)
    "library-historie-cambria-dafydd-ab-owain.html": "Dafydd ab Owain a Llywelyn ab Iorwerth (Historie of Cambria)",   # under 65 characters (site check, 7 Dec 2026)
    "library-iolo-poems-1794-part-2.html": "Cerddi Iolo 1794, rhan 2: o ‘The Learned Ignorants’ ymlaen",   # under 65 characters (site check, 7 Dec 2026)
    "library-iolo-poems-1794-part-3.html": "Cerddi Iolo 1794, rhan 3: o ‘On the Approach of Winter’ ymlaen",   # under 65 characters (site check, 7 Dec 2026)
    "story-arthurs-battles.html": "Brwydrau Arthur: Baddon, Llongborth a Chamlan yng Nghymru",   # under 65 characters (site check, 7 Dec 2026)
    "story-brut-chronicles-of-england.html": "Y Brut, neu Gronicl Lloegr: Hanes a Ddechreuodd Gyda Brutus",   # under 65 characters (site check, 7 Dec 2026)
    "story-brycheiniog-holds-on.html": "Brycheiniog yn Dal ei Dir, 1093–1282",   # under 65 characters (site check, 7 Dec 2026)
    "story-calennig.html": "Calennig: Traddodiad y Flwyddyn Newydd a’r Hen Galan",   # under 65 characters (site check, 7 Dec 2026)
    "story-clydach-ironworks.html": "Gwaith Haearn Clydach a Bryn Llanelli ym Mrycheiniog",   # under 65 characters (site check, 7 Dec 2026)
    "story-david-samwell.html": "David Samwell: y Llawfeddyg a Welodd y Capten Cook yn Syrthio",   # under 65 characters (site check, 7 Dec 2026)
    "story-dynasty-of-the-holy-grail.html": "Llinach y Greal: Anna, Gweirydd a Gwaed Brenhinol Prydain",   # under 65 characters (site check, 7 Dec 2026)
    "story-hillforts.html": "Bryngaerau Cymru: o Dre’r Ceiri a Chaer Caradog i’r llysoedd",   # under 65 characters (site check, 7 Dec 2026)
    "story-iron-and-tinplate.html": "Haearn a thunplat: sut yr adeiladodd Cymru’r byd diwydiannol",   # under 65 characters (site check, 7 Dec 2026)
    "story-lost-tribes.html": "Y Cymry a Llwythau Coll Israel: Hen Gred am Ddechreuadau’r Cymry",   # under 65 characters (site check, 7 Dec 2026)
    "story-poets-of-brycheiniog.html": "Beirdd Brycheiniog: Hywel Dafi, Huw Cae Llwyd, Hywel ap Goronwy",   # under 65 characters (site check, 7 Dec 2026)
    "story-pytheas.html": "Pytheas a’r Brythoniaid: beth a ysgrifennodd Strabo go iawn",   # under 65 characters (site check, 7 Dec 2026)
    "story-rhys.html": "Yr Arglwydd Rhys ap Gruffudd a’r eisteddfod gyntaf",   # under 65 characters (site check, 7 Dec 2026)
    "story-silver-and-lead.html": "Arian yn y bryniau: ‘Potosí Cymru’ a Bathdy Aberystwyth",   # under 65 characters (site check, 7 Dec 2026)
    "story-stones.html": "Meini hirion Cymru: y cerrig ogam a’r croesau mawr",   # under 65 characters (site check, 7 Dec 2026)
    "story-terraces.html": "Tai teras y gweithwyr haearn: cartrefi’r Gymru ddiwydiannol",   # under 65 characters (site check, 7 Dec 2026)
    "story-welsh-and-hebrew.html": "Cymraeg a Hebraeg: John Davies, Charles Edwards a Henry Rowlands",   # under 65 characters (site check, 7 Dec 2026)
    "text-ann-griffiths-myrtles.html": "Emynau Ann Griffiths: ‘Wele’n Sefyll’ a ‘Rhyfedd, Rhyfedd’",   # under 65 characters (site check, 7 Dec 2026)
    "text-iolo-goch-kings-captains.html": "Cerddi Iolo Goch i’r Brenin Edward a Chapteiniaid Gwynedd",   # under 65 characters (site check, 7 Dec 2026)
    "text-pantycelyn-long-poems.html": "Cerddi Hir Pantycelyn: Golwg ar Deyrnas Crist a Theomemphus",   # under 65 characters (site check, 7 Dec 2026)
    "text-pantycelyn-saviour.html": "Emynau Hiraeth a’r Gwaredwr gan William Williams Pantycelyn",   # under 65 characters (site check, 7 Dec 2026)
}

DC = {   # Welsh search descriptions
    "book-peniarth.html": "Casglodd Robert Vaughan o’r Hengwrt lawysgrifau Peniarth yn yr ail ganrif ar bymtheg. Mae’r casgliad yn cynnwys Llyfr Du Caerfyrddin a Llyfr Taliesin.",   # the old one stopped halfway (audit 21 Dec 2026)
    "story-the-cymry.html": "Pwy yw’r Cymry? Pobl Cymru: eu henw o combrogi, cyd-wladwyr, eu hiaith, eu cyfraith, eu baner a’u hanthem, a Chymru heddiw.",
    "story-laws-in-wales-acts.html": "Sut yr ysgubodd Deddfau 1535 a 1542 Gyfraith Hywel ymaith a gwneud y Saesneg yn iaith y llysoedd a’r swyddi, a sut y cadwodd y Cymry eu hiaith.",
    "town-port-eynon.html": "Port Eynon ar arfordir Gŵyr: pentref y pysgotwyr wystrys, ger Ogof Paviland a ‘Arglwyddes Goch’ Paviland. Hanes y pentref a’r enw.",
    "person-waldo-williams.html": "Bardd heddwch o Sir Benfro. Mae ei unig gyfrol i oedolion, Dail Pren (1956), ymhlith y mwyaf yn y Gymraeg. Ei fywyd, ei gerddi a’r Preselau.",
    "event-cardiff-named-capital.html": "Ar 20 Rhagfyr 1955 cydnabu’r llywodraeth Gaerdydd yn brifddinas Cymru. Sut cafodd Cymru ei phrifddinas, a beth oedd ei ystyr.",
    "place-aberfan.html": "Ar 21 Hydref 1966 llithrodd tomen lo ar Ysgol Pantglas yn Aberfan. Hanes y dydd, y plant a gollwyd, a’r ardd goffa lle bu’r ysgol.",
    "event-protest-at-trefechan-bridge.html": "Ym mis Chwefror 1963 eisteddodd aelodau Cymdeithas yr Iaith ar Bont Trefechan yn Aberystwyth: y brotest gyntaf dros y Gymraeg.",
}

# Batch 2 (24 Nov 2026): the other pages Google showed 1–4 times in the week to 22 Nov. Titles only; their own
# descriptions already read well.
T2 = {
    "text-bleddyn.html": "Bleddyn Fardd’s Elegies for Llywelyn and the Last Princes",
    "event-welsh-for-every-child.html": "Welsh for Every Child, 1988: Welsh in the National Curriculum",
    "place-tonypandy.html": "Tonypandy: the Rhondda Town of the 1910 Strike",
    "town-talley.html": "Talley History: the Lord Rhys’s Abbey of the White Canons",
    "book-brut-brenhinedd.html": "Brut y Brenhinedd: the Welsh History of the Kings of Britain",
    "event-escape-from-tenby.html": "Harri Tudur’s Escape from Tenby to Brittany, 1471",
    "event-free-prescriptions.html": "Free Prescriptions in Wales, 2007: First in Britain",
    "event-geralds-journey.html": "Gerald of Wales’s Journey Through Wales, 1188",
    "event-harri-tudur-is-born.html": "Harri Tudur Born at Pembroke Castle, 1457: the Son of Prophecy",
    "event-john-jenkins-sentenced.html": "John Jenkins and MAC: the Trial at Mold, 1970",
    "event-nests-sons-sail-for-ireland.html": "Nest’s Sons Sail for Ireland, 1169: the Cymry Who Went First",
    "event-newport-and-rebecca.html": "The Newport Rising and the Rebecca Riots, 1839",
    "event-pembroke-dock.html": "Pembroke Dock, 1814: the Royal Dockyard of 250 Ships",
    "event-the-abbey-works.html": "The Abbey Steelworks, Port Talbot, 1951: Biggest in Europe",
    "event-the-fortress-at-caerleon.html": "Caerleon Roman Fortress (Isca), c. AD 75: the Legion’s Base",
    "event-the-ricemarch-psalter.html": "The Ricemarch Psalter, c. 1079: a Welsh Masterpiece of Llanbadarn",
    "event-the-songs-of-heledd.html": "Canu Heledd: the Songs of Heledd for Cynddylan’s Hall",
    "kings-meirionnydd.html": "Kings of Meirionnydd: Every Ruler, in Order",
    "person-t-h-parry-williams.html": "T. H. Parry-Williams: Chair and Crown Twice, Poet of Rhyd-ddu",
    "person-tom-parry-jones.html": "Tom Parry Jones: the Welshman Who Invented the Breathalyser",
    "saints-ceredigion.html": "Saints of Ceredigion: Padarn, Llanbadarn and Cardigan Bay",
    "text-dares.html": "The History of Dares: Troy in Welsh, Before Brutus Sailed",
    "town-kenfig.html": "Kenfig History: the Lost Town Under the Sand Dunes",
    "town-saundersfoot.html": "Saundersfoot History: the Harbour Built for Anthracite",
    "town-st-clears.html": "St Clears History: Norman Mound, Priory and Rebecca",
    "event-strata-florida.html": "Strata Florida Abbey, 1164: Burial Place of the Princes",
    "event-the-council-at-aberdyfi.html": "The Council at Aberdyfi, 1216: Llywelyn Fawr Leads Wales",
    "kings-dyfed.html": "Kings of Dyfed: Every Ruler of the South-West, in Order",
    "book-chirk.html": "The Black Book of Chirk: the Oldest Welsh Laws of Hywel Dda",
    "book-hendregadredd.html": "The Hendregadredd Manuscript: the Poets of the Princes",
    "event-a-world-record.html": "Colin Jackson’s World Record, 1993: 12.91 in the Hurdles",
    "event-battle-of-bryn-glas.html": "Battle of Bryn Glas (Pilleth), 1402: Glyndŵr’s Great Victory",
    "event-cadwallon-defeats-northumbria.html": "Cadwallon of Gwynedd Defeats Northumbria, c. AD 633",
    "event-early-written-welsh.html": "The Oldest Written Welsh: the Surexit Memorandum, c. AD 820",
    "event-geraint-thomas-wins-the-tour.html": "Geraint Thomas Wins the Tour de France, 2018: a Welsh First",
    "event-patrick-goes-to-ireland.html": "Saint Patrick Goes Back to Ireland, c. AD 432",
    "event-the-book-of-the-three-birds.html": "Llyfr y Tri Aderyn, 1653: Morgan Llwyd’s Book of the Three Birds",
    "event-the-castles-become-world-heritage.html": "Welsh Castles Become World Heritage, 1986: the Four Castles",
    "event-the-first-railway-locomotive.html": "The First Railway Locomotive: Trevithick at Merthyr, 1804",
    "event-the-lord-rhys.html": "The Lord Rhys Becomes Ruler of Deheubarth, 1155",
    "event-the-ryder-cup-in-wales.html": "The Ryder Cup at Celtic Manor, 2010: Golf Comes to Wales",
    "event-the-swansea-blitz.html": "The Swansea Blitz, February 1941: Three Nights of Fire",
    "event-tryweryn.html": "Tryweryn, 1965: the Drowning of Capel Celyn",
    "kings-gwy-a-hafren.html": "Kings of Buellt, Gwrtheyrnion and Rhwng Gwy a Hafren",
    "legend-arthur.html": "King Arthur in Wales: the Places That Remember Him",
    "legend-blodeuwedd.html": "Blodeuwedd: the Woman Made of Flowers, from the Mabinogi",
    "legend-cantre.html": "Cantre’r Gwaelod: the Drowned Kingdom Under Cardigan Bay",
    "legend-pwyll.html": "Pwyll and Rhiannon: the First Branch of the Mabinogi",
    "story-arthur.html": "King Arthur, King of the Britons: Badon, Camlan and Gwent",
    "person-cynfelyn.html": "Cunobelinus (Cynfelyn): King of the Britons Before Rome",
    "person-robert-jones-surgeon.html": "Sir Robert Jones: the Welsh Surgeon Who Pioneered X-Rays",
    "place-conwy.html": "Conwy Castle History: Edward I’s Fortress and Walled Town",
    "place-dinorwig.html": "The Slate Landscape of North Wales: World Heritage Quarries",
    "place-llanrhaeadr.html": "Llanrhaeadr-ym-Mochnant: William Morgan and the Welsh Bible",
    "place-penyberth.html": "Penyberth, 1936: the Fire at the Bombing School",
    "place-strataflorida.html": "Strata Florida Abbey History: Princes and Poets",
    "text-duran.html": "The Death of Duran Son of Arthur: Arthur’s Own Lament",
    "text-third-triads.html": "The Third Series of Triads: 126 Triads of the Island of Britain",
    "town-mountain-ash.html": "Mountain Ash History: Guto Nyth Brân and Nos Galan",
    "town-rhyl.html": "Rhyl History: from Fishing Village to Victorian Seaside Town",
    "town-st-asaph.html": "St Asaph History: the Cathedral City and William Morgan",
    "event-printing-comes-to-wales.html": "The First Printing Press in Wales, 1718: Isaac Carter",
    "event-the-first-welsh-medium-state-school.html": "The First Welsh-Medium State School, Llanelli, 1947",
    "town-y-felinheli.html": "Y Felinheli History: the Slate Port of Dinorwig",
    "battle-abergavenny.html": "Abergavenny, 1175: Seisyll ap Dyfnwal and the Men of Gwent",
    "battle-cetill.html": "The Battle of Cetill, 844: the Year Merfyn Frych Died",
    "battle-stalling-down-bryn-owain.html": "Stalling Down (Bryn Owain), 1403: Glyndŵr’s Victory by Cowbridge",
    "book-brut-tywysogion.html": "Brut y Tywysogion: the Chronicle of the Welsh Princes, 682–1282",
    "book-computus.html": "The Computus Fragment: Early Welsh on the Moon and Easter",
    "book-llanbeblig.html": "The Llanbeblig Hours: Caernarfon’s Painted Prayer Book",
    "book-peniarth-16.html": "Peniarth 16: the Oldest Triads of the Island of Britain",
    "event-a-prince-called-arthur.html": "Prince Arthur, 1486: Harri Tudur Names His Son After Arthur",
    "event-back-at-the-world-cup.html": "Wales at the 2022 World Cup: Back After 64 Years",
    "event-canwyll-y-cymry.html": "Canwyll y Cymry, 1681: Vicar Prichard’s Candle of the Welsh",
    "event-cardiff-becomes-a-city.html": "Cardiff Becomes a City, 1905: Coal and Cathays Park",
    "event-dafydd-ap-gwilym.html": "Dafydd ap Gwilym, c. 1340: Wales’s Greatest Poet of Love",
    "event-grand-slam-2008.html": "Wales Grand Slam 2008: Champions After the World Cup",
    "event-jesus-college-oxford.html": "Jesus College, Oxford, 1571: the Welsh College",
    "event-llywelyn-bren-rises.html": "Llywelyn Bren’s Rising, 1316: Glamorgan Against Its Lords",
    "event-national-library-and-museum.html": "National Library and National Museum of Wales Founded, 1907",
    "event-owain-lawgoch-sails.html": "Owain Lawgoch Sails from France to Claim Wales, 1372",
    "event-padarn-at-llanbadarn-fawr.html": "Saint Padarn Founds Llanbadarn Fawr, c. AD 550",
    "event-parliament-at-machynlleth.html": "Glyndŵr’s Parliament at Machynlleth, 1404",
    "event-pontcysyllte-world-heritage.html": "Pontcysyllte Aqueduct Becomes World Heritage, 2009",
    "event-riothamus-king-of-the-britons-crosses-to-gaul.html": "Riothamus, King of the Britons, Crosses to Gaul, c. AD 469",
    "event-the-bible-revised.html": "The 1620 Welsh Bible: Parry and Davies Revise William Morgan",
    "event-the-church-in-wales.html": "The Church in Wales Disestablished, 1920",
    "event-the-circulating-schools.html": "Griffith Jones’s Circulating Schools, 1731: Wales Learns to Read",
    "event-the-depression.html": "The Depression in Wales, 1930s: the Valleys’ Hardest Years",
    "event-the-first-assembly-election.html": "The First Welsh Assembly Election, 1999",
    "event-the-first-grand-slam.html": "Wales Win the First Grand Slam, 1908",
    "event-the-first-welsh-medium-secondary-school.html": "Ysgol Glan Clwyd, 1956: the First Welsh-Medium Secondary School",
    "event-the-four-branches-are-written.html": "The Four Branches of the Mabinogi Written, c. 1090",
    "event-the-history-of-the-kings-of-britain.html": "Geoffrey of Monmouth’s History of the Kings of Britain, c. 1136",
    "event-the-llanelli-riots.html": "The Llanelli Riots of 1911: the Railway Strike Shootings",
    "event-the-march-to-liverpool.html": "Capel Celyn Marches on Liverpool, 1956: Saving Tryweryn",
    "event-the-wales-coast-path.html": "The Wales Coast Path, 2012: 870 Miles Round a Nation",
    "event-wales-at-the-world-cup.html": "Wales at the 1958 World Cup: Quarter-Finals Against Pelé",
    "kings-ceredigion.html": "Kings of Ceredigion and Seisyllwg: Every Ruler, in Order",
    "kings-elfed.html": "Kings of Elfed (Elmet): the British Kingdom of Yorkshire",
    "kings-rheged.html": "Kings of Rheged: Urien, Owain and the Old North",
    "legend-macsen.html": "The Dream of Macsen Wledig: the Emperor Who Married in Arfon",
    "legend-taliesin.html": "Ceridwen’s Cauldron and the Birth of Taliesin",
    "story-bruts.html": "Brut y Tywysogion and Brut y Brenhinedd: the Welsh Chronicles",
    "story-stones.html": "Standing Stones of Wales: Meini Hirion and Ogham Stones",
    "story-tryweryn.html": "Cofiwch Dryweryn: the Drowning of Capel Celyn, Told in Full",
    "mabinogi-peredur.html": "Peredur Son of Efrog: the Welsh Romance of the Grail",
    "person-arthur.html": "King Arthur: King of the Britons, of Gwent and Glywysing",
    "person-eliwlod.html": "Eliwlod ap Madog: Arthur’s Nephew, the Eagle of the Poem",
    "person-eluned-morgan.html": "Eluned Morgan: the First Woman First Minister of Wales",
    "person-mererid-hopwood.html": "Mererid Hopwood: the First Woman to Win the Eisteddfod Chair",
    "person-terry-matthews.html": "Sir Terry Matthews: Newport’s Telecoms Billionaire",
    "place-caerwent.html": "Caerwent Roman Town (Venta Silurum): the Finest Roman Walls",
    "place-dolwyddelan.html": "Dolwyddelan Castle: Llywelyn the Great’s Tower in Eryri",
    "place-epynt.html": "Mynydd Epynt: the Welsh Community Cleared in 1940",
    "story-epynt.html": "Cofiwch Epynt: How 219 People Lost Their Mountain in 1940",
    "town-llangammarch-wells.html": "Llangammarch Wells: John Penry, Epynt Ponies and a Barium Spa",
    "person-john-penry.html": "John Penry of Cefn Brith: the Welsh Martyr and His Four Bibles",
    "place-llanddowror.html": "Llanddowror: Griffith Jones and the Circulating Schools",
    "place-pilleth.html": "Pilleth and Bryn Glas: Glyndŵr’s Battlefield of 1402",
    "text-huan.html": "The Deceiving of Huan: Gwydion and the Milky Way",
    "text-sycharth.html": "Iolo Goch’s Poem to Sycharth, Owain Glyndŵr’s Court",
    "topic-women.html": "Famous Welsh Women in History: a Guide",
    "town-meifod.html": "Meifod History: Mathrafal and the Kings of Powys",
    "town-montgomery.html": "Montgomery History: the 1267 Treaty and Llywelyn’s Title",
    "town-nefyn.html": "Nefyn History: Herring, Princes and Edward I’s Round Table",
    "town-st-fagans.html": "St Fagans History: the Museum and the 1648 Battle",
    "event-joseph-of-arimathea-comes-to-ynys-wydrin.html": "Joseph of Arimathea Comes to Ynys Wydrin (Glastonbury), AD 63",
    "person-richard-pennant.html": "Richard Pennant, Lord Penrhyn, and the Penrhyn Slate Quarry",
    "person-sulien.html": "Sulien of Llanbadarn: Bishop of St Davids, Wisest of the Britons",
    "text-eagle.html": "Arthur and the Eagle: the Old Welsh Poem of Eliwlod",
    "battle-builth-taken.html": "Builth Castle Taken by Llywelyn ap Gruffudd, 1260",
    "battle-caereinion-castle.html": "Caereinion Castle, 1167: Owain Gwynedd and the Lord Rhys",
    "battle-campstone-hill.html": "Campstone Hill, 1404: Glyndŵr in Herefordshire",
    "battle-castell-y-bere.html": "Castell y Bere, 1283: Dafydd ap Gruffudd’s Last Stand",
    "battle-gwrgystu-and-llanrwst.html": "Gwrgystu and Llanrwst, 954: the Royal Houses at War",
    "battle-llywelyns-rising-of-1212.html": "Llywelyn the Great’s Rising of 1212 Against King John",
    "battle-maes-cogwy.html": "Maes Cogwy (Maserfield), 642: Oswald Falls",
    "battle-narberth-and-wiston.html": "Narberth and Wiston, 1220: Llywelyn the Great in Dyfed",
    "battle-radnor.html": "Radnor, 1196: the Lord Rhys’s Last Great Campaign",
    "battle-rhodri-beats-the-vikings.html": "Rhodri the Great Beats the Vikings, 856: Horm Is Killed",
    "battle-the-llanelli-railway-strike.html": "The Llanelli Railway Strike Shootings, 19 August 1911",
    "battle-the-siege-of-pembroke-1648.html": "The Siege of Pembroke, 1648: Poyer and Laugharne",
    "battle-the-viking-fleet-in-the-severn.html": "The Viking Fleet in the Severn, 915: Wales Fights Back",
    "battle-william-marshal-retakes-cardigan-and-carmarthen.html": "William Marshal Retakes Cardigan and Carmarthen, 1223",
    "book-classbook.html": "The Book of Commoneus: a Ninth-Century Welsh Schoolbook",
    "book-juvencus.html": "The Juvencus Englynion: the Oldest Welsh Poetry in Writing",
    "book-llandaf.html": "The Book of Llandaf (Liber Landavensis): Saints and Charters",
    "book-llyfr-ancr.html": "Llyfr Ancr Llanddewibrefi: the Book of the Anchorite, 1346",
    "event-armes-prydein.html": "Armes Prydein, c. AD 930: the Prophecy of Britain",
    "event-barry-docks-open.html": "Barry Docks Open, 1889: David Davies and the Coal Port",
    "event-battle-of-chester.html": "The Battle of Chester, c. AD 613: How the Welsh Became Cymry",
    "event-battle-of-mynydd-carn.html": "Battle of Mynydd Carn, 1081: Gruffudd ap Cynan Wins Gwynedd",
    "event-bomb-at-the-temple-of-peace.html": "MAC’s Bomb at the Temple of Peace, Cardiff, 1967",
    "event-bryn-celli-ddu.html": "Bryn Celli Ddu: Anglesey’s Midsummer Passage Tomb, c. 3000 BC",
    "event-caratacus-speaks-in-rome.html": "Caratacus’s Speech in Rome, AD 51: the Briton Who Won His Freedom",
    "event-caswallon-against-caesar.html": "Caswallon Against Julius Caesar, 54 BC",
    "event-counties-with-welsh-names.html": "Gwynedd, Powys and Dyfed Return: the New Counties of 1974",
    "event-cymru-fydd.html": "Cymru Fydd, 1886: Home Rule for Wales, Lloyd George and Tom Ellis",
    "event-football-association-of-wales.html": "The Football Association of Wales Founded, 1876",
    "event-glyndwrs-rising.html": "Owain Glyndŵr’s Rising, 1400: Proclaimed Prince of Wales",
    "event-gruffudd-ap-cynan-rebuilds-gwynedd.html": "Gruffudd ap Cynan Rebuilds Gwynedd, c. 1100",
    "event-gwynfor-and-s4c.html": "Gwynfor Evans and S4C, 1980: the Fast That Won a Channel",
    "event-hen-wlad-fy-nhadau.html": "Hen Wlad Fy Nhadau, 1856: How the Welsh Anthem Was Written",
    "event-henry-ii-turned-back.html": "Henry II Turned Back on the Berwyn, 1165",
    "event-john-daviess-dictionary.html": "John Davies of Mallwyd’s Welsh Dictionary, 1632",
    "event-keep-the-home-fires-burning.html": "Keep the Home Fires Burning, 1914: Ivor Novello’s Song",
    "event-keir-hardie-for-merthyr.html": "Keir Hardie Elected for Merthyr, 1900",
    "event-liverpool-says-sorry.html": "Liverpool Apologises for Tryweryn, 2005",
    "event-llywelyn-fawr-supreme.html": "Treaty of Worcester, 1218: Llywelyn the Great Supreme in Wales",
    "event-maelgwn-and-the-yellow-plague.html": "Maelgwn Gwynedd and the Yellow Plague, AD 547",
    "event-mary-joness-walk.html": "Mary Jones’s Walk to Bala for a Welsh Bible, 1800",
    "event-merfyn-frych.html": "Merfyn Frych Becomes King of Gwynedd, c. AD 825",
    "event-owain-gwynedd.html": "Owain Gwynedd Becomes King, 1137: Gwynedd Leads Wales",
    "event-pelagius.html": "Pelagius, c. AD 415: the Briton Who Challenged Augustine",
    "event-plaid-cymru-leads-wales.html": "Plaid Cymru Wins the 2026 Senedd Election: 43 of 96 Seats",
    "event-pontcysyllte-opens.html": "Pontcysyllte Aqueduct Opens, 1805: Telford’s Stream in the Sky",
    "event-revenge-for-rhodri.html": "Revenge for Rhodri, c. AD 881: Anarawd Wins at the Conwy",
    "event-rome-lets-go.html": "Rome Leaves Britain, AD 410: the British Kingdoms Rise",
    "event-tewdrig-at-tintern.html": "Tewdrig, King of Gwent, Wins at Tintern, c. AD 630",
    "event-the-aberfan-tribunal-reports.html": "The Aberfan Tribunal Report, 1967: the Coal Board to Blame",
    "event-the-abergele-martyrs.html": "The Abergele Martyrs, 1969: Alwyn Jones and George Taylor",
    "event-the-ambush-at-coed-eulo.html": "The Battle of Ewloe (Coed Eulo), 1157: Henry II Ambushed",
    "event-the-axe-factory-at-graig-lwyd.html": "Graig Lwyd Axe Factory, Penmaenmawr: Stone Age Wales",
    "event-the-bishops-palace-at-st-davids.html": "The Bishop’s Palace at St Davids, c. 1340",
    "event-the-book-of-llandaf.html": "The Book of Llandaf Written, c. 1125",
    "event-the-court-of-great-sessions.html": "The Court of Great Sessions, 1542: Wales’s Own Courts",
    "event-the-deisi-in-dyfed.html": "The Déisi in Dyfed, c. AD 380: Irish Kings and Ogham Stones",
    "event-the-equals-sign.html": "Who Invented the Equals Sign? Robert Recorde of Tenby, 1557",
    "event-the-family-at-trefeca.html": "Howell Harris’s Family at Trefeca, 1752",
    "event-the-ffestiniog-railway-carries-passengers.html": "Ffestiniog Railway, 1865: First Narrow-Gauge Passenger Line",
    "event-the-first-welsh-dictionary.html": "The First Welsh Dictionary: William Salesbury, 1547",
    "event-the-future-generations-act.html": "The Well-being of Future Generations Act, 2015: a World First",
    "event-the-gorsedd-joins-the-eisteddfod.html": "Iolo Morganwg’s Gorsedd Joins the Eisteddfod, Carmarthen, 1819",
    "event-the-henges-of-llandygai.html": "The Henges of Llandygái, c. 3000 BC: Stone Age Bangor",
    "event-the-millennium-stadium.html": "The Millennium Stadium Opens, 1999",
    "event-the-mirror-of-the-first-ages.html": "Drych y Prif Oesoedd, 1716: Theophilus Evans’s Proud History",
    "event-the-nato-summit.html": "The NATO Summit in Wales, 2014: Celtic Manor",
    "event-the-peoples-of-wales.html": "Silures, Ordovices, Demetae: the Peoples of Wales, c. 100 BC",
    "event-the-siege-of-harlech.html": "The Siege of Harlech, 1468: Men of Harlech",
    "event-the-silures-defeat-a-legion.html": "The Silures Defeat a Roman Legion, AD 52",
    "event-the-tripartite-indenture.html": "The Tripartite Indenture, 1405: Glyndŵr’s Greater Wales",
    "event-the-tywyn-stone.html": "The Tywyn Stone (Cadfan Stone): the Oldest Welsh Inscription",
    "event-the-visions-of-the-sleeping-bard.html": "Gweledigaetheu y Bardd Cwsc, 1703: Ellis Wynne’s Classic",
    "event-the-womens-peace-petition.html": "The Welsh Women’s Peace Petition, 1924: 390,296 Names to America",
    "event-tinkinswood.html": "Tinkinswood Burial Chamber: a 40-Tonne Capstone, c. 3800 BC",
    "event-twm-sion-cati.html": "Twm Siôn Cati, 1559: Thomas Jones of Tregaron",
    "event-tynged-yr-iaith.html": "Tynged yr Iaith, 1962: Saunders Lewis’s Lecture",
    "event-victory-at-cadfan.html": "Coed Llathen and Cymerau, 1257: Victory for Deheubarth",
    "legend-branwen.html": "Branwen Daughter of Llŷr: the Second Branch of the Mabinogi",
    "legend-twm.html": "Twm Siôn Cati: the Welsh Robin Hood of Tregaron",
    "story-copper-kingdom.html": "The Copper Kingdom: Parys Mountain, Anglesey",
    "story-fwa.html": "The Free Wales Army: Byddin Rhyddid Cymru",
    "story-glyndwr.html": "Owain Glyndŵr’s Letters: the Pennal Letter and More",
    "story-joseph.html": "Joseph of Arimathea in Britain: Glastonbury and the First Church",
    "story-rhys.html": "The Lord Rhys: Prince of Deheubarth and the First Eisteddfod",
    "story-world.html": "Wales and the World: Welsh People Who Changed It",
    "mabinogi-rhonabwy.html": "The Dream of Rhonabwy (Breuddwyd Rhonabwy): Arthur’s Camp",
    "person-adam-of-usk.html": "Adam of Usk: the Chronicler Who Saw Glyndŵr’s Age",
    "person-catrin-glyndwr.html": "Catrin Glyndŵr: Owain’s Daughter, Wife of Edmund Mortimer",
    "person-coel-hen.html": "Coel Hen: Old King Cole, Forefather of the Old North",
    "person-deiniol.html": "Saint Deiniol: Founder of Bangor Cathedral",
    "person-evan-roberts.html": "Evan Roberts: the 1904–05 Welsh Revival",
    "person-grace-williams.html": "Grace Williams: Barry’s Great Welsh Composer",
    "person-isaac-carter.html": "Isaac Carter: the First Printer in Wales, 1718",
    "person-isaac-roberts.html": "Isaac Roberts: the Welsh Astronomer Who Photographed Galaxies",
    "person-john-dee.html": "John Dee: Elizabeth I’s Welsh Mathematician and Adviser",
    "person-mark-drakeford.html": "Mark Drakeford: First Minister of Wales, 2018–2024",
    "person-michael-d-jones.html": "Michael D. Jones: Founder of Y Wladfa, Welsh Patagonia",
    "person-owain-ap-beli.html": "Owain ap Beli: King of Strathclyde, Victor of Strathcarron",
    "person-stepney-davies.html": "The Stepney Spare Wheel: Thomas and Walter Davies of Llanelli",
    "person-thomas-williams-llanidan.html": "Thomas Williams: the Copper King of Parys Mountain",
    "person-tommy-farr.html": "Tommy Farr: the Tonypandy Terror Who Fought Joe Louis",
    "person-tudur-aled.html": "Tudur Aled: the Greatest Poet of the Welsh Gentry",
    "place-botanic.html": "National Botanic Garden of Wales: Its History",
    "place-caerdrewyn.html": "Caer Drewyn Hillfort, Corwen: Owain Gwynedd and Glyndŵr",
    "place-fishguard.html": "Carregwastad Point: the Last Invasion of Britain, 1797",
    "place-llandaf.html": "Llandaff Cathedral History: Dyfrig, Teilo and Euddogwy",
    "place-llanfairpwll.html": "Llanfairpwllgwyngyll: the Longest Place Name and Its Story",
    "place-margam.html": "Margam Stones Museum: Early Christian Crosses of Glamorgan",
    "place-neathabbey.html": "Neath Abbey History: the Fairest Abbey in Wales",
    "place-powis.html": "Powis Castle History: the Red Castle of the Princes of Powys",
    "place-stfagans.html": "St Fagans National Museum of History: Its Story",
    "place-tomenymur.html": "Tomen y Mur: the Roman Fort with Its Own Amphitheatre",
    "place-trefeca.html": "Trefeca: Howell Harris’s Christian Community",
    "place-ybala.html": "Bala: Mary Jones, Thomas Charles and the Welsh Bible",
    "text-benfras-marwnad-dafydd.html": "Dafydd Benfras’s Elegy for Dafydd ap Llywelyn",
    "text-gwagedd.html": "Siôn Cent’s Vanity of the World: the Welsh Poem",
    "text-huail.html": "Arthur and Huail Son of Caw: Maen Huail in Ruthin",
    "text-llywelyn-fardd-arwyrain-owain.html": "Llywelyn Fardd’s Praise Poem for Owain Gwynedd",
    "text-months.html": "The Stanzas of the Months: Old Welsh Wisdom for Each Month",
    "text-pen54.html": "The Triads of Peniarth 54: Arthur’s Three Courts",
    "text-prydydd-moch-arwyrain-llywelyn.html": "Prydydd y Moch’s Praise of Llywelyn the Great",
    "topic-countryside.html": "Welsh Farming and Countryside History: a Guide",
    "town-connahs-quay.html": "Connah’s Quay History: the Port on the Dee",
    "town-llansanffraid-glan-conwy.html": "Llansanffraid Glan Conwy: Saint Ffraid and the Green Turf",
    "town-pembroke-dock.html": "Pembroke Dock History: the Royal Dockyard Town",
    "town-st-dogmaels.html": "St Dogmaels History: the Abbey and the Sagranus Stone",
    "trail-rebels.html": "Welsh Rebels and Risings: a History Trail",
    "trail-roman.html": "Roman Wales: Forts, Roads and Towns to Visit",
}

TC2 = {
    "event-dafydd-prince-of-wales.html": "Dafydd ap Llywelyn yn Dywysog Cymru",
    "event-prince-of-wales.html": "Llywelyn ap Gruffudd yn Dywysog Cymru",
    "event-the-menai-bridge.html": "Pont y Borth (1826): pont grog Telford dros y Fenai",
    "event-the-tywyn-stone.html": "Carreg Cadfan, Tywyn: yr arysgrif Gymraeg hynaf",
    "place-dolwyddelan.html": "Castell Dolwyddelan: tŵr Llywelyn Fawr yn Eryri",
    "place-rhuddlan.html": "Castell Rhuddlan a Statud Rhuddlan (1284)",
    "person-mark-williams-snooker.html": "Mark Williams: pencampwr snwcer y byd deirgwaith",
    "town-aberdaron.html": "Hanes Aberdaron: pererinion Enlli ac R. S. Thomas",
    "town-blaenau-ffestiniog.html": "Hanes Blaenau Ffestiniog: y dref a doeodd y byd",
    "town-llanfihangel-yng-ngwynfa.html": "Llanfihangel-yng-Ngwynfa: plwyf Ann Griffiths",
    "town-st-donats.html": "Hanes Sain Dunwyd (St Donat’s): y castell a Choleg Iwerydd",
    "town-st-fagans.html": "Hanes Sain Ffagan (St Fagans): yr amgueddfa a’r frwydr",
    "battle-llechryd.html": "Brwydr Llechryd (1088): Rhys ap Tewdwr yn ennill yn ôl",
    "legend-manawydan.html": "Manawydan fab Llŷr: Trydedd Gainc y Mabinogi",
    "place-chepstow.html": "Castell Cas-gwent: castell carreg hynaf Prydain sy’n sefyll",
    "place-llangollen.html": "Hanes Llangollen: y Ddyfrdwy a’r Eisteddfod",
    "trail-saints.html": "Seintiau a ffynhonnau sanctaidd Cymru: llwybr",
    "person-dewi-sant.html": "Dewi Sant: Nawddsant Cymru a’i fywyd",
    "topic-law.html": "Cyfraith a llywodraeth Cymru: o Hywel Dda i’r Senedd",
    "topic-sport.html": "Hanes chwaraeon Cymru: rygbi, pêl-droed a bocsio",
    "town-abergavenny.html": "Hanes y Fenni (Abergavenny): Gobannium a’r castell",
    "town-bridgend.html": "Hanes Pen-y-bont ar Ogwr (Bridgend) a’i gestyll",
    "town-builth-wells.html": "Hanes Llanfair-ym-Muallt (Builth Wells): Cilmeri a’r Sioe",
    "town-llanfihangel-crucorney.html": "Llanfihangel Crucornau: Tafarn y Skirrid, yr hynaf",
    "town-rhuddlan.html": "Hanes Rhuddlan: llys Gruffudd ap Llywelyn a’r castell",
    "visit-conwy.html": "Diwrnod yng Nghonwy: castell, Plas Mawr a’r Gogarth",
    "town-overton-on-dee.html": "Hanes Owrtyn (Overton-on-Dee): coed yw’r fynwent",
    "battle-bryn-derwin.html": "Brwydr Bryn Derwin (1255): buddugoliaeth Llywelyn",
    "legend-macsen.html": "Breuddwyd Macsen Wledig: yr ymerawdwr ac Arfon",
    "event-the-general-strike.html": "Y Streic Gyffredinol (1926) a glowyr Cymru",
    "event-the-llangollen-international-eisteddfod.html": "Eisteddfod Ryngwladol Llangollen (1947): canu dros heddwch",
    "event-the-swansea-blitz.html": "Blitz Abertawe (1941): tair noson o dân",
    "story-glyndwr.html": "Llythyrau Owain Glyndŵr: Llythyr Pennal a mwy",
    "story-welsh-not.html": "Y Welsh Not: hanes y gosb a’r frwydr dros yr iaith",
    "place-fishguard.html": "Carreg Wastad (1797): y goresgyniad olaf ar Brydain",
    "place-hafod.html": "Gwaith Copr yr Hafod: Abertawe, Copperopolis",
    "place-merthyr.html": "Hanes Merthyr Tudful: prifddinas haearn y byd",
    "place-offasdyke.html": "Clawdd Offa: hanes y clawdd ar y ffin",
    "place-penrhyn.html": "Castell Penrhyn: llechi, siwgr a’r chwarelwyr",
    "place-tonypandy.html": "Tonypandy: streic 1910 a chwm Rhondda",
    "book-bible.html": "Beibl William Morgan (1588): y Beibl Cymraeg",
    "library-mabinogion-culhwch.html": "Culhwch ac Olwen yn llawn, Cymraeg a Saesneg",
    "era-ancient.html": "Oes y Cerrig yng Nghymru: yr helwyr a’r ffermwyr cyntaf",
    "era-modern.html": "Cymru’r Ugeinfed Ganrif: rhyfel, glo a’r iaith",
    "person-charlotte-church.html": "Charlotte Church: Voice of an Angel o Gaerdydd",
    "person-david-edward-hughes.html": "David Edward Hughes: dyfeisiwr y meicroffon",
    "person-desmond-llewelyn.html": "Desmond Llewelyn: Q yn ffilmiau James Bond",
    "person-dylan-thomas.html": "Dylan Thomas: bardd Abertawe ac Under Milk Wood",
    "person-geraint-thomas.html": "Geraint Thomas: enillydd Cymreig y Tour de France",
    "person-ifan-ab-owen-edwards.html": "Ifan ab Owen Edwards: sylfaenydd yr Urdd (1922)",
    "person-jan-morris.html": "Jan Morris: Everest, Cymru a Fenis",
    "person-joseph-parry.html": "Joseph Parry: cyfansoddwr ‘Myfanwy’ o Ferthyr",
    "person-michael-sheen.html": "Michael Sheen: actor balch Port Talbot",
    "person-shirley-bassey.html": "Shirley Bassey: llais Goldfinger o Tiger Bay",
    "person-t-rowland-hughes.html": "T. Rowland Hughes: O Law i Law a Chwalfa",
    "person-terry-matthews.html": "Syr Terry Matthews: biliwnydd telathrebu Casnewydd",
    "person-thomas-charles.html": "Thomas Charles o’r Bala: yr ysgolion Sul a’r Beibl",
    "person-tom-jones.html": "Syr Tom Jones: y llais o Bontypridd",
    "person-william-salesbury.html": "William Salesbury: y Testament Newydd Cymraeg (1567)",
    "saints-llydaw.html": "Saint Cymru dros y môr: Llydaw, Cernyw ac Iwerddon",
    "text-knights.html": "Pedwar marchog ar hugain llys y Brenin Arthur",
    "town-crymych.html": "Hanes Crymych: y Preselau a’r cerrig gleision",
    "town-llanrhaeadr-ym-mochnant.html": "Llanrhaeadr-ym-Mochnant: lle cyfieithwyd y Beibl Cymraeg",
    "town-milford-haven.html": "Hanes Aberdaugleddau (Milford Haven): Harri Tudur a’r morfilwyr",
    "town-pontypool.html": "Hanes Pont-y-pŵl (Pontypool): tun lacr a’r rheng flaen",
    "town-y-felinheli.html": "Hanes Y Felinheli: porthladd llechi Dinorwig",
    "pack-ancient.html": "Oes y Cerrig: pecyn i athrawon, Cwricwlwm i Gymru",
    "kings-brycheiniog.html": "Brenhinoedd Brycheiniog: pob brenin yn ei drefn",
    "battle-brunanburh.html": "Brwydr Brune (Brunanburh), 937",
    "battle-cardiff.html": "Brwydr Caerdydd (1404): Glyndŵr yn y de",
    "battle-painscastle.html": "Brwydr Castell Paen (1198): Gwenwynwyn",
    "event-barclodiad-y-gawres.html": "Barclodiad y Gawres, Môn: siambr gladdu tua 3,000 CC",
    "event-castell-henllys.html": "Castell Henllys: bryngaer Oes yr Haearn, tua 400 CC",
    "event-cunedda-comes-to-gwynedd.html": "Cunedda’n dod i Wynedd: sylfaenydd y llinach",
    "event-death-of-saint-david.html": "Marw Dewi Sant: ‘Gwnewch y pethau bychain’",
    "event-john-daviess-dictionary.html": "Geiriadur John Davies, Mallwyd (1632)",
    "event-llywelyn-fawr-dies.html": "Marw Llywelyn Fawr (1240)",
    "event-national-library-and-museum.html": "Sefydlu’r Llyfrgell a’r Amgueddfa Genedlaethol (1907)",
    "event-the-britannia-bridge.html": "Pont Britannia (1850): pont Stephenson dros y Fenai",
    "event-the-caerwys-eisteddfod.html": "Eisteddfod Caerwys (1523 a 1567–68)",
    "event-the-first-copper-works-at-swansea.html": "Gwaith copr cyntaf Abertawe: dechrau Copperopolis",
    "event-the-message-of-peace-and-goodwill.html": "Neges Heddwch ac Ewyllys Da plant Cymru (1922)",
    "event-the-wales-millennium-centre.html": "Canolfan Mileniwm Cymru yn agor (2004)",
    "event-the-welsh-bible.html": "Y Beibl Cymraeg (1588): William Morgan",
    "event-tintern-abbey.html": "Abaty Tyndyrn (1131): yr abaty Sistersaidd cyntaf",
    "event-treaty-of-montgomery.html": "Cytundeb Trefaldwyn (1267): Llywelyn yn Dywysog Cymru",
    "event-wales-and-france-make-a-treaty.html": "Cytundeb Cymru a Ffrainc (1404): Glyndŵr",
    "story-arthur.html": "Y Brenin Arthur, Brenin y Brythoniaid: Baddon a Chamlan",
    "story-welsh-revival.html": "Yma o Hyd: sut y daeth y Gymraeg yn ôl",
    "place-botanic.html": "Gardd Fotaneg Genedlaethol Cymru: ei hanes",
    "place-epynt.html": "Mynydd Epynt: y gymuned a gliriwyd yn 1940",
    "story-epynt.html": "Cofiwch Epynt: sut y gyrrwyd 219 o bobl o’u mynydd yn 1940",
    "town-llangammarch-wells.html": "Llangamarch: John Penry, merlod Epynt a sba bariwm",
    "person-john-penry.html": "John Penry o Gefn Brith: y merthyr Cymreig a’i bedwar Beibl",
    "place-golden-grove.html": "Y Gelli Aur: plasty a pharc yn nyffryn Tywi",
    "place-llanfairpwll.html": "Llanfairpwllgwyngyll: hanes yr enw hiraf",
    "place-penygwryd.html": "Pen-y-Gwryd: gwesty dringwyr Everest",
    "book-myddfai.html": "Llyfr Meddygon Myddfai: hen feddyginiaethau Cymru",
    "mabinogi-macsen.html": "Breuddwyd Macsen Wledig: canllaw i’r chwedl",
    "era-medieval.html": "Oes y Tywysogion yng Nghymru (1100–1282)",
    "era-today.html": "Cymru heddiw: datganoli a’r Senedd",
    "person-alun-wyn-jones.html": "Alun Wyn Jones: y mwyaf o gapiau yn hanes rygbi",
    "person-billy-meredith.html": "Billy Meredith: y Dewin Cymreig o’r Waun",
    "person-bonnie-tyler.html": "Bonnie Tyler: Total Eclipse of the Heart o Sgiwen",
    "person-daniel-owen.html": "Daniel Owen: nofelydd mawr y Gymraeg o’r Wyddgrug",
    "person-edward-lhuyd.html": "Edward Lhuyd: naturiaethwr ac ieithydd mawr Cymru",
    "person-elihu-yale.html": "Elihu Yale: noddwr Prifysgol Iâl, claddwyd yn Wrecsam",
    "person-gruffudd-ap-llywelyn.html": "Gruffudd ap Llywelyn: yr unig Frenin Cymru gyfan",
    "person-gwenllian.html": "Gwenllian ferch Gruffydd: Tywysoges ryfelgar Deheubarth",
    "person-hugh-griffith.html": "Hugh Griffith: enillydd Oscar Ben-Hur o Fôn",
    "person-ian-rush.html": "Ian Rush: seren goliau Cymru a Lerpwl",
    "person-ifor-williams.html": "Syr Ifor Williams: ysgolhaig Aneirin a Thaliesin",
    "person-joe-calzaghe.html": "Joe Calzaghe: pencampwr bocsio diguro Cymru",
    "person-john-charles.html": "John Charles: y Cawr Addfwyn o Abertawe a Juventus",
    "person-kyffin-williams.html": "Syr Kyffin Williams: peintiwr Eryri a Môn",
    "person-llywelyn-ap-gruffudd.html": "Llywelyn ap Gruffudd: ein Llyw Olaf, Tywysog Cymru",
    "person-mark-hughes.html": "Mark Hughes: Sparky, seren Cymru a Man United",
    "person-megan-lloyd-george.html": "Megan Lloyd George: y ferch gyntaf yn AS dros Gymru",
    "person-nennius.html": "Nennius: hanesydd y Brythoniaid a’r Historia Brittonum",
    "person-nest.html": "Nest ferch Rhys: Tywysoges Deheubarth",
    "person-neville-southall.html": "Neville Southall: gôl-geidwad mawr Cymru ac Everton",
    "person-owain-gwynedd.html": "Owain Gwynedd: Brenin Gwynedd, Tywysog cyntaf y Cymry",
    "person-roy-jenkins.html": "Roy Jenkins o Abersychan: gwladweinydd diwygiadol",
    "person-sir-john-williams.html": "Syr John Williams: sylfaenydd y Llyfrgell Genedlaethol",
    "person-thomas-gee.html": "Thomas Gee: cyhoeddwr mawr Dinbych",
    "person-thomas-williams-llanidan.html": "Thomas Williams, Llanidan: Brenin Copr Mynydd Parys",
    "person-urien-rheged.html": "Urien Rheged: brenin Rheged ac arwr Taliesin",
    "text-gorhoffedd-gwalchmai.html": "Gorhoffedd Gwalchmai: cerdd falch bardd y tywysogion",
    "text-lhuyd.html": "Chwedlau Eryri a gasglodd Edward Lhuyd",
    "town-barry.html": "Hanes Y Barri (Barry): porthladd glo mwyaf y byd",
    "town-chepstow.html": "Hanes Cas-gwent (Chepstow): y castell carreg hynaf sydd wedi goroesi",
    "town-flint.html": "Hanes Y Fflint (Flint): castell a bwrdeistref",
    "town-mountain-ash.html": "Hanes Aberpennar (Mountain Ash): Guto Nyth Brân",
    "town-raglan.html": "Hanes Rhaglan (Raglan): y castell mawr",
}
T.update(T2); TC.update(TC2)


# Batch 3 (24 Nov 2026): the searches with many impressions and no clicks (Search Console, week to 23 Nov) and the
# pages people visited (GoatCounter 21-24 Nov). The searcher's own words first, then a reason to open the page.
T3 = {
    "town-port-eynon.html": "Port Eynon, Gower: Salt House, Culver Hole and Its History",
    "person-waldo-williams.html": "Waldo Williams: the Poet of Peace, Dail Pren and Preseli",
    "person-owain-gwynedd.html": "Owain Gwynedd: the King Who Turned Back Henry II",
    "event-owain-gwynedd-dies.html": "Owain Gwynedd (Died 1170): His Life, Wars and Legacy",
    "town-aberdare.html": "Aberdare History: the Athens of Wales, Iron and Keir Hardie",
    "story-longbow.html": "Welsh Longbow Archers: the Bow of Gwent That Won Agincourt",
    "battle-irfon-bridge-cilmeri.html": "Cilmeri 1282: Where Llywelyn the Last Fell at Irfon Bridge",
    "place-chirk.html": "Chirk Castle History: Castell y Waun, the Border Castle of 1295",
    "town-tonypandy.html": "Tonypandy History: the Rhondda Town Behind the 1910 Riots",
    "person-max-boyce.html": "Max Boyce: ‘I Was There’, the Miner Who Sang Welsh Rugby",
    "person-anarawd.html": "Anarawd ap Rhodri: Avenger of Rhodri Mawr at Conwy, 881",
    "person-ann-griffiths.html": "Ann Griffiths of Dolwar Fach: the Great Hymn Writer of Wales",
    "person-bonnie-tyler.html": "Bonnie Tyler: From Skewen to ‘Total Eclipse of the Heart’",
    "event-frances-hoggan-doctor.html": "Frances Hoggan of Brecon: First British Woman MD, 1870",
    "event-senedd-cymru.html": "Senedd Cymru 2020: the Assembly Becomes a Welsh Parliament",
    "town-ysbyty-ifan.html": "Ysbyty Ifan: the Knights of St John’s Hospice in the Hills",
    "town-port-talbot.html": "Port Talbot History: Steel, Richard Burton and Anthony Hopkins",
    "battle-hawarden.html": "Hawarden, Palm Sunday 1282: Dafydd Strikes and the War Begins",
    "event-the-act-of-uniformity.html": "The Act of Uniformity, 1662: the Great Ejection in Wales",
    "place-dinlligwy.html": "Din Lligwy, Anglesey: a Walled Village of Roman Times",
    "person-owain-glyndwr.html": "Owain Glyndŵr: Prince of Wales, His Rising and Parliament",
    "text-llyfr-iorwerth.html": "The Book of Iorwerth: the Welsh Law of Gwynedd in English",
    "text-yn-enw-domni.html": "‘In the Name of the Lord’ (Yn Enw Domni): an Old Welsh Hymn",
    "story-aberfan.html": "Aberfan, 21 October 1966: the Disaster and the Village",
}
D3 = {
    "town-port-eynon.html": "The story of Port Eynon on Gower: the Salt House, Culver Hole, the oyster boats, the lifeboat of 1916 and the Red Lady of Paviland nearby.",
    "person-waldo-williams.html": "Waldo Williams (1904–1971), the Preseli poet of Dail Pren and ‘Mewn Dau Gae’, a man of peace who went to prison rather than pay tax for war.",
    "person-owain-gwynedd.html": "Son of Gruffudd ap Cynan, he won at Crug Mawr, turned back Henry II in 1165 and was the first to call himself Prince of the Cymry. His life.",
    "event-owain-gwynedd-dies.html": "The life of Owain Gwynedd, King of Gwynedd: Crug Mawr, Henry II turned back in 1165, Basingwerk, his poets and his death in 1170.",
    "town-gorseinon.html": "Gorseinon history: the pits, the tinplate works, the strike of 1899 and the 1904 Revival next door at Loughor. The town on the Llwchwr and its people.",
    "town-tonypandy.html": "The history of Tonypandy in the Rhondda: what its name means, the coal that built it, and the 1910 Cambrian Combine strike and riots.",
}
T.update(T3); D.update(D3)

# Batch 4 (25 Nov 2026, thread "Make top 100 searched pages 10-minute reads"): the weakest English titles among the
# 100 pages Google shows most (Search Console week to 23 Nov), so the name people type comes first, then why to click.
T4 = {
    "person-cerys-matthews.html": "Cerys Matthews: the Voice of Catatonia and ‘International Velvet’",
    "person-phil-bennett.html": "Phil Bennett: Felinfoel’s Fly-Half and the Greatest Try",
    "person-gwyn-thomas.html": "Gwyn Thomas (1913–1981): the Rhondda Novelist and Wit",
    "person-ray-milland.html": "Ray Milland: the Neath Actor Who Won the Oscar in 1946",
    "person-iolo-morganwg.html": "Iolo Morganwg: Founder of the Gorsedd of the Bards, 1792",
    "town-overton-on-dee.html": "Overton-on-Dee: the Yews, One of the Seven Wonders of Wales",
    "town-llanfair-caereinion.html": "Llanfair Caereinion History: the Welshpool Light Railway",
    "text-llywelyn-fardd-cadfan.html": "Canu Cadfan: Llywelyn Fardd’s Poem to Saint Cadfan of Tywyn",
    "place-menai.html": "Menai Bridge History: Telford’s Suspension Bridge of 1826",
    "place-aberfan.html": "Aberfan Disaster, 21 October 1966: the Village Remembers",
    "library-enwogion-cymru.html": "Enwogion Cymru (1852): 2,000 Famous Welsh Lives, in Full",
    "era-kings.html": "The Age of Kings in Wales, 800–1100: Rhodri, Hywel, Gruffudd",
}
T.update(T4)

# Batch 5 (25 Nov 2026): searched pages brought up to five minutes, each with a title people want to click.
T5 = {
    "text-annales-glyndwr.html": "Annals of Owain Glyndŵr: The Rising Told by the Cymry",
    "text-sages.html": "The Seven Sages of Rome in Cymraeg: A Priest’s Retelling",
    "text-dares.html": "Ystorya Dared: The Fall of Troy in Medieval Wales",
    "text-duran.html": "Arthur’s Lament for His Son Duran: A Lost Englyn",
    "text-third-triads.html": "Iolo Morganwg’s Third Triads: 126 Triads of Britain",
    "text-knights.html": "The 24 Knights of Arthur’s Court: The Welsh List",
    "text-huan.html": "Twyll Huan: Why the Owl and Milky Way Have Welsh Names",
    "text-sycharth.html": "Iolo Goch’s Sycharth: Inside Owain Glyndŵr’s Court",
    "text-rhieingerdd-efa.html": "Cynddelw’s Maiden Song for Efa, Princess of Powys",
    "text-hywel-fwyall.html": "Sir Hywel of the Axe: Iolo Goch’s Poem at Cricieth",
    "person-madog.html": "Prince Madog: The Welsh Voyage to America in 1170",
    "town-abergavenny.html": "Abergavenny History: Castle, Market and the Cymry",
    "town-rhuddlan.html": "Rhuddlan History: Castle, Statute and Gruffudd ap Cynan",
    "town-llancarfan.html": "Llancarfan: St Cadog’s Monastery and Its Hidden Paintings",
    "person-eliwlod.html": "Eliwlod: Arthur’s Golden-Tongued Knight and the Eagle",
    "kings-brycheiniog.html": "Brycheiniog: Kings of Brecon and the Llangors Crannog",
    "battle-einion-ab-anarawd-takes-humphreys-castle.html": "Castell Hywel 1158: Einion ab Anarawd Takes the Castle",
    "battle-painscastle.html": "Painscastle: Maud de Braose, Henry III and Llywelyn",
    "battle-mold-castle-taken.html": "Mold Castle 1146: Owain Gwynedd’s Christmas Victory",
    "battle-cefnllys-taken.html": "Cefnllys Castle 1262: Llywelyn Takes the Palace Ridge",
    "person-ann-griffiths.html": "Ann Griffiths: Hymns, Life and Legacy of the Dolwar Poet",
    "event-castell-henllys.html": "Castell Henllys: Walk Into a Rebuilt Iron Age Village",
    "event-cunedda-comes-to-gwynedd.html": "Cunedda Comes to Gwynedd: The King Who Founded a Kingdom",
    "event-cwmbran.html": "Cwmbrân: Wales’s First New Town and Its Hidden Past",
    "event-death-of-saint-david.html": "Saint David’s Death: Dewi’s Last Words and His Story",
    "event-llywelyn-fawr-dies.html": "Llywelyn Fawr Dies: The Death of Llywelyn the Great",
    "event-the-caerwys-eisteddfod.html": "The Caerwys Eisteddfod: The Silver Harp and the Bards",
    "event-the-first-copper-works-at-swansea.html": "Swansea’s First Copper Works: How Copperopolis Began",
    "event-the-welsh-bible.html": "The Welsh Bible of 1588: William Morgan’s Great Work",
    "event-tintern-abbey.html": "Tintern Abbey: History of Wales’s First Cistercian Abbey",
    "event-wales-and-france-make-a-treaty.html": "Owain Glyndŵr’s Treaty With France, 1404",
    "text-bidiau.html": "The Bidiau: Ancient Welsh Wisdom Poems",
    "text-cynddelw-arwyrain-rhys.html": "Cynddelw’s Song to the Lord Rhys",
    "text-giants.html": "The Giants of Wales and the Hills They Named",
    "text-gorhoffedd-gwalchmai.html": "Gwalchmai’s Boast: Poet of Owain Gwynedd",
    "text-hywel-rhuddlan.html": "Hywel ab Owain Gwynedd: The Burning of Rhuddlan",
    "text-lhuyd.html": "Edward Lhuyd’s Notes on Eryri, 1693",
    "text-segrave.html": "Llywelyn the Great’s Letter of 1230",
    "text-six-ages.html": "Elis Gruffydd: The Soldier of Calais’s Chronicle",
    "text-y-gofeisws-byd.html": "Alexander the Great in the Book of Taliesin",
    "text-ystorie.html": "Ystorie Kymru: A Welsh History From Brutus",
    "person-dennis-coslett.html": "Dennis Coslett: Free Wales Army Commandant and Rebel Poet",
    "person-gwydre.html": "Gwydre Son of Arthur: Who Fell on the Preseli Hills",
    "person-nest.html": "Nest ferch Rhys: The Helen of Wales and Her Sons",
    "person-r-s-thomas.html": "R. S. Thomas: Poet-Priest of Llŷn Nominated for the Nobel",
    "person-thomas-gee.html": "Thomas Gee of Denbigh: Y Faner and the Tithe War",
    "person-urien-rheged.html": "Urien Rheged: Greatest King of the Old North",
    "person-adam-of-usk.html": "Adam of Usk: Eyewitness Chronicler of Glyndŵr’s War",
    "person-coel-hen.html": "Coel Hen: Old King Cole and the Kings of the North",
    "person-deiniol.html": "Saint Deiniol: Founder of Bangor and First Bishop",
    "person-evan-james-williams.html": "Evan James Williams: The Physicist Who Beat the U-boats",
    "battle-llywelyns-rising-of-1212.html": "Llywelyn the Great’s 1212 Rising: Wales in Magna Carta",
    "event-barry-docks-open.html": "Barry Docks 1889: How David Davies Built a Coal Port",
    "event-battle-of-chester.html": "Battle of Chester c. AD 613: the Monks of Bangor-on-Dee",
    "event-battle-of-mynydd-carn.html": "Battle of Mynydd Carn 1081: Two Welsh Kings Win Back Wales",
    "event-caratacus-speaks-in-rome.html": "Caratacus (Caradog): His Last Stand and Speech in Rome",
    "event-cymru-fydd.html": "Cymru Fydd 1886: Lloyd George and the First Home Rule Call",
    "event-football-association-of-wales.html": "FAW Founded 1876: Wales’s First Match and Oldest Ground",
    "event-glyndwrs-rising.html": "Owain Glyndŵr’s Rising 1400–1415: a Prince Never Taken",
    "event-gruffudd-ap-cynan-rebuilds-gwynedd.html": "Gruffudd ap Cynan: White Churches and a Stronger Gwynedd",
    "event-gwynfor-and-s4c.html": "Gwynfor Evans and S4C: the Fast That Won a Welsh Channel",
}
D5 = {
    "text-annales-glyndwr.html": "Year by year from Hyddgant to 1415, when the seers said Owain never died. The Welsh-side chronicle, with the man who copied it.",
    "text-sages.html": "Fourteen stories to save a prince, put into Cymraeg by Llewelyn Offeiriad about 1400, with a witch from Culhwch ac Olwen.",
    "text-dares.html": "The ‘eyewitness’ history of Troy that opened Welsh histories, copied by Gutun Owain at Basingwerk. Read it with notes.",
    "text-duran.html": "Three lines given to Arthur himself, asking Sanddef Angel-Face to keep the crows from his son. With Llachau, Amr and Gwydre.",
    "text-third-triads.html": "Hu Gadarn, the bards and the laws in 126 triads printed in 1801 by the man who founded the Gorsedd on Primrose Hill.",
    "text-knights.html": "Gwalchmai, Peredur, Owain and St Cadog in eight triads, with Arthur’s sword Caledfwlch, spear and dagger. Written by about 1455.",
    "text-huan.html": "Gwydion searched the sky for his son and made Caer Gwydion, the Milky Way. A short story copied by a man in the Fleet prison.",
    "text-sycharth.html": "Moat, deer park, nine halls and a gate never locked: Iolo Goch’s poem shows Glyndŵr’s home before it burned in 1403.",
    "text-rhieingerdd-efa.html": "The greatest poet of the 12th century praises Efa, daughter of Madog ap Maredudd, as white as the snow on Epynt.",
    "text-hywel-fwyall.html": "The Black Prince set food before his axe each day. Iolo Goch’s dream of Cricieth castle and its Welsh constable.",
    "person-madog.html": "Madog ab Owain Gwynedd sailed west about 1170. Read how his voyage and the Welsh Indians were remembered from Meredudd ap Rhys to Alabama.",
    "town-abergavenny.html": "From Hamelin’s castle and priory to its market hall and the martyr David Lewis: the story of Abergavenny, gateway to the Black Mountains.",
    "town-rhuddlan.html": "Rhuddlan was a seat of Welsh kings long before Edward I’s castle. Read its story from Gruffudd ap Llywelyn to the Statute of Rhuddlan of 1284.",
    "town-llancarfan.html": "St Cadog’s Llancarfan had 36 canons, survived Danish raids in AD 988, and hides a St George painted in the 1480s, one of the best in Britain.",
    "person-eliwlod.html": "Eliwlod, nephew of King Arthur, speaks to him as an eagle on an oak in the Cymraeg poem Ymddiddan Arthur a’r Eryr. Read his words of wisdom.",
    "kings-brycheiniog.html": "Brycheiniog, the realm of Brychan, had its royal crannog on Llangors Lake, built about AD 890. Meet the kings who ruled Brecon before the Normans.",
    "battle-einion-ab-anarawd-takes-humphreys-castle.html": "In 1158 Einion ab Anarawd, nephew of the Lord Rhys, took Humphrey’s Castle in Ceredigion. Read the full story of the day.",
    "battle-painscastle.html": "Painscastle in Elfael saw Gwenwynwyn’s siege of 1198 and Henry III’s stone castle of 1231, when Llywelyn the Great won a famous skirmish near Hay.",
    "battle-mold-castle-taken.html": "Owain Gwynedd’s men took Mold castle before Christmas 1146. See how Y Wyddgrug was won again by Llywelyn in 1199 and by Dafydd in 1245.",
    "battle-cefnllys-taken.html": "Llywelyn ap Gruffudd took Mortimer’s castle at Cefnllys in 1262. Explore the hilltop above the Ithon, its lost borough and St Michael’s church.",
    "person-ann-griffiths.html": "Ann Griffiths of Dolwar Fach left just over 70 stanzas, saved by her maid Ruth. Read ‘Wele’n sefyll rhwng y myrtwydd’ and the story of her hymns.",
    "event-castell-henllys.html": "Thatched roundhouses rebuilt on their 2,000-year-old foundations near Eglwyswrw, with chariot-stopping stones and 35 years of digs.",
    "event-cunedda-comes-to-gwynedd.html": "How Cunedda and his sons came from Manaw Gododdin, drove out the Irish and named Ceredigion and Meirionnydd.",
    "event-cwmbran.html": "Designated on 4 November 1949, Cwmbrân grew beside Llantarnam Abbey, a Roman soldier’s tombstone and a canal of 42 locks.",
    "event-death-of-saint-david.html": "Dewi’s last sermon, ‘do the little things’, the hill that rose at Llanddewi Brefi, and why two pilgrimages equalled Rome.",
    "event-llywelyn-fawr-dies.html": "On 11 April 1240 Llywelyn the Great died a monk at Aberconwy, mourned by poets as the ‘second Achilles’.",
    "event-the-caerwys-eisteddfod.html": "Poets and harpers met at Caerwys in 1523 and again in 1567–68, when 55 performers received degrees and one harper won the silver harp.",
    "event-the-first-copper-works-at-swansea.html": "In 1717 John Lane lit the first copper furnace at Landore, starting the works that built Morriston and Copperopolis.",
    "event-the-welsh-bible.html": "In 1588 William Morgan gave Wales the whole Bible in Cymraeg, after Salesbury’s New Testament of 1567.",
    "event-tintern-abbey.html": "Founded on 9 May 1131 by white monks on the Wye: King Tewdrig’s victory, the great church of 1269 and Wordsworth’s ruin.",
    "event-wales-and-france-make-a-treaty.html": "Sealed in Paris on 14 July 1404, Owain’s alliance with Charles VI brought 140 French ships to Milford Haven.",
    "text-bidiau.html": "Two runs of three-line sayings from the Red Book of Hergest, older than 1250: the red comb of the cock, the grey wolf, and wisdom for life.",
    "text-cynddelw-arwyrain-rhys.html": "The great poet of the princes hails Rhys ap Gruffudd as a dragon, the lord who rebuilt Cardigan in stone and held the first recorded eisteddfod in 1176.",
    "text-giants.html": "Sleep on Cadair Idris and wake a poet or mad: Siôn Dafydd Rhys’s c. 1600 account of the giants, Rhita’s beard cloak and Arthur’s victories.",
    "text-gorhoffedd-gwalchmai.html": "A 12th-century court poet of Môn sings of the nightingale, the sea at Aberffraw and Owain Gwynedd’s victories in one of the finest Welsh poems.",
    "text-hywel-rhuddlan.html": "A warrior prince and poet sees the red court of Rhuddlan burn and a fleet of three hundred ships on the third of May. With full English.",
    "text-lhuyd.html": "Arthur’s soldiers’ graves at Llyn Dinas, the hairy man’s cave and Trystan and Esyllt: what the people of Eryri told Edward Lhuyd in 1693.",
    "text-segrave.html": "In 1230 Llywelyn wrote to England’s justiciar to keep the peace and his son Dafydd’s marriage alliance. The story behind the letter, and the letter.",
    "text-six-ages.html": "More than 2,400 pages from the Creation to 1552, written in Cymraeg in Calais by a Flintshire soldier: the longest prose work in Welsh.",
    "text-y-gofeisws-byd.html": "A medieval Welsh poem on Alexander, who broke Darius three times and died in golden fetters, from the 14th-century Book of Taliesin.",
    "text-ystorie.html": "Written in the early 1600s by a gentleman of Mawddwy: the Britons from Brutus to Cadwaladr, told in Cymraeg for his own people.",
    "person-dennis-coslett.html": "Miner, sailor and FWA commandant who spoke only Cymraeg at the 53-day Swansea trial of 1969 and told the judge: I am ready to suffer for Wales.",
    "person-gwydre.html": "Arthur’s son Gwydre fell to the boar Twrch Trwyth at Cwm Cerwyn, below Foel Cwmcerwyn, Pembrokeshire’s highest hill. Meet his brothers Amr and Llacheu.",
    "person-nest.html": "Daughter of Rhys ap Tewdwr, princess of Deheubarth, grandmother of Gerallt Gymro and mother of the FitzGeralds who went to Ireland.",
    "person-r-s-thomas.html": "From Manafon to Aberdaron and Sarn y Plas: the priest who learned Cymraeg, wrote of Iago Prytherch and a hidden God, nominated for the Nobel in 1996.",
    "person-thomas-gee.html": "The Denbigh printer whose Y Faner reached 50,000 readers, who refused Church rates and led farmers in the tithe war, and printed a 10-volume encyclopaedia.",
    "person-urien-rheged.html": "Taliesin’s lord, who besieged the Angles on Lindisfarne for three days and nights and answered Fflamddwyn at Argoed Llwyfain with the sword.",
    "person-adam-of-usk.html": "Priest and lawyer from Usk who recorded Pilleth 1402, the fight at Usk in 1405, and Owain buried by night in a grave no one has found.",
    "person-coel-hen.html": "The real Coel the Old, a king of the Britons around AD 400, forefather of Urien Rheged, Llywarch Hen, Peredur and a whole family of northern kings.",
    "person-deiniol.html": "Prince of the Old North who founded Bangor about 525; his Bangor-on-Dee had over 2,000 monks, and its learned men met Augustine of Canterbury.",
    "person-evan-james-williams.html": "Stonemason’s son from Cwmsychbant who first photographed muon decay at Aberystwyth in 1939, then changed depth-charge settings to sink the U-boats.",
    "battle-llywelyns-rising-of-1212.html": "In 1212 Llywelyn united the princes, took back Gwynedd’s castles, won Welsh clauses in Magna Carta and held a Welsh parliament at Aberdyfi.",
    "event-barry-docks-open.html": "Opened in July 1889 before 2,000 guests, Barry became the world’s busiest coal port by 1913. Its founder’s bronze statue still faces the docks.",
    "event-battle-of-chester.html": "Bede reports that about 1,200 people who came to pray for the British army were killed at Chester. Most had come from the monastery at Bangor-on-Dee. The story starts at Augustine’s Oak, where their bishops would not bow.",
    "event-battle-of-mynydd-carn.html": "Gruffudd ap Cynan and Rhys ap Tewdwr marched from St Davids in 1081 and won in the evening light. Its poem is the oldest dated verse in Cymraeg.",
    "event-caratacus-speaks-in-rome.html": "King Caradog made his last stand among the Ordovices, was taken to Rome in chains, then won his freedom from Emperor Claudius with one speech in AD 51.",
    "event-cymru-fydd.html": "Founded in London in 1886, Cymru Fydd sought self-government for Wales with Tom Ellis, Lloyd George and Michael D. Jones of Patagonia fame.",
    "event-football-association-of-wales.html": "Founded at Wrexham’s Wynnstay Arms in 1876, the FAW sent Wales to its first international in Glasgow. The Racecourse is the oldest international ground still in use.",
    "event-glyndwrs-rising.html": "Proclaimed Prince of Wales in 1400, Owain Glyndŵr took Harlech, held parliaments at Machynlleth, wrote the Pennal letter and was never captured.",
    "event-gruffudd-ap-cynan-rebuilds-gwynedd.html": "After years of exile, Gruffudd ap Cynan made Gwynedd glitter with limewashed churches like stars, and his sons spread its rule to Meirionnydd.",
    "event-gwynfor-and-s4c.html": "Gwynfor Evans’s pledge to fast to death won the Welsh channel. S4C opened on 1 November 1982, with SuperTed on its very first night.",
}
T.update(T5); D.update(D5)


# Batch 6 (25 Nov 2026): the rest of the searched pages brought up to five minutes.
T6 = {
    "text-benfras-marwnad-dafydd.html": "Dafydd Benfras’s Elegy for Prince Dafydd ap Llywelyn",
    "text-cynddelw-englynion-owain-fychan.html": "Cynddelw’s Englynion to Owain Fychan, Prince of Powys",
    "text-gwagedd.html": "Siôn Cent’s Vanity of the World: The Poem and Its Story",
    "text-huail.html": "Huail and King Arthur: The Stone at Ruthin and Its Story",
    "text-kervit-vrten.html": "A Praise Poem From the Black Book of Carmarthen",
    "text-llywelyn-fardd-arwyrain-owain.html": "Llywelyn Fardd’s Praise of Owain Gwynedd, Soldier-Poet",
    "text-months.html": "Englynion y Misoedd: The Welsh Poem of the Twelve Months",
    "text-pen54.html": "Arthur’s Three Courts: The Triads of Peniarth 54",
    "text-prydydd-moch-arwyrain-llywelyn.html": "Prydydd y Moch’s Great Praise of Llywelyn the Great",
    "book-myddfai.html": "The Physicians of Myddfai: Their Medieval Book of Cures",
    "event-henry-ii-turned-back.html": "Henry II Turned Back, 1165: Beaten by the Berwyn Storm",
    "event-keir-hardie-for-merthyr.html": "Keir Hardie Wins Merthyr, 1900: Wales’s First Labour MP",
    "event-liverpool-says-sorry.html": "Liverpool Says Sorry for Tryweryn: Capel Celyn Drowned",
    "event-maelgwn-and-the-yellow-plague.html": "Maelgwn Gwynedd and the Yellow Plague, AD 547",
    "event-mary-joness-walk.html": "Mary Jones’s Walk to Bala, 1800: The Girl and Her Bible",
    "event-merfyn-frych.html": "Merfyn Frych, King of Gwynedd: Founder of Rhodri’s Line",
    "event-pelagius.html": "Pelagius: The Briton Who Challenged Augustine",
    "event-plaid-cymru-leads-wales.html": "Plaid Cymru Wins the 2026 Senedd Election: 43 Seats",
    "event-pontcysyllte-opens.html": "Pontcysyllte Aqueduct Opens, 1805: Telford’s Stream in the Sky",
    "event-revenge-for-rhodri.html": "Revenge for Rhodri, AD 881: Anarawd’s Victory on the Conwy",
    "event-rome-lets-go.html": "Rome Leaves Britain, AD 410: How the British Kingdoms Rose",
    "event-tewdrig-at-tintern.html": "Tewdrig, King of Gwent: Victory at Tintern Ford, AD 630",
    "event-the-aberfan-tribunal-reports.html": "Aberfan Tribunal Report 1967: Why the Coal Board Was Blamed",
    "event-the-ambush-at-coed-eulo.html": "Battle of Coed Eulo 1157: Owain Gwynedd Ambushes Henry II",
    "event-the-axe-factory-at-graig-lwyd.html": "Graig Lwyd Axe Factory: Stone Age Axes from Penmaenmawr",
    "event-the-bishops-palace-at-st-davids.html": "St Davids Bishop’s Palace: Henry de Gower’s Medieval Marvel",
    "event-the-court-of-great-sessions.html": "Court of Great Sessions 1542–1830: Wales’s Own High Courts",
    "event-the-deisi-in-dyfed.html": "The Déisi in Dyfed: Irish Kings, Ogham Stones and Vortipor",
    "event-the-ffestiniog-railway-carries-passengers.html": "Ffestiniog Railway 1865: First Narrow-Gauge Passenger Line",
    "event-the-first-welsh-dictionary.html": "The First Welsh Dictionary: William Salesbury’s 1547 Book",
    "event-the-future-generations-act.html": "Future Generations Act 2015: Wales’s World-First Law",
    "event-the-henges-of-llandygai.html": "Henges of Llandygái: Stone Age Bangor’s Sacred Landscape",
    "event-the-millennium-stadium.html": "Millennium Stadium: Cardiff’s World Cup Home Since 1999",
    "event-the-nato-summit.html": "NATO Summit 2014 in Wales: When the World Came to Newport",
    "event-the-peoples-of-wales.html": "The Silures, Ordovices and Demetae: Wales Before Rome",
    "event-the-siege-of-harlech.html": "The Siege of Harlech 1461–1468: The Men of Harlech’s Stand",
    "event-the-silures-defeat-a-legion.html": "The Silures Defeat a Roman Legion: Wales Against Rome",
    "event-the-tripartite-indenture.html": "The Tripartite Indenture: Owain Glyndŵr’s Greater Wales",
    "event-the-visions-of-the-sleeping-bard.html": "The Visions of the Sleeping Bard: Ellis Wynne’s 1703 Classic",
    "event-tinkinswood.html": "Tinkinswood: A 6,000-Year-Old Tomb With a 40-Ton Capstone",
    "event-tynged-yr-iaith.html": "Tynged yr Iaith 1962: The Lecture That Saved Cymraeg",
    "event-victory-at-cadfan.html": "Battle of Cymerau 1257: The Welsh Victory at Cadfan",
    "person-dyfnwal-hen.html": "Dyfnwal Hen: Founder of the Kings of Strathclyde",
    "person-luned.html": "Luned: The Heroine of Owain and the Lady of the Fountain",
    "person-owain-ap-beli.html": "Owain ap Beli: The King Who Won Strathcarron, 642",
    "person-j-e-lloyd.html": "Sir J. E. Lloyd: The Historian Who Wrote Wales’s Story",
    "place-golden-grove.html": "Golden Grove (Gelli Aur): Vaughans, Cawdors and a Park",
    "place-dowlais-ironworks.html": "Dowlais Ironworks: Once the Largest Ironworks on Earth",
    "place-greenfield.html": "Greenfield Valley: Copper King’s Mills and Cotton Mills",
    "place-llandaf.html": "Llandaff Cathedral: 1,400 Years of Dyfrig and Teilo",
    "place-margam.html": "Margam Stones, Abbey and Orangery: A Visitor’s History",
    "place-neathabbey.html": "Neath Abbey: The Fairest Abbey in Wales and Its History",
    "place-tomenymur.html": "Tomen y Mur: Roman Fort and Mur y Castell of the Mabinogi",
    "saints-rhos.html": "Saints of North-East Wales: St Asaph, Holywell and More",
    "battle-abergwili.html": "Battle of Abergwili 1022: Llywelyn ap Seisyll Wins",
    "topic-science.html": "Welsh Inventors and Scientists: Pi, Radar and the Internet",
    "topic-sport.html": "Welsh Sport History: 1905, Grand Slams and World Champions",
    "topic-women.html": "Famous Welsh Women in History: Princesses to Pioneers",
    "visit-conwy.html": "A Day Out in Conwy: Castle, Plas Mawr and the Great Orme",
    "visit-gwent.html": "Monmouth Day Out: Tintern, Raglan and the Three Castles",
    "era-ancient.html": "Stone Age Wales: Neanderthals, Paviland and Great Tombs",
    "mabinogi-peredur.html": "Peredur Son of Efrog: The Welsh Grail Romance Explained",
}
D6 = {
    "text-benfras-marwnad-dafydd.html": "The poet’s farewell to Dafydd ap Llywelyn, who held the Conwy against Henry III in 1245 and died at Aber in 1246. Welsh text and English.",
    "text-cynddelw-englynion-owain-fychan.html": "Cynddelw’s verses to the lord of Mechain who stormed Carreghofa castle in 1163, with the story of the sons of Madog of Powys.",
    "text-gwagedd.html": "‘Where are the fair towers?’ The great cywydd ‘Pruddlawn ydyw’r corff priddlyd’ by Siôn Cent, c. 1400–1430, in Cymraeg and English.",
    "text-huail.html": "Huail son of Caw, Arthur’s rival, and the stone Maen Huail at Ruthin, from Elis Gruffydd’s chronicle of c. 1550 and Caradog’s Life of Gildas.",
    "text-kervit-vrten.html": "A 14-line song for Aeddan ‘the lion’, kept in the oldest book of Welsh poetry, written about 1250 at Carmarthen priory.",
    "text-llywelyn-fardd-arwyrain-owain.html": "A soldier-poet comes home to Owain Gwynedd after 1160, remembering Crug Mawr and the march south. Old Welsh text with English.",
    "text-months.html": "Twelve stanzas of farm and Bible wisdom, one per month, copied by Salesbury and Lewis Morris’s family, with Gutun Owain’s lost months.",
    "text-pen54.html": "Arthur’s courts at Mynyw, Celliwig and Pen Rhionydd, and the heroes of the Old North, in a poets’ book written about 1480.",
    "text-prydydd-moch-arwyrain-llywelyn.html": "‘I will raise you up’: Llywelyn ab Iorwerth’s chief poet sings his victories from Aberconwy in 1194 to the march on Powys.",
    "book-myddfai.html": "Cures of Rhiwallon and his sons, doctors to Rhys Gryg c. 1240, and the Lady of Llyn y Fan Fach as Myddfai families tell it.",
    "event-henry-ii-turned-back.html": "In 1165 rain on the Berwyn broke Henry II’s great army. Then Rhys took Cardigan and Owain Gwynedd won Rhuddlan after a three-month siege.",
    "event-keir-hardie-for-merthyr.html": "On a wet 3 October 1900, Merthyr elected Keir Hardie with 5,745 votes, the first Labour MP from Wales. In 1906 he nearly doubled it.",
    "event-liverpool-says-sorry.html": "In 2005 Liverpool apologised for drowning Capel Celyn. The village’s fight, the boat-shaped memorial chapel, and Cofiwch Dryweryn.",
    "event-maelgwn-and-the-yellow-plague.html": "Maelgwn won his throne on the Dyfi sands, gave Cybi his fort at Caergybi and kept 24 bards at Degannwy, until the Yellow Plague came.",
    "event-mary-joness-walk.html": "Mary Jones saved for six years and walked barefoot about 25 miles to buy a Bible from Thomas Charles. Her story helped found the Bible Society in 1804.",
    "event-merfyn-frych.html": "In AD 825 Merfyn Frych, from the land of Manaw, took Gwynedd. His marriage to Nest of Powys gave his son Rhodri Mawr a kingdom.",
    "event-pelagius.html": "Pelagius, a Briton in Rome, taught that people can choose to live well. In AD 429 Germanus crossed to Britain to argue against his teaching.",
    "event-plaid-cymru-leads-wales.html": "On 7 May 2026 Plaid Cymru won 43 of 96 Senedd seats. The road from Gwynfor Evans’s Carmarthen win in 1966 to government.",
    "event-pontcysyllte-opens.html": "On 26 November 1805, boats crossed 126 feet above the Dee as 8,000 cheered. Hollow piers, ox-blood mortar and Telford’s cast-iron trough.",
    "event-revenge-for-rhodri.html": "Rhodri Mawr fell to the English in AD 878. Three years later his son Anarawd crushed the Mercians at the mouth of the Conwy.",
    "event-rome-lets-go.html": "The last Roman coins at Segontium date to about AD 394. How Macsen Wledig, a lost legion and words like ffenestr shaped early Wales.",
    "event-tewdrig-at-tintern.html": "The hermit king who left his cell to lead Gwent against the Saxons at the ford of Tintern, and the stone coffin at Mathern that still held him.",
    "event-the-aberfan-tribunal-reports.html": "76 days, 136 witnesses and one plain finding: the National Coal Board was to blame. What the Tribunal heard, and the village’s long fight after.",
    "event-the-ambush-at-coed-eulo.html": "In the woods near Ewloe, Owain Gwynedd’s sons nearly killed Henry II and sent his standard-bearer fleeing. How Gwynedd outfought an English king.",
    "event-the-axe-factory-at-graig-lwyd.html": "Axes made on a mountain above Penmaenmawr 5,500 years ago and carried across Britain, second only to Langdale. In 1919 Samuel Hazzledine Warren recognised evidence of prehistoric axe-making. Excavations the following year uncovered working floors and large quantities of stone fragments and unfinished axes.",
    "event-the-bishops-palace-at-st-davids.html": "The arcaded parapet, rose window and great hall of the bishop who built from St Davids to Lamphey and Swansea. Its story and how to visit.",
    "event-the-court-of-great-sessions.html": "For almost 300 years Wales had its own high courts, merciful juries and judges riding four circuits, until Parliament abolished them in 1830.",
    "event-the-deisi-in-dyfed.html": "How an Irish people came to rule Dyfed, left the Vortipor stone in Latin and ogham, and whose kingdom passed to Hywel Dda after AD 904.",
    "event-the-ffestiniog-railway-carries-passengers.html": "Slate by gravity, steam in 1863, passengers from 5 January 1865, and the 1870 Little Wonder trials that drew engineers from Russia to Mexico.",
    "event-the-first-welsh-dictionary.html": "About 7,000 words of Cymraeg in one of the first books ever printed in the language, and the dictionaries that followed, from Mallwyd to GPC.",
    "event-the-future-generations-act.html": "Seven goals, a Commissioner for those not yet born and 7,000 people who helped shape it: the Welsh law the UN said the world would follow.",
    "event-the-henges-of-llandygai.html": "Two henges, a cursus and one of the oldest farmhouses in Britain, about 3700 BC, found near Bangor in 1966 before an industrial estate was built.",
    "event-the-millennium-stadium.html": "A first ever win over the Springboks, the 1999 World Cup final and Grand Slams under a roof that closes, on the old Arms Park.",
    "event-the-nato-summit.html": "60 world leaders at the Celtic Manor, once a maternity hospital: the Wales Summit Declaration and Obama’s ‘bore da’.",
    "event-the-peoples-of-wales.html": "The four peoples of the Britons who held Wales 2,000 years ago, and how Dyfed and Gwynedd still carry their names.",
    "event-the-siege-of-harlech.html": "Harlech Castle held out for seven years, from 1461 to 1468, remembered as the longest siege in British history. The siege that gave Wales its most famous march.",
    "event-the-silures-defeat-a-legion.html": "In AD 52 the Silures of south-east Wales beat a Roman legion and wore out a governor. Rome needed Caerleon to hold them.",
    "event-the-tripartite-indenture.html": "Owain, Mortimer and Percy agreed to divide Britain, with a Wales reaching to the Mersey. The pact Shakespeare put on stage.",
    "event-the-visions-of-the-sleeping-bard.html": "A bard asleep on a Welsh mountain sees the World, Death and Hell. The witty 1703 classic that went through 32 editions.",
    "event-tinkinswood.html": "A New Stone Age tomb near Cardiff whose 40-ton roof stone took some 200 people to raise. What the bones inside reveal.",
    "event-tynged-yr-iaith.html": "Saunders Lewis’s 1962 radio lecture warned Cymraeg could die by 2000, and sparked Cymdeithas yr Iaith within months.",
    "event-victory-at-cadfan.html": "In June 1257 the princes of Deheubarth destroyed a royal army near Llandeilo, with over 2,000 slain. The battle and after.",
    "person-dyfnwal-hen.html": "Dyfnwal the Old heads the royal line of Alt Clut in the Welsh pedigrees: forefather of Rhydderch Hael, and of kings who ruled the Clyde for 300 years.",
    "person-luned.html": "The loyal maiden of the Mabinogion who saved Owain with a ring of invisibility, won him a countess, and was rescued from the fire by Owain and his lion.",
    "person-owain-ap-beli.html": "In December 642 Owain, king of the Britons of the Clyde, killed Domnall Brecc of Dál Riata. His victory was sung in Y Gododdin. Read his story.",
    "person-j-e-lloyd.html": "His History of Wales (1911) told the Age of the Princes from the sources and is still trusted. He was also first editor of the Dictionary of Welsh Biography.",
    "place-golden-grove.html": "Where Jeremy Taylor wrote Holy Living in the 1650s, and Wyatville built a Tudor-style mansion for Earl Cawdor in 1826–34, above the Tywi near Llandeilo.",
    "place-dowlais-ironworks.html": "Founded in 1759, by 1840 Dowlais had 18 furnaces and made rails for the world. The Guests, Lady Charlotte, the 1820 stables and what you can see today.",
    "place-greenfield.html": "Below Holywell, Thomas Williams made copper bolts for the navy and four cotton mills spun by 1800. Walk from St Winefride’s Well to Basingwerk Abbey.",
    "place-llandaf.html": "The church of Dyfrig, Teilo and Euddogwy beside the Taf in Cardiff: the Book of Llandaf, Rossetti and Morris, the 1941 bomb and Epstein’s 16-foot Christ.",
    "place-margam.html": "Nearly thirty early carved stones and crosses, a Cistercian abbey of 1147, the longest orangery in Britain and Margam Castle, all in one country park.",
    "place-neathabbey.html": "Founded in 1130 and praised by Lewys Morgannwg, it sheltered Edward II in 1326, then gave its name to ironworks that built locomotives. Visit the ruins.",
    "place-tomenymur.html": "A Roman fort of about AD 78 above Trawsfynydd with its own amphitheatre, and the court of Lleu and Blodeuwedd in the Fourth Branch of the Mabinogi.",
    "saints-rhos.html": "Cyndeyrn and Asaph at Llanelwy, Gwenfrewi’s well at Holywell, Tudno on the Great Orme and Trillo’s tiny chapel: the saints between the Conwy and the Dee.",
    "battle-abergwili.html": "Near Carmarthen in 1022 the king of Gwynedd beat Rhain, who claimed to be a son of Maredudd ab Owain. Read the Brut’s account and what happened next.",
    "topic-science.html": "The equals sign, π, the fuel cell, airborne radar and packet switching: the Welsh minds who changed science, from Myddfai to the Nobel Prize.",
    "topic-sport.html": "From the 1905 win over the All Blacks to the 35–28 win of November 2026: Welsh rugby, boxing champions, John Charles and Olympic gold.",
    "topic-women.html": "Siwan the envoy, Ann Griffiths, Cranogwen the sailor-poet, Lady Rhondda and the 390,296-name peace petition: the women who led Wales.",
    "visit-conwy.html": "One day from Conwy: Edward I’s castle built in four years, Plas Mawr, the princes’ court at Aber and 5 miles of Bronze Age copper mines.",
    "visit-gwent.html": "From Monmouth: Tintern, the first Cistercian abbey in Wales, Raglan of the poets, White Castle and Skenfrith, with drive times and a map.",
    "era-ancient.html": "230,000-year-old Neanderthal teeth, the Red Lady of Paviland, Bryn Celli Ddu’s midsummer sunrise and the Preseli bluestones of Stonehenge.",
    "mabinogi-peredur.html": "Peredur, one of the three Welsh romances: the bleeding spear, the head on a platter, and the real Peredur of the year 580.",
}
T.update(T6); D.update(D6)

# Batch 7 (daily check, 25 Nov 2026 evening): seven pages lengthened to 5+ minutes.
T7 = {
    "person-thomas-pennant.html": "Thomas Pennant: The Naturalist Who Toured Wales",
    "legend-gwenffrewi.html": "St Gwenffrewi’s Well, Holywell: The Saint and Her Spring",
    "person-red-lady-of-paviland.html": "Red Lady of Paviland: Wales’s 33,000-Year-Old Gower Burial",
    "event-wales-in-magna-carta.html": "Wales in Magna Carta: The Three Welsh Clauses of 1215",
    "event-the-penrhyn-lockout.html": "The Penrhyn Lockout 1900–1903: Bethesda’s Great Strike",
    "person-gwrtheyrn.html": "Gwrtheyrn (Vortigern): Forefather of the Kings of Powys",
    "place-llywernog.html": "Llywernog Silver-Lead Mine: The Waterwheels of Ponterwyd",
}
D7 = {
    "person-thomas-pennant.html": "Flintshire naturalist whose Tours in Wales (1778–81) told Owain Glyndŵr’s life. Johnson called him the best traveller he ever read.",
    "legend-gwenffrewi.html": "Beuno raised her up, and the spring that burst where she fell still flows at Treffynnon, a place of pilgrimage for over 1,300 years.",
    "person-red-lady-of-paviland.html": "Not a lady but a young man, buried with red ochre and mammoth ivory in Goat’s Hole on Gower about 33,000 years ago.",
    "event-wales-in-magna-carta.html": "How Llywelyn won Welsh law, his son Gruffudd and the hostages into Magna Carta in 1215, and the Peace of Worcester that followed.",
    "event-the-penrhyn-lockout.html": "Some 2,800 Bethesda quarrymen stayed out three years, 1900–1903: window cards, touring choirs and a Commons debate in 1903.",
    "person-gwrtheyrn.html": "Gwrtheyrn, king of the Britons after Rome, named on the Pillar of Eliseg as forefather of the kings of Powys; his line ruled Gwrtheyrnion.",
    "place-llywernog.html": "The Llywernog mine near Ponterwyd: 60 miners in 1791, great waterwheels, and a steam engine first run on Christmas Day 1869.",
}
T.update(T7); D.update(D7)

# Batch 8 (25 Nov 2026 evening, Search Console last 24 hours): three plain titles made click-worthy.
T8 = {
    "event-the-general-strike.html": "The General Strike of 1926: The Welsh Miners Who Held Out",
    "saints-llydaw.html": "Welsh Saints Across the Sea: Brittany, Cornwall and Ireland",
    "library-liber-landavensis-appendix.html": "The Book of St Chad’s Welsh Margins: The Llandaf Grants",
}
D8 = {
    "event-the-general-strike.html": "May 1926: the country stopped for nine days, and the miners of the south Wales coalfield stayed out for six months more.",
    "saints-llydaw.html": "Samson, Paul Aurelian, Petroc and more: the saints of Wales who sailed to Brittany, Cornwall and Ireland and left their names there.",
    "library-liber-landavensis-appendix.html": "The Welsh grants written in the margins of the Book of St Chad, in full: the Latin beside W. J. Rees’s English of 1840.",
}
TC8 = {
    "event-keep-the-home-fires-burning.html": "Keep the Home Fires Burning (1914): cân Ivor Novello",
}
T.update(T8); D.update(D8); TC.update(TC8)

# Batch 9 (26 Nov 2026): visited pages raised to 10 minutes.
T9 = {
    "person-max-boyce.html": "Max Boyce: The Glynneath Miner Who Sang Welsh Rugby",
    "person-anarawd.html": "Anarawd ap Rhodri: King of Gwynedd Who Avenged Rhodri Mawr",
    "event-neanderthals-at-pontnewydd.html": "Pontnewydd Cave: The Neanderthals, the First People in Wales",
    "era-roman.html": "Roman Wales: Conquest, Caerleon and Romano-British Society",
    "person-aneurin-bevan.html": "Aneurin Bevan: The Tredegar Miner Who Founded the NHS",
}
D9 = {
    "person-max-boyce.html": "From Glynneath’s pits to a No. 1 album: Max Boyce, Hymns and Arias, Llanelli’s 9–3 and the Grand Slams of 1971–78, told in full.",
    "person-anarawd.html": "Eldest son of Rhodri Mawr, he beat the Mercians by the Conwy in AD 881 (Dial Rhodri) and held Anglesey against the Viking settlers.",
    "event-neanderthals-at-pontnewydd.html": "Neanderthal teeth and a child’s jaw, about 230,000 years old, from a cave above the Elwy: the oldest human remains found in Wales.",
    "era-roman.html": "Roman Wales, AD 48–410: Caradog and the Silures, Caerleon’s legionary fortress, Caerwent, Dolaucothi gold, Macsen Wledig and the sources.",
    "person-aneurin-bevan.html": "Nye Bevan, collier from Tredegar, opened the NHS on 5 July 1948: his march on the workhouse, In Place of Fear and the stones on Waun-y-Pound.",
}
T.update(T9); D.update(D9)

# Batch 10 (26 Nov 2026): the Tryweryn, MAC and Free Wales Army long reads raised to 10+ minutes.
T10 = {
    "story-tryweryn.html": "Cofiwch Dryweryn: The Welsh Village Drowned for Liverpool’s Water",
    "story-mac.html": "MAC: The Secret War Over Welsh Water, 1963–69",
    "story-fwa.html": "Free Wales Army: Cayo Evans and the White Eagle",
}
D10 = {
    "story-tryweryn.html": "Capel Celyn’s march on Liverpool, 35 of 36 Welsh MPs against, the last Christmas in the valley and the wall at Llanrhystud, told in full.",
    "story-mac.html": "Born of Tryweryn: the pipeline bombs, John Jenkins, Abergele, the investiture and the peaceful road that ran beside them.",
    "story-fwa.html": "Green uniforms, the white eagle of Eryri, David Frost, the 53-day trial at Swansea and the verdicts on investiture day, 1 July 1969.",
}
TC10 = {
    "story-tryweryn.html": "Cofiwch Dryweryn: y pentref Cymraeg a foddwyd er mwyn dŵr Lerpwl",
    "story-mac.html": "MAC: y rhyfel cudd dros ddŵr Cymru, 1963–69",
    "story-fwa.html": "Byddin Rhyddid Cymru: Cayo Evans, yr Eryr Gwyn ac achos 1969",
}
T.update(T10); D.update(D10); TC.update(TC10)

# Batch 10 (26 Nov 2026 afternoon): visited pages raised to 10 minutes.
T10 = {
    "legend-culhwch.html": "Culhwch and Olwen: Arthur and the Hunt for Twrch Trwyth",
    "person-david-edward-hughes.html": "David Edward Hughes: The Bala Inventor of the Microphone",
}
D10 = {
    "legend-culhwch.html": "The oldest prose about Arthur’s court: Culhwch’s forty tasks and the boar hunt from Porth Clais over Preseli to the Severn, valley by valley.",
    "person-david-edward-hughes.html": "A printing telegraph used across Europe, the 1878 microphone he gave freely to the world, and radio waves heard in a London street in 1879.",
}
T.update(T10); D.update(D10)

# Batch 11 (26 Nov 2026 evening, Search Console list): pages raised to 10 minutes.
T11 = {
    "battle-the-lord-rhys-takes-the-castles.html": "The Lord Rhys Takes the Castles, 1189: A Welsh Victory",
    "battle-the-tithe-war-mochdre.html": "The Tithe War at Mochdre, 1887: Welsh Farmers Stand Firm",
    "place-pantycelyn.html": "Pantycelyn: Home of William Williams, the Great Hymn Writer",
}
D11 = {
    "battle-the-lord-rhys-takes-the-castles.html": "In 1189 the Lord Rhys took St Clears, Laugharne and Llansteffan, then in 1196 burned Carmarthen and beat the Marcher lords at Radnor.",
    "battle-the-tithe-war-mochdre.html": "Chapel farmers refused tithes to the Church. At Mochdre in June 1887 they stood firm; Llanefydd and Cardiganshire followed until the 1891 Act.",
    "place-pantycelyn.html": "The farmhouse near Llandovery where William Williams wrote Guide Me, O Thou Great Redeemer, from 1748 to his death in 1791.",
    "event-keep-the-home-fires-burning.html": "How a Cardiff boy of 21 wrote the Great War’s best-loved song, and how Wales gave the war Pack Up Your Troubles too.",
    "battle-abergavenny.html": "Seisyll ap Dyfnwal and the men of Gwent at Abergavenny Castle in 1175, how Gwent took it back in 1182, and the town’s Welsh eisteddfodau.",
}
T.update(T11); D.update(D11)
T11b = {"text-kyd-karhwine-morva.html": "Kyd Karhwine Morva: An Old Welsh Lament for Men Lost at Sea"}
D11b = {"text-kyd-karhwine-morva.html": "‘Though I love the strand, I hate the sea’: a lament from the Black Book of Carmarthen, c. 1250, linked to Llywarch Hen, with full text."}
T.update(T11b); D.update(D11b)

# Batch 12 (29 Nov 2026, Ifan: "go over every title that has come up on Google"): every page in Search Console
# since the site began (weeks to 23 and 26 Nov), checked against the searches. Good titles were left alone (the
# November core update: no needless churn). Changed: the Welsh name people search beside the English one
# (Cas-gwent, Aberdaugleddau, Pont-y-pŵl, Rhaeadr Gwy, Aberteifi, Merthyr Tudful), bare "Name · History of Wales"
# titles, and descriptions Google would have cut off mid-sentence.
T12 = {
    "town-milford-haven.html": "Milford Haven (Aberdaugleddau): Harri Tudur and the Whalers",
    "town-chepstow.html": "Chepstow History: Britain’s Oldest Surviving Stone Castle",
    "town-pontypool.html": "Pontypool (Pont-y-pŵl) History: Japanned Tin and the Front Row",
    "town-rhayader.html": "Rhayader (Rhaeadr Gwy): The Lord Rhys’s Castle and Rebecca",
    "town-cardigan.html": "Cardigan (Aberteifi): Home of the First Eisteddfod, 1176",
    "town-merthyr-tydfil.html": "Merthyr Tydfil (Merthyr Tudful): Iron Town and the 1831 Rising",
    "person-catherine-zeta-jones.html": "Catherine Zeta-Jones: Her Swansea Family and Her Oscar",
    "person-ernest-jones.html": "Ernest Jones: The Gowerton Doctor Who Saved Freud in 1938",
    "era-industrial.html": "Industrial Wales, 1800–1914: Iron, Coal, Slate and Chapel",
    "laws.html": "Cyfraith Hywel: Medieval Welsh Law & Manuscripts (c. 940–1542)",   # Ifan, 3 Dec 2026 (the site ending drops: over 65 characters)
    "wales-in-10.html": "The History of Wales in 10 Minutes: The Whole Story, Short",
    "battle-cuneddas-sons-drive-out-the-irish.html": "Cunedda’s Sons Drive the Irish Out of Gwynedd, c. AD 450",
    # the screenshot pages of 29 Nov that were already ten minutes long
    "place-rhuddlan.html": "Rhuddlan Castle History: From Gruffudd ap Llywelyn to 1284",
    "legend-dwynwen.html": "Santes Dwynwen: The Welsh Saint of Lovers and Her Three Wishes",
    "battle-kidwelly.html": "Kidwelly Castle, 1403: Owain Glyndŵr’s Men and the French",
    "battle-dettingen.html": "Dettingen, 1743: The Royal Welch Fusiliers in the First Line",
    "town-porthcawl.html": "Porthcawl History: The Coal Harbour That Became a Seaside Town",
    "town-llanfair-caereinion.html": "Llanfair Caereinion History: The Welshpool Light Railway",
    "text-drudwas.html": "The Death of Drudwas: Arthur’s Knight and the Three Birds",
    "book-annales.html": "Annales Cambriae, the Annals of Wales: Badon and Camlann",
    "story-protest.html": "A Nation of Protest: Merthyr, Rebecca and the Chartists",
    "library-meddygon-myddfai-remedies-101-200.html": "The Physicians of Myddfai: Remedies 101–200, Welsh and English",
}
D12 = {
    "battle-woodbury-hill.html": "In August 1405 Owain Glyndŵr led a Welsh and French army deep into England. Welsh tradition places it on Woodbury Hill, nine miles from Worcester, where it faced the king for eight days and marched home unbeaten.",
    "text-maelgwn.html": "The kings of the Cymry (the Welsh) meet on the sands at Aberdyfi to choose a chief king, and Maelgwn of Gwynedd sits fast in his chair of waxed wings.",
    "town-cardigan.html": "The Lord Rhys held the first recorded eisteddfod at his castle here at Christmas 1176. The history of Cardigan (Aberteifi), and what its name means.",
    "town-buckley.html": "A town of potteries and brickworks since the Middle Ages, using the local clay. The history of Buckley (Bwcle), Flintshire, and what its name means.",
    "town-llanover.html": "Augusta Hall, Lady Llanover, made her home here a centre of Welsh life in the 1800s: a Welsh-speaking household with its own harpist and the triple harp.",
    "place-penrhyn.html": "A vast neo-Norman castle near Bangor, built in 1820–37 on slate and sugar money. Its story is also the story of the quarrymen of Bethesda.",
    "town-holt.html": "The Roman legion at Chester made its tiles and pottery by the Dee at Holt. Its castle was built after 1282, and its medieval bridge still crosses the river.",
    "laws.html": "Explore Cyfraith Hywel (medieval Welsh law): Hywel Dda at Whitland, galanas and sarhaed, women's legal rights, Peniarth MS 28, and primary sources.",   # Ifan, 3 Dec 2026
    "event-owain-writes-to-scotland-and-ireland.html": "In 1401 Owain Glyndŵr writes to Robert III of Scotland as a cousin, both of the line of Brutus, and to the lords of Ireland, asking them to stand with Wales.",
    "book-yny.html": "The first book printed in Welsh, 1546, by Sir John Price of Brecon: the alphabet, a calendar, the Creed, the Lord’s Prayer and the Ten Commandments.",
    "town-talley.html": "In the 1180s the Lord Rhys founded an abbey at Talley for the White Canons, between the two lakes of the village; it was their order’s only house in Wales.",
    "book-brut-brenhinedd.html": "The Welsh History of the Kings of Britain, from Brutus to Cadwaladr: the Welsh versions, made from the 13th century on, of Geoffrey of Monmouth’s Latin.",
    "event-free-prescriptions.html": "On 1 April 2007 Wales became the first part of Britain to abolish NHS prescription charges. Free dispensing depends on NHS registration or entitlement.",
    "event-the-abbey-works.html": "In 1951 the Abbey Works opened on the coast at Port Talbot: for a time the largest steelworks in Europe, and work for generations of the town.",
    "town-llanrhaeadr-ym-mochnant.html": "Here the vicar, William Morgan, translated the whole Bible into Welsh, published in 1588. The history of Llanrhaeadr-ym-Mochnant and what its name means.",
    "event-nests-sons-sail-for-ireland.html": "In 1169 Robert FitzStephen, son of Nest ferch Rhys, lands at Bannow Bay with longbowmen and knights from the south of Wales, the first to cross to Ireland.",
    "battle-cetill.html": "In the year Merfyn Frych died, 844, the Welsh Annals record ‘the battle of Cetill’: four words of Latin in the oldest copy, read here line by line.",
    "story-bruts.html": "Brut y Tywysogion and Brut y Brenhinedd: how the monks of Strata Florida kept the history of Wales from Brutus to 1282, and the books that hold it.",
    "place-caerwent.html": "Venta Silurum, market town of the Silures: its Roman walls, still five metres high in places, are the finest in Britain.",
    "book-annales.html": "The oldest chronicle of Wales, kept at St Davids: Badon and Camlann, where Arthur fell, and the deaths of Maelgwn, Rhodri Mawr and Hywel Dda.",
    "battle-cuneddas-sons-drive-out-the-irish.html": "Cunedda came from Manaw Gododdin with his sons and drove the Irish out with great slaughter, the Historia Brittonum says: and how Gwynedd began.",
    "person-catherine-zeta-jones.html": "Born in Swansea in 1969 to Dai Jones of a sweet factory and Patricia, named after her grandmothers: from Annie at the Grand Theatre to an Oscar.",
    "person-ernest-jones.html": "The Gowerton doctor who became the first English-speaking psychoanalyst, wrote Freud’s great life and in 1938 brought Freud and Anna safely out of Vienna.",
    "place-llanrhaeadr.html": "William Morgan was vicar here while he translated the whole Bible into Welsh, published in 1588: the book that kept Cymraeg (Welsh) alive.",
}
TC12 = {
    "event-cwmbran.html": "Cwmbrân (1949): tref newydd gyntaf Cymru",
    "event-senedd-cymru.html": "Senedd Cymru (2020): y Cynulliad yn dod yn Senedd",
    "town-mynachlog-ddu.html": "Mynachlog-ddu: cartref Waldo Williams a Thwm Carnabwth",
    "town-clydach.html": "Hanes Clydach: purfa nicel Ludwig Mond (1902)",
    "town-llancarfan.html": "Llancarfan: mynachlog ac ysgol fawr Sant Cadog",
    "town-llanuwchllyn.html": "Llanuwchllyn: bro O. M. Edwards a’r Urdd",
    "town-ysbyty-ifan.html": "Ysbyty Ifan: ysbyty Marchogion Sant Ioan",
    "person-ann-griffiths.html": "Ann Griffiths: emynyddes fawr Dolwar Fach",
    "person-r-s-thomas.html": "R. S. Thomas: bardd ac offeiriad Pen Llŷn",
    "person-madog-ap-gruffudd-maelor.html": "Madog ap Gruffudd Maelor: tywysog Powys Fadog",
    "text-kyd-karhwine-morva.html": "Kyd karhwine morva: hen alarnad am y môr",
    "text-giants.html": "Cewri Cymru: Idris a chewri’r bryniau",
    "text-six-ages.html": "Cronicl Chwe Oes y Byd: Elis Gruffydd, milwr Calais",
    "text-ystorie.html": "Ystorie Kymru: hanes y Brythoniaid o Brutus i Gadwaladr",
    "book-juvencus.html": "Englynion y Juvencus: rhai o’r cerddi Cymraeg hynaf",
    "era-saints.html": "Oes y Seintiau yng Nghymru: Dewi, Teilo a’r teyrnasoedd",
    "person-catherine-zeta-jones.html": "Catherine Zeta-Jones: ei theulu yn Abertawe a’r Oscar",
}
DC12 = {
    "event-cwmbran.html": "Ar 4 Tachwedd 1949 dynodwyd Cwmbrân yn dref newydd gyntaf Cymru, tref wedi’i chynllunio i deuluoedd gweithio’r cymoedd dwyreiniol.",
    "event-senedd-cymru.html": "Ar 6 Mai 2020 daeth y Cynulliad Cenedlaethol yn Senedd Cymru, a chafodd pobl 16 ac 17 oed y bleidlais.",
}
T.update(T12); D.update(D12); TC.update(TC12); DC.update(DC12)

# Batch 12b (29 Nov 2026): pages new in Search Console's week to 29 Nov.
T12b = {
    "place-kidwelly.html": "Kidwelly Castle History: Gwenllian, the Lord Rhys and Glyndŵr",
    "battle-ceri.html": "Ceri, 1228: Llywelyn the Great Sends Henry III Home in Shame",
}
TC12b = {
    "town-porthcawl.html": "Hanes Porthcawl: harbwr glo a ddaeth yn dref glan môr",
    "town-whitland.html": "Hendy-gwyn ar Daf (Whitland) a thraddodiad cyfreithiau Hywel Dda",
    "battle-dettingen.html": "Dettingen (1743): y Ffiwsilwyr Brenhinol Cymreig yn y rheng flaen",
    "battle-namur.html": "Namur (1695): anrhydedd brwydr gyntaf y Ffiwsilwyr Cymreig",
    "person-ciwa.html": "Santes Ciwa: santes wyryf Llangiwa yng Ngwent",
    "book-computus.html": "Y Darn Computus: Cymraeg cynnar am y lleuad a’r Pasg",
}
DC12b = {
    "person-ciwa.html": "Santes wyryf Llangiwa yng Ngwent, a gedwir ar 8 Chwefror yn y calendrau Cymraeg. Hi yw Saint Kew yng Nghernyw.",
}
T.update(T12b); TC.update(TC12b); DC.update(DC12b)
# Batch 13 (29 Nov 2026, GoatCounter + Search Console list): pages raised to 10 minutes.
T13 = {
    "person-gwalchmai.html": "Gwalchmai fab Gwyar: Arthur’s Nephew, the Welsh Gawain",
    "text-buarth-beirdd.html": "Buarth Beirdd: Taliesin’s Poem of the Bardic Chair",
    "event-the-laws-in-wales-acts.html": "Laws in Wales Acts 1535 and 1542: How Wales Endured",
    "place-parclebreos.html": "Parc le Breos Burial Chamber, Gower: 5,800-Year-Old Tomb",
    "battle-korea.html": "The Welch Regiment in Korea 1951–52: Welsh Soldiers",
    "battle-the-siege-of-ynys-metcaut-lindisfarne.html": "Siege of Lindisfarne c. 590: Urien Traps the Angles",
    "event-urien-besieges-lindisfarne.html": "Urien of Rheged: Taliesin’s King at Lindisfarne",
    "person-john-jones-seryddwr.html": "John Jones Seryddwr: Bangor’s Slate-Quay Astronomer",
}
D13 = {
    "person-gwalchmai.html": "Arthur’s most courteous warrior: how Gwalchmai won Peredur with gentle words, fell beside his uncle, and lies at Castell Gwalchmai in Pembrokeshire.",
    "text-buarth-beirdd.html": "Taliesin mocks the false bards in this Book of Taliesin poem. Read the Welsh text and English, with the story of the chaired bard and Peniarth 2.",
    "event-the-laws-in-wales-acts.html": "Thirteen shires, 27 MPs, the Great Sessions on four circuits and the Council at Ludlow: how Wales kept its voice after the Acts of Union.",
    "place-parclebreos.html": "A Neolithic tomb hidden in a Gower valley: bones of 40 people, dug by Sir John Lubbock in 1869, rebuilt in 1961, beside Cathole Cave.",
    "battle-korea.html": "Young national servicemen from Wales held Hill 355 through a bitter winter; 32 never came home. Patrols, a Military Cross and the memorials.",
    "battle-the-siege-of-ynys-metcaut-lindisfarne.html": "Four British kings led by Urien of Rheged penned the Angles of Bernicia on Lindisfarne for three days and nights as the tide cut the island off.",
    "event-urien-besieges-lindisfarne.html": "Taliesin swore he would not smile in old age if he failed to praise Urien. Read the poems of Argoed Llwyfain, Owain and ‘A head I bear’.",
    "person-john-jones-seryddwr.html": "A farm boy from Dwyran who loaded slate at Port Penrhyn, read Greek and Hebrew, and had his own hand-ground mirror silvered by George Calver.",
}
T.update(T13); D.update(D13)


# Batch 14 (30 Nov 2026, thread "Make AI-feature Google pages 10-minute reads"): pages Google's AI answers and readers
# found, brought to ten minutes, each with a title people want to click.
T14 = {
    "event-aberfan.html": "Aberfan Disaster 1966: The Village and Its Children",
    "event-colleges-at-cardiff-and-bangor.html": "Cardiff and Bangor University Colleges, 1883–1884",
    "topic-industry.html": "Welsh Industry: Coal, Iron, Slate, Copper and Wool",
    "text-sages.html": "The Seven Sages of Rome in Welsh: Chwedleu Seith Doethon",
    "text-third-triads.html": "Iolo Morganwg’s Third Series of Welsh Triads (1801)",
    "text-rhieingerdd-efa.html": "Cynddelw’s Song for Efa: A 12th-Century Welsh Love Poem",
    "event-the-tripartite-indenture.html": "Tripartite Indenture 1405: Glyndŵr’s Greater Wales",
    "event-the-silures-defeat-a-legion.html": "The Silures Defeat a Roman Legion, AD 52",
    "event-the-abergele-martyrs.html": "The Abergele Martyrs 1969: Alwyn Jones and George Taylor",
    "event-hen-wlad-fy-nhadau.html": "Hen Wlad Fy Nhadau: Story of the Welsh National Anthem",
    "event-glyndwrs-rising.html": "Owain Glyndŵr’s Rising 1400: The Great Welsh Revolt",
    "event-frances-hoggan-doctor.html": "Frances Hoggan: First Welsh Woman Doctor (Zurich 1870)",
    "event-bryn-celli-ddu.html": "Bryn Celli Ddu: Anglesey’s Midsummer Sunrise Tomb",
    "event-barry-docks-open.html": "Barry Docks 1889: World’s Busiest Coal Port",
    "person-yr-arglwydd-rhys.html": "The Lord Rhys: Prince of Deheubarth, Welsh Hero",
    "person-pol.html": "Saint Pol Aurelian: Welsh Saint and Bishop of Léon",
    "place-strataflorida.html": "Strata Florida Abbey: Burial Place of Welsh Princes",
    "place-tomenymur.html": "Tomen y Mur: Roman Fort and Welsh Court in Ardudwy",
    "legend-branwen.html": "Branwen: The Second Branch of the Welsh Mabinogi",
    "kings-rheged.html": "Rheged: Urien and the Welsh Kingdom of the Old North",
    "battle-mold-castle-taken.html": "Mold Castle Taken, 1146: Owain Gwynedd Wins the Alun",
    "battle-llywelyns-rising-of-1212.html": "Llywelyn’s Rising of 1212: Gwynedd Wins Back the North",
    "battle-maes-osfeilion.html": "Maes Osfeilion: The Welsh Drive the Vikings from Môn",
}
D14 = {
    "event-aberfan.html": "On 21 October 1966 a coal tip buried Pantglas school: 144 died, 116 of them children. The rescue, the Tribunal, the tips and the 2025 law.",
    "event-colleges-at-cardiff-and-bangor.html": "How Welsh quarrymen’s weekly pennies and a race between six towns founded the colleges at Cardiff and Bangor, and the University of Wales.",
    "topic-industry.html": "Wales, the first industrial nation: Trevithick’s 1804 locomotive, Lucy Thomas’s steam coal, Tower Colliery and three World Heritage Sites.",
    "text-sages.html": "A story told in 30 languages, made Welsh by Llewelyn the Priest: fourteen stories, the wolf and the shepherd’s dogs, and the Red Book copy.",
    "text-third-triads.html": "The 126 triads printed in the Myvyrian Archaiology in 1801: Iolo’s papers, the Gorsedd’s ’Truth against the World’ and the men who printed them.",
    "text-rhieingerdd-efa.html": "Cynddelw Brydydd Mawr’s maiden song for Efa, daughter of Madog ap Maredudd of Powys, kept in the Hendregadredd Manuscript found in a wardrobe.",
    "event-the-tripartite-indenture.html": "How Owain Glyndŵr, Mortimer and Percy agreed in 1405 to divide England and Wales into three, with an enlarged Wales reaching the Severn and the Mersey, and what became of it.",
    "event-the-silures-defeat-a-legion.html": "How the Silures of south-east Wales beat a Roman legion under Manlius Valens, wore out Ostorius, and gave their name to the Silurian rocks.",
    "event-the-abergele-martyrs.html": "Two men of Abergele who died on the eve of the 1969 investiture, and the summer of protest, song and resistance across Wales.",
    "event-hen-wlad-fy-nhadau.html": "Written in Pontypridd in January 1856 by Evan and James James: how Glan Rhondda became the Welsh anthem, from Llangollen 1858 to today.",
    "event-glyndwrs-rising.html": "Proclaimed Prince of Wales at Glyndyfrdwy on 16 September 1400: Conwy, Hyddgen, Bryn Glas, Harlech and the parliaments of Owain’s Wales.",
    "event-frances-hoggan-doctor.html": "Born in Brecon in 1843, Frances Hoggan gained her MD at Zurich in 1870, the first British woman with a European medical degree.",
    "event-bryn-celli-ddu.html": "A 5,000-year-old passage tomb on Ynys Môn whose passage catches the midsummer sunrise, with new finds of rock art and a great cairn.",
    "event-barry-docks-open.html": "Opened by David Davies in July 1889, Barry Docks shipped 11 million tons of coal in 1913 and turned a hamlet into a town of thousands.",
    "person-yr-arglwydd-rhys.html": "How the Lord Rhys became justice of South Wales, won castles across Dyfed in 1189 and left sons who ruled the south.",
    "person-pol.html": "The boy from Penychen who studied under Illtud, sailed to Brittany, rang the bell Hirglas and became the first bishop of Léon.",
    "place-strataflorida.html": "The abbey of the Lord Rhys in the hills of Pumlumon: mother of abbeys, home of the chronicle and the princes’ chapter house.",
    "place-tomenymur.html": "A Roman fort on Sarn Helen near Trawsfynydd that became Mur y Castell, where William Rufus and Henry I marched on Gwynedd.",
    "legend-branwen.html": "Branwen daughter of Llŷr, the war in Ireland, the cauldron of rebirth and the head of Brân, told from the White Book of Rhydderch.",
    "kings-rheged.html": "Urien of Rheged, Owain’s ravens, Rhydderch Hael at the Rock of Clyde and Kentigern, who carried the North’s faith to St Asaph.",
    "battle-mold-castle-taken.html": "How Owain Gwynedd took Mold in 1146, and how the Welsh princes held the vale of the Alun until 1277.",
    "battle-llywelyns-rising-of-1212.html": "How Llywelyn the Great joined the Welsh princes, allied with France and the pope, and won back the Perfeddwlad in 1212.",
    "battle-maes-osfeilion.html": "How the sons of Rhodri drove Ingimund’s Norse fleet out of Anglesey, and why no Viking kingdom ever took root in Wales.",
}
T.update(T14); D.update(D14)

# 30 Nov 2026: Tonypandy. The event page is the main page for "Tonypandy riots"; the battle page takes a different angle
# so the two stop competing for the same search.
T15 = {
    "battle-tonypandy.html": "Tonypandy 1910: Churchill, the Troops and the Rhondda Valley",
}
D15 = {
    "battle-tonypandy.html": "Why soldiers and Metropolitan police were sent into the Rhondda in November 1910, where they stood, and what Churchill decided.",
}
T.update(T15); D.update(D15)

# Ifan, 30 Nov 2026: his own title and description for the Tryweryn long read.
T.update({"story-tryweryn.html": "Capel Celyn and the Tryweryn Controversy (1955–1965)"})
D.update({"story-tryweryn.html": "The flooding of Capel Celyn and the Tryweryn controversy (1955–1965): the 1957 Westminster vote, Cofiwch Dryweryn, primary sources and political legacy."})
TC.update({"story-tryweryn.html": "Boddi Capel Celyn a Dadl Tryweryn (1955–1965)"})

# 30 Nov 2026: titles and descriptions that answer the searches people made on Bing.
T16 = {
    "person-alfred-russel-wallace.html": "Alfred Russel Wallace: Usk-Born Discoverer of Natural Selection",
    "person-mark-williams-snooker.html": "Mark Williams (Snooker): Three-Time World Champion from Cwm",
    "person-clough-williams-ellis.html": "Who Built Portmeirion? Sir Clough Williams-Ellis and His Village",
    "person-william-jones-orientalist.html": "Sir William Jones: What He Did and Why It Matters",
    "person-thomas-williams-llanidan.html": "Thomas Williams (1737–1802): the Copper King of Parys Mountain",
    "person-constantine-the-great.html": "Did Constantine the Great Come to Britain? Yes, in 305–306",
}
D16 = {
    "person-alfred-russel-wallace.html": "Born near Usk in 1823, Wallace found evolution by natural selection on his own; his paper was read with Darwin’s in 1858. His life and work.",
    "person-mark-williams-snooker.html": "Mark Williams of Cwm, Ebbw Vale: world snooker champion in 2000, 2003 and 2018, Triple Crown winner, and the oldest ranking-event winner.",
    "person-clough-williams-ellis.html": "Portmeirion is the Italianate village on the Meirionnydd coast built by Sir Clough Williams-Ellis from 1925 to 1975. Who he was and why he built it.",
    "person-william-jones-orientalist.html": "Sir William Jones (1746–1794) showed that Sanskrit, Greek, Latin and the languages of Europe share one source, and founded the Asiatic Society.",
    "person-thomas-williams-llanidan.html": "Thomas Williams, born in Anglesey in 1737, made Parys Mountain the world’s greatest copper mine and was known as Twm Chwarae Teg. His life.",
    "person-constantine-the-great.html": "Constantine came to Britain in 305 with his father, fought the Picts, and was proclaimed emperor at York in 306. His British story and Wales.",
}
T.update(T16); D.update(D16)

# 1 Dec 2026: titles and descriptions for more of the searches people made on Bing.
T17 = {
    "person-gwendoline-margaret-davies.html": "Gwendoline and Margaret Davies: the Sisters of Gregynog",
    "person-richard-vaughan-carbery.html": "Richard Vaughan, Earl of Carbery: Lord of Golden Grove",
    "person-isaac-roberts.html": "Isaac Roberts: the Welsh Astronomer Who Photographed Andromeda",
    "person-henry-vaughan.html": "Henry Vaughan, the Silurist: Poet of the Usk",
    "person-gruffudd-ap-llywelyn.html": "Gruffudd ap Llywelyn (c. 1010–1063): King of All Wales",
}
D17 = {
    "person-gwendoline-margaret-davies.html": "The Davies sisters of Llandinam and Gregynog collected Monet, Renoir and Cézanne and gave them to Wales. Their lives, their art and their gift.",
    "person-richard-vaughan-carbery.html": "Richard Vaughan, Earl of Carbery, of Golden Grove in the Tywi valley: soldier, Lord President of Wales and patron. His life and his house.",
    "person-isaac-roberts.html": "Isaac Roberts, born near Denbigh, took the 1888 photograph that showed Andromeda is a spiral. His life, his telescopes and his star pictures.",
    "person-henry-vaughan.html": "Who was the Silurist? Henry Vaughan of Llansantffraed by the Usk, poet of Silex Scintillans, who named himself after the Silures of his land.",
    "person-gruffudd-ap-llywelyn.html": "Gruffudd ap Llywelyn, the only king to rule all of Wales: Rhyd-y-groes 1039, Hereford 1055, his wars with the English and his death in 1063.",
}
T.update(T17); D.update(D17)

# 1 Dec 2026 daily run: a title that says what happened at Dinas Newydd.
T18 = {"battle-dinas-newydd.html": "Dinas Newydd, 921: Wales and the English Burhs on the Border"}
D18 = {"battle-dinas-newydd.html": "The battle of Dinas Newydd in 921, recorded in the Welsh chronicles, in the years of Hywel Dda and the English burhs at Rhuddlan and Thelwall."}
T.update(T18); D.update(D18)
T19 = {"event-the-book-of-taliesin.html": "The Book of Taliesin: Wales’s Oldest Poems of Urien and Owain"}
D19 = {"event-the-book-of-taliesin.html": "The Book of Taliesin, copied about 1325: the songs to Urien of Rheged and his son Owain, Argoed Llwyfain, and how Sir Ifor Williams found the oldest poems."}
T.update(T19); D.update(D19)
T20 = {"event-british-bishops-at-arles.html": "British Bishops at Arles, AD 314: The Early Church in Britain",
       "event-the-merthyr-rising.html": "The Merthyr Rising, 1831: Dic Penderyn and the Red Flag",
       "battle-gaza-and-jerusalem.html": "Gaza and Jerusalem, 1917: The Welsh Division in Palestine"}
D20 = {"event-british-bishops-at-arles.html": "Three bishops from Britain, from York, London and probably Caerleon, sat at the Council of Arles in AD 314: the British church, recorded.",
       "event-the-merthyr-rising.html": "June 1831: the ironworkers of Merthyr Tydfil rose, raised the red flag and held the town; the story of the rising and of Dic Penderyn.",
       "battle-gaza-and-jerusalem.html": "The 53rd (Welsh) Division at Gaza and the taking of Jerusalem in December 1917, and the Welsh soldiers who fought there."}
T.update(T20); D.update(D20)
T21 = {"story-coins.html": "Ancient Coins in Wales: British Gold, Roman Hoards, Hywel’s Penny"}
D21 = {"story-coins.html": "Ancient coins found in Wales: the gold staters of the Britons, Roman hoards, Carausius and Allectus, and the one silver penny struck for Hywel Dda."}
T.update(T21); D.update(D21)
# Port Eynon: shown at position 5 with no clicks (Search Console, 4 Dec 2026)
T22 = {"town-port-eynon.html": "Port Eynon, Gower: Smugglers, Culver Hole and the Salt House"}
D22 = {"town-port-eynon.html": "John Lucas’s Salt House and its smugglers’ tales, with eight excise men watching the bay; Culver Hole, a medieval dovecote in the cliff; the 1916 lifeboat storm."}
TC22 = {"town-port-eynon.html": "Port Eynon, Gŵyr: Smyglwyr, Culver Hole a’r Tŷ Halen"}
DC22 = {"town-port-eynon.html": "Tŷ Halen John Lucas a straeon y smyglwyr, gydag wyth swyddog tollau’n gwylio’r bae; Culver Hole, colomendy canoloesol yn y clogwyn; a storm bad achub 1916. Hanes Porth Einon."}
T.update(T22); D.update(D22); TC.update(TC22); DC.update(DC22)
# Wallace: Bing position 8 with many showings and no clicks (4 Dec 2026)
T23 = {"person-alfred-russel-wallace.html": "Alfred Russel Wallace: The Welshman Who Found Natural Selection"}
D23 = {"person-alfred-russel-wallace.html": "Born at Usk in 1823, Wallace learnt his science in the Welsh hills, found natural selection on his own in the Malay islands, and was read beside Darwin in 1858."}
T.update(T23); D.update(D23)
# Tinopolis and the National Eisteddfod: shown with no clicks (Ifan approved 6 Dec 2026)
T24 = {"event-tinopolis.html": "Tinopolis: How Llanelli Became Tinplate Capital of the World",
       "event-the-national-eisteddfod.html": "The National Eisteddfod: Wales’s Great Festival Since 1861"}
T.update(T24)
# Titles Ifan approved 6 Dec 2026 (Bing and Search Console searches)
T25 = {"person-roald-dahl.html": "Roald Dahl in Llandaff: His Cardiff Childhood and Wales",
       "person-arthur-prince-of-wales.html": "Arthur, Prince of Wales (1486–1502): The Tudor Heir at Ludlow",
       "place-beaumaris.html": "Beaumaris Castle History: Edward I’s Last Castle in Wales",
       "place-pentreifan.html": "Pentre Ifan: The Great Stone Tomb of the Preseli Hills",
       "story-cromwell-welsh-roots.html": "Oliver Cromwell’s Welsh Roots: Morgan Williams of Glamorgan",
       "symbols.html": "Welsh Symbols and Emblems",
       "timeline.html": "History of Wales Timeline: 230,000 BC to Today",
       "battle-grosmont-1405.html": "The Battle of Grosmont, 1405: Glyndŵr’s Rising in Gwent",
       "battle-pencader.html": "The Battle of Pencader, 1041",
       "town-pencader.html": "Pencader: The Old Man of Pencader and Its Village",
       "event-owain-glyndwr-at-carreg-cennen.html": "Owain Glyndŵr at Carreg Cennen Castle, 1403",
       "place-narberth-castle.html": "Narberth Castle: Arberth of the Mabinogi",
       "town-narberth.html": "Narberth (Arberth): Court of Pwyll in the Mabinogi"}
D25 = {"person-alfred-russel-wallace.html": "What did Alfred Russel Wallace discover? Evolution by natural selection, found on his own and read beside Darwin in 1858, and the Wallace Line. Born at Usk."}
T.update(T25); D.update(D25)
# Weekly search run, 7 Dec 2026: plain or weak titles on pages Google and Bing showed (Ifan: "make sure all the pages have good titles")
T26 = {"place-chepstow.html": "Chepstow Castle History: Britain’s Oldest Surviving Stone Castle",
       "place-penmynydd.html": "Penmynydd, Anglesey: Where the Tudor Dynasty Began",
       "place-sycharth.html": "Sycharth: Owain Glyndŵr’s Home and Court in Powys",
       "place-llancarfan.html": "Llancarfan: Saint Cadog’s Monastery and Its Wall Paintings",
       "place-enlli.html": "Bardsey Island (Ynys Enlli): The Island of 20,000 Saints",
       "place-segontium.html": "Segontium Roman Fort, Caernarfon: Macsen Wledig’s Fortress",
       "place-dolforwyn.html": "Dolforwyn Castle: Llywelyn ap Gruffudd’s Castle Above the Severn",
       "place-neath-castle.html": "Neath Castle History: The Norman Castle Razed in 1231",
       "battle-dolforwyn.html": "The Siege of Dolforwyn Castle, 1277",
       "battle-bryn-onnen.html": "The Battle of Bryn Onnen, 869: A Line in the Welsh Annals",
       "battle-glywysing-laid-waste.html": "Glywysing Laid Waste, 864: Duda’s Raid in the Welsh Annals",
       "event-radio-cymru.html": "Radio Cymru Begins, 1977: National Radio in Cymraeg (Welsh)",
       "event-iron-at-merthyr.html": "Dowlais Ironworks Founded, 1759: The Rise of Merthyr Tydfil",
       "event-richard-gwyn-executed.html": "Saint Richard Gwyn (1584): Poet and Martyr of Wrexham",
       "event-the-last-invasion-of-britain.html": "The Last Invasion of Britain, Fishguard 1797: Jemima Nicholas",
       "event-copper-from-the-great-orme.html": "Great Orme Copper Mines: Bronze Age Mining, c. 2000 BC",
       "event-maredudd-ransoms-his-people.html": "Maredudd ab Owain Ransoms Anglesey From the Vikings, AD 989",
       "event-the-carmarthen-eisteddfod.html": "The Carmarthen Eisteddfod, c. 1451: The 24 Strict Metres",
       "person-catrin-o-ferain.html": "Catrin o Ferain (Catrin of Berain): Mam Cymru, Mother of Wales",
       "person-lewis-jones-patagonia.html": "Lewis Jones: Founder of Trelew and the Welsh in Patagonia"}
T.update(T26)
# 7 Dec 2026 afternoon: titles for pages in Ifan's Search Console and visitor screenshots
T27 = {"person-ifor-williams.html": "Sir Ifor Williams: The Scholar Who Unlocked Aneirin and Taliesin",
       "event-llangrannog.html": "Urdd Camp Llangrannog, 1932: Wales’s Favourite Youth Camp",
       "battle-crecy.html": "The Welsh at Crécy, 1346: Archers and Spearmen of Wales",
       "place-celyn.html": "Capel Celyn: The Village Drowned for Liverpool’s Water",
       "person-gwen-john.html": "Gwen John: The Painter from Tenby, Rodin and Meudon",
       "person-jimmy-wilde.html": "Jimmy Wilde, the Mighty Atom: Wales’s Great Flyweight Champion",
       "text-sibyl.html": "The Prophecy of the Sibyl: A Medieval Welsh Prophecy",
       "text-crist-iesu-lleufer.html": "Crist Iesu Lleufer: Christ Jesus, Lord of Light, a Red Book Poem"}
T.update(T27)
# 7 Dec 2026 evening: plain titles on pages in Ifan's Search Console, Bing and visitor screenshots
T28 = {"event-brychans-kingdom.html": "Brychan’s Kingdom, c. AD 450: Brycheiniog and Its Saintly Family",
       "event-richard-ii-at-flint.html": "Richard II at Flint Castle, 1399: The King Who Gave Up in Wales",
       "battle-coed-llathen-and-cymerau.html": "Battles of Coed Llathen and Cymerau, 1257: A Welsh Victory",
       "person-tom-jones.html": "Sir Tom Jones: The Voice from Treforest, Pontypridd",
       "person-tudful.html": "Saint Tudful: The Martyr Who Gave Merthyr Tydfil Its Name",
       "town-cardiff.html": "Cardiff (Caerdydd) History: From Roman Fort to Capital City",
       "story-radnor-forest-churches.html": "The Churches Round Radnor Forest: St Michael and the Dragon",
       "story-lost-letters.html": "The Lost Letters of Welsh: How the Old Spelling Was Written"}
T.update(T28)
# 8 Dec 2026: plain titles on pages in Ifan's visitor and search screenshots
T29 = {"event-the-mold-gold-cape.html": "The Mold Gold Cape: Bronze Age Treasure of Bryn yr Ellyllon",
       "battle-mon-laid-waste.html": "Anglesey Laid Waste, 853: The Viking Raid on Môn",
       "place-barry-training-college.html": "Barry Training College, 1914: Glamorgan’s College for Teachers",
       "event-the-methodists-break-away.html": "The Methodists Break Away, 1811: Wales Becomes a Land of Chapels",
       "event-the-great-revival.html": "The Welsh Revival of 1904–05: Evan Roberts and the Great Revival",
       "event-the-pillar-of-eliseg.html": "The Pillar of Eliseg, c. AD 850: Powys’s Royal Stone, Llangollen",
       "person-howell-harris.html": "Howell Harris of Trefeca: Leader of the Welsh Methodist Revival",
       "person-john-evans-waunfawr.html": "John Evans of Waunfawr: Explorer of the Missouri, Seeking Madog",
       "person-ceiriog.html": "Ceiriog (John Ceiriog Hughes): The Poet of the Songs of Wales",
       "town-swansea.html": "Swansea (Abertawe) History: Copperopolis, Castle and Name"}
T.update(T29)

# 8 Dec evening: landing and AI-read pages with plain or "· History of Wales" titles
T30 = {"battle-maes-garmon.html": "Maes Garmon, AD 429: The Alleluia Victory near Mold",
       "event-the-treachery-of-the-blue-books.html": "The Treachery of the Blue Books, 1847: Wales on Trial",
       "event-victory-at-bosworth.html": "Victory at Bosworth, 1485: Henry Tudor and the Welsh Who Won",
       "person-julien-macdonald.html": "Julien Macdonald: Merthyr Fashion Designer Who Led Givenchy",
       "person-walford-davies.html": "Sir Walford Davies: Music Director to the University of Wales",
       "person-cynan-meiriadog.html": "Cynan Meiriadog: The Briton Who Founded Brittany",
       "person-dafydd-ap-gwilym.html": "Dafydd ap Gwilym: Life of the Great Poet of Love and Nature",
       "text-preiddeu-annwfn.html": "Preiddeu Annwfn: Arthur’s Voyage to the Otherworld",
       "text-marwnad-uthr-pendragon.html": "Marwnad Uthr Pendragon: The Death-Song of Arthur’s Father",
       "text-gofyn-march.html": "Tudur Aled’s Poem Asking for a Horse: A Welsh Gift Poem",
       "place-bersham-ironworks.html": "Bersham Ironworks: John Wilkinson’s Cannon Works near Wrexham",
       "place-caer-leb-romano-british-farm.html": "Caer Lêb, Anglesey: A Romano-British Farm near Brynsiencyn",
       "place-castell-deudraeth.html": "Castell Deudraeth: The Castle of Cynan’s Sons, Seen in 1188"}
T.update(T30)

# 8 Dec late: three Taliesin pages shown for the same searches; each title now says what it is
T31 = {"person-taliesin.html": "Taliesin, Chief of Bards: The Sixth-Century Poet of the Britons",
       "mabinogi-taliesin.html": "Hanes Taliesin: Gwion Bach, Ceridwen and the Cauldron",
       "library-mabinogion-taliesin.html": "Hanes Taliesin in Full: The Welsh Text Beside the English"}
T.update(T31)

# 9 Dec morning: visited pages still showing a plain "· History of Wales" title
T32 = {"legend-llynyfan.html": "The Lady of Llyn y Fan Fach: The Lake Maiden of Myddfai",
       "text-armes-prydein-fawr.html": "Armes Prydein: The Great Prophecy in the Book of Taliesin",
       "place-aberdulais-tin-works.html": "Aberdulais Tin Works and Falls: Copper 1584, Tinplate from 1830",
       "text-ymddiddan-myrddin-thaliesin.html": "The Dialogue of Myrddin and Taliesin: Black Book of Carmarthen",
       "person-freddie-welsh.html": "Freddie Welsh: Pontypridd’s World Lightweight Champion, 1914",
       "place-dinasemrys.html": "Dinas Emrys: Gwrtheyrn’s Tower and the Red Dragon, Beddgelert",
       "place-bangor-normal-college.html": "Bangor Normal College, 1858: Training the Teachers of Wales",
       "place-ybere.html": "Castell y Bere: Llywelyn the Great’s Castle Beneath Cader Idris",
       "story-empress-helen-true-cross.html": "Empress Helen and the True Cross: Helen of the Britons in Wales",
       "town-brynamman.html": "Brynamman (Brynaman): Amman Valley History and Name"}
T.update(T32)

# 9 Dec night (Bing + GoatCounter visited pages): titles say what each page is, in the words people search
T33 = {"person-roald-dahl.html": "Roald Dahl, Born in Llandaff: His Cardiff Childhood",
       "person-gwenwynwyn.html": "Gwenwynwyn ab Owain Cyfeiliog: Prince of Powys Wenwynwyn",
       "person-alfred-russel-wallace.html": "Alfred Russel Wallace of Usk: Discoverer of Natural Selection",
       "town-narberth.html": "Narberth (Arberth), Pembrokeshire: History and the Court of Pwyll",
       "place-dolforwyn.html": "Dolforwyn Castle: Llywelyn ap Gruffudd’s Castle, Siege of 1277",
       "symbols.html": "Welsh Symbols: The Red Dragon, Leek, Daffodil, Harp and More",
       "place-hen-domen.html": "Hen Domen, Montgomery: The Timber Castle by Rhyd Chwima",
       "place-maen-llia-standing-stone.html": "Maen Llia: Bronze Age Standing Stone above Ystradfellte",
       "place-gors-fawr-stone-circle.html": "Gors Fawr Stone Circle, Mynachlog-ddu: Preseli Bluestones",
       "place-cerrig-duon-stone-circle.html": "Cerrig Duon Stone Circle and Maen Mawr, Upper Tawe Valley",
       "place-bryn-cader-faner-cairn-circle.html": "Bryn Cader Faner: The Bronze Age Crown Cairn near Talsarnau",
       "place-east-orchard-castle.html": "East Orchard Castle, St Athan: Manor of the Berkerolles",
       "place-deganwy.html": "Deganwy: Maelgwn Gwynedd’s Court above the Conwy",
       "place-garthcelyn.html": "Garth Celyn, Abergwyngregyn: Court of the Princes of Gwynedd",
       "battle-arfderydd.html": "Battle of Arfderydd, 573: The Fall of King Gwenddolau",
       "battle-craig-y-dorth.html": "Battle of Craig y Dorth, 1404: Glyndŵr’s Victory near Monmouth",
       "person-hywel-dda.html": "Hywel Dda (Hywel the Good) and the Laws of Wales",
       "person-llywelyn-fawr.html": "Llywelyn Fawr (Llywelyn the Great): Prince of Gwynedd",
       "person-dafydd-ap-gruffudd.html": "Dafydd ap Gruffudd: The Last Independent Prince of Wales",
       "event-gwenllian-and-the-great-revolt.html": "Gwenllian at Kidwelly and the Great Revolt of 1136",
       "event-wales-beat-the-all-blacks.html": "Wales 3–0 All Blacks, 1905: The Match at Cardiff Arms Park",
       "story-welsh-surnames.html": "Welsh Surnames: Where Jones, Davies and the ap Names Come From",
       "person-teilo.html": "Saint Teilo: Founder of Llandeilo Fawr, Friend of Dewi Sant",
       "town-llanelli.html": "Llanelli: History and Name of Tinopolis",
       "town-penarth.html": "Penarth: History and Name of the Victorian Dock Town",
       "town-wrexham.html": "Wrexham (Wrecsam): History and Name of North Wales’s City",
       "town-ammanford.html": "Ammanford (Rhydaman): History and Name of the Mining Town",
       "town-aberaeron.html": "Aberaeron: History and Name of the Georgian Harbour Town",
       "town-whitland.html": "Whitland (Hendy-gwyn): Hywel Dda’s Town of the Laws",
       "town-crickhowell.html": "Crickhowell (Crucywel): History and Name, Crug Hywel"}
T.update(T33)

# 10 Dec (Ifan chose "change all 11"): visited pages with plain titles
T34 = {"place-harlech.html": "Harlech Castle History: Owain Glyndŵr’s Court and the Long Siege",
       "place-caerffili.html": "Caerphilly Castle History: The Largest Castle in Wales",
       "place-swansea-castle.html": "Swansea Castle History: The Castle at the Mouth of the Tawe",
       "battle-agincourt.html": "Agincourt, 1415: The Welsh Longbowmen and Dafydd Gam",
       "place-cardiff-university.html": "Cardiff University History: The College Founded in 1883",
       "event-the-first-eisteddfod.html": "The First Eisteddfod, 1176: The Lord Rhys at Cardigan Castle",
       "town-neath.html": "Neath (Castell-nedd): History and Name, Roman Nidum and Its Abbey",
       "town-morriston.html": "Morriston (Treforys): History and Name of the Copper Town",
       "town-llangollen.html": "Llangollen: History and Name, Saint Collen’s Town on the Dee",
       "town-brymbo.html": "Brymbo: History and Name of the Iron and Steel Village",
       "town-cwmgwili.html": "Cwmgwili: History and Name of the Colliers’ Village"}
T.update(T34)

# 14 Dec (Ifan 12 Dec: "all the searched pages get good titles"): visited/searched pages 9–12 Dec with plain titles
T35 = {"event-aberfans-money-returned.html": "Aberfan’s Money Returned, 1997: The £150,000 Paid Back",
       "event-death-at-cilmeri.html": "Death at Cilmeri, 1282: The Fall of Llywelyn ap Gruffudd",
       "event-gildas-writes.html": "Gildas Writes De Excidio Britanniae (c. AD 540)",
       "event-gresford.html": "The Gresford Disaster, 1934: 266 Lives Lost at the Colliery",
       "event-investiture-at-caernarfon.html": "The 1969 Investiture at Caernarfon Castle",
       "event-mail-order-is-born.html": "Mail Order Is Born, 1861: Pryce Pryce-Jones of Newtown",
       "event-rebecca-rides.html": "The Rebecca Riots, 1843: Rebecca and Her Daughters",
       "event-robert-owen-at-new-lanark.html": "Robert Owen at New Lanark (1800): The Newtown Reformer",
       "event-senghenydd.html": "The Senghenydd Disaster, 1913: 440 Lives at Universal Colliery",
       "event-the-black-chair.html": "The Black Chair (1917): Hedd Wyn and the Birkenhead Eisteddfod",
       "event-the-elegy-for-llywelyn.html": "The Elegy for Llywelyn (1282) by Gruffudd ab yr Ynad Coch",
       "event-the-laws-of-hywel-dda.html": "The Laws of Hywel Dda (c. AD 945): Whitland and Welsh Law",
       "event-the-royal-charter-storm.html": "The Royal Charter Storm, 1859: The Great Wreck off Anglesey",
       "kings-gwent.html": "Kings and Princes of Gwent: Rulers of South-East Wales",
       "story-wales-and-the-popes.html": "Wales and the Popes: Welsh Princes, Saints and Rome",
       "person-aelhaearn.html": "Saint Aelhaearn: Founder of Llanaelhaearn in Llŷn",
       "person-gwyddelan.html": "Saint Gwyddelan of Dolwyddelan",
       "person-ynyr-gwent.html": "Saint Ynyr Gwent: King of Gwent at Caerwent",
       "person-bugi.html": "Saint Bugi: Father of Saint Beuno",
       "person-ciwg.html": "Saint Ciwg of Llangiwg",
       "person-cynyr.html": "Cynyr of Caer Gawch: Grandfather of Saint David",
       "person-robert-owen.html": "Robert Owen of Newtown: Father of the Co-operative Movement",
       "person-enzo-maccarinelli.html": "Enzo Maccarinelli: Big Macc, Swansea’s World Champion Boxer",
       "person-dylan-thomas.html": "Dylan Thomas: Swansea’s Poet of Fern Hill and Under Milk Wood",
       "person-evan-roberts.html": "Evan Roberts of Loughor: Leader of the 1904–05 Welsh Revival",
       "place-brecon-castle.html": "Brecon Castle History: Bernard de Neufmarché and Brycheiniog",
       "place-carmarthen-castle.html": "Carmarthen Castle History: The Royal Castle of West Wales",
       "place-cefnllys-castle.html": "Cefnllys Castle: The Mortimer Castle Above the Ithon",
       "place-glyndyfrdwy.html": "Glyndyfrdwy: Owain Glyndŵr’s Estate Where the 1400 Rising Began",
       "place-lavernock.html": "Lavernock Point: Marconi’s First Radio Message Over Sea, 1897",
       "place-llancaiach-fawr.html": "Llancaiach Fawr Manor: Charles I’s Visit in 1645",
       "place-st-lythans-chambered-tomb.html": "St Lythans Burial Chamber: Neolithic Tomb in the Vale",
       "place-vyrnwy.html": "Lake Vyrnwy and Llanwddyn: The Village Drowned for Liverpool",
       "text-cadair-ceridwen.html": "Cadair Ceridwen: The Chair of Ceridwen, Book of Taliesin",
       "text-cadair-teyrnon.html": "Cadair Teyrnon: The Chair of Teyrnon, Book of Taliesin",
       "text-canu-i-urien.html": "Canu i Urien: Taliesin’s Song for Urien of Rheged",
       "text-collen.html": "Buchedd Collen: The Life of Saint Collen of Llangollen",
       "text-geni-crist.html": "Geni Crist: The Birth of Christ, an Old Welsh Poem",
       "text-marwnad-dylan.html": "Marwnad Dylan Eil Ton: Death-Song of Dylan Son of the Wave",
       "text-marwnad-llywelyn.html": "Marwnad Llywelyn ap Gruffudd: Gruffudd ab yr Ynad Coch’s Elegy",
       "text-myrddin-wyllt.html": "Myrddin Wyllt: The Story of Myrddin the Wild",
       "text-yr-afallennau.html": "Yr Afallennau: The Apple Trees of Myrddin",
       "text-clywaid.html": "Clywaid: The Stanzas of ‘Have You Heard?’",
       "text-cyfoesi-myrddin.html": "Cyfoesi Myrddin a Gwenddydd: Myrddin and His Sister Foretell",
       "library-liber-landavensis-8.html": "Book of Llandaff, Chapter VIII: Grants of Bishops Pater to Gwgan",
       "battle-rhyd-y-groes.html": "Battle of Rhyd-y-groes, 1039: Gruffudd ap Llywelyn’s Victory",
       "battle-llwchwr.html": "Battle of Llwchwr, 1136: The Welsh Rising in Gower"}
T.update(T35)

# 14 Dec weekly run: shown pages with plain titles
T33 = {"battle-dyfed-struck-and-st-davids-burned.html": "Dyfed Laid Waste, AD 645: When the Monastery of Dewi Was Burnt",
       "battle-the-flemings-take-rhos.html": "The Flemings Take Rhos, c. 1108: Henry I’s Settlers in Dyfed",
       "battle-mortimers-cross.html": "Mortimer’s Cross, 1461: Jasper and Owain Tudor’s Army of Wales",
       "person-gruff-rhys.html": "Gruff Rhys: Super Furry Animals Singer and the Album Mwng",
       "text-clywaid.html": "Englynion y Clywaid: ‘Have You Heard?’ Welsh Wise Sayings",
       "text-canu-dewi.html": "Canu Dewi: Gwynfardd Brycheiniog’s Poem in Praise of Dewi Sant",
       "text-marwnad-y-milfeib.html": "Marwnad y Milfeib: The Elegy of the Thousand Sons",
       "book-bible.html": "William Morgan’s Bible, 1588: The First Whole Bible in Welsh"}
T.update(T33)

# 14 Dec weekly SEO run: St Dwynwen's Day (25 Jan) six weeks ahead
T34 = {"legend-dwynwen.html": "St Dwynwen’s Day, 25 January: The Welsh Saint of Lovers"}
D34 = {"legend-dwynwen.html": "Santes Dwynwen, the Welsh saint of lovers, kept on 25 January: her three wishes, Maelon’s freedom and her church on Ynys Llanddwyn, Anglesey."}
T.update(T34); D.update(D34)

# 14 Dec: pages Bing and Google show on page one but nobody clicks; titles now answer the search words
T35 = {"person-alfred-russel-wallace.html": "Alfred Russel Wallace: The Welsh-Born Co-Discoverer of Evolution",
       "person-arthur-prince-of-wales.html": "Arthur, Prince of Wales: Henry VII’s Heir, Died at Ludlow 1502",
       "person-roald-dahl.html": "Roald Dahl, Born in Llandaff, 1916: His Cardiff Childhood",
       "town-llandaff.html": "Llandaff (Llandaf), Cardiff: Cathedral City of Teilo and Dyfrig",
       "town-cwmbran.html": "Cwmbran (Cwmbrân) History: The First New Town in Wales, 1949",
       "town-caerphilly.html": "Caerphilly (Caerffili) History: The Largest Castle in Wales",
       "person-llywelyn-fawr.html": "Llywelyn the Great (Llywelyn Fawr): Prince of Gwynedd and Wales",
       "place-dolbadarn.html": "Dolbadarn Castle, Llanberis: Llywelyn the Great’s Round Tower",
       "town-maesteg.html": "Maesteg History: Coal, Iron and Choirs of the Llynfi Valley",
       "person-ivor-allchurch.html": "Ivor Allchurch: Swansea’s Golden Boy and the 1958 World Cup"}
D35 = {"person-arthur-prince-of-wales.html": "Arthur Tudor (1486–1502), eldest son of Harri Tudur, named for King Arthur, Prince of Wales from 1489, husband of Catherine of Aragon, died at Ludlow.",
       "town-llandaff.html": "Llandaff in Cardiff: the cathedral of Teilo and Dyfrig, begun about 1120, the Book of Llandaff, Roald Dahl’s birthplace, and what the name Llandaf means.",
       "town-caerphilly.html": "Caerphilly Castle, begun by Gilbert de Clare in 1268 against Llywelyn ap Gruffudd, is the largest castle in Wales. The town’s story and what Caerffili means.",
       "person-llywelyn-fawr.html": "Llywelyn ab Iorwerth, Llywelyn the Great (c. 1173–1240): prince of Gwynedd who ruled most of Wales for forty years and married Joan, daughter of King John."}
T.update(T35); D.update(D35)

# 14 Dec afternoon (searched pages batch 2, "FIRST: 14 Dec day check" in /mnt/project-files/searched-pages/queue.md)
T36S = {"town-aberdaron.html": "Aberdaron: The Pilgrims’ Village at the End of Llŷn",
        "person-idloes.html": "Saint Idloes: Patron Saint of Llanidloes on the Severn",
        "kings-powys.html": "Kings and Princes of Powys: The Royal Line of Mid Wales",
        "town-haverfordwest.html": "Haverfordwest (Hwlffordd): Pembrokeshire’s County Town",
        "place-gwal-y-filiast-llanglydwen.html": "Gwal y Filiast, Llanglydwen: Neolithic Tomb in the Taf Valley",
        "place-twlc-y-filiast-llangynog.html": "Twlc y Filiast, Llangynog: Neolithic Tomb near Carmarthen",
        "place-cefnamwlch-coetan-arthur.html": "Coetan Arthur, Cefnamwlch: Neolithic Burial Chamber on Llŷn",
        "place-coetan-arthur-st-davids-head.html": "Coetan Arthur, St Davids Head: Neolithic Burial Chamber",
        "place-kings-quoit-manorbier.html": "King’s Quoit, Manorbier: Neolithic Burial Chamber by the Sea"}
assert all(len(v) <= 65 for v in T36S.values()), [v for v in T36S.values() if len(v) > 65]
T.update(T36S)

T37S = {"person-gruffudd-ap-llywelyn-fawr.html": "Gruffudd ap Llywelyn Fawr: Son of Llywelyn the Great",
        "town-cemaes.html": "Cemaes, Anglesey: Village, Bay and the Meaning of the Name",
        "story-bran.html": "Brân Fendigaid: The Blessed Giant King of the Mabinogi",
        "legend-tylwyth.html": "The Tylwyth Teg: Elidyr and the Fair Folk of Wales",
        "place-cofiwch-dryweryn.html": "Cofiwch Dryweryn: The Wall That Remembers Tryweryn",
        "place-cwmystwyth.html": "Cwmystwyth and Copa Hill: Bronze Age Copper Mine in Ceredigion",
        "event-the-red-dragon-made-official.html": "The Red Dragon Made the Official Flag of Wales, 1959",
        "event-william-at-st-davids.html": "William the Conqueror at St Davids, 1081",
        "event-cardiffs-first-dock.html": "Cardiff’s First Dock, 1839: The Bute West Dock",
        "text-rhyfeddaf-na-chiawr.html": "Alexander the Great in Old Welsh Poetry: Rhyfeddaf na Chiawr",
        "text-llafurwr.html": "Y Llafurwr (The Ploughman): Iolo Goch’s Poem in English"}
assert all(len(v) <= 65 for v in T37S.values()), [v for v in T37S.values() if len(v) > 65]
T.update(T37S)

T38S = {"person-gwyneth-jones.html": "Dame Gwyneth Jones: The Soprano from Pontnewynydd",
        "person-aled-jones.html": "Aled Jones: The Boy Soprano from Llandegfan, Anglesey",
        "place-ruthin-castle.html": "Ruthin Castle: Where Glyndŵr’s Rising Began in 1400",
        "place-llys-y-fran.html": "Llys-y-frân Reservoir, Pembrokeshire: History of the Dam",
        "place-carn-llidi-burial-chambers.html": "Carn Llidi Burial Chambers: Neolithic Tombs Near St Davids",
        "place-garn-gilfach-pencaer.html": "Garn Gilfach, Pencaer: Neolithic Burial Chamber Near Strumble",
        "place-carn-wnda-llanwnda.html": "Carn Wnda, Llanwnda: Neolithic Burial Chamber on Pencaer",
        "place-llandegfedd.html": "Llandegfedd Reservoir: The Dam Between Pontypool and Usk",
        "place-cardiff-bay-barrage.html": "Cardiff Bay Barrage: How the Tidal Bay Became a Lake",
        "place-cerrig-y-gof-newport.html": "Cerrig y Gof, Newport: Five Neolithic Chambers in One Mound",
        "place-garn-fadryn.html": "Garn Fadryn: The Hillfort at the Heart of Llŷn",
        "place-llech-y-drybedd-nevern.html": "Llech y Drybedd, Nevern: Neolithic Burial Chamber",
        "battle-maes-gwenllian.html": "Maes Gwenllian, 1136: Gwenllian’s Battle at Kidwelly",
        "event-treaty-of-montgomery.html": "Treaty of Montgomery, 1267: Llywelyn Recognised Prince of Wales",
        "mabinogi-math.html": "Math fab Mathonwy: The Fourth Branch of the Mabinogi",
        "mabinogi-culhwch.html": "Culhwch and Olwen: Arthur’s Court in the Mabinogion",
        "person-jemima-nicholas.html": "Jemima Nicholas: Jemima Fawr and the French Landing of 1797",
        "town-dolgellau.html": "Dolgellau: Glyndŵr’s Council of 1404 and the Meaning of the Name",
        "text-llyfr-cyfnerth.html": "The Book of Cyfnerth: Laws of Hywel Dda in Welsh and English",
        "text-graves.html": "Englynion y Beddau: The Stanzas of the Graves",
        "text-cad-goddau.html": "Cad Goddau: The Battle of the Trees, the Poem in Full",
        "text-vita-gwenfrewi.html": "The Life of Gwenfrewi: The Maiden of Holywell and Her Well",
        "person-usyllt.html": "Saint Usyllt: Father of Saint Teilo, Patron of St Issell’s",
        "person-kelly-jones.html": "Kelly Jones: The Stereophonics Singer from Cwmaman",
        "person-ken-follett.html": "Ken Follett: The Cardiff-Born Master Storyteller",
        "town-llanelli.html": "Llanelli: Tinopolis, Its History and the Meaning of the Name",
        "event-the-welsh-not.html": "The Welsh Not: How Children Were Punished for Speaking Welsh"}
assert all(len(v) <= 65 for v in T38S.values()), [v for v in T38S.values() if len(v) > 65]
T.update(T38S)

# 15 Dec: Welsh Remedies long reads whose page titles run past 65 characters (src/remedieshub.py)
T37R = {"story-remedies-wounds.html": "Wounds and Broken Bones: How the Physicians of Myddfai Healed"}
TC37R = {"story-remedies-oxymel.html": "Mêl, Finegr a Medd: Ocsimel a Meddyginiaethau’r Gegin"}
assert all(len(v) <= 65 for v in list(T37R.values()) + list(TC37R.values()))
T.update(T37R); TC.update(TC37R)

# 16 Dec: GoatCounter, Search Console and Bing check (thread "Check titles and lengths of 16 Dec searched pages")
T39S = {"battle-rorkes-drift.html": "Rorke’s Drift, 1879: The 24th Regiment of Brecon and Seven VCs",
        "battle-llanidloes.html": "Llanidloes, 1839: The Chartist Rising in Mid Wales",
        "battle-mynydd-hyddgen.html": "Battle of Hyddgen, 1401: Owain Glyndŵr’s Victory on Pumlumon",
        "person-dic-penderyn.html": "Dic Penderyn: The Merthyr Rising Martyr Hanged in 1831",
        "person-betsi-cadwaladr.html": "Betsi Cadwaladr: The Nurse from Bala Who Went to the Crimea",
        "person-megan-lloyd-george.html": "Megan Lloyd George: First Woman MP for a Welsh Seat",
        "event-y-beibl-bach.html": "Y Beibl Bach, 1630: The Little Welsh Bible for Every Home",
        "event-rome-meets-the-deceangli.html": "Rome Meets the Deceangli, AD 48: Rome Reaches North-East Wales",
        "place-caerleon.html": "Caerleon (Isca): Roman Legion Fortress, Amphitheatre and Baths",
        "legend-lludd.html": "Lludd and Llefelys: The Three Plagues of the Island of Britain",
        "text-gorwyn-blaen-onn.html": "Gorwyn Blaen Onn: ‘Bright Are the Ash-Tops’, an Old Welsh Poem"}
assert all(len(v) <= 65 for v in T39S.values()), [v for v in T39S.values() if len(v) > 65]
T.update(T39S)

# 17 Dec: GoatCounter, Search Console, Bing and Cloudflare AI-paths check (thread "Check titles and lengths of 17 Dec searched pages")
T40S = {"place-tintern.html": "Tintern Abbey: The First Cistercian Abbey in Wales, on the Wye",
        "event-the-nhs.html": "The NHS, 1948: Aneurin Bevan and the Tredegar Medical Aid Society",
        "battle-monte-cassino.html": "Monte Cassino, 1944: The Four Battles and the Welsh Guards",
        "battle-maes-moydog.html": "Maes Moydog, 1295: The Battle of Madog ap Llywelyn’s Rising",
        "story-hywel.html": "Hywel Dda and the Laws of Wales: Six Hundred Years of Welsh Law",
        "story-welsh-at-cassino.html": "The Welsh at Monte Cassino, 1944: The Welsh Guards in Italy",
        "story-language.html": "How the Welsh Language Survived: Banned, Beaten, Still Spoken",
        "place-tenby-museum.html": "Tenby Museum: The Oldest Independent Museum in Wales, 1878",
        "place-cantref-elfael.html": "Elfael: The Medieval Cantref of South Radnorshire",
        "place-aberconwy-house.html": "Aberconwy House: The Medieval Merchant’s House of Conwy",
        "text-cynddylan.html": "The Death of Cynddylan: One of the Oldest Poems in Welsh",
        "text-trystan.html": "Trystan and Esyllt: The Welsh Telling of the Great Love Story",
        "text-dunod.html": "The Answer of Dunod: The Abbot of Bangor-on-Dee to Augustine",
        "text-gwaith-argoed-llwyfain.html": "Gwaith Argoed Llwyfain: Taliesin’s Song of Urien and Owain",
        "town-ebbw-vale.html": "Ebbw Vale (Glynebwy): History of the Iron and Steel Town",
        "person-rob-brydon.html": "Rob Brydon: Baglan’s Comedian, Uncle Bryn of Gavin and Stacey",
        "person-sion-dafydd-rhys.html": "Siôn Dafydd Rhys: Anglesey Doctor and His Welsh Grammar of 1592",
        "person-william-preece.html": "Sir William Preece: The Caernarfon Engineer Who Backed Marconi"}
assert all(len(v) <= 65 for v in T40S.values()), [v for v in T40S.values() if len(v) > 65]
T.update(T40S)

# 17 Dec evening: GoatCounter visited pages check (thread "Check titles and lengths of 17 Dec visited pages")
T41S = {"place-hendy-castle.html": "Hendy Castle: The Earthwork on the Loughor in Carnwyllion",
        "place-llys-nefyn.html": "Llys Nefyn: The Royal Court of the Princes of Gwynedd in Llŷn",
        "event-art-in-kendricks-cave.html": "Kendrick’s Cave, Great Orme: The Oldest Decorated Object in Wales",
        "event-fire-at-penyberth.html": "Fire at Penyberth, 1936: Saunders Lewis and the Bombing School",
        "person-gredifael.html": "Saint Gredifael: Founder of the Church of Penmynydd, Anglesey",
        "text-padarn.html": "The Englyn on Padarn’s Staff: Old Welsh Verse from Llanbadarn",
        "text-caledfwlch.html": "Arthur and Caledfwlch: The Sword in the Stone, a Welsh Story",
        "story-arthur-and-the-gilgamesh-epic.html": "Arthur and the Gilgamesh Epic: Owain, His Lion and Enkidu"}
assert all(len(v) <= 65 for v in T41S.values()), [v for v in T41S.values() if len(v) > 65]
T.update(T41S)

# 17 Dec night: GoatCounter visited pages check (thread "Check titles and lengths of tonight's visited pages")
T42S = {"battle-edgecote.html": "Edgecote, 1469: Earl William Herbert and the Men of South Wales",
        "person-ryan-davies.html": "Ryan Davies: Glanaman’s Star of Ryan a Ronnie and Fo a Fe",
        "event-owain-is-never-taken.html": "Owain Glyndŵr Is Never Taken, c. 1415: Never Captured or Betrayed",
        "place-bangor.html": "Bangor Cathedral: Saint Deiniol’s Church, Founded About AD 530",
        "person-thomas-button.html": "Sir Thomas Button: The St Lythans Sailor Who Explored Hudson Bay",
        "mabinogi-geraint.html": "Geraint fab Erbin: The Welsh Story of Geraint and Enid",
        "story-civil-war.html": "The Civil War in Wales, 1642–1660: Sieges, St Fagans and the King",
        "story-ffynnon-fair-cefn.html": "Ffynnon Fair: St Mary’s Star-Shaped Holy Well by the Elwy"}
assert all(len(v) <= 65 for v in T42S.values()), [v for v in T42S.values() if len(v) > 65]
T.update(T42S)

# 18 Dec evening visited check (Ifan 18 Dec 5:18 PM "Good titles? 10 minutes plus?"): pages read today whose titles were only the page name
T43S = {"place-rhaglan.html": "Raglan Castle: The Herberts’ Great Tower and the Siege of 1646",
        "place-cardiff-castle.html": "Cardiff Castle: Roman Fort, Norman Keep and Ifor Bach’s Raid",
        "event-y-wladfa.html": "Y Wladfa, 1865: The Mimosa Lands the Welsh in Patagonia",
        "event-the-first-gorsedd.html": "The First Gorsedd, 1792: Iolo Morganwg’s Bards on Primrose Hill",
        "battle-moel-y-don.html": "Moel-y-don, 1282: Edward I’s Bridge of Boats Across the Menai",
        "event-yale.html": "Elihu Yale, 1718: How Yale College Took a Welsh Family’s Name",
        "place-mold.html": "Bryn yr Ellyllon, Mold: Where the Gold Cape Was Found in 1833",
        "place-moel-y-gaer-llanbedr.html": "Moel y Gaer Hill Fort Above Llanbedr Dyffryn Clwyd",
        "town-manorbier.html": "Manorbier: Gerald of Wales’s Birthplace and Its Castle",
        "town-talysarn.html": "Talysarn: The Dorothea Quarry and R. Williams Parry’s Village",
        "town-treorchy.html": "Treorchy (Treorci): Rhondda Home of the Male Voice Choir"}
assert all(len(v) <= 65 for v in T43S.values()), [v for v in T43S.values() if len(v) > 65]
T.update(T43S)

# 18 Dec late (Ifan shared five pages on Facebook, "make sure they have good titles"): 18 Poems EN+CY, Capel Celyn march CY
T44S = {"event-18-poems.html": "18 Poems, 1934: Dylan Thomas’s First Book, Published at Twenty"}
TC44S = {"event-18-poems.html": "18 Poems, 1934: llyfr cyntaf Dylan Thomas, yn ugain oed",
         "event-the-march-to-liverpool.html": "Capel Celyn yn gorymdeithio i Lerpwl, 1956: dros Dryweryn"}
assert all(len(v) <= 65 for v in list(T44S.values()) + list(TC44S.values()))
T.update(T44S); TC.update(TC44S)

# 19 Dec visited check (Ifan 19 Dec 12:01 PM "Check these have good titles, briefs, 10 minutes plus, pictures"): titles that were only the page name
T45S = {"story-the-carol-at-caerwys.html": "The Carol at Caerwys: Jane Ellis’s Carol, Recorded in 1910",
        "person-baglan.html": "Saint Baglan ab Ithel Hael: Founder of Baglan Church in Glamorgan",
        "place-nevern-castle.html": "Nevern Castle: Head of Cemais, Taken by the Lord Rhys in 1191",
        "place-whitland-abbey.html": "Whitland Abbey: First Cistercian House of the Cymry, 1140",
        "person-william-herbert.html": "William Herbert of Raglan: Earl of Pembroke and Builder of Raglan"}
TC45S = {"story-the-carol-at-caerwys.html": "Carol Caerwys: carol Jane Ellis, a recordiwyd yn 1910",
         "place-nevern-castle.html": "Castell Nanhyfer: caer Cemais a gipiodd yr Arglwydd Rhys, 1191",
         "place-whitland-abbey.html": "Abaty Hendy-gwyn: tŷ Sistersaidd cyntaf y Cymry, 1140",
         "person-william-herbert.html": "Wiliam Herbert o Raglan: Iarll Penfro ac adeiladwr Rhaglan",
         "battle-the-fall-of-degannwy.html": "Cwymp Degannwy (822): y Mersiaid yn dinistrio’r gaer",
         "event-cardiff-city-win-the-cup.html": "Caerdydd yn ennill Cwpan yr FA, 1927: y Cwpan yn gadael Lloegr",
         "person-aneurin-bevan.html": "Aneurin Bevan: y glöwr o Dredegar a sefydlodd y GIG"}
assert all(len(v) <= 65 for v in list(T45S.values()) + list(TC45S.values())), [v for v in list(T45S.values()) + list(TC45S.values()) if len(v) > 65]
T.update(T45S); TC.update(TC45S)

# 19 Dec afternoon visited check (Ifan 19 Dec 4:01 PM "Check these pages"): Cymraeg titles that were only the page name
TC46S = {"event-the-act-of-uniformity.html": "Deddf Unffurfiaeth, 1662: bwrw’r Piwritaniaid o eglwysi Cymru",
         "event-rome-lets-go.html": "Rhufain yn gadael Prydain, 410 OC: codi teyrnasoedd y Brythoniaid",
         "event-early-written-welsh.html": "Y Gymraeg ysgrifenedig hynaf: cofnod Surexit, tua 820 OC",
         "event-newport-and-rebecca.html": "Gwrthryfel Casnewydd a Merched Beca, 1839",
         "story-hywel.html": "Hywel Dda a chyfraith Cymru: chwe chan mlynedd o gyfraith Gymreig"}
assert all(len(v) <= 65 for v in TC46S.values()), [v for v in TC46S.values() if len(v) > 65]
TC.update(TC46S)

# 19 Dec (Ifan: "Same for that page", good title): Llansteffan Castle EN+CY
T46S = {"place-llansteffan-castle.html": "Llansteffan Castle: Iron Age Fort and Prize of the Welsh Princes"}
TC46S = {"place-llansteffan-castle.html": "Castell Llansteffan: caer Oes yr Haearn a gwobr tywysogion Cymru",
         "event-wales-beat-the-all-blacks-1953.html": "Cymru 13–8 y Crysau Duon, 1953: cais buddugol Ken Jones"}
assert all(len(v) <= 65 for v in list(T46S.values()) + list(TC46S.values()))
T.update(T46S); TC.update(TC46S)

# 19 Dec (Ifan: Cybi and Tudno pages made complete after site searches for "cybi" and "tudno")
T47S = {"person-cybi.html": "Saint Cybi: Holyhead’s Saint and His Church in a Roman Fort",
        "person-tudno.html": "Saint Tudno: Hermit of the Great Orme Who Gave Llandudno Its Name"}
TC47S = {"person-cybi.html": "Sant Cybi: sant Caergybi a’i eglwys mewn caer Rufeinig",
         "person-tudno.html": "Sant Tudno: meudwy’r Gogarth a roddodd ei enw i Landudno"}
assert all(len(v) <= 65 for v in list(T47S.values()) + list(TC47S.values()))
T.update(T47S); TC.update(TC47S)

# 19 Dec evening visited check (Ifan 19 Dec 6:54 PM "And these")
T48S = {"place-old-beaupre-castle.html": "Old Beaupre Castle: The Bassetts’ Manor and Its Porch of 1600"}
TC48S = {"place-old-beaupre-castle.html": "Hen Gastell y Bewpyr: maenor teulu Basset a’i phorth o 1600",
         "place-llandaf.html": "Eglwys Gadeiriol Llandaf: 1,400 o flynyddoedd Dyfrig a Theilo"}
assert all(len(v) <= 65 for v in list(T48S.values()) + list(TC48S.values()))
T.update(T48S); TC.update(TC48S)

# 20 Dec (Ifan's Facebook picks from the on-this-day list: Lloyd George chosen 20 Dec 1888; Builth fire 20 Dec 1691)
T49S = {"event-lloyd-george-elected.html": "Lloyd George Elected: Won by 18 Votes in Caernarfon, 1890",
        "town-builth-wells.html": "Builth Wells: Llywelyn’s Last Fight, the Castle and Great Fire"}
TC49S = {"event-lloyd-george-elected.html": "Ethol Lloyd George: ennill o 18 pleidlais yng Nghaernarfon, 1890",
         "town-builth-wells.html": "Llanfair-ym-Muallt: brwydr olaf Llywelyn, y castell a’r tân mawr"}
assert all(len(v) <= 65 for v in list(T49S.values()) + list(TC49S.values())), [len(v) for v in list(T49S.values()) + list(TC49S.values())]
T.update(T49S); TC.update(TC49S)

# Titles sweep night 1 (Ifan 18 Dec 6:28 PM "Yes" to sharper titles for every page whose title was only its name; /mnt/project-files/titles-sweep/brief.md)
TSW1 = {"court-aber.html": "Garth Celyn in 3D: Llywelyn the Last’s Court at Aber, 1282",
        "court-caerphilly.html": "Caerphilly Castle in 3D: The Largest Castle in Wales, c. 1326",
        "court-conwy.html": "Conwy Castle in 3D: Eight Towers Above the Estuary, c. 1290",
        "court-cwmhir.html": "Abbey Cwmhir in 3D: The Fourteen-Bay Nave in 1282",
        "court-dinefwr.html": "Dinefwr Castle in 3D: Royal Seat of Deheubarth, c. 1257",
        "court-dolbadarn.html": "Dolbadarn Castle in 3D: Gwynedd’s Tower Above the Lakes, c. 1270",
        "court-dolforwyn.html": "Dolforwyn Castle in 3D: Llywelyn ap Gruffudd’s Castle, 1277",
        "court-dryslwyn.html": "Dryslwyn Castle in 3D: Deheubarth’s Castle and Town, May 1287",
        "court-glyndyfrdwy.html": "Glyndyfrdwy in 3D: Where Owain Glyndŵr Was Proclaimed, 1400",
        "court-harlech.html": "Harlech Castle in 3D: Gatehouse, Water Gate and Hall, c. 1325",
        "court-pentre-ifan.html": "Pentre Ifan in 3D: The Great Capstone and Cairn, c. 3600 BC",
        "court-strata-florida.html": "Strata Florida in 3D: Abbey of the Princes of Deheubarth, c. 1270",
        "court-sycharth.html": "Sycharth in 3D: Owain Glyndŵr’s Court on Its Mound, 1400",
        "event-euro-2016.html": "Euro 2016: Wales Beat Belgium and Reach the Semi-Finals",
        "event-the-1868-election.html": "The 1868 Election: Henry Richard and the Liberal Wave in Wales",
        "event-the-war-of-1282-begins.html": "The War of 1282 Begins: Dafydd ap Gruffudd Takes Hawarden",
        "event-wales-beat-the-all-blacks-2026.html": "Wales Beat the All Blacks 35–28, 2026: First Win Since 1953",
        "event-welsh-language-act-1993.html": "Welsh Language Act 1993: Welsh and English on Equal Terms",
        "kings-glywysing.html": "Kings of Glywysing and Morgannwg: The Lands of Glywys and Morgan",
        "kings-gwynedd.html": "Kings and Princes of Gwynedd: The Strongest Welsh Kingdom",
        "kings-rhos.html": "Kings and Princes of Rhos: Maelgwn Gwynedd’s Court at Deganwy",
        "kings-ystrad-clud.html": "Kings of Alt Clut and Strathclyde: Six Centuries on the Clyde",
        "legend-cadair.html": "The Chair of Idris: The Giant Poet of Cadair Idris",
        "legend-melangell.html": "Melangell and the Hare: The Saint of Pennant Melangell",
        "legend-owain.html": "Owain Glyndŵr, Who Never Died: Asleep in the Mountain",
        "library-anwyl-prolegomena-prolegomena.html": "Prolegomena to the Study of Old Welsh Poetry, by Edward Anwyl",
        "library-dylan-young-dog-extraordinary-little-cough.html": "Extraordinary Little Cough: Dylan Thomas, Portrait of the Artist",
        "library-dylan-young-dog-patricia-edith-and-arnold.html": "Patricia, Edith, and Arnold: Dylan Thomas, Portrait of the Artist",
        "library-dylan-young-dog-who-do-you-wish-was-with-us.html": "Who Do You Wish Was With Us? Dylan Thomas, Young Dog Stories",
        "library-gael-and-cymbri-geoffrey-monmouth.html": "Geoffrey of Monmouth and Welsh Compared: Betham’s Gael and Cymbri",
        "library-gael-and-cymbri-language-gaul.html": "The Language of Gaul and the Gods of the Britons: Betham, 1834",
        "library-gael-and-cymbri-phenician-names-in-mediterranean.html": "Phenician Names in the Mediterranean: Betham’s Gael and Cymbri",
        "library-gael-and-cymbri-preliminary-observations.html": "Preliminary Observations: Sir William Betham’s Gael and Cymbri",
        "library-gael-and-cymbri-siege-tyre.html": "The Siege of Tyre and the Phenicians in Britain: Betham",
        "library-giles-ancient-britons-caesar-second-invasion.html": "Caesar’s Second Invasion of Britain: Giles’s Ancient Britons",
        "library-giles-ancient-britons-constantine-britain.html": "Constantine of Britain to Patrick: Giles’s Ancient Britons",
        "library-giles-ancient-britons-governors-after-nero.html": "Agricola and the Governors After Nero: Giles’s Ancient Britons",
        "library-giles-ancient-britons-preface.html": "Preface to Caesar’s First Landing: Giles’s Ancient Britons",
        "library-giles-ancient-britons-saint-alban.html": "Saint Alban and Constantine the Great: Giles’s Ancient Britons",
        "library-giles-ancient-britons-sons-constantine.html": "The Sons of Constantine to Macsen Wledig: Giles’s Ancient Britons",
        "library-giles-ancient-britons-trade-druids.html": "The Druids and the First Christians in Britain: Giles",
        "library-giles-ancient-britons-vortigern-saxons.html": "Vortigern and the Saxons: Giles’s History of the Ancient Britons",
        "library-giles-documents-bede.html": "Bede on the Britons, Latin and English: Giles’s Documents, 1847",
        "library-giles-documents-gildas-1.html": "Gildas, On the Ruin of Britain, Part 1: Latin and English",
        "library-giles-documents-gildas-2.html": "Gildas, On the Ruin of Britain, Part 2: Latin and English",
        "library-giles-documents-gildas-3.html": "Gildas, On the Ruin of Britain, Part 3: Latin and English",
        "library-giles-documents-nennius-1.html": "Nennius, The History of the Britons, Part 1: Latin and English",
        "library-giles-documents-nennius-2.html": "Nennius, The History of the Britons, Part 2: Latin and English",
        "library-giles-documents-writers-cxvi-cxxiv.html": "Greek and Latin Writers on Britain CXVI–CXXIV: Giles, 1847",
        "library-giles-documents-writers-i-x.html": "Greek and Latin Writers on Britain I–X: Giles’s Documents, 1847",
        "library-giles-documents-writers-lix-lxxxiii.html": "Greek and Latin Writers on Britain LIX–LXXXIII: Giles, 1847",
        "library-giles-documents-writers-lxxxiv-cxv.html": "Greek and Latin Writers on Britain LXXXIV–CXV: Giles, 1847",
        "library-giles-documents-writers-xii-xxviii.html": "Greek and Latin Writers on Britain XII–XXVIII: Giles, 1847",
        "library-giles-documents-writers-xxx-liv.html": "Greek and Latin Writers on Britain XXX–LIV: Giles, 1847",
        "library-giles-documents.html": "Historical Documents Concerning the Ancient Britons, Giles 1847",
        "library-historie-cambria-dafydd-ap-llywelyn.html": "Dafydd ap Llywelyn and Llywelyn ap Gruffudd: Historie of Cambria",
        "library-historie-cambria-glamorgan.html": "The Winning of Glamorgan: The Historie of Cambria, 1584",
        "library-historie-cambria-gruffudd-ap-llywelyn.html": "Gruffudd ap Llywelyn to Gruffudd ap Cynan: Historie of Cambria",
        "library-historie-cambria-llywelyn-ap-gruffudd.html": "Llywelyn ap Gruffudd and Archbishop Peckham: Historie of Cambria",
        "library-historie-cambria-llywelyn-the-last.html": "The Grievances of Wales and the Last Prince: Historie of Cambria",
        "library-historie-cambria-princes-english-blood.html": "Princes of Wales of English Blood: Historie of Cambria, 1584",
        "library-iolo-poems-1794-part-1.html": "Iolo Morganwg’s Poems, Lyric and Pastoral, 1794: The Preface",
        "library-iolo-poems-1794-part-2.html": "The Learned Ignorants and More: Iolo Morganwg’s Poems, 1794",
        "library-iolo-poems-1794-part-3.html": "Song for Journeymen Masons and More: Iolo Morganwg’s Poems, 1794"}
TCSW1 = {"court-aber.html": "Garth Celyn mewn 3D: llys Llywelyn ein Llyw Olaf yn Aber, 1282",
        "court-caerphilly.html": "Castell Caerffili mewn 3D: castell mwyaf Cymru tua 1326",
        "place-conwy.html": "Castell Conwy: caer Edward I ar safle abaty Aberconwy",
        "place-cwmhir.html": "Abaty Cwm-hir: lle claddwyd corff Llywelyn ap Gruffudd, 1282",
        "place-dinefwr.html": "Castell Dinefwr: llys yr Arglwydd Rhys a thywysogion Deheubarth",
        "place-dolbadarn.html": "Castell Dolbadarn: tŵr crwn Llywelyn Fawr ym Mwlch Llanberis",
        "place-dolforwyn.html": "Castell Dolforwyn: castell Llywelyn ap Gruffudd uwch Hafren, 1273",
        "place-dryslwyn.html": "Castell Dryslwyn: castell Deheubarth a gwarchae 1287",
        "place-glyndyfrdwy.html": "Glyndyfrdwy: lle cyhoeddwyd Owain Glyndŵr yn Dywysog, 1400",
        "place-harlech.html": "Castell Harlech: llys Owain Glyndŵr a gwarchae 1461–1468",
        "court-pentre-ifan.html": "Pentre Ifan mewn 3D: y maen capan a’r garnedd hir tua 3600 CC",
        "event-strata-florida.html": "Abaty Ystrad Fflur, 1164: claddfa tywysogion Cymru",
        "text-sycharth.html": "Sycharth, gan Iolo Goch: cerdd i lys Owain Glyndŵr",
        "event-euro-2016.html": "Ewro 2016: curo Gwlad Belg a chyrraedd y rownd gynderfynol",
        "event-the-1868-election.html": "Etholiad 1868: Henry Richard a’r Rhyddfrydwyr yng Nghymru",
        "event-the-war-of-1282-begins.html": "Dechrau rhyfel 1282: Dafydd ap Gruffudd yn cipio Penarlâg",
        "event-wales-beat-the-all-blacks-2026.html": "Cymru 35–28 y Crysau Duon, 2026: y fuddugoliaeth gyntaf ers 1953",
        "event-welsh-language-act-1993.html": "Deddf yr Iaith Gymraeg 1993: y Gymraeg a’r Saesneg yn gyfartal",
        "kings-glywysing.html": "Brenhinoedd Glywysing a Morgannwg: tiroedd Glywys a Morgan",
        "saints-gwynedd.html": "Seintiau Gwynedd a Môn: Deiniol, Beuno, Cybi, Seiriol ac Enlli",
        "saints-rhos.html": "Seintiau Rhos a’r Berfeddwlad: Llanelwy a ffynnon Gwenffrewi",
        "kings-ystrad-clud.html": "Brenhinoedd Alclud ac Ystrad Clud: chwe chanrif ar y Clud",
        "legend-cadair.html": "Cadair Idris: y cawr o fardd a ddarllenai’r sêr",
        "legend-melangell.html": "Melangell a’r ysgyfarnog: santes Pennant Melangell",
        "mabinogi-owain.html": "Owain, neu Iarlles y Ffynnon: Owain fab Urien a’r llew",
        "mabinogi-taliesin.html": "Hanes Taliesin: Gwion Bach a phair awen Ceridwen",
        "library-anwyl-prolegomena-prolegomena.html": "Rhagarweiniad i astudio’r hen farddoniaeth Gymraeg, Edward Anwyl",
        "library-dylan-young-dog-who-do-you-wish-was-with-us.html": "Pwy hoffech chi oedd gyda ni? Stori gan Dylan Thomas",
        "library-gael-and-cymbri-geoffrey-monmouth.html": "Sieffre o Fynwy a’r Gymraeg: The Gael and Cymbri, Betham",
        "library-gael-and-cymbri-language-gaul.html": "Iaith Gâl a duwiau’r Brythoniaid: The Gael and Cymbri, Betham",
        "library-gael-and-cymbri-preliminary-observations.html": "Sylwadau rhagarweiniol: The Gael and Cymbri, Syr William Betham",
        "library-giles-ancient-britons-caesar-second-invasion.html": "Ail ymosodiad Cesar: History of the Ancient Britons, J. A. Giles",
        "library-giles-ancient-britons-constantine-britain.html": "Cystennin o Brydain hyd Badrig: hanes yr hen Frythoniaid, Giles",
        "library-giles-ancient-britons-governors-after-nero.html": "Agricola a’r llywodraethwyr wedi Nero: hanes yr hen Frythoniaid",
        "library-giles-ancient-britons-sons-constantine.html": "Meibion Cystennin hyd Macsen Wledig: hanes yr hen Frythoniaid",
        "library-giles-ancient-britons-trade-druids.html": "Y derwyddon a’r Cristnogion cyntaf ym Mhrydain: J. A. Giles",
        "library-giles-ancient-britons-vortigern-saxons.html": "Gwrtheyrn a’r Saeson: History of the Ancient Britons, J. A. Giles",
        "library-giles-documents-bede.html": "Beda am y Brythoniaid, Lladin a Saesneg: ffynonellau Giles, 1847",
        "library-giles-documents-gildas-1.html": "Gildas, Am Ddinistr Prydain, rhan 1: Lladin a Saesneg",
        "library-giles-documents-gildas-2.html": "Gildas, Am Ddinistr Prydain, rhan 2: Lladin a Saesneg",
        "library-giles-documents-gildas-3.html": "Gildas, Am Ddinistr Prydain, rhan 3: Lladin a Saesneg",
        "library-giles-documents-nennius-1.html": "Nennius, Hanes y Brythoniaid, rhan 1: Lladin a Saesneg",
        "library-giles-documents-nennius-2.html": "Nennius, Hanes y Brythoniaid, rhan 2: Lladin a Saesneg",
        "library-giles-documents-writers-cxvi-cxxiv.html": "Awduron Groeg a Lladin am Brydain CXVI–CXXIV: Giles, 1847",
        "library-giles-documents-writers-i-x.html": "Awduron Groeg a Lladin am Brydain I–X: ffynonellau Giles, 1847",
        "library-giles-documents-writers-lix-lxxxiii.html": "Awduron Groeg a Lladin am Brydain LIX–LXXXIII: Giles, 1847",
        "library-giles-documents-writers-lxxxiv-cxv.html": "Awduron Groeg a Lladin am Brydain LXXXIV–CXV: Giles, 1847",
        "library-giles-documents-writers-xii-xxviii.html": "Awduron Groeg a Lladin am Brydain XII–XXVIII: Giles, 1847",
        "library-giles-documents-writers-xxx-liv.html": "Awduron Groeg a Lladin am Brydain XXX–LIV: Giles, 1847",
        "library-historie-cambria-dafydd-ap-llywelyn.html": "Dafydd ap Llywelyn a Llywelyn ap Gruffudd: Historie of Cambria",
        "library-historie-cambria-glamorgan.html": "Ennill Morgannwg a dyddiau Gruffudd ap Cynan: Historie of Cambria",
        "library-historie-cambria-gruffudd-ap-llywelyn.html": "O Ruffudd ap Llywelyn hyd Ruffudd ap Cynan: Historie of Cambria",
        "library-historie-cambria-llywelyn-ap-gruffudd.html": "Llywelyn ap Gruffudd a’r Archesgob Peckham: Historie of Cambria",
        "library-historie-cambria-princes-english-blood.html": "Tywysogion Cymru o waed brenhinol Lloegr: Historie of Cambria",
        "library-iolo-poems-1794-part-1.html": "Cerddi Saesneg Iolo Morganwg, 1794: y Rhagair a’r cerddi cyntaf"}
assert all(len(v) <= 65 for v in list(TSW1.values()) + list(TCSW1.values()))
T.update(TSW1); TC.update(TCSW1)

# T50S: visited pages of 20 Dec 2026 (Ifan "If they need improving, do them Monday 1:30am"), run 21 Dec
T50S = {'person-caemen.html': 'Saint Caemen: The Irish Abbot of Eglwys Gymyn', 'person-keir-hardie.html': "Keir Hardie: Merthyr’s First Labour MP and the Valleys of Wales", 'person-william-price.html': 'Dr William Price: Surgeon, Druid and Pioneer of Cremation', 'person-cynfran.html': 'Saint Cynfran: Son of Brychan, Llysfaen and His Holy Well', 'person-madog-ap-maredudd.html': 'Madog ap Maredudd: The Last King of All Powys', 'event-the-cymmrodorion.html': 'The Cymmrodorion: The London Welsh Society Founded in 1751', 'event-the-war-of-1282-begins.html': 'The War of 1282: Hawarden, Aberedw and the Last Prince', 'town-llangrannog.html': 'Llangrannog: St Carannog, Cranogwen and the Urdd Camp', 'town-kidwelly.html': 'Kidwelly: Gwenllian’s Battle and the Castle of 1106', 'kings-gwynedd.html': 'Kings and Princes of Gwynedd: Aberffraw, Maelgwn to Llywelyn', 'kings-gwent.html': 'Kings of Gwent: Caerwent, Tewdrig, Caradog and Caerleon', 'place-rhondda-heritage-park.html': 'Rhondda Heritage Park: The Lewis Merthyr Colliery, Trehafod', 'battle-the-vyrnwy.html': 'The Vyrnwy (1400): Glyndŵr’s First Battle Near Welshpool', 'place-oxwich-castle.html': 'Oxwich Castle, Gower: The Mansels’ Tudor Manor and Dovecote', 'story-wallace.html': 'William Wallace: The Scottish Hero Called “the Welshman”'}
TC50S = {'person-caemen.html': 'Sant Caemen: Abad o Iwerddon ac Eglwys Gymyn', 'person-keir-hardie.html': 'Keir Hardie: Aelod Llafur Cyntaf Cymru, dros Ferthyr Tudful', 'person-william-price.html': 'Dr William Price: Llawfeddyg, Derwydd ac Arloeswr Amlosgi', 'person-cynfran.html': 'Sant Cynfran: Mab Brychan, Llysfaen a Ffynnon Gynfran', 'person-madog-ap-maredudd.html': 'Madog ap Maredudd: Brenin Olaf Powys Gyfan', 'event-the-cymmrodorion.html': 'Y Cymmrodorion: Cymdeithas Cymry Llundain ers 1751', 'event-the-war-of-1282-begins.html': 'Rhyfel 1282: Penarlâg, Aberedw a’r Tywysog Olaf', 'town-llangrannog.html': 'Llangrannog: Sant Carannog, Cranogwen a Gwersyll yr Urdd', 'town-kidwelly.html': 'Cydweli: Brwydr Gwenllian a Chastell 1106', 'kings-gwynedd.html': 'Brenhinoedd a Thywysogion Gwynedd: Maelgwn i Lywelyn', 'kings-gwent.html': 'Brenhinoedd Gwent: Caer-went, Tewdrig a Chaerllion', 'place-rhondda-heritage-park.html': 'Parc Treftadaeth Cwm Rhondda: Glofa Lewis Merthyr', 'battle-the-vyrnwy.html': 'Efyrnwy (1400): Brwydr Gyntaf Glyndŵr ger y Trallwng', 'place-oxwich-castle.html': 'Castell Oxwich, Gŵyr: Plasty Tuduraidd y Mansel', 'battle-the-lord-rhys-takes-the-castles.html': 'Yr Arglwydd Rhys yn Cipio’r Cestyll (1189)', 'event-the-merthyr-rising.html': 'Gwrthryfel Merthyr 1831: y Faner Goch a Dic Penderyn', 'event-the-silures-defeat-a-legion.html': 'Y Silwriaid yn Trechu Lleng Rufeinig (52 OC)', 'book-annales.html': 'Annales Cambriae: Cronicl Hynaf Cymru, Baddon a Chamlan', 'place-harlech.html': 'Castell Harlech: Llys Owain Glyndŵr a’r Gwarchae Hir', 'person-red-lady-of-paviland.html': 'Dynes Goch Paviland: Claddedigaeth 33,000 Oed yng Ngŵyr', 'legend-culhwch.html': 'Culhwch ac Olwen: Llys Arthur yn y Mabinogion', 'story-joseph.html': 'Joseff o Arimathea ym Mhrydain: Glastonbury a’r Eglwys Gyntaf', 'event-aberfans-money-returned.html': 'Arian Aberfan yn Dychwelyd, 1997: Ad-dalu’r £150,000', 'person-dafydd-ap-gwilym.html': 'Dafydd ap Gwilym: Bywyd Bardd Mawr Serch a Natur', 'wales-in-10.html': 'Hanes Cymru mewn 10 Munud: Yr Holl Stori yn Fyr'}
T.update(T50S); TC.update(TC50S)

# 21 Dec (Ifan's Facebook picks from the on-this-day list)
T51S = {"place-tymawrwybrnant.html": "Tŷ Mawr Wybrnant: Birthplace of the Man Who Gave Wales Its Bible",
        "event-the-miners-strike.html": "The Miners’ Strike 1984–85: The Year the Valleys Stood Firm",
        "event-the-taff-vale-railway.html": "Taff Vale Railway: Brunel’s Line, Valleys Coal and the 1901 Case"}
TC51S = {"place-tymawrwybrnant.html": "Tŷ Mawr Wybrnant: man geni’r gŵr a roddodd y Beibl i Gymru",
         "event-the-miners-strike.html": "Streic y glowyr 1984–85: y flwyddyn y safodd y cymoedd yn gadarn",
         "event-the-taff-vale-railway.html": "Rheilffordd Cwm Taf: lein Brunel, glo’r cymoedd ac achos 1901"}
assert all(len(v) <= 65 for v in list(T51S.values()) + list(TC51S.values()))
T.update(T51S); TC.update(TC51S)

# T52S: visited/searched pages of 21 Dec 2026 (Ifan "Check"), grown pages and name-only titles
T52S = {"book-black.html": "The Black Book of Carmarthen: Oldest Book in Cymraeg, c.1250",
        "book-peniarth.html": "The Peniarth Manuscripts: Hengwrt, Robert Vaughan and the NLW",
        "place-eliseg.html": "Pillar of Eliseg: Cyngen’s Cross for the Kings of Powys",
        "person-gwyndaf-hen.html": "Saint Gwyndaf Hen: Son of Emyr Llydaw and the Two Llanwndas",
        "town-trellech.html": "Trellech: The Lost Medieval Iron Town of Monmouthshire",
        "town-st-donats.html": "St Donat’s: The Stradlings’ Castle and Atlantic College",
        "town-blackwood.html": "Blackwood: Chartist Town of the Sirhowy Valley and Islwyn",
        "person-thomas-charles.html": "Thomas Charles of Bala: Sunday Schools, Mary Jones and the Bible",
        "person-john-williams-archbishop.html": "Archbishop John Williams (1582–1650): Conwy’s Lord Keeper",
        "battle-aberconwy.html": "Battle of Aberconwy, 1194: Llywelyn Fawr’s First Victory",
        "battle-frontinus-and-the-silures.html": "Frontinus and the Silures, AD 74: Rome’s Long War in Gwent",
        "event-the-mines-royal-act-frees-the-mines-of-wales.html": "Mines Royal Act 1693: How the Mines of Wales Were Freed",
        "place-dinasbran.html": "Castell Dinas Brân: The Princes of Powys Fadog Above Llangollen",
        "battle-morfa-rhuddlan.html": "Morfa Rhuddlan, 796: Caradog of Gwynedd and the Lament",
        "event-madog-ap-llywelyns-revolt.html": "Madog ap Llywelyn’s Revolt, 1294: The Rising Across Wales"}
TC52S = {"book-black.html": "Llyfr Du Caerfyrddin: y llyfr hynaf yn Gymraeg, tua 1250",
         "book-peniarth.html": "Llawysgrifau Peniarth: Hengwrt, Robert Vaughan a’r Llyfrgell",
         "place-eliseg.html": "Colofn Eliseg: croes Cyngen i frenhinoedd Powys",
         "person-gwyndaf-hen.html": "Gwyndaf Hen Sant: mab Emyr Llydaw, nawddsant y ddwy Lanwnda",
         "town-trellech.html": "Tryleg (Trellech): tref haearn goll yr Oesoedd Canol",
         "town-st-donats.html": "Sain Dunwyd: castell y Stradlingiaid a Choleg yr Iwerydd",
         "town-blackwood.html": "Coed-duon: tref y Siartwyr yng Nghwm Sirhywi ac Islwyn",
         "person-thomas-charles.html": "Thomas Charles o’r Bala: yr ysgolion Sul, Mari Jones a’r Beibl",
         "person-john-williams-archbishop.html": "Yr Archesgob John Williams (1582–1650): Ceidwad y Sêl o Gonwy",
         "battle-aberconwy.html": "Brwydr Aberconwy, 1194: buddugoliaeth gyntaf Llywelyn Fawr",
         "battle-frontinus-and-the-silures.html": "Frontinus a’r Silwriaid, 74 OC: rhyfel hir Rhufain yng Ngwent",
         "event-the-mines-royal-act-frees-the-mines-of-wales.html": "Deddf y Mwynfeydd Brenhinol 1693: rhyddhau mwynfeydd Cymru",
         "place-dinasbran.html": "Castell Dinas Brân: tywysogion Powys Fadog uwch Llangollen",
         "place-eliseg.html": "Colofn Eliseg: croes Cyngen i frenhinoedd Powys",
         "event-madog-ap-llywelyns-revolt.html": "Gwrthryfel Madog ap Llywelyn, 1294: codi ar draws Cymru",
         "place-stadiwm.html": "Hanes Stadiwm Principality: cartref rygbi Cymru",
         "place-llanrhaeadr.html": "Llanrhaeadr-ym-Mochnant: William Morgan a’r Beibl Cymraeg",
         "place-brecon-castle.html": "Castell Aberhonddu: Bernard de Neufmarché a Brycheiniog",
         "legend-dwynwen.html": "Dydd Santes Dwynwen, 25 Ionawr: nawddsant cariadon Cymru",
         "legend-pwyll.html": "Pwyll a Rhiannon: Cainc Gyntaf y Mabinogi",
         "place-parclebreos.html": "Siambr gladdu Parc le Breos, Gŵyr: beddrod 5,800 oed",
         "place-dinlligwy.html": "Din Lligwy, Môn: pentref caerog o oes y Rhufeiniaid",
         "place-deganwy.html": "Degannwy: llys Maelgwn Gwynedd uwchben afon Conwy",
         "place-pentreifan.html": "Pentre Ifan: beddrod cerrig mawr y Preseli",
         "book-brut-brenhinedd.html": "Brut y Brenhinedd: hanes Cymraeg brenhinoedd Prydain",
         "book-llanbeblig.html": "Llyfr Oriau Llanbeblig: llyfr gweddi lliwgar Caernarfon",
         "kings-rhos.html": "Brenhinoedd a Thywysogion Rhos: Maelgwn a llys Degannwy",
         "battle-morfa-rhuddlan.html": "Morfa Rhuddlan, 796: Caradog o Wynedd a’r alaw alar"}
assert all(len(v) <= 65 for v in list(T52S.values()) + list(TC52S.values()))
T.update(T52S); TC.update(TC52S)

# T53S: Monday search and AI-read pages of 21 Dec 2026 evening (Bing keywords, AI crawler paths), grown pages and name-only titles
T53S = {"symbols.html": "Symbols of Wales: The Red Dragon, Leek, Daffodil, Harp and More",
        "place-rudbaxton-rath.html": "Rudbaxton Rath: Iron Age Hillfort and St Leonard’s Chapel",
        "place-plas-baglan.html": "Plas Baglan: Castle of the Lords of Afan Above Port Talbot",
        "event-copper-at-aberdulais.html": "Copper at Aberdulais, 1584: The Mines Royal at the Falls",
        "place-caldey-island.html": "Caldey Island: Samson’s Abbey and the Caldey Stone, Tenby",
        "place-llanllugan-llanllyr.html": "Llanllugan and Llanllyr: The Two Cistercian Nunneries of Wales",
        "place-grwyne-fawr.html": "Grwyne Fawr Reservoir: The Black Mountains Dam of 1912–1928",
        "place-crai-reservoir.html": "Crai Reservoir: Swansea’s Fforest Fawr Dam, 1898–1907"}
TC53S = {"symbols.html": "Symbolau Cymru: y Ddraig Goch, y Genhinen, y Delyn a’r Fari Lwyd",
         "place-rudbaxton-rath.html": "Rhath Rudbaxton: bryngaer Oes yr Haearn a chapel Sant Lleonard",
         "place-plas-baglan.html": "Plas Baglan: castell arglwyddi Afan uwchben Port Talbot",
         "event-copper-at-aberdulais.html": "Copr yn Aberdulais, 1584: y ffwrneisi copr wrth y rhaeadr",
         "place-caldey-island.html": "Ynys Bŷr: abaty Samson a Charreg Bŷr ger Dinbych-y-pysgod",
         "place-llanllugan-llanllyr.html": "Llanllugan a Llanllŷr: dau leiandy Sistersaidd Cymru",
         "place-grwyne-fawr.html": "Cronfa Grwyne Fawr: argae’r Mynydd Du, 1912–1928",
         "place-crai-reservoir.html": "Cronfa Crai: argae Abertawe yn Fforest Fawr, 1898–1907"}
assert all(len(v) <= 65 for v in list(T53S.values()) + list(TC53S.values()))
T.update(T53S); TC.update(TC53S)

# T54S: GoatCounter visited pages of 21 Dec 2026 late evening, grown pages with name-only titles
T54S = {"person-daniel-james-gwyrosydd.html": "Daniel James (Gwyrosydd): The Treboeth Poet Who Wrote Calon Lân",
        "place-aberffraw.html": "Aberffraw: Royal Court of the Princes of Gwynedd, Anglesey",
        "place-llysrhosyr.html": "Llys Rhosyr: Llywelyn’s Royal Court Under the Newborough Sands",
        "event-the-fed.html": "The Fed, 1898: The South Wales Miners’ Federation",
        "town-newborough.html": "Newborough (Niwbwrch): Princes’ Rhosyr and the Borough of 1303"}
TC54S = {"place-aberffraw.html": "Aberffraw: llys brenhinol tywysogion Gwynedd ym Môn",
         "place-llysrhosyr.html": "Llys Rhosyr: llys Llywelyn dan dywod Niwbwrch",
         "event-the-fed.html": "Y Ffed, 1898: Ffederasiwn Glowyr De Cymru",
         "town-newborough.html": "Niwbwrch: Rhosyr y tywysogion a bwrdeistref 1303"}
assert all(len(v) <= 65 for v in list(T54S.values()) + list(TC54S.values())), [(k,len(v)) for k,v in T54S.items()]
T.update(T54S); TC.update(TC54S)
# 21 Dec weekly run: shown pages still carrying a plain "· History of Wales" title
T52W = {"battle-mynydd-carn.html": "Mynydd Carn, 1081: Gruffudd ap Cynan and Rhys ap Tewdwr’s Victory",
        "battle-aberconwy.html": "Aberconwy, 1194: Young Llywelyn ab Iorwerth Defeats His Uncle",
        "battle-frontinus-and-the-silures.html": "Frontinus and the Silures, c. AD 74: Rome’s War in Gwent",
        "event-builders-of-the-dolmens.html": "Builders of the Dolmens, c. 3500 BC: Pentre Ifan’s Stone Tombs",
        "event-macsen-wledig.html": "Macsen Wledig, AD 383: Magnus Maximus, Emperor from Britain",
        "place-eliseg.html": "Pillar of Eliseg, Llangollen: Cyngen of Powys’s Stone Cross",
        "person-thomas-charles.html": "Thomas Charles of Bala: Sunday Schools, Mary Jones and the Bible",
        "town-blackwood.html": "Blackwood (Coed-duon) History: The Chartists’ Town of 1839",
        "battle-the-fall-of-degannwy.html": "The Fall of Degannwy, AD 822: the Saxons Destroy the Fortress",
        "book-peniarth.html": "The Peniarth Manuscripts: Robert Vaughan’s Great Welsh Library"}
T.update(T52W)

# Hywel ap Goronwy (Ifan's own draft, 21 Dec 2026): his search titles and descriptions as he wrote them
THYWG = {"person-hywel-ap-goronwy.html": "Hywel ap Goronwy: Welsh Prince of Ystrad Tywi"}
TCHYWG = {"person-hywel-ap-goronwy.html": "Hywel ap Goronwy: Tywysog Ystrad Tywi"}
DHYWG = {"person-hywel-ap-goronwy.html": "Discover Hywel ap Goronwy, the Welsh prince who fought in 1096, ruled Ystrad Tywi, Kidwelly and Gower, and inspired early medieval Welsh poetry."}
DCHYWG = {"person-hywel-ap-goronwy.html": "Hanes Hywel ap Goronwy, y tywysog Cymreig a ymladdodd yn 1096, a fu’n arglwydd Ystrad Tywi, Cydweli a Gŵyr ac a folwyd mewn cerdd lys gynnar."}
T.update(THYWG); TC.update(TCHYWG); D.update(DHYWG); DC.update(DCHYWG)

# Titles sweep night 2 (22 Dec; Ifan 18 Dec "Yes"; /mnt/project-files/titles-sweep/brief.md)
TSW2 = {"library-iolo-poems-1794-part-6.html": "Institutional Triades to Poetical Triades: Iolo Morganwg, 1794",
        "library-seint-greal.html": "Y Seint Greal: The Welsh Holy Grail from Peniarth MS 11, 1876",
        "library-sketch-of-the-cymry-caswallon-to-arthur.html": "Caswallon, Caradog and Arthur: Early History of the Cymry",
        "library-sketch-of-the-cymry-preface.html": "Preface: Sketch of the Early History of the Cymry",
        "library-wynne-history-wales-aeddan-to-bleddyn.html": "Aeddan ap Blegywryd to Bleddyn: William Wynne’s History of Wales",
        "library-wynne-history-wales-anarawd-to-idwal.html": "Anarawd to Idwal ap Meurig: William Wynne’s History of Wales",
        "library-wynne-history-wales-dafydd-ap-llywelyn.html": "Llywelyn the Great’s Last Years: William Wynne’s History of Wales",
        "library-wynne-history-wales-description.html": "Sir John Price’s Description of Wales: William Wynne’s History",
        "library-wynne-history-wales-gruffudd-ap-cynan.html": "Gruffudd ap Cynan’s Later Years: William Wynne’s History of Wales",
        "library-wynne-history-wales-llywelyn-ap-gruffudd.html": "Llywelyn ap Gruffudd, the Last Prince: William Wynne’s History",
        "library-wynne-history-wales-princes-english-blood.html": "Princes of Wales of English Blood: William Wynne’s History",
        "library-wynne-history-wales-trahaearn-and-gruffudd-ap-cynan.html": "Bleddyn, Trahaearn and Gruffudd ap Cynan: Wynne’s History",
        "story-ab-ithel-old-records.html": "John Williams ab Ithel: Archaeologia Cambrensis and Barddas",
        "story-acton-griscom-geoffrey.html": "Acton Griscom, 1929: Geoffrey’s History Beside a Welsh Chronicle",
        "story-adelina-patti-craig-y-nos.html": "Adelina Patti and Craig-y-Nos: The World’s Most Famous Singer",
        "story-aneurin-owen-ancient-laws.html": "Aneurin Owen and the Laws of Hywel Dda, Printed in 1841",
        "story-anglesey-lifeboats-nafsiporos.html": "The Nafsiporos, 1966: Holyhead and Moelfre Save Fifteen Sailors",
        "story-arthur-kelton-chronicle.html": "Arthur Kelton’s Chronicle, 1547: The British History in Verse",
        "story-bill-cooper-after-the-flood.html": "Bill Cooper’s After the Flood, 1995: The British Chronicles",
        "story-bleddyn-ap-maenarch.html": "Bleddyn ap Maenarch: Last King of Brycheiniog, Fell in 1093",
        "story-brecknock-abergavenny-canal.html": "The Brecknock and Abergavenny Canal, Dug 1796 to 1812",
        "story-brecknock-agricultural-society.html": "The Brecknockshire Agricultural Society, Founded in 1755",
        "story-brecon-forest-tramroad.html": "Brecon Forest Tramroad: John Christie’s Line Across Fforest Fawr",
        "story-brecon-priory-monasteries.html": "Brecon Priory and the Monasteries of Brycheiniog, from Llangorse",
        "story-breconshire-commons-enclosure.html": "The Enclosure of the Breconshire Commons, 1482 to the 1800s",
        "story-british-church-said-no.html": "The British Church That Said No to Rome: Augustine’s Oak, c. 603",
        "story-brutus.html": "Brutus of Troy, Father of the Britons and First King of Britain",
        "story-changed-the-world.html": "Welsh People Who Changed the World: The Equals Sign to the NHS",
        "story-cholera-in-wales.html": "Cholera in Wales, 1832–1866: Four Epidemics, Town by Town",
        "story-christianity.html": "The First Christians of Britain: The Faith Here Before AD 37",
        "story-corris-railway.html": "The Corris Railway, 1859–1948: Slate Down the Dulas Valley",
        "story-crwth-and-pibgorn.html": "The Crwth, the Pibgorn and the Old Musical Instruments of Wales",
        "story-crymych-fort.html": "The Roman Fort Near Crymych, Found 2024, and Macsen Wledig’s Camp",
        "story-david-powel-historie-of-cambria.html": "David Powel, Vicar of Ruabon, and the Historie of Cambria, 1584",
        "story-eo-gordon-prehistoric-london.html": "E. O. Gordon’s Prehistoric London, 1914: Its Mounds and Circles",
        "story-epynt-inns.html": "The Drovers’ Arms and the Inns on the Drovers’ Road Over Epynt",
        "story-epynt-last-week.html": "The Last Week on Epynt, June 1940: Iorwerth Peate and the Homes",
        "story-farmsteads-of-bannau-brycheiniog.html": "The Farmsteads of Bannau Brycheiniog: Longhouses, Halls and Barns",
        "story-firsts.html": "Wales Did It First: The First Steam Railway Journey and More",
        "story-forgotten-stones-hero-kings.html": "Forgotten Stones of the Hero Kings: Margam and Llantwit Major",
        "story-gesail-gyfarch-stone.html": "The Gesail Gyfarch Stone: Saved from a Cowhouse Wall in 1881",
        "story-glyndwr-war.html": "Owain Glyndŵr’s War of Independence, 1400–1415: The Whole Story",
        "story-great-church-rebuilding.html": "The Great Rebuilding of the Churches of Wales, c. 1450 Onwards",
        "story-great-forest-of-brecknock.html": "The Great Forest of Brecknock: Fforest Fawr and Its Commoners",
        "story-henry-rowlands-mona-antiqua.html": "Henry Rowlands and Mona Antiqua Restaurata, Anglesey, 1723",
        "story-hiring-fairs.html": "The Hiring Fairs of Mid Wales at Calan Gaeaf and Calan Mai",
        "story-home-front-wales.html": "The Home Front in Wales, 1939–1945: Evacuees and Land Girls",
        "story-iolo.html": "Iolo Morganwg, the Bard of Liberty: Founder of the Gorsedd",
        "story-john-lewis-history-of-great-britain.html": "John Lewis of Llynwene: A Radnorshire History of the Britons",
        "story-john-morris-age-of-arthur.html": "John Morris’s The Age of Arthur, 1973: Arthur as Real as Alfred",
        "story-john-williams-madog-enquiry.html": "John Williams, 1791: The Records of Prince Madog’s Voyage",
        "story-kings-of-the-britons.html": "The Kings of the Britons from Brutus to Cadwaladr: The Welsh Brut",
        "story-learning.html": "The Oldest Schools in Britain: The Druids and Llantwit Major",
        "story-lifeboat-rescues.html": "The Lifeboat Crews of Wales: Great Rescues Since 1828",
        "story-llanwddyn.html": "The Drowning of Llanwddyn, 1888: Lake Vyrnwy and Liverpool’s Dam",
        "story-llywel-stone.html": "The Llywel Stone: Saved from Becoming a Gatepost Near Trecastle",
        "story-lost-railway-stations.html": "The Lost Railway Stations of Wales: Closed Lines and Lost Halts",
        "story-lucius.html": "King Lleurwg (Lucius) and His Letter to Rome Asking for Baptism",
        "story-madog.html": "Prince Madog’s Voyage to America in 1170, and the Welsh Indians",
        "story-moated-manor-sites.html": "Nearly Sixty Moated Manor Sites of Brecon, Radnor and Gwent",
        "story-nansi-richards.html": "Nansi Richards, Telynores Maldwyn: The Welsh Triple Harp",
        "story-nantyglo-round-towers.html": "The Round Towers of Nantyglo, Built c. 1816 for Joseph Bailey",
        "story-patrick.html": "Saint Patrick, the Briton from Wales: Banwen and His Welsh Home",
        "story-peniarth-28-and-the-four-ancient-books.html": "Peniarth 28 and the Four Ancient Books of Wales",
        "story-penillion-and-cerdd-dant.html": "Penillion Singing and Cerdd Dant: Singing Verses to the Harp",
        "story-peter-roberts-chronicle.html": "Peter Roberts, 1811: The First English Brut of Tysilio",
        "story-queen-marsia.html": "Queen Marsia, Wife of King Cyhelyn, and the Marsian Laws",
        "story-red-kites.html": "The Red Kites That Never Left Mid Wales: Y Barcud Coch Saved",
        "story-renaissance-houses-glamorgan-gwent.html": "Renaissance Houses of Glamorgan and Gwent: Ruperra and the Vale",
        "story-researching-the-war.html": "Tracing a Family’s Second World War in Wales: Where to Start",
        "story-revival.html": "Gwynfor, Plaid Cymru and the Fast for a Welsh Television Channel",
        "story-rice-rees-welsh-saints.html": "Rice Rees, 1836: The First Full History of the Welsh Saints",
        "story-richard-deacon-madoc.html": "Richard Deacon’s Madoc and the Discovery of America, 1967",
        "story-roman-writers-on-wales.html": "What the Roman Writers Said About Wales: Caesar to Tacitus",
        "story-royal-college-of-the-christians.html": "The Royal College of the Christians at Llantwit Major",
        "story-saints-bells.html": "The Hand-Bells of the Welsh Saints: Iron and Bronze Bells",
        "story-scotch-cattle.html": "The Scotch Cattle: Secret Unions of the Monmouthshire Valleys",
        "story-second-war.html": "The Second Civil War in Wales, 1648: St Fagans and the Puritans",
        "story-shipwrecks-wreckers-smugglers.html": "Wreckers and Smugglers of the Welsh Coast: Crigyll to Llŷn",
        "story-smithett-lewis-joseph-glastonbury.html": "Lionel Smithett Lewis: Joseph of Arimathea and Glastonbury",
        "story-stone-of-brutus.html": "The Stone of Brutus: London Stone on Cannon Street",
        "story-swansea-copper-1850.html": "Swansea’s Copper Works in 1850: The Trade from the Inside",
        "story-thirteen-treasures.html": "The Thirteen Treasures of the Island of Britain and Myrddin",
        "story-tithe-war.html": "The Tithe War, 1886–1891: Thomas Gee and the Chapel Farmers",
        "story-tredegar-and-ebbw-1850.html": "Tredegar and the Ebbw Valley in 1850: A Day in the Town",
        "story-trojan-war-650-bc.html": "The Trojan War of 650 BC: Wilson and Blackett’s Dating",
        "story-unconquered.html": "The Land That Would Not Be Conquered: Wales, Vikings and Normans",
        "story-valleys-to-the-wells.html": "When the Valleys Went to the Wells: The Spa Towns of Mid Wales",
        "story-vaulted-halls-pembrokeshire.html": "Vaulted Halls and Tower-Houses of Pembrokeshire: Lamphey, Lydstep",
        "story-voice-for-peace.html": "The Voice of Wales for Peace, 1848–1938: Henry Richard Onwards",
        "story-wales-at-war.html": "Wales at War, 1939–1945: Evacuees, Bombed Ports and Bevin Boys",
        "story-welsh-in-flanders-1297.html": "Welsh Archers in Flanders, 1297: Five Thousand Men with Edward I",
        "story-welsh-manors-hay-pencelli.html": "The Welsh Manors of Hay and Pencelli: Welsh Tenure to the 1800s",
        "story-welsh-presidents.html": "The Presidents of America with Welsh Roots: What the Records Show",
        "story-welsh-regiments-1944.html": "The Welsh Regiments, 1944–45: D-Day, Brussels, Cassino and Kohima"}
TCSW2 = {"library-iolo-poems-1794-part-6.html": "O ‘Institutional Triades’ hyd ‘Poetical Triades’: Iolo, 1794",
        "library-seint-greal.html": "Y Seint Greal o Lawysgrif Peniarth 11, gyda chyfieithiad 1876",
        "library-sketch-of-the-cymry-caswallon-to-arthur.html": "Caswallon, Caradog ac Arthur: hanes cynnar y Cymry",
        "library-sketch-of-the-cymry-preface.html": "Cyflwyniad a rhagair: Sketch of the Early History of the Cymry",
        "library-wynne-history-wales-aeddan-to-bleddyn.html": "O Aeddan ap Blegywryd hyd Fleddyn: History of Wales William Wynne",
        "library-wynne-history-wales-dafydd-ap-llywelyn.html": "Blynyddoedd olaf Llywelyn Fawr: History of Wales William Wynne",
        "library-wynne-history-wales-description.html": "Disgrifiad Syr John Prys o Gymru: History of Wales William Wynne",
        "library-wynne-history-wales-gruffudd-ap-cynan.html": "Blynyddoedd diweddarach Gruffudd ap Cynan: hanes William Wynne",
        "library-wynne-history-wales-llywelyn-ap-gruffudd.html": "Llywelyn ap Gruffudd, y tywysog olaf: hanes William Wynne",
        "library-wynne-history-wales-trahaearn-and-gruffudd-ap-cynan.html": "Bleddyn, Trahaearn a Gruffudd ap Cynan: hanes William Wynne",
        "story-adelina-patti-craig-y-nos.html": "Adelina Patti a Chraig-y-nos: cantores enwocaf y byd",
        "story-bleddyn-ap-maenarch.html": "Bleddyn ap Maenarch: brenin olaf Brycheiniog",
        "story-brutus.html": "Brutus o Gaerdroea, tad y Brythoniaid a brenin cyntaf Prydain",
        "story-christianity.html": "Cristnogion cyntaf Prydain: y ffydd yma cyn 37 OC",
        "story-iolo.html": "Iolo Morganwg, Bardd Rhyddid: sylfaenydd Gorsedd y Beirdd",
        "story-learning.html": "Ysgolion hynaf Prydain: y Derwyddon a Llanilltud Fawr",
        "story-lucius.html": "Y Brenin Lleurwg a’i lythyr at y Pab yn Rhufain",
        "story-madog.html": "Mordaith y Tywysog Madog i America yn 1170, a’r Indiaid Cymreig",
        "story-patrick.html": "Padrig Sant, y Brython o Gymru, nawddsant Iwerddon",
        "era-revival.html": "Oes yr Adfywiad: ysgolion, emynau a’r eisteddfod wedi’i haileni",
        "story-unconquered.html": "Y wlad na ellid ei choncro: Cymru, y Llychlynwyr a’r Normaniaid"}
assert all(len(v) <= 65 for v in list(TSW2.values()) + list(TCSW2.values()))
T.update(TSW2); TC.update(TCSW2)

# 22 Dec (Ifan's Facebook picks from the on-this-day list)
TFB22S = {"person-richey-edwards.html": "Richey Edwards: Blackwood’s Poet of the Manic Street Preachers",
        "place-nant-y-moch.html": "Nant-y-moch: Hyddgen, the Rheidol Railway and the Pumlumon Dam"}
TCFB22S = {"person-richey-edwards.html": "Richey Edwards: bardd y Manic Street Preachers o’r Coed-duon",
         "place-nant-y-moch.html": "Nant-y-moch: Hyddgen, Rheilffordd Rheidol ac argae Pumlumon"}
assert all(len(v) <= 65 for v in list(TFB22S.values()) + list(TCFB22S.values()))
T.update(TFB22S); TC.update(TCFB22S)

# Titles sweep batch 3 (22 Dec daytime, OVERRIDE 7; /mnt/project-files/titles-sweep/brief.md)
TSW3 = {"story-when-did-wales-become-a-country.html": "When Did Wales Become a Country? Rhodri Mawr to Hywel Dda",
        "story-william-probert-ancient-laws.html": "William Probert, 1823: The Ancient Laws of Cambria in English",
        "story-window-tax.html": "The Window Tax and Other Old Taxes in Wales, 1662 to 1851",
        "story-workhouses-of-wales.html": "The Workhouses of Wales and the New Poor Law of 1834",
        "story-writers.html": "The Writers Who Recorded Early Wales: Gildas to Gerald, 1188",
        "story-wynne-history-of-wales.html": "William Wynne’s History of Wales, 1697: The Princes in English",
        "story-ynys-hir.html": "Ynys-hir Stone Circle on Mynydd Epynt: 27 Stones and a Cairn",
        "person-arthmael.html": "Saint Arthmael of Penychen: Saint Armel of Brittany",
        "person-bach-sant.html": "Saint Bach, Founder of Eglwys Fach in the Conwy Valley",
        "person-benjamin-hall.html": "Benjamin Hall, Lord Llanover: The Great Bell Bears His Name",
        "person-bleiddian.html": "Saint Bleiddian (Lupus of Troyes) and Llanblethian",
        "person-boda-and-bodfan.html": "Saints Boda and Bodfan: Bodfan, Patron of Abergwyngregyn",
        "person-branwen.html": "Branwen ferch Llŷr: Her Starling and Her Grave on the Alaw",
        "person-brinley-richards.html": "Brinley Richards: Composer of ‘God Bless the Prince of Wales’",
        "person-cadog.html": "Saint Cadog: Prince of Gwynllŵg and Founder of Llancarfan",
        "person-carbery-pryse.html": "Sir Carbery Pryse of Gogerddan: Esgair Hir Lead and the 1693 Act",
        "person-carnhuanawc.html": "Thomas Price (Carnhuanawc): Historian of Wales and the Harp",
        "person-cathan.html": "Saint Cathan, Patron of Llangathen in Cantref Mawr",
        "person-ceinwen.html": "Saint Ceinwen (Cain): Brychan’s Daughter, Llangeinor and Anglesey",
        "person-cewydd.html": "Saint Cewydd, the Welsh Rain Saint of Aberedw and Diserth",
        "person-cledwyn-hughes.html": "Cledwyn Hughes: Anglesey’s Member and the Welsh Language Act 1967",
        "person-clydwyn.html": "Saint Clydwyn, Son of Brychan, Who Won the Land of South Wales",
        "person-custennin-fendigaid.html": "Custennin Fendigaid: Crowned at Silchester, Father of Uthr",
        "person-custennin-gorneu.html": "Saint Cystennin Gorneu: The King Who Became a Monk, Llangystennin",
        "person-cynddylig.html": "Saint Cynddylig of Capel Cynddilig, Llanrhystud",
        "person-cynfor.html": "Saint Cynfor, Founder of Lann Conuur in Gower (Bishopston)",
        "person-cyngar.html": "Saint Cyngar: Congresbury, Llandochau and Hope (Llangyngar)",
        "person-cynheiddon.html": "Saint Cynheiddon, Daughter of Brychan, of Mynydd Cyfor, Kidwelly",
        "person-cynin.html": "Saint Cynin: Grandson of Brychan and Bishop at Llangynin",
        "person-cynon-ap-clydno.html": "Cynon Son of Clydno: Warrior of Y Gododdin and the Fountain Tale",
        "person-cynwyl.html": "Saint Cynwyl: Bangor-on-Dee, Cynwyl Gaeo and Cynwyl Elfed",
        "person-d-a-thomas.html": "D. A. Thomas, Viscount Rhondda: Coal Owner and Food Controller",
        "person-david-jones-madagascar.html": "David Jones of Neuadd-lwyd: The Bible in Malagasy, 1818",
        "person-deiniol-the-younger.html": "Saint Deiniol the Younger: Son of Deiniol of Bangor",
        "person-dunwyd.html": "Saint Dunwyd of St Donat’s and Welsh St Donats",
        "person-dyfnog.html": "Saint Dyfnog: Ffynnon Ddyfnog and the Jesse Window of 1533",
        "person-dyfrwyr.html": "The Seven Dyfrwyr: Brothers Saved by Saint Teilo, Llanddowror",
        "person-edern.html": "Saint Edern of the Royal House of Gwynedd: Edern and Bodedern",
        "person-edeyrn.html": "Saint Edeyrn, Son of Gwrtheyrn, Founder of Llanedeyrn",
        "person-edgar-evans.html": "Edgar Evans of Rhossili: At the South Pole with Scott, 1912",
        "person-einion-frenin.html": "Saint Einion Frenin, King of Llŷn: Penmon, Bardsey and Llanengan",
        "person-elaeth.html": "Saint Elaeth Frenin: King of the North and Monk at Penmon",
        "person-elgar.html": "Saint Elgar: From Slavery in Ireland to Hermit of Bardsey",
        "person-eliffer-gosgorddfawr.html": "Eliffer Gosgorddfawr: King of the North, Father of Peredur",
        "person-emyr-llydaw.html": "Saint Emyr Llydaw: Forefather of Samson, Padarn and Cadfan",
        "person-eurgain.html": "Saint Eurgain, Daughter of Maelgwn Gwynedd: Llaneurgain, Northop",
        "person-ffraid.html": "Saint Ffraid (Brigid) and Llansanffraid Glan Conwy",
        "person-garmon.html": "Saint Garmon: The Alleluia Victory of 429 and Llanarmon Churches",
        "person-george-douglas-pennant.html": "George Douglas-Pennant, Lord Penrhyn: The Penrhyn Quarry, 1900",
        "person-glywys-cernyw.html": "Saint Glywys Cernyw, Son of Gwynllyw and Brother of Cadog",
        "person-gwallter-mechain.html": "Walter Davies (Gwallter Mechain): Poet, Parson and Scholar",
        "person-gwerthefyr-fendigaid.html": "Gwerthefyr Fendigaid (Vortimer): Four Battles Against the Saxons",
        "person-gwyn-sant.html": "Saint Gwyn, First of the Five Saints of Llanpumsaint",
        "person-gwynhoedl.html": "Saint Gwynhoedl, Son of Seithenin: Patron of Llangwnnadl",
        "person-gwynin.html": "Saint Gwynin of Dwygyfylchi, Son of the House of Helig",
        "person-heilin.html": "Saint Heilin, Son of Brychan, of Dyffryn Aled and Llangefni",
        "person-henwg.html": "Saint Henwg of Caerleon, Father of Taliesin, Chief of the Bards",
        "person-hugh-myddelton.html": "Sir Hugh Myddelton of Denbigh: The New River to London, 1613",
        "person-huw-t-edwards.html": "Huw T. Edwards: Chair of the Council for Wales, 1949–1958",
        "person-iestyn.html": "Saint Iestyn: Llaniestyn in Llŷn and Anglesey",
        "person-ieuan-gwas-padrig.html": "Saint Ieuan Gwas Padrig: Patrick’s Servant at Cerrigydrudion",
        "person-ieuan-gwyllt.html": "Ieuan Gwyllt (John Roberts): The 1859 Tune Book and ‘Moab’",
        "person-james-cowles-prichard.html": "James Cowles Prichard, 1831: Welsh in the Family of Sanskrit",
        "person-john-morris-jones.html": "Sir John Morris-Jones: A Welsh Grammar and Cerdd Dafod",
        "person-john-williams-ab-ithel.html": "John Williams ab Ithel: Rector of Llanymawddwy, Llangollen 1858",
        "person-john-wynn-gwydir.html": "Sir John Wynn of Gwydir: The History of the Gwydir Family",
        "person-leoline-jenkins.html": "Sir Leoline Jenkins of Llantrisant: Jesus College and Nijmegen",
        "person-lewis-edwards.html": "Lewis Edwards: Founder of Bala College, 1837, and Y Traethodydd",
        "person-llonio.html": "Saint Llonio Lawhir, Founder of Llandinam on the Severn",
        "person-llorcan-wyddel.html": "Saint Llorcan Wyddel, Raised from the Dead by Beuno: Llanllugan",
        "person-lluan.html": "Saint Lluan, Daughter of Brychan: Mother of Aedan of Dál Riata",
        "person-llwyd-ap-iwan.html": "Llwyd ap Iwan: Mapping Welsh Patagonia and the Andes Valleys",
        "person-llyr-merini.html": "Saint Llŷr Merini, Father of Caradog Freichfras",
        "person-llywel.html": "Saint Llywel, Disciple of Teilo and First Patron of Llywel",
        "person-llywelyn-sant.html": "Saint Llywelyn of Trallwng: His Community of Monks at Welshpool",
        "person-macmoil.html": "Saint Macmoil, Pupil of Cadog: Cefn Mamoel in Bedwellty",
        "person-madog-ab-gildas.html": "Saint Madog ab Gildas (Maedoc): First Bishop of Ferns",
        "person-madog-ap-gruffudd-maelor.html": "Madog ap Gruffudd Maelor: Prince of Powys Fadog and Valle Crucis",
        "person-madrun.html": "Saint Madrun, Daughter of Gwrthefyr: Carn Fadryn in Llŷn",
        "person-marcan.html": "Saint Marcan of Ceredigion and Saint-Marcan in Brittany"}
TCSW3 = {"story-writers.html": "Yr awduron a gofnododd Gymru gynnar: o Gildas hyd Gerallt, 1188",
        "story-ynys-hir.html": "Cylch cerrig Ynys-hir, Mynydd Epynt: 27 carreg a charnedd",
        "person-arthmael.html": "Sant Arthfael o Benychen: Sant Armel Llydaw",
        "person-boda-and-bodfan.html": "Boda a Bodfan Sant: Bodfan, nawddsant Abergwyngregyn",
        "person-branwen.html": "Branwen ferch Llŷr: y ddrudwen a’i bedd ar lan Alaw",
        "person-brinley-richards.html": "Brinley Richards: cyfansoddwr ‘Ar D’wysog Gwlad y Bryniau’",
        "person-cadog.html": "Cadog Sant: tywysog Gwynllŵg a sefydlydd Llancarfan",
        "person-carbery-pryse.html": "Syr Carbery Pryse o Ogerddan: plwm Esgair Hir a Deddf 1693",
        "person-carnhuanawc.html": "Thomas Price (Carnhuanawc): hanesydd Cymru a’r delyn deires",
        "person-ceinwen.html": "Santes Ceinwen (Cain): merch Brychan, Llangeinor a Môn",
        "person-cledwyn-hughes.html": "Cledwyn Hughes: aelod Môn a Deddf yr Iaith Gymraeg 1967",
        "person-custennin-fendigaid.html": "Custennin Fendigaid: coronwyd yn Silchester, tad Uthr Bendragon",
        "person-custennin-gorneu.html": "Sant Cystennin Gorneu: y brenin a ddaeth yn fynach",
        "person-cynddylig.html": "Sant Cynddylig a Chapel Cynddilig, Llanrhystud",
        "person-cynheiddon.html": "Santes Cynheiddon, merch Brychan, ar Fynydd Cyfor, Cydweli",
        "person-cynon-ap-clydno.html": "Cynon fab Clydno: rhyfelwr y Gododdin a chwedl y ffynnon",
        "person-cynwyl.html": "Sant Cynwyl: Bangor Is-coed, Cynwyl Gaeo a Chynwyl Elfed",
        "person-d-a-thomas.html": "D. A. Thomas, Is-iarll Rhondda: perchennog glo a Rheolwr Bwyd",
        "person-david-jones-madagascar.html": "David Jones o Neuadd-lwyd: y Beibl yn y Falagaseg, 1818",
        "person-edern.html": "Sant Edern o deulu brenhinol Gwynedd: Edern a Bodedern",
        "person-edeyrn.html": "Sant Edeyrn, mab Gwrtheyrn, sefydlydd Llanedeyrn",
        "person-einion-frenin.html": "Sant Einion Frenin, brenin Llŷn: Penmon, Enlli a Llanengan",
        "text-elaeth.html": "Sant Elaeth, brenin a bardd: dwy gerdd yn Llyfr Du Caerfyrddin",
        "person-ffraid.html": "Santes Ffraid (Brigid) a Llansanffraid Glan Conwy",
        "person-george-douglas-pennant.html": "George Douglas-Pennant, Arglwydd Penrhyn: chwarel y Penrhyn",
        "person-gwallter-mechain.html": "Walter Davies (Gwallter Mechain): bardd, offeiriad ac ysgolhaig",
        "person-gwerthefyr-fendigaid.html": "Gwerthefyr Fendigaid: pedair brwydr yn erbyn y Saeson",
        "person-ieuan-gwas-padrig.html": "Sant Ieuan Gwas Padrig: gwas Padrig yng Ngherrigydrudion",
        "person-ieuan-gwyllt.html": "Ieuan Gwyllt (John Roberts): llyfr tonau 1859 a ‘Moab’",
        "person-james-cowles-prichard.html": "James Cowles Prichard, 1831: y Gymraeg yn perthyn i’r Sansgrit",
        "person-john-williams-ab-ithel.html": "John Williams ab Ithel: rheithor Llanymawddwy, Llangollen 1858",
        "person-llorcan-wyddel.html": "Sant Llorcan Wyddel, a godwyd yn fyw gan Feuno: Llanllugan",
        "person-llywel.html": "Sant Llywel, disgybl Teilo a nawddsant cyntaf Llywel",
        "person-llywelyn-sant.html": "Sant Llywelyn o’r Trallwng: sefydlydd cymuned y Trallwng",
        "person-marcan.html": "Marcan Sant o Geredigion a Saint-Marcan yn Llydaw"}
assert all(len(v) <= 65 for v in list(TSW3.values()) + list(TCSW3.values()))
T.update(TSW3); TC.update(TCSW3)
# T55V: visited and searched pages of 22 Dec 2026 (Cloudflare AI paths, Bing, Google 24h), grown pages with weak titles
T55V = {"event-an-english-prince-of-wales.html": "1301: Edward of Caernarfon, the First English Prince of Wales",
        "event-the-first-old-age-pensions.html": "Five Shillings at Seventy: The First Old-Age Pensions, 1909",
        "battle-crogen.html": "Battle of Crogen, 1165: Owain Gwynedd Turns Back Henry II",
        "place-llanerchaeron.html": "Llanerchaeron: John Nash’s Villa in the Aeron Valley",
        "place-tudor-merchants-house-tenby.html": "The Tudor Merchant’s House, Tenby: A Home on Quay Hill"}
TC55V = {"event-an-english-prince-of-wales.html": "1301: Edward o Gaernarfon, Tywysog Cymru cyntaf o Sais",
         "event-the-first-old-age-pensions.html": "Pum swllt yn saith deg: y pensiynau henoed cyntaf, 1909",
         "battle-crogen.html": "Brwydr Crogen, 1165: Owain Gwynedd yn troi Harri II yn ôl",
         "place-llanerchaeron.html": "Llanerchaeron: fila John Nash yn Nyffryn Aeron",
         "place-tudor-merchants-house-tenby.html": "Tŷ’r Masnachwr Tuduraidd, Dinbych-y-pysgod: cartref ar Quay Hill"}
assert all(len(v) <= 65 for v in list(T55V.values()) + list(TC55V.values()))
T.update(T55V); TC.update(TC55V)
