# A real picture for every page: the photograph or old artwork behind each page's title, and on its card.
# Ifan (2026-11-12) asked for real pictures instead of the drawn scenes, on every page.
#
# Every picture is one already kept on the site, with its Wikimedia Commons credit:
#   "g:<id>"  a gallery picture (src/gallery_photos.py, files in src/static/gallery/)
#   "p:<id>"  a person's photo (src/photos.py PERSON_PHOTOS, files in src/static/photos/)
#   "l:<key>" a legend photo (src/art.py LEGEND_PHOTOS, files in src/static/legends/)
#   "t:<id>"  the old picture of a then and now pair (src/thennow.py, files in src/static/thennow/)
#   "q:<id>"  a place's own photo (src/photos.py PLACE_PHOTOS, files in src/static/photos/)
# To change a page's picture, change its line in PAGE below. Pages not listed take their own picture: a person their
# portrait (or the picture tied to them in src/photos2.py), a place its photo. build.py calls dress() on every page and
# card_img() for the cards.
#
# No page falls back to the stock picture of its age (Ifan, 17 November 2026: battle pages showed the canal boat on
# Pontcysyllte at Rorke's Drift). Only the age's own page and teacher pack use ERA. A page with no picture of its own
# stops the build (see MISSING and check_missing() below): give it a line in PAGE.
import json
import os
import re
from html import escape as _esc
from urllib.parse import quote as _q

import gallery_photos as GP
import sharp as SH
import photos as PH
import art as A
import thennow as TN

COMMONS = "https://commons.wikimedia.org/wiki/"
_HERE = os.path.dirname(os.path.abspath(__file__))
_LOCAL = json.load(open(os.path.join(_HERE, "photo_files.json"), encoding="utf-8"))

# One picture for each age: the age's own page, its teacher pack, and any page in that age without its own picture.
ERA = dict(
    ancient="g:place-pentreifan",
    britons="g:place-castellhenllys",
    roman="g:place-caerleon",
    saints="g:place-stdavids",
    kings="g:place-eliseg",
    medieval="g:place-dolbadarn",
    glyndwr="g:place-harlech",
    tudor="g:place-rhaglan",
    revival="g:place-ybala",
    industrial="g:place-pontcysyllte",
    modern="g:place-celyn",
    today="g:place-senedd",
)

PAGE = {
    # pages that had no picture of their own, so their What's new lines had none (Ifan, 14 November 2026)
    "story-rhys.html": "g:person-yr-arglwydd-rhys@50% 22%",
    "story-nest.html": "g:cast-cilgerran",
    "place-picton-castle.html": "g:cast-picton",
    "place-llansteffan-castle.html": "g:cast-llansteffan",
    "place-white-castle.html": "g:cast-white-castle",
    "books.html": "g:trea-st-chad@50% 30%",
    "firsts.html": "g:place-pontcysyllte",
    # The Druids long read (src/druids.py)
    "story-druids.html": "g:druid-teaching@50% 30%",
    # The standing stones of Wales long read (src/stones.py)
    "story-stones.html": "c:Carew Cross - geograph.org.uk - 6878650.jpg@50% 30%",
    "story-inscribed.html": "c:Catamanus Stone, in Llangadwaladr church. November 2018.jpg@50% 50%",
    # The ley lines and cairns of Wales long read (src/leylines.py)
    "story-leys.html": "c:Preseli Hills H2a.jpg@50% 45%",
    # Iron, Power and Protest: Merthyr and the Rising of 1831 (src/merthyr.py)
    "story-merthyr-rising.html": "c:MerthyrTydfilCyfarthfaCastleFrontView.jpg@50% 55%",
    # Slate, solidarity and survival: reading the Penrhyn dispute (src/penrhyn_dispute.py)
    "story-penrhyn-dispute.html": "g:indu-penrhyn-quarry@50% 40%",
    # How Welsh Slate Roofed the World (src/slate.py): Dinorwig from the air; the two new slate places on the map
    "story-slate-roofing-the-world.html": "c:Chwarel Dinorwig World Heritage Site, from a drone 02.jpg@50% 50%",
    "place-penrhyn-quarry.html": "g:indu-penrhyn-quarry",
    "place-llechwedd.html": "g:indu-llechwedd",
    # the princes of Powys and Deheubarth (src/princes4.py)
    "person-gwenwynwyn.html": "g:cast-powis",
    "person-madog-ap-gruffudd-maelor.html": "g:holy-valle-crucis",
    "person-maelgwn-ap-rhys.html": "g:place-strataflorida",
    "person-rhys-gryg.html": "g:place-dinefwr",
    # historic places of importance (src/places3.py)
    "place-garthcelyn.html": "g:person-siwan",
    "place-dolwyddelan.html": "g:cast-dolwyddelan",
    "place-dinasemrys.html": "g:land-dinas-emrys",
    "place-llysrhosyr.html": "g:anci-llys-rhosyr",
    "place-cricieth.html": "g:cast-criccieth",
    "place-dolforwyn.html": "g:person-llywelyn-ap-gruffudd",
    "place-dryslwyn.html": "g:cast-dryslwyn",
    "place-carregcennen.html": "g:cast-carreg-cennen",
    "place-ewloe.html": "g:cast-ewloe",
    "place-dinasbran.html": "g:cast-dinas-bran",
    "place-cwmhir.html": "g:holy-cwmhir",
    "place-powis.html": "g:cast-powis",
    "place-kidwelly.html": "g:cast-kidwelly",
    "place-vallecrucis.html": "g:holy-valle-crucis",
    "place-penmon.html": "g:holy-penmon",
    "place-talley.html": "g:holy-talley",
    "place-basingwerk.html": "g:holy-basingwerk",
    "place-margam.html": "g:holy-margam",
    "place-neathabbey.html": "g:holy-neath-abbey",
    "place-drumau.html": "c:Carreg Bica Standing Stone - geograph.org.uk - 3363270.jpg@50% 45%",
    "place-llanthony.html": "g:holy-llanthony",
    "place-pennantmelangell.html": "g:holy-pennant-melangell",
    "place-llanbadarn.html": "g:holy-llanbadarn",
    "place-bangor.html": "g:holy-bangor",
    "place-llandaf.html": "g:holy-llandaff",
    "place-llanelwy.html": "g:holy-st-asaph",
    "place-stnons.html": "g:person-dewi-sant",
    "place-llanddewibrefi.html": "g:person-dewi-sant",
    "place-llancarfan.html": "g:person-cadog",
    "place-carewcross.html": "g:cast-carew",
    "place-ygaer.html": "g:anci-y-gaer",
    "place-tomenymur.html": "g:anci-tomen-y-mur",
    "place-dinlligwy.html": "g:anci-din-lligwy",
    "place-barclodiad.html": "g:anci-barclodiad",
    "place-tinkinswood.html": "g:anci-tinkinswood",
    "place-maenceti.html": "g:anci-maen-ceti",
    "place-parclebreos.html": "g:anci-parc-le-breos",
    "place-carregsamson.html": "g:anci-carreg-samson",
    "place-tymawr.html": "g:land-south-stack",
    "place-pilleth.html": "g:person-owain-glyndwr",
    "place-pennal.html": "g:trea-pennal-letter",
    "place-chirk.html": "g:cast-chirk",
    "place-plasmawr.html": "g:buil-plas-mawr",
    "place-erddig.html": "g:buil-erddig",
    "place-penrhyn.html": "g:cast-penrhyn",
    "place-bigpit.html": "g:indu-big-pit-winding",
    "place-llanystumdwy.html": "g:person-lloyd-george",
    "place-wmc.html": "g:buil-wmc",
    # long reads
    "story-castles.html": "g:place-caernarfon",
    "story-language.html": "g:trea-bible-1588",
    "story-hywel.html": "g:trea-laws-hywel",
    "story-coal.html": "g:place-blaenavon",
    "story-protest.html": "g:place-westgate",
    "story-world.html": "c:Gaiman, Chubut ca.1911.jpg",
    "churches.html": "g:place-stdavids",
    "place-mynydd-y-gaer.html": "c:Bracken-clad Mynydd y Gaer - geograph.org.uk - 6301009.jpg",  # the mountain from the north (Alan Hughes, geograph)
    "place-breiddin.html": "c:Breidden Hill - geograph.org.uk - 676305.jpg",  # hillforts batch 1, 14 Dec 2026
    "place-llanymynech-hill.html": "c:Llanymynech Hill - geograph.org.uk - 3296936.jpg",  # hillforts batch 1, 14 Dec 2026
    "place-moel-y-gaer-rhosesmor.html": "c:Ramparts and Ditch, Moel y Gaer, Rhosesmor - geograph.org.uk - 7429337.jpg",  # hillforts batch 1, 14 Dec 2026
    "place-foel-fenlli.html": "c:Moel Fenlli, yn y bore bach, yng Ngorffennaf 2024 - early morning drone image of Moel Fenlli, Clwydian Hills, in the country of Wales 22.jpg",  # hillforts batch 1, 14 Dec 2026
    "place-pen-dinas.html": "c:Bryngaer, Pendinas - Pendinas Hillfort - geograph.org.uk - 3991280.jpg",  # hillforts batch 1, 14 Dec 2026
    "place-garn-boduan.html": "c:The fort wall on Garn Boduan - geograph.org.uk - 5843739.jpg",  # hillforts batch 1, 14 Dec 2026
    "place-dinas-dinlle.html": "c:Roundhouse at Dinas Dinlle hill fort - geograph.org.uk - 7728373.jpg",  # hillforts batch 1, 14 Dec 2026
    "place-twmbarlwm.html": "c:Heading northeast towards Castle Mound on Twmbarlwm above Risca - geograph.org.uk - 7940573.jpg",  # hillforts batch 1, 14 Dec 2026
    "place-sudbrook.html": "c:Sudbrook Camp - geograph.org.uk - 7316516.jpg",  # hillforts batch 1, 14 Dec 2026
    "place-moel-arthur.html": "c:Aerial image of Moel Arthur - Awyrlun o Foel Arthur; Bryniau Clwyd SSSI; Mehefin 2023 02.jpg",  # hillforts batch 2, 15 Dec 2026
    "place-penycloddiau.html": "c:Bryngaer Penycloddiau Hillfort; Bryniau Clwyd; Gogledd Cymru North Wales 02.JPG",  # hillforts batch 2, 15 Dec 2026
    "place-moel-hiraddug.html": "c:Bryngaer Geltaidd Moel Hiraddug ger Diserth, Sir Ddinbych, Cymru (Wales) - o fewn AONB Bryniau Clwyd (Clwydian Hills) 06.jpg",  # hillforts batch 2, 15 Dec 2026
    "place-pen-y-corddyn.html": "c:Pen y Corddyn Mawr - geograph.org.uk - 3253720.jpg",  # hillforts batch 2, 15 Dec 2026
    "place-garn-fadryn.html": "c:Iron Age Hillfort, Carn Fadryn - geograph.org.uk - 4143734.jpg",  # hillforts batch 2, 15 Dec 2026
    "place-braich-y-dinas.html": "c:Braich y Dinas, Penmaenmawr 18c, Cymru - Wales.jpg",  # hillforts batch 2, 15 Dec 2026
    "place-pen-y-gaer-llanbedr.html": "c:Chevaux de frise, Pen-y-gaer hill fort - geograph.org.uk - 2829430.jpg",  # hillforts batch 2, 15 Dec 2026
    "place-craig-gwrtheyrn.html": "c:Craig-gwrtheyrn Camp - geograph.org.uk - 723901.jpg",  # hillforts batch 2, 15 Dec 2026
    "place-ffridd-faldwyn.html": "c:Ffridd Faldwyn hillfort - geograph.org.uk - 1115125.jpg",  # hillforts batch 2, 15 Dec 2026
    "place-garn-goch.html": "c:Defences on Garn Goch - geograph.org.uk - 2958957.jpg",  # hillforts batch 3, 17 Dec 2026
    "place-carn-ingli.html": "c:Stone walls on Carn Ingli - geograph.org.uk - 4972687.jpg",  # hillforts batch 3, 17 Dec 2026
    "place-foel-drygarn.html": "c:Triangulation pillar on a Bronze-Age cairn on Foeldrygarn (geograph 5192298).jpg",  # hillforts batch 3, 17 Dec 2026
    "place-cefn-carnedd.html": "c:On a clear day you can see for miles - geograph.org.uk - 1614409.jpg",  # hillforts batch 3, 17 Dec 2026
    "place-crug-hywel.html": "c:Crug Hywel - geograph.org.uk - 5862738.jpg",  # hillforts batch 3, 17 Dec 2026
    "place-pen-y-crug.html": "c:Pen-y-Crug - Ditch and Ramparts - geograph.org.uk - 6617467.jpg",  # hillforts batch 3, 17 Dec 2026
    "place-coed-y-bwnydd.html": "c:Hillfort banks on Coed y Bwnydd in bluebell season - geograph.org.uk - 1869879.jpg",  # hillforts batch 3, 17 Dec 2026
    "place-y-bwlwarcau.html": "c:Y Bwlwarcau - geograph.org.uk - 5542706.jpg",  # hillforts batch 3, 17 Dec 2026
    "place-castell-odo.html": "c:Castell Odo 609772.jpg",  # hillforts batch 3, 17 Dec 2026
    "place-dinas-dinorwig.html": "c:The eastern ramparts of Dinas Dinorwig - geograph.org.uk - 4754566.jpg",  # hillforts batch 3, 17 Dec 2026
    "place-moel-y-gaer-llanbedr.html": "c:Moel y Gaer, Llanbedr.jpg",  # hillforts batch 3, 17 Dec 2026
    "place-gaer-fawr-guilsfield.html": "c:Ramparts at Gaer Fawr hill fort - geograph.org.uk - 568617.jpg",  # hillforts batch 3, 17 Dec 2026
    "place-stilltud-church.html": "g:place-llanilltud",  # St Illtud’s Church itself (Colin Smith, geograph)  # Cathedrals, Abbeys and Churches (src/churches.py)
    "welsh-overseas.html": "c:Gaiman, Chubut ca.1911.jpg",  # the Welsh overseas (src/overseas.py)
    "royal-palaces.html": "g:anci-llys-rhosyr",  # The Royal Palaces of Wales hub (src/palaces.py)
    "laws-of-wales.html": "c:Cynulliad Cenedlaethol Cymru, Tŷ Hywel, Bae Caerdydd.jpg",  # Laws Made for Wales hub (src/lawshub.py)
    "remedies.html": "g:land-llyn-y-fan",  # Welsh Remedies hub (src/remedieshub.py)
    "monuments.html": "q:gwal-y-filiast-llanglydwen",  # Monuments of Wales hub (src/monumentshub.py)
    "dams-and-reservoirs.html": "c:Lake Vyrnwy Dam into the sun.jpg",  # Dams and Reservoirs hub (src/damshub.py)
    "person-rachel-jenkins.html": "c:Vista de Gaiman.JPG",  # the watered valley of the Camwy (no portrait of her survives)
    "person-edwyn-cynrig-roberts.html": "c:Gaiman, Chubut ca.1911.jpg",  # until the PC keeps his portrait (photos2.py); then take this out
    "person-love-jones-parry.html": "c:Vista de Gaiman.JPG",  # until the PC keeps his portrait (photos2.py); then take this out
    "story-arthur.html": "g:person-arthur",
    "story-glyndwr.html": "g:trea-pennal-letter",
    "story-longbow.html": "c:Longbowmen.jpg",
    "story-learning.html": "g:place-llanilltud",
    "story-unconquered.html": "g:cast-dolwyddelan",
    "story-firsts.html": "g:place-merthyr",
    "person-gwenole.html": "c:Abbaye de Landévennec.jpg",
    "story-brittany.html": "c:Procession des saints de Bretagne - diocèse de Rennes, cathédrale saint Pierre, Rennes, France.jpg",
    "story-revival.html": "g:person-gwynfor-evans",
    "story-iolo.html": "g:person-iolo-morganwg",
    "story-coelbren.html": "g:person-dafydd-ap-gwilym",
    "story-was-iolo-a-forger.html": "g:person-iolo-morganwg",  # Iolo with a manuscript (src/iolo_debate.py)
    "story-wilson-blackett.html": "g:anci-maen-ceti",
    "story-brutus.html": "g:trea-red-book",
    "story-celts.html": "g:person-edward-lhuyd@50% 15%",
    "story-welsh-surnames.html": "g:place-ybala",  # Bala: in Penllyn nearly one person in three was a Jones (src/welsh_surnames.py)
    "story-pen-gwyn.html": "c:Robert Havell after John James Audubon, Great Auk, 1836, NGA 32482.jpg",  # the great auk, the first penguin (src/penguin.py)
    "story-david-samwell.html": "c:Captainjamescookportrait.jpg@50% 25%",  # Cook, whose death Samwell saw (src/samwell.py)
    "story-tolkien-and-cymraeg.html": "g:trea-red-book",  # Tolkien and Cymraeg: the old Welsh books he loved
    "story-neglected-british-history.html": "g:holy-basingwerk",  # Petrie: the best text of Tysilio is in the Book of Basingwerk
    "story-peter-roberts-chronicle.html": "g:trea-red-book",  # Roberts: the Welsh Brut of the kings (src/defenders.py)
    "story-acton-griscom-geoffrey.html": "c:Jesus-College-MS-111 00115 58r (cropped) Brut y Tywysogion.jpg",  # Griscom: the Welsh chronicles at Jesus College
    "story-john-morris-age-of-arthur.html": "g:person-arthur",  # Morris: Arthur
    "story-bill-cooper-after-the-flood.html": "c:Catgualart fili' catguolaum obiit.png",  # Cooper: Harley MS 3859, the manuscript of Nennius
    "story-welsh-presidents.html": "g:land-yr-wyddfa",  # Jefferson: "from near the mountain of Snowdon"
    "story-madog.html": "g:land-south-stack",
    "story-caradog.html": "g:person-caratacus",
    "story-macsen.html": "g:place-segontium",
    "story-christianity.html": "g:holy-margam",
    "story-industry.html": "g:indu-ffestiniog-rly",
    "story-mac.html": "g:peop-cofia-1282",
    "story-fwa.html": "g:peop-celyn-protest",
    "person-dennis-coslett.html": "g:peop-celyn-line",
    "story-lucius.html": "g:holy-llandaff",
    "story-bran.html": "g:place-harlech",
    "story-joseph.html": "c:Glastonbury Abbey Ruins 2.JPG",
    "story-aberfan.html": "g:place-aberfan",
    "story-patrick.html": "g:place-stdavids",
    "story-wallace.html": "c:Wallace Monument, Stirling, Scotland-LCCN2002695056.jpg@50% 40%",  # the Wallace Monument, Library of Congress photochrom
    "story-tryweryn.html": "g:place-celyn@50% 55%",
    "story-epynt.html": "g:place-epynt",
    "story-place-names-2026.html": "c:Aberdare town centre, (2) 8.15.jpg",
    "story-welsh-names-return.html": "g:land-yr-wyddfa",
    "story-welsh-not.html": "l:iaith-1966",  # Cymdeithas yr Iaith at Llangefni, 1966 (Geoff Charles), src/art.py LEGEND_PHOTOS
    # legends that have no photograph of their own yet
    "legend-dragons.html": "g:land-dinas-emrys",
    "legend-lludd.html": "g:land-dinas-emrys",
    "legend-macsen.html": "g:place-segontium",
    "legend-pwyll.html": "g:anci-carn-ingli",
    "legend-manawydan.html": "g:anci-gors-fawr",
    "legend-culhwch.html": "g:anci-carreg-samson",
    "legend-dwynwen.html": "g:land-llanddwyn",
    "legend-melangell.html": "g:holy-pennant-melangell",
    "legend-gwenffrewi.html": "g:place-treffynnon",
    "legend-cadair.html": "g:land-cadair-idris",
    "legend-owain.html": "g:holy-valle-crucis",
    "legend-twm.html": "p:twm-sion-cati",
    "legend-afanc.html": "g:land-yr-wyddfa",
    "legend-tylwyth.html": "g:land-llyn-idwal",
    "legend-arthur.html": "g:anci-maen-ceti",
    # the ages of kings and the saints of each kingdom
    "kings.html": "g:place-eliseg",
    "kings-chart.html": "g:place-dinefwr",
    "kings-gwynedd.html": "g:place-aberffraw",
    "kings-powys.html": "g:place-mathrafal",
    "kings-deheubarth.html": "g:place-dinefwr",
    "kings-dyfed.html": "g:place-castellhenllys",
    "kings-ceredigion.html": "g:holy-llanbadarn",
    "kings-gwent.html": "g:place-caerwent",
    "kings-glywysing.html": "g:holy-margam",
    "kings-brycheiniog.html": "g:land-pen-y-fan",
    "kings-gwy-a-hafren.html": "g:place-epynt",
    "kings-rhos.html": "g:person-llywelyn-fawr",
    "kings-meirionnydd.html": "g:land-cadair-idris",
    "kings-ergyng.html": "g:holy-llanthony",
    "kings-rheged.html": "g:trea-book-taliesin",
    "kings-gododdin.html": "g:trea-book-aneirin",
    "kings-ystrad-clud.html": "c:Castle from pier, Dumbarton, Scotland-LCCN2001705975.jpg",
    "kings-elfed.html": "g:trea-book-taliesin",
    "kings-efrog.html": "g:anci-tomen-y-mur",
    "saints.html": "g:holy-st-govans",
    "saints-dyfed.html": "g:place-stdavids",
    "saints-ystrad-tywi.html": "g:holy-talley",
    "saints-ceredigion.html": "g:holy-llanbadarn",
    "saints-gwynedd.html": "g:place-enlli",
    "saints-rhos.html": "g:holy-llangelynnin",
    "saints-powys.html": "g:holy-pennant-melangell",
    "saints-brycheiniog.html": "g:holy-brecon",
    "saints-morgannwg.html": "g:place-llanilltud",
    "saints-gwent.html": "g:place-caerwent",
    "saints-llydaw.html": "g:person-illtud",
    # topic guides and trails
    "topics.html": "g:place-library",
    "topic-abroad.html": "c:Vista de Gaiman.JPG",
    "topic-countryside.html": "g:place-stfagans",
    "topic-faith.html": "g:holy-soar-y-mynydd",
    "family-history.html": "g:holy-soar-y-mynydd",
    "topic-industry.html": "g:place-dinorwig",
    "topic-language.html": "g:trea-black-book",
    "topic-law.html": "g:place-hendygwyn",
    "topic-music.html": "g:trea-welsh-harp",
    "topic-science.html": "g:person-william-grove",
    "topic-sport.html": "g:place-stadiwm",
    "topic-war.html": "g:place-caerffili",
    "topic-women.html": "g:person-gwenllian",
    "trails.html": "g:place-offasdyke",
    "trail-coal.html": "g:indu-rhondda",
    "trail-sea.html": "g:land-south-stack",
    "trail-song.html": "g:holy-tabernacl",
    "trail-women.html": "g:place-fishguard",
    "trail-kings.html": "g:person-llywelyn-fawr",
    "trail-arthur.html": "g:person-arthur",
    "trail-saints.html": "g:place-treffynnon",
    "trail-language.html": "g:trea-bible-1588",
    "trail-castles.html": "g:cast-carreg-cennen",
    "trail-roman.html": "g:place-caerleon",
    "trail-mabinogi.html": "g:anci-tomen-y-mur",
    "trail-rebels.html": "g:place-machynlleth",
    "trail-poets.html": "g:place-yrysgwrn",
    "trail-world.html": "g:place-llangollen",
    "trail-first-peoples.html": "g:place-brynceliddu",
    "trail-firsts.html": "g:person-robert-recorde",
    "trail-tudors.html": "g:place-penfro",
    "trail-sport.html": "g:place-stadiwm",
    # index pages and the rest
    "stories.html": "g:trea-black-book",
    "legends.html": "g:land-dinas-emrys",
    "mabinogion.html": "g:trea-red-book",
    "literature.html": "g:trea-book-aneirin",
    "books-and-authors.html": "g:place-library",
    "further-reading.html": "g:place-library",
    "online-sources.html": "g:place-library",
    "videos.html": "g:place-caerleon",
    "documents.html": "g:trea-llywelyn-seal",
    "symbols.html": "g:trea-lovespoon",
    "play.html": "g:place-caerleon",
    "quiz.html": "g:place-conwy",
    "weekly-quiz.html": "g:place-harlech",
    "pairs.html": "g:cast-carreg-cennen",
    "map-game.html": "g:cast-criccieth",
    "names.html": "g:buil-llanfairpwll",
    "journey.html": "g:land-crib-goch",
    "ride-glyndwr.html": "g:person-owain-glyndwr",
    "timeline.html": "g:place-eliseg",
    "people.html": "g:buil-city-hall",
    "map.html": "g:place-beaumaris",
    "family-trees.html": "g:place-penfro",
    "onthisday.html": "g:place-stfagans",
    "daily.html": "g:land-llyn-ogwen",
    "today.html": "g:land-llyn-ogwen",
    "whatsnew.html": "g:place-senedd",
    "wales-today.html": "g:place-senedd",
    "about.html": "g:place-library",
    "accessibility.html": "g:place-library",
    "forum.html": "g:place-senedd",   # the forum: the debating chamber of Wales (src/forum.py)
    "shop.html": "g:place-harlech",
    "teachers.html": "g:buil-old-college",
    "reference.html": "g:place-library",
    "a-z.html": "g:trea-black-book",
    "questions.html": "g:buil-national-museum",
    "battles.html": "g:cast-carreg-cennen",
    "maps.html": "g:place-offasdyke",
    "sites.html": "g:anci-maen-ceti",
    "towns.html": "g:buil-tenby",
    "town-place-name-map.html": "g:buil-llanfairpwll",
    "welsh.html": "g:trea-black-book",
    "wales-in-10.html": "g:land-yr-wyddfa",
    "castles.html": "g:place-harlech",
    "gallery.html": "g:place-conwy",
    "then-and-now.html": "t:conwy",
    "404.html": "g:land-borth-forest",
    "laws.html": "g:trea-laws-hywel",
    "courts.html": "g:anci-llys-rhosyr",  # every court in 3D on one page
    "court-sycharth.html": "g:place-sycharth",  # the courts in 3D (src/courts.py); Ifan's own Sycharth model since 25 Nov 2026
    "court-aber.html": "g:person-siwan",
    "court-dinefwr.html": "g:place-dinefwr",
    "court-glyndyfrdwy.html": "g:person-owain-glyndwr",  # Ifan's own Glyndyfrdwy model (27 Nov 2026)
    "place-glyndyfrdwy.html": "c:Owain Glyndwr's Mount from the A5 road - geograph.org.uk - 1862225.jpg",
    "place-llys-nefyn.html": "c:Old watch tower, Nefyn - geograph.org.uk - 5555932.jpg",  # Llys Nefyn (6 Dec 2026)
    "place-llan-faes.html": 'c:Eleanor de Montfort effigy, St Mary & Nicholas Beaumaris, formerly thought to be of Joan.jpg',
    "place-ystumgwern.html": 'c:25500 Harlech Castle, inner ward, granary Harlech 20240530 0046.jpg',
    "place-bryn-euryn.html": 'c:Bryn Euryn, 1795.jpg',
    "place-dinorben.html": 'c:Bryngaer Dinorben hill fort inner bank 1922 (Section 20) workman by spoil.png',
    "place-llanbedrgoch.html": 'c:Llanbedrgoch Viking weights.jpg',
    "place-talgarth.html": 'c:Tower of the Church of St Gwendoline, Talgarth - geograph.org.uk - 3294893.jpg',
    "place-gwynedd-commote-courts.html": 'c:Castell Prysor (1130218).jpg',
    "place-southern-royal-seats.html": 'c:Castell y Rhodwydd - geograph.org.uk - 127753.jpg',
    "court-harlech.html": "g:place-harlech",  # Ifan's own Harlech in 3D (build.py recon_page)
    "court-caerphilly.html": "g:place-caerffili",  # Ifan's own 3D reconstructions of 25 Nov 2026
    "court-conwy.html": "g:place-conwy",
    "court-dolbadarn.html": "g:place-dolbadarn",
    "court-dolforwyn.html": "g:person-llywelyn-ap-gruffudd",  # Ifan’s own Dolforwyn in 3D (8 Dec 2026)
    "court-strata-florida.html": "g:place-strataflorida",
    "court-cwmhir.html": "g:holy-cwmhir",  # Ifan’s own Abbey Cwmhir in 3D (28 Nov 2026)
    "court-dryslwyn.html": "g:cast-dryslwyn",  # Ifan’s own Dryslwyn in 3D (3 Dec 2026)
    "court-pentre-ifan.html": "g:place-pentreifan",
    "story-mabinogi.html": "g:trea-red-book",
    # the Mabinogi tale guides (src/mabinogi_tales.py)
    "mabinogi-pwyll.html": "c:Narberth castle pembrokeshire.jpg@50% 55%",
    "mabinogi-branwen.html": "c:Branwen drudwy.JPG@50% 40%",
    "mabinogi-manawydan.html": "c:DV405 no.86 Narberth Castle.png",
    "mabinogi-math.html": "c:Dinas Dinlle.jpg",
    # the people of the Mabinogi (src/mabinogi_people.py): the country of their tale
    "person-pwyll.html": "g:anci-carn-ingli",
    "person-rhiannon.html": "g:anci-carn-ingli",
    "person-pryderi.html": "g:anci-carn-ingli",
    "person-arawn.html": "g:anci-carn-ingli",
    "person-cigfa.html": "g:anci-gors-fawr",
    "person-teyrnon.html": "g:place-caerwent",
    "person-branwen.html": "g:place-harlech",
    "person-manawydan.html": "g:place-harlech",
    "person-matholwch.html": "g:place-harlech",
    "person-efnysien.html": "g:place-harlech",
    "person-math.html": "g:anci-tomen-y-mur",
    "person-gwydion.html": "g:anci-tomen-y-mur",
    "person-gilfaethwy.html": "g:anci-tomen-y-mur",
    "person-goewin.html": "g:anci-tomen-y-mur",
    "person-arianrhod.html": "g:anci-tomen-y-mur",
    "person-dylan-ail-don.html": "g:anci-tomen-y-mur",
    "person-lleu.html": "g:anci-tomen-y-mur",
    "person-blodeuwedd.html": "g:anci-tomen-y-mur",
    "person-gronw-pebr.html": "g:land-llyn-tegid",
    "person-rhydderch-ab-ieuan-llwyd.html": "g:place-strataflorida",
    "person-hywel-fychan.html": "g:trea-red-book",
    "person-tegid.html": "g:land-llyn-tegid",
    "person-carnhuanawc.html": "g:place-library",
    "mabinogi-culhwch.html": "g:anci-carn-ingli",
    "mabinogi-macsen.html": "g:place-segontium",
    "mabinogi-lludd.html": "g:land-dinas-emrys",
    "mabinogi-rhonabwy.html": "g:cast-powis",
    "mabinogi-owain.html": "g:place-caerleon",
    "mabinogi-peredur.html": "g:land-brecon-beacons",
    "mabinogi-geraint.html": "g:place-caerleon",
    "mabinogi-taliesin.html": "g:land-llyn-tegid",
    "person-llwyd-fab-cil-coed.html": "g:anci-carn-ingli",
    "person-ysbaddaden.html": "g:anci-carn-ingli",
    "person-beli-mawr.html": "g:land-dinas-emrys",
    "person-lludd.html": "g:land-dinas-emrys",
    "person-llefelys.html": "g:land-dinas-emrys",
    "person-cynan-meiriadog.html": "g:place-segontium",
    "person-rhonabwy.html": "g:cast-powis",
    "person-luned.html": "g:place-caerleon",
    "person-cynon-ap-clydno.html": "g:place-caerleon",
    "person-ceridwen.html": "g:land-llyn-tegid",
    "person-elis-gruffydd.html": "g:place-library",
}

import ages12 as _A12  # the places of the Age of Revival (src/ages12.py)
PAGE.update(_A12.PICTURES)

# More pictures, found on Commons for this (tools/commons_research.py) and kept on the site by tools/fetch_photos.py.
# Commons file -> (author, licence, licence link, what it shows EN, CY). Use them as "c:<Commons file>".
_BY = "https://creativecommons.org/licenses/by/"
_BYSA = "https://creativecommons.org/licenses/by-sa/"
_PD = "https://creativecommons.org/publicdomain/mark/1.0/"
EXTRA = {
    "Lligwy Bay - geograph.org.uk - 3178386.jpg": ("Christine Courtney", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0", "Lligwy Bay on the north-east coast of Anglesey, below the old royal village of Penrhosllugwy", "Traeth Lligwy ar arfordir gogledd-ddwyrain Môn, islaw hen bentref brenhinol Penrhosllugwy"),
    "Mwnt Church from Foel-y-Mwnt - geograph.org.uk - 7381863.jpg": ("Colin Park", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0", "The Church of the Holy Cross, Eglwys y Grog, at Mwnt, seen from Foel y Mwnt above the Ceredigion coast north of Cardigan", "Eglwys y Grog ym Mwnt, o Foel y Mwnt uwchben arfordir Ceredigion i’r gogledd o Aberteifi"),
    "Coedwig betraidd Borth ger Aberystwyth - The Borth petrified, submerged forest 01.jpg": ("Llywelyn2000", "CC BY-SA 4.0", "https://creativecommons.org/licenses/by-sa/4.0/", "Stumps of the sunken forest at low tide on the beach at Borth, with the village beyond", "Bonion y goedwig foddedig ar drai ar draeth y Borth, a’r pentref y tu hwnt"),
    "Brinore Tramroad - geograph.org.uk - 7209674.jpg": ("Derek Harper", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0", "The trackbed of the Brinore Tramroad near Talybont-on-Usk, the horse railway of 1814–15 from Trefil to the canal, now a track through the woods of Bannau Brycheiniog", "Gwely Tramffordd Brinore ger Tal-y-bont ar Wysg, rheilffordd geffylau 1814–15 o Drefil i’r gamlas, sydd bellach yn llwybr drwy goed Bannau Brycheiniog"),
    "Dylife from Penycrocbren - geograph.org.uk - 2470720.jpg": ("David Purchase", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0/", "Dylife and its old lead workings, seen from Penycrocbren, the hill of the Roman fortlet and the gibbet", "Dylife a’i hen weithfeydd plwm, o Benycrocbren, bryn y gaer Rufeinig fach a’r grocbren"),
    "GVT waiting room at Pontfadog - geograph.org.uk - 1307484.jpg": ("Richard Green", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0", "The Glyn Valley Tramway waiting room of 1893 at Pontfadog, restored by the Glyn Valley Tramway Group", "Ystafell aros Tramffordd Dyffryn Glyn o 1893 ym Mhontfadog, wedi’i hadfer gan y Glyn Valley Tramway Group"),
    "Limestone cliffs, Loggerheads - geograph.org.uk - 35455.jpg": ("David Medcalf", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0", "Limestone cliffs above the gorge of the river Alyn in Loggerheads Country Park, near Mold, where the Leete was cut for the Mold Mines in 1824", "Clogwyni calchfaen uwchben ceunant afon Alun ym Mharc Gwledig Loggerheads, ger yr Wyddgrug, lle torrwyd y Leete i Fwynfeydd yr Wyddgrug yn 1824"),
    "Mabinogion_-_Peredur_and_the_bloody_spear.jpg": ("S. Williams", "Public domain", "https://creativecommons.org/publicdomain/mark/1.0/",
        "Peredur sees the bleeding spear, from an old edition of the Mabinogion",
        "Peredur yn gweld y waywffon waedlyd, o hen argraffiad o’r Mabinogion"),
    "Jubilee Tower - geograph.org.uk - 1325231.jpg": ("Chris Heaton", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0", "The stump of the Jubilee Tower on the summit of Moel Famau, highest point of the Clwydian Range, begun in 1810 for George III’s golden jubilee and blown down in 1862", "Bôn Tŵr y Jiwbilî ar gopa Moel Famau, man uchaf Bryniau Clwyd, a ddechreuwyd yn 1810 ar gyfer jiwbilî aur Siôr III ac a chwythwyd i lawr yn 1862"),
    "Kilns and chimneys at Porth Wen brickworks - geograph.org.uk - 1121394.jpg": ("Eric Jones", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0", "The three beehive kilns and chimneys of Porth Wen Brickworks, Llanbadrig, Ynys Môn", "Tair odyn gwch gwenyn a simneiau Gwaith Brics Porth Wen, Llanbadrig, Ynys Môn"),
    "Abergynolwyn nestling in the valley - geograph.org.uk - 1921533.jpg": ("John Firth", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0", "Abergynolwyn in the Dysynni valley, the village built in the 1860s for the men of Bryn Eglwys slate quarry", "Abergynolwyn yng nghwm Dysynni, y pentref a godwyd yn y 1860au i ddynion chwarel lechi Bryneglwys"),
    "Derelict pumping engine house, The British - geograph.org.uk - 7107401.jpg": ("M J Roscoe", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0", "The derelict Cornish pumping engine house of 1845 at the British, Abersychan, built by the British Iron Company to drain its mines (February 2022)", "Tŷ injan bwmpio Cernywaidd 1845 yn y British, Abersychan, a godwyd gan y British Iron Company i sychu ei byllau (Chwefror 2022)"),
    "The old church at Vaynor - geograph.org.uk - 3718571.jpg": ("Jeremy Bolwell", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0", "The tower of the old church of St Gwynno at Vaynor, the last fragment of the medieval parish church above the Taf Fechan", "Tŵr hen eglwys Sant Gwynno yn y Faenor, darn olaf yr eglwys blwyf ganoloesol uwchben Taf Fechan"),
    "Cwmorthin Terrace (Tai Llyn) - geograph.org.uk - 6937575.jpg": ("Brian Deegan", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0", "The ruined quarrymen's homes of Cwmorthin Terrace (Tai Llyn) beside Llyn Cwmorthin, above Tanygrisiau", "Adfeilion cartrefi'r chwarelwyr yn Rhes Cwmorthin (Tai Llyn) ger Llyn Cwmorthin, uwchben Tanygrisiau"),
    "Wireworks Bridge, Tintern - geograph.org.uk - 1945379.jpg": ("Philip Pankhurst", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0/", "The Wireworks Bridge over the Wye at Tintern, built in 1874–5 to carry the branch line to the Abbey Wireworks", "Pont y Gwaith Gwifrau dros afon Gwy yn Nhyndyrn, a godwyd yn 1874–5 i gario’r gangen reilffordd at Waith Gwifrau’r Abaty"),
    "St. Illtyd's church - geograph.org.uk - 677847.jpg": ("Graham Horn", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0/", "St Illtyd’s, the Old Church on the ridge above Llanhilleth, with the Carpenters’ Arms beside it", "Eglwys Sant Illtud, yr Hen Eglwys ar y grib uwchben Llanhiledd, gyda’r Carpenters’ Arms wrth ei hymyl"),
    "Confluence of the Rhonddas, Porth - geograph.org.uk - 2612325.jpg": ("Jaggery", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0/", "The Rhondda Fawr meets the Rhondda Fach beside Rheola Bridge in Porth, where Tynewydd Colliery stood", "Y Rhondda Fawr yn cwrdd â’r Rhondda Fach wrth Bont y Rheola yn y Porth, lle safai Glofa Tynewydd"),
    "Ice Tower, Dunraven Castle - geograph.org.uk - 2029862.jpg": ("Eirian Evans", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0/", "The ice tower in the walled garden at Dunraven Park, Southerndown: a banqueting room above an ice chamber", "Tŵr yr iâ yn yr ardd furiog ym Mharc Dwnrhefn, Southerndown: neuadd wledda uwchben siambr iâ"),
    "Albion Colliery, Cilfynydd, Wales circa 1894 - Glofa'r Albion, Cilfynydd, Cymru.jpg": ("Unknown author", "Public domain", "https://creativecommons.org/publicdomain/mark/1.0/", "The Albion Colliery at Cilfynydd, photographed about 1894, before the explosion of 23 June", "Glofa’r Albion yng Nghilfynydd, tua 1894, cyn tanchwa 23 Mehefin"),
    "Common Land, Halkyn Mountain - geograph.org.uk - 628000.jpg": ("Eirian Evans", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0/", "Common land on Halkyn Mountain, Flintshire, among the humps and hollows of the old lead workings", "Tir comin ar Fynydd Helygain, Sir y Fflint, ymhlith twmpathau a phantiau’r hen weithfeydd plwm"),
    "Disused lighthouse at Talacre - geograph.org.uk - 4308580.jpg": ("Gary Rogers", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0/", "The Point of Ayr lighthouse of 1776 on the sands at Talacre, at the mouth of the Dee", "Goleudy’r Parlwr Du o 1776 ar y tywod yn Nhalacre, yng ngheg afon Dyfrdwy"),
    "Plaque recording the site of Nine Mile Point Colliery Workmen's Institute, Cwmfelinfach - geograph.org.uk - 2836836.jpg": ("Jaggery", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0/", "Plaque marking the site of the Nine Mile Point Colliery Workmen’s Institute, Cwmfelinfach", "Plac yn nodi safle Neuadd y Gweithwyr Glofa Nine Mile Point, Cwmfelin-fach"),
    "Trees and Folly Tower - geograph.org.uk - 1997643.jpg": ("David Roberts", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0/", "The Folly Tower on the ridge above Pontypool, rebuilt by the people of the town and opened in 1994", "Tŵr y Ffoli ar y grib uwchben Pont-y-pŵl, a ailgodwyd gan bobl y dref ac a agorwyd yn 1994"),
    "A path through Cosmeston Medieval Village - geograph.org.uk - 3273508.jpg": ("Jaggery", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0/", "A path through the rebuilt village at Cosmeston, near Penarth, set in the year 1350", "Llwybr drwy’r pentref a ailgodwyd yn Cosmeston, ger Penarth, wedi’i osod yn y flwyddyn 1350"),
    "Capel Ffynnon Fair (St. Mary's Well Chapel) - geograph.org.uk - 1949437.jpg": ("Joseph Jones", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0/", "The ivy-grown gable of the ruined well chapel at Ffynnon Fair, Cefn Meiriadog, among the trees by the river Elwy", "Talcen eiddewog capel adfeiliedig y ffynnon yn Ffynnon Fair, Cefn Meiriadog, ymhlith y coed ar lan afon Elwy"),
    "Llanwonno Church - geograph.org.uk - 6743894.jpg": ("Alan Hughes", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0", "St Gwynno’s church, Llanwonno, on the hill between the Rhondda Fach and the Cynon, where Guto Nyth Brân and Glanffrwd are buried", "Eglwys Sant Gwynno, Llanwynno, ar y bryn rhwng y Rhondda Fach a Chwm Cynon, lle claddwyd Guto Nyth Brân a Glanffrwd"),
    "The Meadow Shaft at Minera Lead Mines Country Park, Wrexham, Cymru (Wales); 2022 25.jpg": ("Llywelyn2000", "CC BY-SA 4.0", "https://creativecommons.org/licenses/by-sa/4.0", "The restored Cornish engine house and chimney over Meadow Shaft, Minera Lead Mines", "Y tŷ injan Cernywaidd a’r simnai wedi’u hadfer uwchben Siafft y Meadow, Mwyngloddiau Plwm y Mwynglawdd"),
    "Round Tower at Nantyglo - geograph.org.uk - 3363256.jpg": ("Rude Health", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0/", "One of the two round towers built for Joseph Bailey at Nantyglo, about 1816", "Un o’r ddau dŵr crwn a godwyd i Joseph Bailey yn Nant-y-glo, tua 1816"),
    "Dolgarrog Dam Disaster Boulders - geograph.org.uk - 1442049.jpg": ("Richard Hoare", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0", "Boulders brought down by the flood of 1925 at Dolgarrog, with the slate plaque that tells the story", "Clogfeini a ddygwyd i lawr gan lif 1925 yn Nolgarrog, gyda’r plac llechen sy’n adrodd yr hanes"),
    "Kenfig Pool - geograph.org.uk - 3141848.jpg": ("David Lewis", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0/", "Kenfig Pool among the dunes of Kenfig National Nature Reserve", "Pwll Cynffig ymhlith twyni Gwarchodfa Natur Genedlaethol Cynffig"),
    "Nansi Richards, Telynores Maldwyn, playing the triple harp at the Art Festival, Bangor (1503900).jpg": ("Geoff Charles", "CC BY-SA 4.0", "https://creativecommons.org/licenses/by-sa/4.0", "Nansi Richards, Telynores Maldwyn, playing the triple harp at the Art Festival in Bangor, 1965", "Nansi Richards, Telynores Maldwyn, yn canu’r delyn deires yng Ngŵyl Gelf Bangor, 1965"),
    "Bedford Monument, Hafod Estate, near Cwmystwyth - geograph.org.uk - 8395162.jpg": ("Joseph French", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0", "The Bedford Monument at Hafod, the obelisk Thomas Johnes raised to his friend the Duke of Bedford above the Ystwyth valley", "Cofeb Bedford yn yr Hafod, yr obelisg a gododd Thomas Johnes i’w gyfaill Dug Bedford uwchben cwm Ystwyth"),
    "Bird's eye view of Nant Gwrtheyrn - geograph.org.uk - 6891513.jpg": ("Oliver Dixon", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0", "A bird's eye view of Nant Gwrtheyrn, the old quarry village of Porth y Nant above the sea under Yr Eifl", "Golwg o’r awyr ar Nant Gwrtheyrn, hen bentref chwarel Porth y Nant uwchben y môr dan yr Eifl"),
    "Trellech - Tump Terret Castle Mound - geograph.org.uk - 473817.jpg": ("Roy Parkhouse", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0/", "Tump Terret, the castle mound of the lost town of Trellech", "Tump Terret, tomen castell tref goll Tryleg"),
    # The Wealth of the West (src/lr_wealth_of_the_west.py): the Mold gold cape
    "Mold cape British Museum img01.jpg": ("Andreas Praefcke", "Public domain", "https://creativecommons.org/publicdomain/mark/1.0/",
           "The Mold gold cape, about 1900–1600 BC, beaten from a single ingot of gold, in the British Museum", "Mantell aur yr Wyddgrug, tua 1900–1600 CC, wedi’i churo o un ingot o aur, yn yr Amgueddfa Brydeinig"),
    "St Michael and All Angels, Cascob - geograph.org.uk - 3013906.jpg": ("Philip Pankhurst", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0/", "St Michael and All Angels, Cascob, on the eastern edge of Radnor Forest", "Eglwys Mihangel a’r Holl Angylion, Casgob, ar ymyl ddwyreiniol Fforest Clud"),
    "Capel Soar-y-Mynydd, Ceredigion (geograph 2407910).jpg": ("Roger D Kidd", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0/", "Capel Soar-y-Mynydd, the chapel of 1822 on the bank of the Camddwr above Tregaron", "Capel Soar-y-Mynydd, capel 1822 ar lan y Camddwr uwchlaw Tregaron"),
    "Maesyronnen Chapel above Glasbury - geograph.org.uk - 3124146.jpg": ("Jeremy Bolwell", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0/", "Maesyronnen above Glasbury: the chapel made from a longhouse’s cow-house about 1696, with the caretaker’s cottage at its end", "Maesyronnen uwchben y Clas-ar-Wy: y capel a wnaed o feudy hen dŷ hir tua 1696, a bwthyn y gofalwr yn ei ben"),
    # The four older finds of 8 December 2026 (src/lr_newport_ship.py, lr_langstone_hoard.py, lr_chariot_burial.py, lr_caerau_hillfort.py)
    "Newport ship.jpg": ("Owain", "CC BY-SA 3.0", "https://creativecommons.org/licenses/by-sa/3.0/",
           "The Newport Ship in the coffer dam on 8 September 2002, being recorded by the archaeologists", "Llong Casnewydd yn y coffor-argae ar 8 Medi 2002, yn cael ei chofnodi gan yr archaeolegwyr"),
    "Langstone Church - geograph.org.uk - 1449688.jpg": ("John Lord", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0/",
           "The church at Langstone, near the field where the Silures laid their bowls, strainer and tankard in the peat", "Yr eglwys yn Langstone, ger y cae lle gosododd y Silwriaid eu dysglau, eu hidlydd a’u tancard yn y mawn"),
    "Iron Age Europe Chariot Burials (28140777403).jpg": ("Gary Todd", "CC0", "https://creativecommons.org/publicdomain/zero/1.0/",
           "Iron Age chariot burials from mainland Europe, Neues Museum, Berlin", "Claddedigaethau cerbyd o Oes yr Haearn o dir mawr Ewrop, Neues Museum, Berlin"),
    "Caerau Fort and St. Mary's - geograph.org.uk - 2435273.jpg": ("Gareth James", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0/",
           "Caerau hillfort and the ruined church of St Mary, on the hill above Ely in west Cardiff", "Bryngaer Caerau ac adfail eglwys y Santes Fair, ar y bryn uwchben Trelái yng ngorllewin Caerdydd"),
    "Frongoch Internment Camp Memorial and field, Gwynedd 2026 05.jpg": ("Llywelyn2000", "CC BY-SA 4.0", "https://creativecommons.org/licenses/by-sa/4.0/",
           "The memorial and the camp field at Frongoch, near Bala, in 2026", "Y gofeb a chae’r gwersyll yn Frongoch, ger y Bala, yn 2026"),
    "Welsh Presbyterian Church, Princes Road, Liverpool (2).JPG": ("Rept0n1x", "CC BY-SA 3.0", "https://creativecommons.org/licenses/by-sa/3.0/",
           "The Welsh chapel on Princes Road, Toxteth, Liverpool", "Capel y Cymry yn Princes Road, Toxteth, Lerpwl"),
    "William Marshal, First Earl of Pembroke, in the Temple Church - geograph.org.uk - 8094569.jpg": ("Marathon", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0/",
           "The effigy of William Marshal, Earl of Pembroke, in the Temple Church, London", "Delw William Marshal, Iarll Penfro, yn Eglwys y Deml, Llundain"),
    "Llyfrgell Sant Deiniol and Gladstone's Library Hawarden Penarlâg 10.JPG": ("Llywelyn2000", "CC BY-SA 3.0", "https://creativecommons.org/licenses/by-sa/3.0/",
           "Gladstone’s Library, Hawarden, in its red sandstone", "Llyfrgell Gladstone, Penarlâg, yn ei thywodfaen coch"),
    "Christmas Truce 1914 IWM Q 50719.jpg": ("Harold Burge Robson, Imperial War Museums (Q 50719)", "Public domain", "https://creativecommons.org/publicdomain/mark/1.0/",
           "British and German soldiers together in no man’s land during the Christmas truce of 1914", "Milwyr Prydain a’r Almaen gyda’i gilydd yn nhir neb yn ystod cadoediad Nadolig 1914"),
    "The statue of Guto Nyth Bran aka Gruffydd Morgan. Mountain Ash, Rhondda Cynon Taf.jpg": ("Rosser1954", "CC BY 4.0", "https://creativecommons.org/licenses/by/4.0/",
           "The statue of Guto Nyth Brân in Mountain Ash, with a dog running beside him: the Nos Galan races finish beside it", "Cerflun Guto Nyth Brân yn Aberpennar, a chi yn rhedeg wrth ei ochr: wrth ei ymyl y mae rasys Nos Galan yn gorffen"),
    "Queen Street, Cardiff (4641724).jpg": ("Martin Ridley, National Library of Wales", "Public domain", "https://creativecommons.org/publicdomain/mark/1.0/",
           "Queen Street, Cardiff, about 1905", "Heol y Frenhines, Caerdydd, tua 1905"),
    "A Sunday morning chat with Sali Mali and Sam Tân on Y Maes - geograph.org.uk - 294937.jpg": ("Eric Jones", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0/",
           "Sam Tân and Sali Mali meet the children on Y Maes in Caernarfon", "Sam Tân a Sali Mali yn cwrdd â’r plant ar y Maes yng Nghaernarfon"),
    "Ffestiniog Railway at Tan-y-Bwlch - geograph.org.uk - 3451783.jpg": ("Gareth James", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0/",
           "The Ffestiniog Railway at Tan-y-Bwlch, one of the small railways of Merioneth that lie behind Ivor’s", "Rheilffordd Ffestiniog yn Nhan-y-Bwlch, un o reilffyrdd bach Meirionnydd sydd y tu ôl i un Ivor"),
    "“Dr Death Ray”‘s bungalow laboratory at Tor Clawdd - geograph.org.uk - 6045917.jpg": ("Alan Hughes", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0/",
           "Tor Clawdd in 2019: the bungalow that Harry Grindell Matthews built as his home and laboratory", "Tor Clawdd yn 2019: y byngalo a gododd Harry Grindell Matthews yn gartref ac yn labordy"),
    "How Green Was My Valley (1941 poster - Style A).jpg": ("Twentieth Century-Fox", "Public domain", "https://creativecommons.org/publicdomain/mark/1.0/",
           "The poster for How Green Was My Valley, 1941", "Poster How Green Was My Valley, 1941"),
    "Chapter House and Diocesan Centre, Brecon Cathedral (geograph 4250683).jpg": ("Philip Pankhurst", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0/",
           "The old Priory buildings beside Brecon Cathedral", "Hen adeiladau’r Priordy ger Eglwys Gadeiriol Aberhonddu"),
    "Griffith Observatory (18994825184).jpg": ("Steven Straiton", "CC BY 2.0", "https://creativecommons.org/licenses/by/2.0/",
           "Griffith Observatory, on its hill in Griffith Park, Los Angeles", "Arsyllfa Griffith, ar ei bryn ym Mharc Griffith, Los Angeles"),
    "Alpenglow on Snowy Star Dune and Crestone Peaks (31601451293).jpg": ("National Park Service, Patrick Myers", "Public domain", "https://creativecommons.org/publicdomain/mark/1.0/",
           "Snow on the Great Sand Dunes and the Sangre de Cristo mountains, Colorado, the country of Old Bill’s last journeys", "Eira ar y Twyni Tywod Mawr a mynyddoedd Sangre de Cristo, Colorado, bro teithiau olaf Old Bill"),
    "P.3. Swansea City Centre 2012.jpg": ("Numero007", "CC BY-SA 4.0", "https://creativecommons.org/licenses/by-sa/4.0/",
           "Swansea and its bay in 2012", "Abertawe a’i bae yn 2012"),
    "Fishguard Harbour.JPG": ("Tim A Lee", "Public domain", "https://creativecommons.org/publicdomain/mark/1.0/",
           "The old harbour at Fishguard", "Yr hen harbwr yn Abergwaun"),
    "Amgueddfa Genedlaethol Caerdydd.JPG": ("Ham II", "CC BY-SA 3.0", "https://creativecommons.org/licenses/by-sa/3.0/",
           "National Museum Cardiff", "Amgueddfa Genedlaethol Caerdydd"),
    "Lewis Merthyr Colliery.jpg": ("FruitMonkey", "CC BY-SA 3.0", "https://creativecommons.org/licenses/by-sa/3.0/",
           "The old Lewis Merthyr Colliery at Trehafod, now the Rhondda Heritage Park", "Hen Lofa Lewis Merthyr yn Nhrehafod, Parc Treftadaeth y Rhondda erbyn hyn"),
    "Llyn Gwynant (21892925581).jpg": ("Takver", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0/",
           "Llyn Gwynant, in Nant Gwynant, Eryri", "Llyn Gwynant, yn Nant Gwynant, Eryri"),
    "Prestatyn Overview.jpg": ("WelshOfWallStreet", "CC BY-SA 4.0", "https://creativecommons.org/licenses/by-sa/4.0/",
           "Prestatyn, between the hills and the sea", "Prestatyn, rhwng y bryniau a’r môr"),
    "Trolleybus in Castle Street, Cardiff in 1970 (geograph 7039145).jpg": ("Alan Murray-Rust", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0/",
           "A trolleybus in Castle Street, Cardiff, on 10 January 1970, the day before the last", "Bws troli yn Stryd y Castell, Caerdydd, ar 10 Ionawr 1970, y diwrnod cyn yr olaf"),
    "Three Cliffs Bay and Penmaen Burrows - geograph.org.uk - 1490096.jpg": ("Colin Smith", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0/",
           "Three Cliffs Bay, Gower", "Bae’r Tri Chlogwyn, Gwyr"),
    "Cemetery at Trealaw - geograph.org.uk - 6530608.jpg": ("Alan Hughes", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0/",
           "The cemetery at Trealaw, in the Rhondda", "Y fynwent yn Nhrealaw, yn y Rhondda"),
    "Glamorganshire Canal, Whitchurch, Cardiff - geograph.org.uk - 2691371.jpg": ("Gareth James", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0/",
           "The Glamorganshire Canal at Whitchurch, Cardiff", "Camlas Morgannwg yn yr Eglwys Newydd, Caerdydd"),
    "Royal Pier, Aberystwyth - geograph.org.uk - 6327486.jpg": ("habiloid", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0/",
           "The Royal Pier, Aberystwyth", "Y Pier Brenhinol, Aberystwyth"),
    "The Old Bridge, Pontypridd.jpg": ("Varitek", "CC BY-SA 3.0", "https://creativecommons.org/licenses/by-sa/3.0/",
           "The Old Bridge at Pontypridd", "Yr Hen Bont ym Mhontypridd"),
    "Monmouth - Monnow Bridge.jpg": ("Bob Crowther", "CC BY 2.0", "https://creativecommons.org/licenses/by/2.0/",
           "The Monnow Bridge at Monmouth", "Pont Mynwy yn Nhrefynwy"),
    "Central Machynlleth, June 2016.jpg": ("Celuici", "CC BY-SA 4.0", "https://creativecommons.org/licenses/by-sa/4.0/",
           "The middle of Machynlleth in 2016", "Canol Machynlleth yn 2016"),
    "Canolfan S4C Yr Egin (cropped).jpg": ("Rhodri ap Dyfrig", "CC BY-SA 4.0", "https://creativecommons.org/licenses/by-sa/4.0/",
           "Yr Egin, Carmarthen, the home of S4C", "Yr Egin, Caerfyrddin, cartref S4C"),
    "Coedydd ac Ogofâu Elwy a Meirchion SSSI ger Llanelwy (St Asaph) 12.jpg": ("Llywelyn2000", "CC BY-SA 4.0", "https://creativecommons.org/licenses/by-sa/4.0/",
           "The caves and woods of the Elwy valley, near St Asaph", "Ogofâu a choed dyffryn Elwy, ger Llanelwy"),
    "Bayeux Tapestry William.jpg": ("Bayeux Tapestry; photograph by Myrabella", "Public domain", "https://creativecommons.org/publicdomain/mark/1.0/",
           "William of Normandy in the Bayeux Tapestry", "Gwilym o Normandi ym Mrodwaith Bayeux"),
    "Immigrant Landing Station, N.Y. LCCN97502077.jpg": ("A. Loeffler, Library of Congress", "Public domain", "https://creativecommons.org/publicdomain/mark/1.0/",
           "The immigrant landing station on Ellis Island, New York, in 1905", "Yr orsaf lanio i ymfudwyr ar Ynys Ellis, Efrog Newydd, yn 1905"),
    "Mr Ifor Williams, y saer o Cynwyd ger Corwen a'i weithwyr yn chwarae dartiau amser cinio (1477940).jpg": ("Geoff Charles, National Library of Wales", "CC BY-SA 4.0", "https://creativecommons.org/licenses/by-sa/4.0/",
           "Workmen playing darts in their dinner hour at Cynwyd, near Corwen, in 1964", "Gweithwyr yn chwarae dartiau yn eu hawr ginio yng Nghynwyd, ger Corwen, yn 1964"),
    "Rhayader centre.jpg": ("Velela", "Public domain", "https://creativecommons.org/publicdomain/mark/1.0/",
           "The centre of Rhayader", "Canol Rhaeadr Gwy"),
    "Penmaenmawr & Foel Lus - geograph.org.uk - 3153833.jpg": ("Ceri Thomas", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0/",
           "Penmaenmawr and Foel Lus", "Penmaenmawr a’r Foel Lus"),
    "PowisCastle.jpg": ("Alexander Forst-Rakoczy", "CC BY-SA 2.0 AT", "https://creativecommons.org/licenses/by-sa/2.0/at/deed.en",
           "Powis Castle, near Welshpool", "Castell Powys, ger y Trallwng"),
    "Aberbargoed, Commercial Street.jpg": ("Robin Drayton", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0/",
           "Commercial Street, Aberbargoed", "Commercial Street, Aberbargod"),
    "Guest Memorial Library, Dowlais, Merthyr Tydfil - Wide.jpg": ("Varitek", "CC BY-SA 3.0", "https://creativecommons.org/licenses/by-sa/3.0/",
           "The Guest Memorial Library, Dowlais", "Llyfrgell Goffa Guest, Dowlais"),
    "Rhyl Lifeboat Memorial - geograph.org.uk - 4890523.jpg": ("Gerald England", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0/",
           "The lifeboat memorial at Rhyl", "Cofeb y bad achub yn y Rhyl"),
    "Rhyl Clock Tower - geograph.org.uk - 4958739.jpg": ("Jeff Buck", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0/",
           "The Clock Tower at Rhyl", "Tŵr y Cloc yn y Rhyl"),
    "The Berwyns from Foel Cwm Sian Llwyd - geograph.org.uk - 647905.jpg": ("Bill Rowley", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0/",
           "The Berwyn mountains from Foel Cwm Siân Llwyd", "Mynyddoedd y Berwyn o Foel Cwm Siân Llwyd"),
    "St Dogwells Church - geograph.org.uk - 3733447.jpg": ("Dylan Moore", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0/",
           "The church at St Dogwells, Pembrokeshire", "Eglwys Llantydewi, Sir Benfro"),
    "Stone Circle, Kerry Ridgeway - geograph.org.uk - 3382272.jpg": ("Chris Andrews", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0/",
           "The stone circle on the Kerry Ridgeway", "Y cylch cerrig ar Gefnffordd Ceri"),
    "Amlwch Port From The Headland - geograph.org.uk - 1436555.jpg": ("Whatlep", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0/",
           "Amlwch Port from the headland", "Porth Amlwch o’r penrhyn"),
    "Castle Square, Haverfordwest.jpg": ("Richard Kelly", "CC BY-SA 4.0", "https://creativecommons.org/licenses/by-sa/4.0/",
           "Castle Square, Haverfordwest", "Sgwâr y Castell, Hwlffordd"),
    "Wreckage of Vickers Wellington B.III -BK309 JN-N- (42397998030).jpg": ("Alan Wilson", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0/",
           "The wreck of Ken Rees’s Wellington, in the museum at Sola, Norway", "Gweddillion Wellington Ken Rees, yn yr amgueddfa yn Sola, Norwy"),
    "Hen Neuadd y Dref Merthyr.jpg": ("Robin Drayton", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0/",
           "The old Town Hall, Merthyr Tydfil", "Hen Neuadd y Dref, Merthyr Tudful"),
    "Aberystwyth University Old College 02.jpg": ("Jopparn", "CC BY-SA 4.0", "https://creativecommons.org/licenses/by-sa/4.0/",
           "The Old College, Aberystwyth", "Yr Hen Goleg, Aberystwyth"),
    "Amundsen-scott-south pole station 2007.jpg": ("Bill Spindler, U.S. Antarctic Program, National Science Foundation", "Public domain", "https://creativecommons.org/publicdomain/mark/1.0/",
           "The South Pole, with its marker and flags", "Pegwn y De, â’i nod a’i faneri"),
    "Caerphilly aerial.jpg": ("Cadw", "OGL v1.0", "https://www.nationalarchives.gov.uk/doc/open-government-licence/version/1/",
           "Caerphilly from the air", "Caerffili o’r awyr"),
    "Big Pit, Blaenavon - geograph.org.uk - 2872479.jpg": ("Chris Andrews", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0/",
           "Big Pit, Blaenavon", "Pwll Mawr, Blaenafon"),
    "Pontcysyllte Aqueduct from the south end.jpg": ("DeFacto", "CC BY-SA 4.0", "https://creativecommons.org/licenses/by-sa/4.0/",
           "The Pontcysyllte Aqueduct from its south end", "Traphont Ddŵr Pontcysyllte o’r pen deheuol"),
    "The official programme. New Zealand v Wales. Cardiff Arms Park, December 16th, 1905. Printed and published by Rees' Electric Press, Plymouth Street, Cardiff, in conjunction with the Welsh Football (21311280700).jpg": ("National Library of New Zealand", "No known copyright restrictions", "https://www.flickr.com/commons/usage/",
           "The official programme for New Zealand v Wales, 16 December 1905", "Rhaglen swyddogol Seland Newydd v Cymru, 16 Rhagfyr 1905"),
    "Grade II listed Llanelli Town Hall (geograph 3054862).jpg": ("Jaggery", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0/",
           "Llanelli Town Hall", "Neuadd y Dref, Llanelli"),
    "Maindy Pool & Cycle Track.jpg": ("Seth Whales", "Public domain", "https://creativecommons.org/publicdomain/mark/1.0/",
           "Maindy, Cardiff, where Joe Erskine won the title", "Maendy, Caerdydd, lle enillodd Joe Erskine y teitl"),
    "Mary Quant (1966).jpg": ("Jack de Nijs for Anefo", "CC0", "https://creativecommons.org/publicdomain/zero/1.0/",
           "Mary Quant in 1966", "Mary Quant yn 1966"),
    "Chaz Riding Daytona 2008.jpg": ("David Pettit", "CC BY-SA 3.0", "https://creativecommons.org/licenses/by-sa/3.0/",
           "Chaz Davies riding at Daytona in 2008", "Chaz Davies yn rasio yn Daytona yn 2008"),
    "Hafod House (1131119).jpg": ("J. C. Stadler after John Smith", "CC0", "https://creativecommons.org/publicdomain/zero/1.0/",
           "Hafod, near Cwmystwyth, in 1809", "Yr Hafod, ger Cwmystwyth, yn 1809"),
    "Ruins of Usk Castle - geograph.org.uk - 1426120.jpg": ("Pauline Eccles", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0/",
           "The ruins of Usk Castle", "Adfeilion Castell Brynbuga"),
    "Brynmawr market square - geograph.org.uk - 688053.jpg": ("andy dolman", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0/",
           "The market square, Brynmawr", "Sgwâr y farchnad, Bryn-mawr"),
    "Margam Sands and Port Talbot Steelworks - geograph.org.uk - 2313915.jpg": ("Gareth James", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0/",
           "Margam Sands, Port Talbot", "Traeth Margam, Port Talbot"),
    "Grays Colliery, Abertillery (4641438).jpg": ("Martin Ridley, National Library of Wales", "Public domain", "https://creativecommons.org/publicdomain/mark/1.0/",
           "Grays Colliery, Abertillery", "Glofa Grays, Abertyleri"),
    "Dyserth - geograph.org.uk - 5767053.jpg": ("Stephen McKay", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0/",
           "The village of Dyserth, near Rhyl", "Pentref Diserth, ger y Rhyl"),
    "Resurgam II sketch.jpg": ("George Garrett", "Public domain", "https://creativecommons.org/publicdomain/mark/1.0/",
           "George Garrett’s early pencil sketch for the submarine Resurgam", "Braslun pensil cynnar George Garrett ar gyfer llong danfor y Resurgam"),
    "Grand Theatre - geograph.org.uk - 1485009.jpg": ("Colin Smith", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0/",
           "The Grand Theatre, Swansea", "Theatr y Grand, Abertawe"),
    "Denbigh Library (geograph 4696820).jpg": ("Jeff Buck", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0/",
           "The old hall in the middle of Denbigh, now the library", "Yr hen neuadd yng nghanol Dinbych, y llyfrgell erbyn hyn"),
    "Window - Lancaster Dropping Window.jpg": ("Royal Air Force official photographer", "Public domain", "https://creativecommons.org/publicdomain/mark/1.0/",
           "A Lancaster dropping ‘Window’ in March 1945. The strips of foil make the pale cloud on the left", "Lancaster yn gollwng ‘Window’ ym mis Mawrth 1945. Y stribedi ffoil yw’r cwmwl golau ar y chwith"),
    "John_Parry,_harpist.jpeg": ("William Parry", "Public domain", "https://creativecommons.org/publicdomain/mark/1.0/",
           "John Parry, Parri Ddall, the blind harper, painted by his son William Parry", "John Parry, Parri Ddall, y telynor dall, gan ei fab William Parry"),
    "Y Gop (Bryn y Saethau), Trelawnyd, Bryniau Clwyd, Sir y Fflint - Gop Hill, Trelawnyd, Flintshire, Moelydd Clwyd (Clwydian Hills), Wales 21.png": ("Llywelyn2000", "CC BY-SA 4.0", "https://creativecommons.org/licenses/by-sa/4.0/",
           "The Gop above Trelawnyd from the air, July 2023, with the cave mouth in the white rock below the cairn", "Y Gop uwchben Trelawnyd o’r awyr, Gorffennaf 2023, a cheg yr ogof yn y graig wen islaw’r garnedd"),
    "BALLINGER(1896) p049 CARDIFF DOCKS, 1894.jpg": ("From John Ballinger, Cardiff, 1896", "Public domain", "https://creativecommons.org/publicdomain/mark/1.0/",
           "The Cardiff docks in 1894", "Dociau Caerdydd yn 1894"),
    "George Childs Dowlais Ironworks 1840.jpg": ("George Childs", "Public domain", "https://creativecommons.org/publicdomain/mark/1.0/",
           "The Dowlais ironworks, above Merthyr Tydfil, painted by George Childs in 1840", "Gwaith haearn Dowlais, uwchlaw Merthyr Tudful, gan George Childs yn 1840"),
    "Fred Keenor statue.jpg": ("Jon Candy", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0/",
           "The statue of Fred Keenor with the FA Cup, outside the Cardiff City Stadium", "Cerflun Fred Keenor â Chwpan yr FA, y tu allan i Stadiwm Dinas Caerdydd"),
    "Suspension bridge over the Menai at Bangor Ferry.jpeg": ("Smith and Greaves", "Public domain", "https://creativecommons.org/publicdomain/mark/1.0/",
           "The suspension bridge over the Menai at Bangor Ferry, in a print of about 1830", "Y bont grog dros y Fenai ger Bangor, mewn print o tua 1830"),
    "Clyro Court (1293400).jpg": ("Percy Benzie Abery", "CC0", "https://creativecommons.org/publicdomain/zero/1.0/",
           "Clyro Court in an old photograph by Percy Benzie Abery", "Clyro Court mewn hen ffotograff gan Percy Benzie Abery"),
    "St. Maelrhys, Llanfaelrhys (20267288491).jpg": ("grassrootsgroundswell", "CC BY 2.0", "https://creativecommons.org/licenses/by/2.0/",
           "The church of Saint Maelrhys at Llanfaelrhys, with its bell", "Eglwys Sant Maelrhys yn Llanfaelrhys, a’i chloch"),
    "Steps to the Beach at Towyn - geograph.org.uk - 4000806.jpg": ("Jeff Buck", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0/",
           "Steps to the beach at Towyn, through the bank of rock that guards the shore", "Grisiau i’r traeth yn Nhywyn, drwy’r clawdd o greigiau sy’n gwarchod y lan"),
    "Maldon Main Street 001.JPG": ("Mattinbgn", "CC BY 3.0", "https://creativecommons.org/licenses/by/3.0/",
           "The main street of Maldon, Victoria, the town where Joseph Jenkins worked for nearly ten years", "Prif stryd Maldon, Victoria, y dref lle bu Joseph Jenkins yn gweithio am bron i ddeng mlynedd"),
    "Rampart remains of iron age fort, St Davids Head - geograph.org.uk - 1529729.jpg": ("Andy F", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0/",
           "The rocks of St Davids Head, with the stones of the old rampart", "Creigiau Penmaen Dewi, a cherrig yr hen ragfur"),
    "Flag of Saint David.svg": ("Stemonitis", "Public domain", "https://creativecommons.org/publicdomain/mark/1.0/",
           "The flag of St David, a gold cross on black", "Baner Dewi Sant, croes aur ar ddu"),
    "(John Godfrey) Parry Thomas (sur Thomas spéciale, Babs) (CNews) - btv1b531555176.jpg": ("Agence Rol, Bibliothèque nationale de France", "Public domain", "https://creativecommons.org/publicdomain/mark/1.0/",
           "Parry Thomas at the wheel of Babs", "Parry Thomas wrth lyw Babs"),
    "Connahs Quay Bridge.jpg": ("Workshopboy", "CC BY-SA 4.0", "https://creativecommons.org/licenses/by-sa/4.0/",
           "The Flintshire Bridge over the Dee at dusk, with the lights of its tower in the water", "Pont Sir y Fflint dros afon Dyfrdwy fin nos, a goleuadau ei thŵr yn y dŵr"),
    "The main street, Sigingstone - geograph.org.uk - 2238405.jpg": ("John Lord", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0/",
           "The main street of Sigingstone, the village beside the field where the aeroplane came down", "Prif stryd Tresigin, y pentref wrth ymyl y cae lle daeth yr awyren i lawr"),
    "Simnel cake (13966418899).jpg": ("James Petts", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0/",
           "A simnel cake of today, with its marzipan, the cake of Mothering Sunday", "Teisen simnel heddiw, a’i marsipán, teisen Sul y Mamau"),
    "De Amerikaanse komiek Harold Lloyd (1893-1971) in een beroemde scène uit zijn film Safety Last, SFA002014420.jpg": ("Spaarnestad Photo", "Public domain", "https://creativecommons.org/publicdomain/mark/1.0/",
           "Harold Lloyd on the hands of the clock in Safety Last!, 1923", "Harold Lloyd ar fysedd y cloc yn Safety Last!, 1923"),
    "HMS Turbulent.jpg": ("Royal Navy official photographer, Imperial War Museums", "Public domain", "https://creativecommons.org/publicdomain/mark/1.0/",
           "HMS Turbulent, the submarine on the outside, moored up during the war", "HMS Turbulent, y llong danfor ar yr ochr allan, wrth ei hangorfa adeg y rhyfel"),
    "Cardiff Blitz memorial, Cathays Cemetery, May 2020.jpg": ("No Swan So Fine", "CC BY-SA 4.0", "https://creativecommons.org/licenses/by-sa/4.0/",
           "The Cardiff Blitz memorial in Cathays Cemetery, a white marble book of names", "Cofeb Blitz Caerdydd ym Mynwent Cathays, llyfr o enwau mewn marmor gwyn"),
    "Port Talbot Steelworks, Luftbild.jpg": ("Clint Budd", "CC BY 2.0", "https://creativecommons.org/licenses/by/2.0/",
           "The steelworks at Port Talbot from the air, in a later year", "Gwaith dur Port Talbot o’r awyr, mewn blwyddyn ddiweddarach"),
    "St Tyfrydog Church in Llandyfrydog - geograph.org.uk - 193473.jpg": ("Nigel Williams", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0/",
           "St Tyfrydog’s Church at Llandyfrydog, Anglesey", "Eglwys Sant Tyfrydog yn Llandyfrydog, Ynys Môn"),
    "Ring-Tailed Lemur eating.jpg": ("Chris_huh", "CC BY-SA 3.0", "https://creativecommons.org/licenses/by-sa/3.0/",
           "A ring-tailed lemur at Bristol Zoo in 2006. Dotty, the ring-tailed lemur of Animal Magic, was Johnny Morris’s companion on the programme", "Lemwr cynffon-gylchog yn Sw Bryste yn 2006. Dotty, lemwr cynffon-gylchog Animal Magic, oedd cydymaith Johnny Morris ar y rhaglen"),
    "Dan yr Ogof caves (9085).jpg": ("Nilfanion", "CC BY-SA 4.0", "https://creativecommons.org/licenses/by-sa/4.0/",
           "The figure of a cave diver at the water’s edge in the show caves of Dan yr Ogof", "Ffigur deifiwr ogofâu ar lan y dŵr yn ogofâu arddangos Dan yr Ogof"),
    "Hendre'r ywydd open hearth.jpg": ("Sionk", "CC BY-SA 4.0", "https://creativecommons.org/licenses/by-sa/4.0/",
           "The open hearth of Hendre’r-ywydd Uchaf, a farmhouse from the Vale of Clwyd now at St Fagans", "Aelwyd agored Hendre’r-ywydd Uchaf, ffermdy o Ddyffryn Clwyd sydd bellach yn Sain Ffagan"),
    # Welsh food and Welsh recipes, 24 December 2026 (src/lr_welsh_food.py, src/lr_welsh_recipes.py)
    "Welsh cakes on a bake stone.jpg": ("Vouliagmeni", "CC BY-SA 4.0", "https://creativecommons.org/licenses/by-sa/4.0/",
           "Welsh cakes on the bakestone", "Pice ar y maen"),
    "Bara Brith (3320696816).jpg": ("zingyyellow...!", "CC BY 2.0", "https://creativecommons.org/licenses/by/2.0/",
           "Bara brith, sliced for tea", "Bara brith, wedi’i sleisio at y te"),
    # Goose blood tart, 26 December 2026 (src/lr_goose_blood_tart.py)
    "BrEcOnBUFFpair.jpg": ("Breconbuffbreeder", "CC BY-SA 4.0", "https://creativecommons.org/licenses/by-sa/4.0/",
           "A goose and gander of the Brecon Buff, Wales’s own breed", "Gŵydd a chlacwydd o frid Brycheiniog, y Brecon Buff, brid Cymru ei hun"),
    # The seven discoveries of 22 December 2026 (src/lr_rossett_villa.py and the six beside it, all built with src/lrkit.py)
    "Pulford Brook - geograph.org.uk - 4273300.jpg": ("Dave Dunford", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0/",
           "Pulford Brook, beside the Roman villa at Rossett", "Nant Pulford, wrth y fila Rufeinig yn yr Orsedd"),
    "Inlaid Wirral type Roman Brooch (FindID 250541).jpg": ("The Portable Antiquities Scheme, Sarah Pevely", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0/",
           "A brooch of the Wirral type, with blue and yellow enamel still bright in its panels: one of this kind was found at Mancot", "Tlws o deip Cilgwri, a’r enamel glas a melyn yn dal yn llachar yn ei baneli: cafwyd un o’r math hwn ym Mancot"),
    "Ingot3.jpg": ("Furius", "CC0", "https://creativecommons.org/publicdomain/zero/1.0/",
           "A Roman pig of lead in the Grosvenor Museum, Chester, cast in AD 74 from the ores of the Deceangli of north-east Wales: the Ceredigion pigs are thirteen years younger", "Mochyn plwm Rhufeinig yn Amgueddfa Grosvenor, Caer, a gastiwyd yn 74 OC o fwynau’r Deceangli yng ngogledd-ddwyrain Cymru: mae moch Ceredigion dair blynedd ar ddeg yn iau"),
    "Bute docks, Cardiff.jpeg": ("Unknown artist", "Public domain", "https://creativecommons.org/publicdomain/mark/1.0/",
        "Ships at the quay in the Bute Docks, Cardiff, in 1853, a few years before William Hall came to the town",
        "Llongau wrth y cei yn Nociau Bute, Caerdydd, yn 1853, ychydig flynyddoedd cyn i William Hall ddod i’r dref"),
    "Llangorse lake from Cockit Hill - geograph.org.uk - 2779046.jpg": ("Chris Andrews", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0/",
        "The royal estate of Llangors in one view, from Cockit Hill: the lake, its fields, and Bannau Brycheiniog behind",
        "Ystad frenhinol Llan-gors mewn un olygfa, o Cockit Hill: y llyn, ei gaeau, a Bannau Brycheiniog y tu ôl"),
    "Radyr Weir on the River Taff - geograph.org.uk - 7888213.jpg": ("Alan Hughes", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0/",
        "Radyr weir on the Taff: in 1705 men were brought to court for taking salmon in this parish",
        "Cored Radur ar afon Taf: yn 1705 dygwyd dynion i’r llys am ddal eogiaid yn y plwyf hwn"),
    "Casa del Administrador de la Fundición de Guayacán - panoramio.jpg": ("Seba Flores", "CC BY-SA 3.0", "https://creativecommons.org/licenses/by-sa/3.0/",
        "The administrator’s house of the Guayacán copper works, now a national monument of Chile",
        "Tŷ gweinyddwr gwaith copr Guayacán, sydd bellach yn heneb genedlaethol yn Chile"),
    "Goodwick Harbour and East Breakwater - geograph.org.uk - 2651630.jpg": ("Stuart Logan", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0/",
           "Goodwick harbour and its breakwater today, built long after the little ship was lost", "Harbwr Wdig a’i forglawdd heddiw, a godwyd ymhell ar ôl colli’r llong fach"),
    "Remains of Royal Fishing Weir - geograph.org.uk - 7439888.jpg": ("Kevin Waterhouse", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0/",
           "The remains of the Rhos Fynach weir at low tide, the great neighbour of the Llanddulas trap", "Gweddillion cored Rhos Fynach ar drai, cymydog mawr cored Llanddulas"),
    "Fonmon Castle - geograph.org.uk - 6834221.jpg": ("Gareth James", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0/",
           "Fonmon Castle: the cemetery lies on its land to the west, and is some six centuries older than its walls", "Castell Ffwl-y-mwn: mae’r fynwent ar ei dir i’r gorllewin, ac yn rhyw chwe chanrif yn hŷn na’i furiau"),
    "Llantysilio Mountain View - geograph.org.uk - 3049980.jpg": ("Glynn Burhouse", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0/",
           "Llantysilio Mountain, on whose lower slopes the ring cairn was built four thousand years ago", "Mynydd Llandysilio, y codwyd y garnedd gylch ar ei lethrau isaf bedair mil o flynyddoedd yn ôl"),
    # The Ann Francis (src/lr_ann_francis.py): Margam Sands, where she was wrecked in 1583
    "Margam Sands at low tide - geograph.org.uk - 2313864.jpg": ("Gareth James", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0/",
           "Margam Sands at low tide, where the Ann Francis was wrecked on 28 December 1583", "Traeth Margam ar drai, lle drylliwyd yr Ann Francis ar 28 Rhagfyr 1583"),
    "Rhayader station with local Mid-Wales line train geograph-2540449-by-Ben-Brooksbank.jpg": ("Ben Brooksbank", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0/", "A local train for Moat Lane at Rhayader station on the Mid-Wales line, 29 August 1949", "Trên lleol i Moat Lane yng ngorsaf Rhaeadr Gwy ar lein Canolbarth Cymru, 29 Awst 1949"),
    # The Kites That Never Left (src/lr_red_kites.py): feeding time at Gigrin Farm
    "Red kite feeding time, Gigrin Farm, Rhayader - geograph.org.uk - 3014572.jpg": ("Jaggery (Geograph)", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0/",
           "Red kites gathering at feeding time, Gigrin Farm, Rhayader", "Barcutiaid yn heidio adeg bwydo, Fferm Gigrin, Rhaeadr Gwy"),
    # The Brecon Forest Tramroad (src/lr_forest_tramroad.py): the Nant Cae bridge abutments
    "Brecon Forest Tramroad - geograph.org.uk - 612899.jpg": ("Alan Bowring", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0/",
           "The stone abutments of an 1820s tramroad bridge over the Nant Cae, below Fan Gyhirych, on the Brecon Forest Tramroad",
           "Ategweithiau carreg pont dramffordd o’r 1820au dros Nant Cae, o dan Fan Gyhirych, ar Dramffordd Fforest Brycheiniog"),
    # Royal court pages (7 Dec 2026, src/place_long_palace_*.py)
    'Castell Prysor (1130218).jpg': ('National Library of Wales', 'CC0', 'https://creativecommons.org/publicdomain/zero/1.0/',
           "Castell Prysor, the princes' mountain court in Cwm Prysor, in an engraving of about 1784",
           'Castell Prysor, llys mynydd y tywysogion yng Nghwm Prysor, mewn engrafiad o tua 1784'),
    'Castell y Rhodwydd - geograph.org.uk - 127753.jpg': ('Eirian Evans, Geograph', 'CC BY-SA 2.0', 'https://creativecommons.org/licenses/by-sa/2.0/',
           'Tomen y Rhodwydd in Iâl, the great mound Owain Gwynedd raised in 1149 to hold the pass from the Vale of Clwyd.',
           'Tomen y Rhodwydd yn Iâl, y domen fawr a gododd Owain Gwynedd yn 1149 i ddal y bwlch o Ddyffryn Clwyd.'),
    'Eleanor de Montfort effigy, St Mary & Nicholas Beaumaris, formerly thought to be of Joan.jpg': ('Tipcake', 'CC0', 'https://creativecommons.org/publicdomain/zero/1.0/',
           "The carved stone lid in Beaumaris church, long known as Siwan's and now thought to show Eleanor; both princesses were buried at Llan-faes.",
           'Y caead carreg cerfiedig yn eglwys Biwmares, a elwid ers tro yn eiddo Siwan ac y credir bellach ei fod yn dangos Elinor; claddwyd y ddwy dywysoges yn Llan-faes.'),
    '25500 Harlech Castle, inner ward, granary Harlech 20240530 0046.jpg': ('Tilman2007', 'CC BY-SA 4.0', 'https://creativecommons.org/licenses/by-sa/4.0/',
           "The south side of Harlech's inner ward: beside the granary stood the room that may be the hall brought from Ystumgwern.",
           "Ochr ddeheuol ward fewnol Harlech: wrth ymyl yr ysgubor safai'r ystafell a all fod y neuadd a ddaeth o Ystumgwern."),
    'Bryn Euryn, 1795.jpg': ('John Ingleby, National Library of Wales', 'Public domain', 'https://creativecommons.org/publicdomain/mark/1.0/',
           'Bryn Euryn above Rhos-on-Sea, painted by John Ingleby in 1795',
           "Bryn Euryn uwchben Llandrillo-yn-Rhos, wedi'i baentio gan John Ingleby yn 1795"),
    'Bryngaer Dinorben hill fort inner bank 1922 (Section 20) workman by spoil.png': ('Unknown, via Internet Archaeology', 'Public domain', 'https://creativecommons.org/publicdomain/mark/1.0/',
           'Digging through the great inner bank of Dinorben hill fort in 1922',
           'Cloddio drwy glawdd mewnol mawr bryngaer Dinorben yn 1922'),
    'Llanbedrgoch Viking weights.jpg': ('Portable Antiquities Scheme', 'CC BY 2.0', 'https://creativecommons.org/licenses/by/2.0/',
           'Lead weights of the Viking age found at Llanbedrgoch, used to weigh silver in trade.',
           'Pwysau plwm o oes y Llychlynwyr a gafwyd yn Llanbedr-goch, i bwyso arian wrth fasnachu.'),
    'Tower of the Church of St Gwendoline, Talgarth - geograph.org.uk - 3294893.jpg': ('Jaggery, Geograph', 'CC BY-SA 2.0', 'https://creativecommons.org/licenses/by-sa/2.0/',
           "The tower of St Gwendoline's Church, Talgarth, the church of Gwen, daughter of Brychan.",
           'Tŵr eglwys y Santes Gwen, Talgarth, eglwys Gwen ferch Brychan.'),
    # Llys Nefyn (src/place_long_palace_llys_nefyn.py): the watch tower on the court mound
    "Old watch tower, Nefyn - geograph.org.uk - 5555932.jpg": ("Gordon Hatton, Geograph", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0/",
           "The old watch tower on the mound of Llys Nefyn, in the middle of Nefyn",
           "Yr hen dŵr gwylio ar domen Llys Nefyn, yng nghanol Nefyn"),
    # Glyndyfrdwy (src/place_long_palace_glyndyfrdwy.py): Owain Glyndŵr's Mount
    "Owain Glyndwr's Mount from the A5 road - geograph.org.uk - 1862225.jpg": ("Jeremy Bolwell, Geograph", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0/",
           "Owain Glyndŵr’s Mount at Glyndyfrdwy, seen from the A5 road in the Dee valley",
           "Mwnt Owain Glyndŵr yng Nglyndyfrdwy, o’r A5 yn nyffryn Dyfrdwy"),
    # Erwood (src/lr_erwood.py): the old bridge over the Wye, 1920s
    "Old Erwood bridge (1293353).jpg": ("Percy Benzie Abery, National Library of Wales", "CC0", "https://creativecommons.org/publicdomain/zero/1.0/",
           "The old bridge over the Wye at Erwood, photographed by P. B. Abery of Builth Wells in the 1920s",
           "Yr hen bont dros afon Gwy yn Erwyd, a dynnwyd gan P. B. Abery o Lanfair-ym-Muallt yn y 1920au"),
    # Abergwesyn (src/lr_abergwesyn.py): the yews of St Michael's
    "Ancient Yews at Abergwesyn. - geograph.org.uk - 569973.jpg": ("Simon Leatherdale", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0/",
           "The ancient yews in the churchyard of St Michael’s, Llanfihangel Abergwesyn, where the church was pulled down in 1964",
           "Yr hen goed yw ym mynwent eglwys Mihangel, Llanfihangel Abergwesyn, lle tynnwyd yr eglwys i lawr yn 1964"),
    # Llanafan Fawr (src/lr_llanafan.py): the ancient yew
    "The Ancient Yew in Llanafan - Fawr Churchyard - geograph.org.uk - 4535871.jpg": ("Paul Wood", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0",
           "The ancient yew in the churchyard of Saint Afan at Llanafan Fawr", "Yr ywen hynafol ym mynwent Afan Sant yn Llanafan Fawr"),
    # Llanwrtyd Wells (src/lr_llanwrtyd.py): Pont Rhyd-y-fferau over the Irfon
    "Across Pont rhyd-y-fferau, Llanwrtyd Wells - geograph.org.uk - 3163966.jpg": ("Jaggery", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0",
           "Pont Rhyd-y-fferau over the Irfon, the bridge where the spa visitors gathered",
           "Pont Rhyd-y-fferau dros yr Irfon, y bont lle ymgasglai ymwelwyr y sba"),
    # When the Valleys Went to the Wells (src/lr_valleys_wells.py): Rock Park, Llandrindod, 1920s
    "A gathering of people at the Rock Park Pump House, Llandrindod (3467154343).jpg": ("P. B. Abery, National Library of Wales", "CC0", "https://creativecommons.org/publicdomain/zero/1.0/",
           "Visitors gathered at the Pump House in Rock Park, Llandrindod Wells, in the 1920s",
           "Ymwelwyr wedi ymgasglu wrth y Pump House yn Rock Park, Llandrindod, yn yr 1920au"),
    # Welsh Journals pages of 8 Dec 2026 (src/lr_hiring_fairs.py, lr_brecknock_agricultural_society.py)
    "Old Market Hall, Llanidloes, Powys.jpg": ("Rosser1954", "CC BY-SA 4.0", "https://creativecommons.org/licenses/by-sa/4.0",
           "The Old Market Hall in the middle of Llanidloes",
           "Yr Hen Neuadd Farchnad yng nghanol Llanidloes"),
    "Brecknockshire Shire Hall, Brecon.jpg": ("Peterjamesb", "CC BY-SA 4.0", "https://creativecommons.org/licenses/by-sa/4.0",
           "The Shire Hall at Brecon, built in 1842, in the county town where the Brecknockshire Agricultural Society was founded in 1755",
           "Neuadd y Sir yn Aberhonddu, a godwyd yn 1842, yn nhref y sir lle sefydlwyd Cymdeithas Amaethyddol Sir Frycheiniog yn 1755"),
    # Welsh Journals pages of 7 Dec 2026 (src/lr_radnorshire_cymraeg.py, lr_bleddyn_ap_maenarch.py, lr_llywel_stone.py)
    "Elan Valley - Claerwen Reservoir (21488887423).jpg": ("Amanda Slater", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0",
           "A dam of the Elan Valley, in the old parish of Cwmdeuddwr, the last Cymraeg-speaking hill country of Radnorshire",
           "Un o argaeau Cwm Elan, ym mhlwyf Cwmdeuddwr, bro Gymraeg olaf bryniau Maesyfed"),
    "Brecon Castle (geograph 4250259).jpg": ("Philip Pankhurst", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0",
           "Brecon Castle, raised by Bernard de Neufmarché after Bleddyn ap Maenarch, the last king of Brycheiniog, fell in 1093",
           "Castell Aberhonddu, a godwyd gan Bernard de Neufmarché wedi i Bleddyn ap Maenarch, brenin olaf Brycheiniog, syrthio yn 1093"),
    # Archaeologia Cambrensis page of 23 Dec 2026 (/mnt/project-files/arch-camb/day10/roath-keynsham-wire.txt)
    "St Edeyrn's church, Llanedeyrn.jpg": ("Gareth James", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0",
           "St Edeyrn’s church, Llanedeyrn, in the heart of the old manor of Roath-Keynsham",
           "Eglwys Sant Edern, Llanedern, yng nghanol hen faenor y Rhath-Keynsham"),
    # Archaeologia Cambrensis page of 23 Dec 2026 (/mnt/project-files/arch-camb/day10/cwm-mael-sulien-wire.txt)
    "Pentref Cwm ac Eglwys Sant Mael a Sant Sulien, Cwm ger Rhuddlan - Church of St Mael and St Sulien, Cwm SE of Rhuddlan, Denbighshire, Wales 43.jpg": ("Llywelyn2000", "CC BY-SA 4.0", "https://creativecommons.org/licenses/by-sa/4.0",
           "The church of Mael and Sulien at Cwm from the air, from the south, with its bell-gable, porch and window of 1769",
           "Eglwys Mael a Sulien yng Nghwm o’r awyr, o’r de, gyda’i chlochdy, ei chyntedd a ffenestr 1769"),
    # Archaeologia Cambrensis page of 23 Dec 2026 (/mnt/project-files/arch-camb/day10/vairdre-book-wire.txt)
    "St Brynach's Church, Nevern, Pembrokeshire - geograph.org.uk - 7310716.jpg": ("Jeff Gogarty", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0",
           "St Brynach’s Church, Nevern, where George Owen of Henllys, lord of Cemais, was buried in 1613",
           "Eglwys Sant Brynach, Nanhyfer, lle claddwyd George Owen o Henllys, arglwydd Cemais, yn 1613"),
    # Archaeologia Cambrensis page of 23 Dec 2026 (/mnt/project-files/arch-camb/day10/little-orme-hoard-wire.txt)
    "Roman Coin, Follis of Constantine I (FindID 219207).jpg": ("Clwyd-Powys Archaeological Trust, Rod Trevaskus", "CC BY-SA 4.0", "https://creativecommons.org/licenses/by-sa/4.0",
           "A bronze coin of Constantine I struck at London, with the sun god and SOLI INVICTO COMITI, the kind of coin found in the Little Orme hoard",
           "Darn efydd Cystennin I a fathwyd yn Llundain, gyda duw’r haul a SOLI INVICTO COMITI, y math o ddarn a gafwyd yng nghelc Trwyn y Fuwch"),
    # Archaeologia Cambrensis page of 23 Dec 2026 (/mnt/project-files/arch-camb/day10/skenfrith-cope-wire.txt)
    "Skenfrith Cope - geograph.org.uk - 7729089.jpg": ("Phil Brandon Hunter", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0",
           "The back of the Skenfrith Cope in St Bridget’s Church: the Virgin borne up by angels, six-winged seraphim on wheels, fleurs-de-lys and double-headed eagles",
           "Cefn Cop Ynysgynwraidd yn Eglwys Sant Ffraid: y Forwyn yn cael ei dwyn i fyny gan angylion, seraffiaid chwe adain ar olwynion, fflwr-dy-lis ac eryrod deuben"),
    # Archaeologia Cambrensis page of 23 Dec 2026 (/tmp/van-wire.txt)
    "Castell y Van - geograph.org.uk - 1729067.jpg": ("Colin Park", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0",
           "The Van, the Tudor house of the Lewises on its ridge east of Caerphilly",
           "Y Fan, plasty Tuduraidd teulu Lewis ar ei grib i’r dwyrain o Gaerffili"),
    # Archaeologia Cambrensis page of 23 Dec 2026 (/mnt/project-files/arch-camb/day10/bryn-y-beirdd-wire.txt)
    "Carreg_Cennen_seen_from_the_southeast_-_geograph.org.uk_-_211604.jpg": ("Nigel Davies", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0",
           "Castell Carreg Cennen on its limestone crag above the river Cennen; Cwrt Bryn-y-beirdd faces it from the hillside across the valley",
           "Castell Carreg Cennen ar ei graig galchfaen uwchben afon Cennen; mae Cwrt Bryn-y-beirdd yn ei wynebu o’r llethr dros y cwm"),
    # Archaeologia Cambrensis page of 23 Dec 2026 (/mnt/project-files/arch-camb/day14/coelbren-wire.txt)
    "Y Gaer Brecon - North Wall.JPG": ("ViennaUK", "CC BY-SA 4.0", "https://creativecommons.org/licenses/by-sa/4.0",
           "The north wall of Y Gaer near Brecon, the fort at the northern end of the Sarn Helen that ran from Neath past Coelbren",
           "Mur gogleddol Y Gaer ger Aberhonddu, y gaer ym mhen gogleddol y Sarn Helen a redai o Gastell-nedd heibio i’r Coelbren"),
    # Archaeologia Cambrensis page of 23 Dec 2026 (/mnt/project-files/arch-camb/day14/cwmbrwyn-wire.txt)
    "Laugharne from the castle (5842).jpg": ("Nilfanion", "CC BY-SA 4.0", "https://creativecommons.org/licenses/by-sa/4.0",
           "Laugharne and the Taf estuary from the castle: Cwmbrwyn lay in this parish, three miles west of its church",
           "Talacharn ac aber Taf o’r castell: roedd Cwmbrwyn yn y plwyf hwn, dair milltir i’r gorllewin o’i eglwys"),
    # Archaeologia Cambrensis page of 23 Dec 2026 (/mnt/project-files/arch-camb/day14/monkton-wire.txt)
    "Pembroke Castle - June 2011.jpg": ("JKMMX", "CC BY-SA 3.0", "https://creativecommons.org/licenses/by-sa/3.0",
           "Pembroke Castle, Arnulf de Montgomery’s seat: his gift of 1098 gave the monks of Sées the church of St Nicholas on the hill across the water at Monkton",
           "Castell Penfro, prif lys Arnulf de Montgomery: rhoddodd ei rodd yn 1098 eglwys Sant Nicolas ar y bryn dros y dŵr ym Monkton i fynachod Sées"),
    # Archaeologia Cambrensis page of 23 Dec 2026 (/mnt/project-files/arch-camb/day12/cochwillan-wire.txt)
    "Llys Hynafol Cochwillan Medieval Hall-House - geograph.org.uk - 824981.jpg": ("Eric Jones", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0",
           "Cochwillan, the fifteenth-century hall-house in the parish of Llanllechid, above the river Ogwen",
           "Cochwillan, y neuadd-dŷ o’r bymthegfed ganrif ym mhlwyf Llanllechid, uwchben afon Ogwen"),
    # Archaeologia Cambrensis page of 23 Dec 2026 (/mnt/project-files/arch-camb/day12/llangwyllog-wire.txt)
    "Eglwys Llangwyllog - geograph.org.uk - 1360975.jpg": ("Eric Jones", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0",
           "The church of Cwyllog at Llangwyllog, in the centre of Anglesey, beside the stream where the hoard was found in 1854",
           "Eglwys Cwyllog yn Llangwyllog, yng nghanol Môn, ger y nant lle cafwyd y celc yn 1854"),
    # Archaeologia Cambrensis page of 23 Dec 2026 (/mnt/project-files/arch-camb/day13/cwmdeuddwr-wire.txt)
    "St Bride's Church Cwmdaudwr, Powys, Wales - Eglwys y Santes Ffraid, Llansanffraid Cwmdeuddwr 20.jpg": ("Llywelyn2000", "CC BY-SA 4.0", "https://creativecommons.org/licenses/by-sa/4.0",
           "St Bride’s Church, Llansantffraid Cwmdeuddwr, across the Wye from Rhayader, on the site of the church where the Lord Rhys confirmed his gifts to Strata Florida in 1184",
           "Eglwys y Santes Ffraid, Llansanffraid Cwmdeuddwr, dros afon Gwy o Raeadr, ar safle’r eglwys lle cadarnhaodd yr Arglwydd Rhys ei roddion i Ystrad Fflur yn 1184"),
    # Archaeologia Cambrensis page of 23 Dec 2026 (/mnt/project-files/arch-camb/day13/emral-wire.txt)
    "Church of St Deiniol, Worthenbury - geograph.org.uk - 4620066.jpg": ("John Lord", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0",
           "St Deiniol’s Church, Worthenbury, built in 1736–39 to Richard Trubshaw’s design, with the box pews and hatchments of the Pulestons of Emral",
           "Eglwys Deiniol, Worthenbury, a godwyd yn 1736–39 i gynllun Richard Trubshaw, gyda seddau bocs a deorynnau teulu Puleston o Emral"),
    # Archaeologia Cambrensis page of 23 Dec 2026 (/mnt/project-files/arch-camb/day13/kerry-dykes-wire.txt)
    "Wantyn Dyke from the forest edge - geograph.org.uk - 1066749.jpg": ("Richard Law", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0",
           "The upper part of Wantyn Dyke on the north side of Kerry Hill, looking down into the misty valley of the Caebitra",
           "Rhan uchaf Clawdd Wanten ar ochr ogleddol Bryn Ceri, yn edrych i lawr i ddyffryn niwlog Caebitra"),
    # Archaeologia Cambrensis page of 23 Dec 2026 (/mnt/project-files/arch-camb/day12/ednowain-wire.txt)
    "Caerwys Sir y Fflint o'r awyr - Caerwys, Flintshire, Wales, from the air - July 2026 02.jpg": ("Llywelyn2000", "CC BY-SA 4.0", "https://creativecommons.org/licenses/by-sa/4.0",
           "Caerwys from the air, below the Clwydian Hills where Ednowain Bendew’s court of Coed y Mynydd was remembered",
           "Caerwys o’r awyr, islaw Bryniau Clwyd lle cofid llys Ednywain Bendew yng Nghoed y Mynydd"),
    # Archaeologia Cambrensis page of 23 Dec 2026 (/mnt/project-files/arch-camb/day11/bulkeley-wire.txt)
    "Beaumaris Courthouse.jpg": ("Necrothesp", "CC BY-SA 3.0", "https://creativecommons.org/licenses/by-sa/3.0/",
           "The courthouse at Beaumaris, built in 1614, where the assizes and quarter sessions of Anglesey met",
           "Llys Biwmares, a godwyd yn 1614, lle cyfarfu brawdlys a sesiwn chwarter Môn"),
    # Archaeologia Cambrensis page of 23 Dec 2026 (/mnt/project-files/arch-camb/day11/burnt-mounds-wire.txt)
    "Defences on Garn Goch - geograph.org.uk - 2958957.jpg": ("Philip Halling", "CC BY-SA 2.0", _BYSA + "2.0",
        "The stone defences of Y Gaer Fawr on Garn Goch", "Amddiffynfeydd cerrig Y Gaer Fawr ar Garn Goch"),
    # Archaeologia Cambrensis page of 23 Dec 2026 (/mnt/project-files/arch-camb/day11/talisman-wire.txt)
    "Caernarfon Castle 1994.jpg": ("Herbert Ortner", "CC BY 4.0", "https://creativecommons.org/licenses/by/4.0",
           "Caernarfon Castle seen across the harbour at the mouth of the River Seiont",
           "Castell Caernarfon dros yr harbwr wrth geg afon Seiont"),
    # Archaeologia Cambrensis page of 23 Dec 2026 (/mnt/project-files/arch-camb/day10/eliz-pembs-wire.txt)
    "Haverfordwest - St Mary's Church - geograph.org.uk - 7012050.jpg": ("Colin Smith", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0/",
           "St Mary’s Church at the top of High Street, Haverfordwest, whose chalice and old copes were sold in the 1560s",
           "Eglwys y Santes Fair ar ben y Stryd Fawr, Hwlffordd, y gwerthwyd ei chwpan cymun a’i hen gapiau yn yr 1560au"),
    # Archaeologia Cambrensis page of 23 Dec 2026 (/mnt/project-files/arch-camb/day10/llanegryn-wire.txt)
    "Hugh Owen Bronyclydwr Apostol y Gogledd (Eglwys Llanegryn oddimewn).jpg": ("From Zachary Mather’s book on Hugh Owen of Bronyclydwr, 1899", "Public domain", "https://creativecommons.org/publicdomain/mark/1.0/",
           "Inside Llanegryn church, looking east to the carved screen and rood loft, as pictured in a book on Hugh Owen of Bronyclydwr printed in 1899",
           "Y tu mewn i eglwys Llanegryn, yn edrych tua’r dwyrain at y sgrin a’r groglofft gerfiedig, fel y’u darluniwyd mewn llyfr ar Hugh Owen o Fronyclydwr a argraffwyd yn 1899"),
    # Archaeologia Cambrensis page of 23 Dec 2026 (/mnt/project-files/arch-camb/day10/old-radnor-wire.txt)
    "Church of St Stephen, Old Radnor - geograph.org.uk - 4933318.jpg": ("Alan Murray-Rust", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0",
           "St Stephen’s church, Old Radnor, from the south-west: the fifteenth-century tower on the rock of Pencraig",
           "Eglwys Sant Steffan, Pencraig, o’r de-orllewin: tŵr y bymthegfed ganrif ar graig Pencraig"),
    # Archaeologia Cambrensis page of 23 Dec 2026 (/mnt/project-files/arch-camb/day9/blackfriars-wire.txt)
    "Aerial view of Cardiff Castle.jpg": ("Clint Budd", "CC BY 2.0", "https://creativecommons.org/licenses/by/2.0",
           "Cardiff Castle from the air, with the trees of Bute Park along its west wall, where the Black Friars stood",
           "Castell Caerdydd o’r awyr, gyda choed Parc Bute ar hyd ei fur gorllewinol, lle safai’r Brodyr Duon"),
    # Archaeologia Cambrensis page of 23 Dec 2026 (/mnt/project-files/arch-camb/day9/mansell-wire.txt)
    "Margam Abbey (St. Mary the Virgin) (18924987732).jpg": ("Hugh Llewelyn", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0",
           "Margam Abbey church, where Sir Robert Mansell’s father and mother were buried",
           "Eglwys Abaty Margam, lle claddwyd tad a mam Syr Robert Mansel"),
    # Archaeologia Cambrensis page of 23 Dec 2026 (/mnt/project-files/arch-camb/day9/tremeirchion-wire.txt)
    "Tomb of Dafydd Ddu Athro o Hiraddug - geograph.org.uk - 627722.jpg": ("Eirian Evans", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0",
           "The canopied tomb of the priest David in Tremeirchion church, held in the parish to be the tomb of Dafydd Ddu Hiraddug",
           "Beddrod canopi yr offeiriad Dafydd yn eglwys Tremeirchion, a gedwir yn y plwyf yn feddrod Dafydd Ddu Hiraddug"),
    # Archaeologia Cambrensis page of 23 Dec 2026 (/mnt/project-files/arch-camb/day8/hen-dre-wire.txt)
    "View of the Rhondda from Penrhys, Rhondda Cynon Taf, Wales.jpg": ("Rosser1954", "CC BY 4.0", "https://creativecommons.org/licenses/by/4.0",
           "The Rhondda Fawr from Penrhys, a valley of steep sides and high flat-topped hills",
           "Y Rhondda Fawr o Benrhys, cwm y llethrau serth a’r bryniau uchel gwastad"),
    # Archaeologia Cambrensis page of 23 Dec 2026 (/mnt/project-files/arch-camb/day8/holy-wells-wire.txt)
    "St Winefride's Well, Wales - Ffynnon Gwenffrewi, Treffynnon, Sir y Fflint 52.jpg": ("Llywelyn2000", "CC BY-SA 4.0", "https://creativecommons.org/licenses/by-sa/4.0",
           "St Winefride’s Well at Holywell, the well chapel and bathing pool below the parish church",
           "Ffynnon Gwenfrewi yn Nhreffynnon, capel y ffynnon a’r pwll ymdrochi islaw eglwys y plwyf"),
    # Archaeologia Cambrensis page of 23 Dec 2026 (/mnt/project-files/arch-camb/day8/slebech-wire.txt)
    "Dedicated To The Knights Hospitaller At Slebech - geograph.org.uk - 4485617.jpg": ("Deborah Tilley", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0",
           "The roofless old church of St John the Baptist at Slebech, church of the Knights of St John, with its tower",
           "Hen eglwys ddi-do Sant Ioan Fedyddiwr yn Slebets, eglwys Marchogion Sant Ioan, a’i thŵr"),
    # Archaeologia Cambrensis page of 22 Dec 2026 (/mnt/project-files/arch-camb/day7/glyndwr-arms-wire.txt)
    "Sceau de majesté de Owain Glyndŵr- Archives nationales - SC-D10136.jpg": ("Archives nationales (France)", "CC BY-SA 4.0", "https://creativecommons.org/licenses/by-sa/4.0",
           "Owain Glyndŵr’s great seal, the face of majesty: the Prince of Wales enthroned, sceptre in hand, a cast in the national archives of France",
           "Sêl fawr Owain Glyndŵr, wyneb y mawredd: Tywysog Cymru ar ei orsedd, teyrnwialen yn ei law, cast yn archifau cenedlaethol Ffrainc"),
    # Archaeologia Cambrensis page of 22 Dec 2026 (/mnt/project-files/arch-camb/day7/radnor-bronze-wire.txt)
    "Bronze Age rapier (incomplete) (FindID 745015).jpg": ("St Albans District Council, Julian Watters (Portable Antiquities Scheme)", "CC BY 2.0", "https://creativecommons.org/licenses/by/2.0",
           "A Bronze Age rapier blade, from the front, the side and the back, with the two round notches at its butt that took the rivets of the handle",
           "Llafn cleddyf main o Oes yr Efydd, o’r blaen, o’r ochr ac o’r cefn, gyda’r ddau hicyn crwn ar ei fôn a ddaliai hoelion y carn"),
    # Archaeologia Cambrensis page of 22 Dec 2026 (/mnt/project-files/arch-camb/day7/tenby-mayors-wire.txt)
    "Tenby Castle (6410).jpg": ("Nilfanion", "CC BY-SA 4.0", "https://creativecommons.org/licenses/by-sa/4.0",
           "The ruins of Tenby Castle on Castle Hill, above the walled town the mayors and bailiffs governed",
           "Adfeilion Castell Dinbych-y-pysgod ar Fryn y Castell, uwchben y dref gaerog a lywodraethai’r meiri a’r beilïaid"),
    # Archaeologia Cambrensis page of 22 Dec 2026 (/mnt/project-files/arch-camb/day6/newton-nottage-wire.txt)
    "Porthcawl - Newton Church - geograph.org.uk - 6997951.jpg": ("Colin Smith", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0",
           "St John the Baptist’s church at Newton, with its saddle-backed tower, the old parish church of Newton Nottage",
           "Eglwys Sant Ioan Fedyddiwr yn y Drenewydd, a’i thŵr talcennog, hen eglwys plwyf Drenewydd yn Notais"),
    # Archaeologia Cambrensis page of 22 Dec 2026 (/mnt/project-files/arch-camb/day6/old-quay-house-wire.txt)
    "The harbour, Tenby - geograph.org.uk - 1016019.jpg": ("Humphrey Bolton", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0",
           "The harbour at Tenby, the town at the seaward end of the Ritec marsh",
           "Yr harbwr yn Ninbych-y-pysgod, y dref ym mhen môr cors y Ritec"),
    # Archaeologia Cambrensis page of 22 Dec 2026 (/mnt/project-files/arch-camb/day6/roman-coins-wire.txt)
    "Segontium Roman Fort - geograph.org.uk - 1287434.jpg": ("JThomas", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0",
           "The low stone walls of the buildings inside Segontium, the Roman fort on the hill above Caernarfon",
           "Muriau cerrig isel yr adeiladau y tu mewn i Segontium, y gaer Rufeinig ar y bryn uwchben Caernarfon"),
    # Archaeologia Cambrensis page of 22 Dec 2026 (/mnt/project-files/arch-camb/day5/arvona-antiqua-wire.txt)
    "Bethesda winter.jpg": ("Maniac Pony", "CC BY 2.5", "https://creativecommons.org/licenses/by/2.5",
           "Bethesda in autumn, looking across the valley to the Penrhyn quarry and the mountains",
           "Bethesda yn yr hydref, ar draws y dyffryn at chwarel y Penrhyn a’r mynyddoedd"),
    # Archaeologia Cambrensis page of 22 Dec 2026 (/mnt/project-files/arch-camb/day5/extent-merioneth-wire.txt)
    "Awyrlun_o_Gastell_y_Bere_yn_Hydref_2024_-_Aerial_image_of_Welsh_castle_Castell_y_Bere_near_Tywyn,_Gwynedd,_Wales_50.png": ("Llywelyn2000", "CC BY-SA 4.0", "https://creativecommons.org/licenses/by-sa/4.0",
           "Castell y Bere from the air, autumn 2024: the Extent of Merioneth counts a ploughland around the castle of Bere",
           "Castell y Bere o’r awyr, hydref 2024: mae Stent Meirionnydd yn cyfrif aradr o dir o amgylch castell y Bere"),
    # Archaeologia Cambrensis page of 22 Dec 2026 (/mnt/project-files/arch-camb/day5/pryces-gunley-wire.txt)
    "St Michael, Chirbury (geograph 2243475).jpg": ("John Salmon", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0",
           "St Michael’s Church, Chirbury, where Edward Prys of Gunley was buried in 1643",
           "Eglwys Sant Mihangel, Chirbury, lle claddwyd Edward Prys o Gunley yn 1643"),
    # Archaeologia Cambrensis page of 22 Dec 2026 (/mnt/project-files/arch-camb/day4/merddyn-gwyn-wire.txt)
    "Lligwy Burial Chamber in Anglesey.jpg": ("Kate Heath", "CC BY 2.0", "https://creativecommons.org/licenses/by/2.0",
           "Lligwy burial chamber near Moelfre, on the limestone north of Pentraeth, where pieces of beakers lay among the bones",
           "Siambr gladdu Llugwy ger Moelfre, ar y calchfaen i’r gogledd o Bentraeth, lle gorweddai darnau o ficeri ymhlith yr esgyrn"),
    # Archaeologia Cambrensis page of 22 Dec 2026 (/mnt/project-files/arch-camb/day4/hafod-adam-wire.txt)
    "Ceiriog Ucha - Pont y Meibion - 20210422103210.jpg": ("GingerBeast", "CC BY-SA 4.0", "https://creativecommons.org/licenses/by-sa/4.0",
           "The old stone bridge at Pontymeibion in Dyffryn Ceiriog, home of the poet Huw Morys, Eos Ceiriog",
           "Yr hen bont gerrig ym Mhontymeibion yn Nyffryn Ceiriog, cartref y bardd Huw Morys, Eos Ceiriog"),
    # Archaeologia Cambrensis page of 22 Dec 2026 (/mnt/project-files/arch-camb/day4/milford-forts-wire.txt)
    "Remains of the East Blockhouse, Angle Peninsula - geograph.org.uk - 5287154.jpg": ("Chris Holifield", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0",
           "The remains of the East Blockhouse on the cliff above the mouth of Milford Haven, at Angle, begun in the reign of Henry VIII",
           "Gweddillion y Blocdy Dwyreiniol ar y clogwyn uwchben ceg Aberdaugleddau, yn Angle, a ddechreuwyd yn nheyrnasiad Harri VIII"),
    # Archaeologia Cambrensis page of 22 Dec 2026 (src/lr_pembs_cliff_castles.py)
    "Deer Park Iron Age Promontory Fort - geograph.org.uk - 7038088.jpg": ("Sandy Gerrard", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0",
           "The great bank of the Deer Park promontory fort at Marloes, cut across the headland from the land",
           "Clawdd mawr caer bentir y Deer Park ym Marloes, wedi’i dorri ar draws y pentir oddi wrth y tir"),
    # Archaeologia Cambrensis page of 22 Dec 2026 (src/lr_tomen_castle_radnor.py)
    "Castell Crugerydd - geograph.org.uk - 3140009.jpg": ("Bill Nicholls", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0",
           "Crug Eryr, the castle mound on the summit of the pass over Radnor Forest, the ‘Tomen’ R. W. Banks described in 1875",
           "Crug Eryr, tomen y castell ar ben y bwlch dros Fforest Clud, y ‘Domen’ a ddisgrifiodd R. W. Banks yn 1875"),
    # Archaeologia Cambrensis page of 22 Dec 2026 (src/lr_hengwrt_library.py)
    "Hengwrt Chaucer (f.2.r) title page.jpg": ("National Library of Wales", "CC0", "https://creativecommons.org/publicdomain/zero/1.0/",
        "The first page of the Hengwrt Chaucer, the Canterbury Tales written in London about 1400, once in Robert Vaughan’s library at Hengwrt",
        "Tudalen gyntaf Chaucer Hengwrt, y Canterbury Tales a ysgrifennwyd yn Llundain tua 1400, gynt yn llyfrgell Robert Vaughan yn Hengwrt"),
    # Archaeologia Cambrensis page of 22 Dec 2026 (/mnt/project-files/arch-camb/day3/menvendanus-wire.txt)
    "Carreg Qvenvendani Stone - geograph.org.uk - 4375572.jpg": ("Alan Richards", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0",
           "The Menvendanus stone standing in its field at Parcau, near Whitland: MENVENDANI FILI BARCUNI, the stone of a son and his father of sixth-century Dyfed",
           "Carreg Menvendanus yn sefyll yn ei chae ym Mharciau, ger Hendy-gwyn: MENVENDANI FILI BARCUNI, carreg mab a’i dad o Ddyfed y chweched ganrif"),
    # Archaeologia Cambrensis page of 22 Dec 2026 (/mnt/project-files/arch-camb/day3/rhosnesni-wire.txt)
    "Bronze age palstave axe (FindID 491854).jpg": ("National Museums Liverpool, Vanessa Oakden (Portable Antiquities Scheme)", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0",
           "A Middle Bronze Age shield-pattern palstave found in Powys, of the Acton Park tradition, from the front, the side and the back",
           "Palstaf patrwm tarian o Ganol Oes yr Efydd a gafwyd ym Mhowys, o draddodiad Acton Park, o’r blaen, o’r ochr ac o’r cefn"),
    # Archaeologia Cambrensis page of 22 Dec 2026 (/mnt/project-files/arch-camb/day3/anglesey-urns-wire.txt)
    "Bodowyr Burial Chamber 20171019 from northwest.jpg": ("Otter", "CC BY-SA 4.0", "https://creativecommons.org/licenses/by-sa/4.0",
           "Bodowyr chambered tomb near Llangaffo, about seven hundred yards from the field at Cae Mickney where thirty-two Bronze Age burials were found in 1882",
           "Beddrod siambr Bodowyr ger Llangaffo, tua saith can llath o’r cae yng Nghae Mickney lle cafwyd deuddeg ar hugain o gladdedigaethau o Oes yr Efydd yn 1882"),
    # Archaeologia Cambrensis page of 22 Dec 2026 (src/lr_civil_war_north_wales.py)
    "Conwy Castle (7989).jpg": ("Nilfanion", "CC BY-SA 4.0", "https://creativecommons.org/licenses/by-sa/4.0",
           "Conwy Castle, held for the king by Sir John Owen of Clenennau until November 1646",
           "Castell Conwy, a ddaliwyd dros y brenin gan Syr John Owen o Glenennau hyd Dachwedd 1646"),
    # Archaeologia Cambrensis page of 22 Dec 2026 (src/lr_plague_haverfordwest.py)
    "Haverford West castle, (with the Priory) Pembrokeshire Octr 1 1824.jpeg": ("William Woolnoth, after Henry Gastineau (National Library of Wales)", "Public domain", "https://creativecommons.org/publicdomain/mark/1.0/",
           "Haverfordwest from the Cleddau in 1824: the ruined priory, the town on the hill and the castle keep",
           "Hwlffordd o’r Cleddau yn 1824: y priordy adfeiliedig, y dref ar y bryn a gorthwr y castell"),
    # Archaeologia Cambrensis page of 22 Dec 2026 (src/lr_first_welsh_charters.py)
    "Flint - Flint Castle - 20220322133345.jpg": ("Gary Bealr", "CC BY-SA 4.0", "https://creativecommons.org/licenses/by-sa/4.0",
           "Flint Castle beside the Dee estuary, where the four charters for Caernarfon, Conwy, Rhuddlan and Flint were given on 8 September 1284",
           "Castell y Fflint ger aber Dyfrdwy, lle rhoddwyd y pedair siarter i Gaernarfon, Conwy, Rhuddlan a’r Fflint ar 8 Medi 1284"),
    # Archaeologia Cambrensis page of 22 Dec 2026: the Vaughans of Corsygedol (src/lr_vaughans_corsygedol.py)
    "Cors y Gedol 02360.jpg": ("Thomas Pennant’s Tour in Wales, National Library of Wales", "Public domain", "https://creativecommons.org/publicdomain/mark/1.0/",
           "Corsygedol in a watercolour from Thomas Pennant’s own copy of his Tour in Wales: the gatehouse and the hall of the Vaughans",
           "Corsygedol mewn dyfrlliw o gopi Thomas Pennant ei hun o’i Daith yng Nghymru: porthdy a neuadd y Fychaniaid"),
    # Archaeologia Cambrensis page of 22 Dec 2026: Llyfr Silin (src/lr_llyfr_silin.py)
    "Church of St Silin, Llansilin - geograph.org.uk - 3671458.jpg": ("Stuart Logan", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0",
           "The church of St Silin at Llansilin, behind its churchyard gates: the parish that gave Llyfr Silin its name",
           "Eglwys Sant Silin yn Llansilin, y tu ôl i gatiau’r fynwent: y plwyf a roddodd ei enw i Lyfr Silin"),
    # Archaeologia Cambrensis page of 17 Dec 2026: Clegyr Boia (src/lr_clegyr_boia.py)
    "Clegyr Boia - geograph.org.uk - 4787143.jpg": ("Alan Hughes", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0",
           "The rocky top of Clegyr Boia, with the grassy hollow inside the old stone rampart and the hills of the St Davids peninsula beyond",
           "Copa creigiog Clegyr Boia, gyda’r pant glaswelltog y tu mewn i’r hen ragfur cerrig a bryniau penrhyn Tyddewi y tu hwnt"),
    # Archaeologia Cambrensis page of 17 Dec 2026: the Gesail Gyfarch stone (src/lr_gesail_gyfarch.py)
    "View across to Gesail Gyfarch - geograph.org.uk - 1815305.jpg": ("Eric Jones", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0",
           "Gesail Gyfarch among its trees below the wooded hill, across the sheep pastures of Eifionydd",
           "Gesail Gyfarch ymysg ei choed dan y bryn coediog, o’r tu draw i borfeydd defaid Eifionydd"),
    # Archaeologia Cambrensis pages of 15 Dec 2026 (src/lr_penrhys.py, lr_saints_bells.py, lr_lords_of_afan.py)
    "Ffynnon Fair, Penrhys 2014-09-04 - 1.jpg": ("August Schwerdfeger", "CC BY 4.0", "https://creativecommons.org/licenses/by/4.0",
           "Ffynnon Fair, the holy well of Penrhys, with its little stone wellhouse above Llwynypia",
           "Ffynnon Fair, ffynnon sanctaidd Penrhys, a’i thŷ ffynnon bach o gerrig uwchben Llwynypia"),
    "St. Gwyddelan’s bell - geograph.org.uk - 4119893.jpg": ("Richard Hoare", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0",
           "St Gwyddelan’s bell, Cloch Wyddelan, the hand-bell of the saint of Dolwyddelan",
           "Cloch Wyddelan, cloch law sant Dolwyddelan"),
    "Margam - Ruins Of Chapter House And Vestibule Of St Mary's Abbey - 20220703114755.jpg": ("Stiffleaf", "CC BY-SA 4.0", "https://creativecommons.org/licenses/by-sa/4.0",
           "The ruined chapter house of Margam Abbey, which the lords of Afan endowed",
           "Cabidyldy adfeiliedig Abaty Margam, a gafodd roddion gan arglwyddi Afan"),
    # Archaeologia Cambrensis pages of 14 Dec 2026 (src/lr_ty_illtud.py, lr_ystafell_fach.py, lr_llangurig.py)
    "Gwernvale Burial Chamber - geograph.org.uk - 3800488.jpg": ("Chris Andrews", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0",
           "Gwernvale near Crickhowell, a chambered long cairn of the same family as Tŷ Illtud, further down the Usk",
           "Gwernvale ger Crucywel, carnedd hir siambrog o’r un teulu â Thŷ Illtud, ymhellach i lawr afon Wysg"),
    "St. David's Parish Church - Llanwrtyd - geograph.org.uk - 2346806.jpg": ("Mick Lobb", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0",
           "St David’s old church, Llanwrtyd, above the Irfon, home of the Ystafell-fach cross-stone since 1903",
           "Hen eglwys Dewi Sant, Llanwrtyd, uwchben yr Irfon, cartref carreg groes Ystafell-fach ers 1903"),
    "Llangurig church - geograph.org.uk - 2609114.jpg": ("David Purchase", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0",
           "St Curig’s church at Llangurig above the River Wye",
           "Eglwys Sant Curig yn Llangurig uwchben afon Gwy"),
    "WelshCarvedStoneBritishMuseum.JPG": ("Simon Speed", "Public domain", "https://creativecommons.org/publicdomain/mark/1.0/",
           "The Llywel Stone in the British Museum, with its three carved figures",
           "Carreg Llywel yn yr Amgueddfa Brydeinig, gyda’i thri ffigur cerfiedig"),
    # Ynys-hir (src/lr_ynys_hir.py): the ridges of Epynt
    "Mynydd Epynt - geograph.org.uk - 6335734.jpg": ("Alan Hughes", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0",
           "The rolling ridges of Mynydd Epynt, where the first people of the mountain raised their stone circle",
           "Cribau tonnog Mynydd Epynt, lle cododd pobl gyntaf y mynydd eu cylch cerrig"),
    # The Last Week on Epynt (src/lr_epynt_last_week.py): the open mountain
    "Across Mynydd Epynt - geograph.org.uk - 1179778.jpg": ("Graham Horn", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0",
           "The open top of Mynydd Epynt, the mountain Iorwerth Peate crossed in the last week of June 1940",
           "Pen agored Mynydd Epynt, y mynydd a groesodd Iorwerth Peate yn wythnos olaf Mehefin 1940"),
    # The inns of old Epynt (src/lr_epynt_inns.py): the Drovers Arms
    "The Drovers Arms - geograph.org.uk - 837616.jpg": ("Graham Horn", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0",
           "The Drovers Arms, the old drovers’ inn at the top of the road over Mynydd Epynt, which closed as a pub in 1940 and was later used by the army; it stands inside the range",
           "Y Drovers Arms, hen dafarn y porthmyn ar ben y ffordd dros Fynydd Epynt, a gaeodd yn dafarn yn 1940 ac a ddefnyddiwyd wedyn gan y fyddin; saif o fewn y maes tanio"),
    # Llandovery College (src/llandovery_college.py): the tower and hall of 1849-51
    "Llandovery College (geograph 5927072).jpg": ("Alan Hughes", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0",
           "Llandovery College: the tower and great hall of 1849–51, by Fuller and Gingell of Bristol",
           "Coleg Llanymddyfri: tŵr a neuadd fawr 1849–51, gan Fuller a Gingell o Fryste"),
    # Mynydd Drumau (src/place_long_ancient_g.py): Carreg Bica on the hill above Skewen
    "Carreg Bica Standing Stone - geograph.org.uk - 3363270.jpg": ("Rude Health", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0",
           "Carreg Bica, the Bronze Age standing stone on Mynydd Drumau",
           "Carreg Bica, maen hir Oes yr Efydd ar Fynydd Drumau"),
    # Pen gwyn (src/penguin.py): the great auk, the first bird to be called the penguin
    "Robert Havell after John James Audubon, Great Auk, 1836, NGA 32482.jpg": ("Robert Havell after John James Audubon, National Gallery of Art, Washington", "CC0", "https://creativecommons.org/publicdomain/zero/1.0/",
           "The great auk, the first bird to be called the penguin, with the white mark on its black head: Robert Havell’s engraving of 1836 after John James Audubon",
           "Y carfil mawr, yr aderyn cyntaf i’w alw’n bengwin, gyda’r nod gwyn ar ei ben du: ysgythriad Robert Havell yn 1836 ar ôl John James Audubon"),
    # David Samwell (src/samwell.py): Captain James Cook by Nathaniel Dance, 1775
    "Captainjamescookportrait.jpg": ("Nathaniel Dance-Holland", "Public domain", "https://creativecommons.org/publicdomain/mark/1.0/",
           "Captain James Cook, painted by Nathaniel Dance in 1775, the year before he sailed on the voyage that David Samwell joined",
           "Y Capten James Cook, wedi’i baentio gan Nathaniel Dance yn 1775, y flwyddyn cyn iddo hwylio ar y fordaith yr ymunodd David Samwell â hi"),
    # How Welsh Slate Roofed the World (src/slate.py): Dinorwig from the air
    "Chwarel Dinorwig World Heritage Site, from a drone 02.jpg": ("Llywelyn2000", "CC BY-SA 4.0", "https://creativecommons.org/licenses/by-sa/4.0",
           "The Dinorwig quarry above Llanberis at sunset, seen from a drone in November 2022: its galleries and tips are part of the Slate Landscape World Heritage Site",
           "Chwarel Dinorwig uwchben Llanberis ar fachlud haul, o ddrôn ym mis Tachwedd 2022: mae ei phonciau a’i thomenni yn rhan o Safle Treftadaeth y Byd Tirwedd Llechi"),
    # Merthyr and the Rising of 1831 (src/merthyr.py): Cyfarthfa Castle
    "MerthyrTydfilCyfarthfaCastleFrontView.jpg": ("Keith Willoughby", "CC0", "https://creativecommons.org/publicdomain/zero/1.0/",
           "Cyfarthfa Castle, Merthyr Tydfil, built in 1824–25 for the ironmaster William Crawshay II; photographed from the front lawn in June 2009",
           "Castell Cyfarthfa, Merthyr Tudful, a godwyd yn 1824–25 i’r meistr haearn William Crawshay II; llun o’r lawnt flaen ym Mehefin 2009"),
    # the ley lines and cairns of Wales (src/leylines.py)
    "Preseli Hills H2a.jpg": ("Helge Klaus Rieder", "CC0", "https://creativecommons.org/publicdomain/zero/1.0/",
           "Carn Ingli above Newport, the mountain of angels", "Carn Ingli uwchben Trefdraeth, mynydd yr angylion"),
    # the standing stones of Wales (src/stones.py)
    "Carew Cross - geograph.org.uk - 6878650.jpg": ("Michael Garlick", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0",
           "The Carew Cross, raised for Maredudd ab Edwin, king of Deheubarth", "Croes Caeriw, a godwyd i Faredudd ab Edwin, brenin Deheubarth"),
    # the inscribed stones of Wales (src/inscribed.py)
    "Catamanus Stone, in Llangadwaladr church. November 2018.jpg": ("Richard Keatinge", "CC BY-SA 4.0", "https://creativecommons.org/licenses/by-sa/4.0",
           "The stone of King Cadfan, CATAMANUS REX SAPIENTISIMUS, at Llangadwaladr", "Carreg y Brenin Cadfan, CATAMANUS REX SAPIENTISIMUS, yn Llangadwaladr"),
    # the Britons in Brittany (src/brittany.py)
    "Abbaye de Landévennec.jpg": ("Rolf Krahl", "CC BY 4.0", "https://creativecommons.org/licenses/by/4.0",
           "The ruins of the abbey of Landévennec, founded by Gwenole", "Adfeilion abaty Landevenneg, a sefydlwyd gan Gwenole"),
    "Procession des saints de Bretagne - diocèse de Rennes, cathédrale saint Pierre, Rennes, France.jpg": ("Alphonse Le Hénaff", "Public domain", _PD,
           "The Procession of the Saints of Brittany, painted for the cathedral of Rennes", "Gorymdaith Saint Llydaw, a baentiwyd i eglwys gadeiriol Roazhon"),
    # the Mabinogi tale guides (src/mabinogi_tales.py)
    "Narberth castle pembrokeshire.jpg": ("WestWalesP", "CC BY-SA 3.0", _BYSA + "3.0",
           "The ruins of Narberth Castle, Arberth, where tradition places the court of Pwyll", "Adfeilion Castell Arberth, lle mae traddodiad yn gosod llys Pwyll"),
    "DV405 no.86 Narberth Castle.png": ("Alphonse Dousseau", "CC0", "https://creativecommons.org/publicdomain/zero/1.0/",
           "Narberth Castle on its hill, painted by Alphonse Dousseau", "Castell Arberth ar ei fryn, gan Alphonse Dousseau"),
    "Branwen drudwy.JPG": ("W. Williams", "Public domain", _PD,
           "Branwen with her starling in the court of Matholwch", "Branwen a’i drudwy yn llys Matholwch"),
    "Dinas Dinlle.jpg": ("Dwalad", "CC BY-SA 4.0", _BYSA + "4.0",
           "Sunset seen from the hillfort of Dinas Dinlle, Lleu’s fort, on the coast of Arfon", "Machlud o fryngaer Dinas Dinlle, caer Lleu, ar arfordir Arfon"),
    "Longbowmen.jpg": ("Luttrell Psalter, British Library", "Public domain", _PD,
                       "Longbowmen at practice with the longbow, from the Luttrell Psalter of about 1325", "Saethwyr bwa hir wrth eu gwaith, o Sallwyr Luttrell, tua 1325"),
    "Gaiman, Chubut ca.1911.jpg": ("Unknown photographer", "Public domain", _PD,
                                   "Gaiman, in the Welsh settlement of Y Wladfa in Patagonia, about 1911", "Y Gaiman, yn y Wladfa ym Mhatagonia, tua 1911"),
    "Vista de Gaiman.JPG": ("Gastón Cuello", "CC BY-SA 3.0", _BYSA + "3.0/",
                            "Gaiman in the Chubut valley, Patagonia, founded by Welsh settlers", "Y Gaiman yn nyffryn Camwy, Patagonia, a sefydlwyd gan wladfawyr o Gymru"),
    "Glastonbury Abbey Ruins 2.JPG": ("Mimihitam", "CC BY-SA 3.0", _BYSA + "3.0/",
                                      "The ruins of Glastonbury Abbey, Ynys Wydrin", "Adfeilion Abaty Glastonbury, Ynys Wydrin"),
    "Castle from pier, Dumbarton, Scotland-LCCN2001705975.jpg": ("Detroit Publishing Co., Library of Congress", "Public domain", _PD,
                                                                 "Dumbarton Rock, Alt Clut, the old fortress of the kings of Ystrad Clud, about 1895", "Craig Dumbarton, Alclud, hen gaer brenhinoedd Ystrad Clud, tua 1895"),
}

# The writers who recorded early Wales (src/writers.py): their pictures, and the long read's.
EXTRA["Ricemarch Psalter, Psalm 1.JPG"] = ("Ithael and Ieuan ap Sulien, Llanbadarn Fawr; Trinity College Dublin", "Public domain", _PD,
                                         "The opening of Psalm 1 in the Rhygyfarch Psalter, made at Llanbadarn Fawr about 1080",
                                         "Dechrau Salm 1 yn Sallwyr Rhygyfarch, a wnaed yn Llanbadarn Fawr tua 1080")
PAGE.update({
    "story-writers.html": "c:Ricemarch Psalter, Psalm 1.JPG@50% 20%",
    "person-gerallt-gymro.html": "g:person-gerallt-gymro",
    "person-asser.html": "g:person-asser",
    "person-nennius.html": "g:land-dinas-emrys",
    "person-rhygyfarch.html": "g:holy-llanbadarn",
    "person-ieuan-ap-sulien.html": "c:Ricemarch Psalter, Psalm 1.JPG@50% 20%",
    "person-elfoddw.html": "g:holy-bangor",
    "person-lifris.html": "g:holy-llandaff",
    "person-caradog-llancarfan.html": "c:Glastonbury Abbey Ruins 2.JPG",
    "person-walter-map.html": "l:lady",
    "person-adam-of-usk.html": "g:trea-pennal-letter",
    "person-gutun-owain.html": "g:holy-basingwerk",
})

# The Bruts (src/bruts.py) and the old books of Wales, one page each (src/oldbooks.py): the picture at the top of each page.
_CC0 = "https://creativecommons.org/publicdomain/zero/1.0/"
EXTRA.update({
    "Aerial image of Moel Arthur - Awyrlun o Foel Arthur; Bryniau Clwyd SSSI; Mehefin 2023 02.jpg": ("Llywelyn2000", "CC BY-SA 4.0", _BYSA + "4.0",
        "Moel Arthur and the ramparts of its hillfort from the air", "Moel Arthur a rhagfuriau ei bryngaer o’r awyr"),
    "Bryngaer Penycloddiau Hillfort; Bryniau Clwyd; Gogledd Cymru North Wales 02.JPG": ("Llywelyn2000", "CC BY-SA 3.0", _BYSA + "3.0",
        "The ramparts of Penycloddiau on the Clwydian Range", "Rhagfuriau Penycloddiau ar Fryniau Clwyd"),
    "Bryngaer Geltaidd Moel Hiraddug ger Diserth, Sir Ddinbych, Cymru (Wales) - o fewn AONB Bryniau Clwyd (Clwydian Hills) 06.jpg": ("Llywelyn2000", "CC BY-SA 4.0", _BYSA + "4.0",
        "The hillfort on Moel Hiraddug above Dyserth", "Y fryngaer ar Foel Hiraddug uwchben Dyserth"),
    "Pen y Corddyn Mawr - geograph.org.uk - 3253720.jpg": ("Rude Health", "CC BY-SA 2.0", _BYSA + "2.0",
        "Pen y Corddyn Mawr, the hill of the fort, above the Dulas valley", "Pen y Corddyn Mawr, bryn y gaer, uwchben dyffryn Dulas"),
    "Iron Age Hillfort, Carn Fadryn - geograph.org.uk - 4143734.jpg": ("Chris Andrews", "CC BY-SA 2.0", _BYSA + "2.0",
        "The stone ramparts of the hillfort on Garn Fadryn", "Rhagfuriau cerrig y fryngaer ar Garn Fadryn"),
    "Braich y Dinas, Penmaenmawr 18c, Cymru - Wales.jpg": ("Unknown artist, 18th century", "Public domain", _PD,
        "An eighteenth-century drawing of the walls and houses of Braich y Dinas", "Llun o’r ddeunawfed ganrif o furiau a thai Braich y Dinas"),
    "Chevaux de frise, Pen-y-gaer hill fort - geograph.org.uk - 2829430.jpg": ("Jonathan Wilkins", "CC BY-SA 2.0", _BYSA + "2.0",
        "The upright stone spikes outside the ramparts of Pen y Gaer", "Y pigau carreg ar eu sefyll y tu allan i ragfuriau Pen y Gaer"),
    "Craig-gwrtheyrn Camp - geograph.org.uk - 723901.jpg": ("Marion Phillips", "CC BY-SA 2.0", _BYSA + "2.0",
        "The entrance and ramparts of Craig Gwrtheyrn above the Teifi", "Mynedfa a rhagfuriau Craig Gwrtheyrn uwchben Teifi"),
    "Ffridd Faldwyn hillfort - geograph.org.uk - 1115125.jpg": ("Derek Harper", "CC BY-SA 2.0", _BYSA + "2.0",
        "The summit of Ffridd Faldwyn hillfort above Montgomery", "Copa bryngaer Ffridd Faldwyn uwchben Trefaldwyn"),
    "Defences on Garn Goch - geograph.org.uk - 2958957.jpg": ("Philip Halling", "CC BY-SA 2.0", _BYSA + "2.0",
        "The stone defences of Y Gaer Fawr on Garn Goch", "Amddiffynfeydd cerrig Y Gaer Fawr ar Garn Goch"),
    "Stone walls on Carn Ingli - geograph.org.uk - 4972687.jpg": ("Gareth James", "CC BY-SA 2.0", _BYSA + "2.0",
        "Stone walls of the fort on Carn Ingli above Newport", "Muriau cerrig y gaer ar Garn Ingli uwchben Trefdraeth"),
    "Triangulation pillar on a Bronze-Age cairn on Foeldrygarn (geograph 5192298).jpg": ("Humphrey Bolton", "CC BY-SA 2.0", _BYSA + "2.0",
        "A Bronze Age cairn on the summit of Foel Drygarn", "Carnedd o’r Oes Efydd ar gopa Foel Drygarn"),
    "On a clear day you can see for miles - geograph.org.uk - 1614409.jpg": ("Graham Horn", "CC BY-SA 2.0", _BYSA + "2.0",
        "Cefn Carnedd, the prominent hill above Caersws, seen from the east", "Cefn Carnedd, y bryn amlwg uwchben Caersŵs, o’r dwyrain"),
    "Crug Hywel - geograph.org.uk - 5862738.jpg": ("Alan Hughes", "CC BY-SA 2.0", _BYSA + "2.0",
        "The flat top of Crug Hywel above Crickhowell", "Pen gwastad Crug Hywel uwchben Crucywel"),
    "Pen-y-Crug - Ditch and Ramparts - geograph.org.uk - 6617467.jpg": ("Colin Smith", "CC BY-SA 2.0", _BYSA + "2.0",
        "The ditches and ramparts of Pen y Crug", "Ffosydd a rhagfuriau Pen y Crug"),
    "Hillfort banks on Coed y Bwnydd in bluebell season - geograph.org.uk - 1869879.jpg": ("Jeremy Bolwell", "CC BY-SA 2.0", _BYSA + "2.0",
        "Bluebells on the banks of Coed y Bwnydd hillfort", "Clychau’r gog ar gloddiau caer fryn Coed y Bwnydd"),
    "Y Bwlwarcau - geograph.org.uk - 5542706.jpg": ("Alan Hughes", "CC BY-SA 2.0", _BYSA + "2.0",
        "The banks of Y Bwlwarcau on Mynydd Margam", "Cloddiau’r Bwlwarcau ar Fynydd Margam"),
    "Castell Odo 609772.jpg": ("Eric Jones", "CC BY-SA 2.0", _BYSA + "2.0",
        "Castell Odo on Mynydd Ystum near Aberdaron", "Castell Odo ar Fynydd Ystum ger Aberdaron"),
    "The eastern ramparts of Dinas Dinorwig - geograph.org.uk - 4754566.jpg": ("Christine Johnstone", "CC BY-SA 2.0", _BYSA + "2.0",
        "The eastern ramparts of Dinas Dinorwig", "Rhagfuriau dwyreiniol Dinas Dinorwig"),
    "Moel y Gaer, Llanbedr.jpg": ("David Quinn", "CC BY-SA 2.0", _BYSA + "2.0",
        "Moel y Gaer above Llanbedr Dyffryn Clwyd", "Moel y Gaer uwchben Llanbedr Dyffryn Clwyd"),
    "Ramparts at Gaer Fawr hill fort - geograph.org.uk - 568617.jpg": ("Philip Ingram", "CC BY-SA 2.0", _BYSA + "2.0",
        "Ramparts of Gaer Fawr hill fort in the oak wood", "Rhagfuriau bryngaer Gaer Fawr yn y coed derw"),
    "Breidden Hill - geograph.org.uk - 676305.jpg": ("John Horner", "CC BY-SA 2.0", _BYSA + "2.0",
        "The summit of Breidden Hill, crowned by the Breiddin hillfort", "Copa Bryn y Breiddin, a bryngaer y Breiddin arno"),
    "Llanymynech Hill - geograph.org.uk - 3296936.jpg": ("Rude Health", "CC BY-SA 2.0", _BYSA + "2.0",
        "Llanymynech Hill on the border of Powys and Shropshire", "Bryn Llanymynech ar y ffin rhwng Powys a Swydd Amwythig"),
    "Ramparts and Ditch, Moel y Gaer, Rhosesmor - geograph.org.uk - 7429337.jpg": ("Chris Andrews", "CC BY-SA 2.0", _BYSA + "2.0",
        "The rampart and ditch of Moel y Gaer hillfort, Rhosesmor", "Rhagfur a ffos bryngaer Moel y Gaer, Rhosesmor"),
    "Moel Fenlli, yn y bore bach, yng Ngorffennaf 2024 - early morning drone image of Moel Fenlli, Clwydian Hills, in the country of Wales 22.jpg": ("Llywelyn2000", "CC BY-SA 4.0", _BYSA + "4.0",
        "Foel Fenlli hillfort in the Clwydian Range at dawn", "Bryngaer Moel Fenlli ym Mryniau Clwyd ar doriad gwawr"),
    "Bryngaer, Pendinas - Pendinas Hillfort - geograph.org.uk - 3991280.jpg": ("Ian Medcalf", "CC BY-SA 2.0", _BYSA + "2.0",
        "The ramparts of Pen Dinas hillfort above Aberystwyth", "Rhagfuriau bryngaer Pen Dinas uwchben Aberystwyth"),
    "The fort wall on Garn Boduan - geograph.org.uk - 5843739.jpg": ("David Medcalf", "CC BY-SA 2.0", _BYSA + "2.0",
        "The stone wall of the hillfort on Garn Boduan", "Mur cerrig y fryngaer ar Garn Boduan"),
    "Roundhouse at Dinas Dinlle hill fort - geograph.org.uk - 7728373.jpg": ("Eirian Evans", "CC BY-SA 2.0", _BYSA + "2.0",
        "The great roundhouse inside Dinas Dinlle hillfort", "Y tŷ crwn mawr y tu mewn i fryngaer Dinas Dinlle"),
    "Heading northeast towards Castle Mound on Twmbarlwm above Risca - geograph.org.uk - 7940573.jpg": ("Colin Park", "CC BY-SA 2.0", _BYSA + "2.0",
        "Inside the hillfort on Twmbarlwm, looking to the castle mound", "Y tu mewn i’r fryngaer ar Dwmbarlwm, tua’r twmpath castell"),
    "Sudbrook Camp - geograph.org.uk - 7316516.jpg": ("M J Roscoe", "CC BY-SA 2.0", _BYSA + "2.0",
        "The banks of Sudbrook Camp on the Severn shore", "Cloddiau Caer Sudbrook ar lan Hafren"),
    "Bracken-clad Mynydd y Gaer - geograph.org.uk - 6301009.jpg": ("Alan Hughes", "CC BY-SA 2.0", _BYSA + "2.0",
        "Mynydd y Gaer, the mountain of the fort, in the hills of Morgannwg between Bridgend and Llantrisant",
        "Mynydd y Gaer ym mryniau Morgannwg rhwng Pen-y-bont ar Ogwr a Llantrisant"),
    "Jesus-College-MS-111 00115 58r (cropped) Brut y Tywysogion.jpg": ("Hywel Fychan ap Hywel Goch and others; Jesus College, Oxford", "CC BY 4.0", _BY + "4.0/",
        "The chronicle of the princes in the Red Book of Hergest, written about 1400", "Cronicl y tywysogion yn Llyfr Coch Hergest, a ysgrifennwyd tua 1400"),
    "Chronical of the Princes (f.260).jpg": ("Medieval scribe; National Library of Wales, Peniarth MS 20", "CC0", _CC0,
        "A page of Brut y Tywysogion in Peniarth 20", "Tudalen o Frut y Tywysogion yn Peniarth 20"),
    "Catgualart fili' catguolaum obiit.png": ("Medieval scribe; British Library, Harley MS 3859", "Public domain", _PD,
        "The Annals of Wales in Harley 3859, the oldest copy of the History of the Britons", "Blwyddnodion Cymru yn Harley 3859, y copi hynaf o Hanes y Brythoniaid"),
    "Liber Landavensis binding.png": ("Medieval craftsman; National Library of Wales", "CC0", _CC0,
        "The binding of the Book of Llandaf", "Rhwymiad Llyfr Llandaf"),
    "Llyfr Gwyn Rhydderch f. 45 r. Beginning of Macsen Wledig.png": ("Medieval scribe; National Library of Wales", "CC0", _CC0,
        "The opening of the Dream of Macsen Wledig in the White Book of Rhydderch", "Dechrau Breuddwyd Macsen Wledig yn Llyfr Gwyn Rhydderch"),
    "Hendregadredd Manuscript-small.jpg": ("Medieval scribe; National Library of Wales", "Public domain", _PD,
        "A page of the Hendregadredd Manuscript", "Tudalen o Lawysgrif Hendregadredd"),
    "Jesus-College-MS-119 00007 2r.jpg": ("Jesus College, Oxford; photograph by the Bodleian Libraries", "CC BY 4.0", _BY + "4.0/",
        "A later owner’s note in the Book of the Anchorite: it was written for Gruffudd ap Llywelyn of Cantref Mawr in 1346", "Nodyn gan berchennog diweddarach yn Llyfr Ancr: fe’i hysgrifennwyd i Ruffudd ap Llywelyn o’r Cantref Mawr yn 1346"),
    "Llyfr du Basing (4401103).jpg": ("Gutun Owain and an earlier scribe; National Library of Wales", "CC0", _CC0,
        "A page of the Black Book of Basingwerk", "Tudalen o Lyfr Du Basing"),
    "Peniarth, Merionethshire 06.jpeg": ("Thomas Nicholls", "Public domain", _PD,
        "Peniarth, near Tywyn, home of the Peniarth manuscripts until 1904", "Peniarth, ger Tywyn, cartref llawysgrifau Peniarth hyd 1904"),
    "Yny_Lhyvyr_hwnn_title_page.jpg": ("Sir John Price; National Library of Wales", "CC0", _CC0,
        "The title page of Yny lhyvyr hwnn, 1546, the first book printed in Welsh", "Wyneb-ddalen Yny lhyvyr hwnn, 1546, y llyfr cyntaf a argraffwyd yn Gymraeg"),
    "WYNNE, Ellis (1671-1734). Gweledigaetheu y bardd cwsc. London; E. Powell, 1703.jpg": ("Ellis Wynne; photograph by Christie’s", "Public domain", _PD,
        "The title page of the first edition of the Visions of the Sleeping Bard, 1703", "Wyneb-ddalen argraffiad cyntaf Gweledigaetheu y Bardd Cwsc, 1703"),
    "Drych y Prif Oesoedd Ab Owen (Carreg Arthur, Abertawe).jpg": ("From O. M. Edwards’s edition of Drych y Prif Oesoedd", "Public domain", _PD,
        "Carreg Arthur on Gower, from O. M. Edwards’s edition of Drych y Prif Oesoedd", "Carreg Arthur ar Benrhyn Gŵyr, o argraffiad O. M. Edwards o Ddrych y Prif Oesoedd"),
})
PAGE.update({
    "story-bruts.html": "c:Jesus-College-MS-111 00115 58r (cropped) Brut y Tywysogion.jpg",
    "book-llandeilo.html": "g:trea-st-chad",
    "book-juvencus.html": "c:Juvencus cryptogram.jpg@50% 35%",  # the manuscript itself (Ifan, 16 November 2026)
    "book-historia.html": "c:Catgualart fili' catguolaum obiit.png",
    "book-llandaf.html": "c:Liber Landavensis binding.png",
    "book-black.html": "g:trea-black-book",
    "book-aneirin.html": "g:trea-book-aneirin",
    "book-taliesin.html": "g:trea-book-taliesin",
    "book-red.html": "g:trea-red-book",
    "book-white.html": "c:Llyfr Gwyn Rhydderch f. 45 r. Beginning of Macsen Wledig.png",
    "book-hendregadredd.html": "c:Hendregadredd Manuscript-small.jpg",
    "book-laws.html": "g:trea-laws-hywel",
    "book-brut-tywysogion.html": "c:Chronical of the Princes (f.260).jpg@50% 30%",
    "book-brut-brenhinedd.html": "p:cadwallon",
    "book-llyfr-ancr.html": "c:Jesus-College-MS-119 00007 2r.jpg",
    "book-basingwerk.html": "c:Llyfr du Basing (4401103).jpg",
    "book-peniarth.html": "c:Peniarth, Merionethshire 06.jpeg",
    "book-yny.html": "c:Yny_Lhyvyr_hwnn_title_page.jpg",
    "book-testament.html": "p:william-salesbury",
    "book-bible.html": "g:trea-bible-1588",
    "book-bardd-cwsc.html": "c:WYNNE, Ellis (1671-1734). Gweledigaetheu y bardd cwsc. London; E. Powell, 1703.jpg",
    "book-drych.html": "c:Drych y Prif Oesoedd Ab Owen (Carreg Arthur, Abertawe).jpg",
    "book-myvyrian.html": "g:person-iolo-morganwg",
})

# Yr Hen Ogledd, the Old North: the long read and the Men of the North (src/hen_ogledd.py)
EXTRA.update({
    "Cynulliad Cenedlaethol Cymru, Tŷ Hywel, Bae Caerdydd.jpg": ("Senedd Cymru", "CC BY 2.0", _BY + "2.0/",
        "Tŷ Hywel in Cardiff Bay, where the National Assembly for Wales first sat in 1999", "Tŷ Hywel ym Mae Caerdydd, lle bu Cynulliad Cenedlaethol Cymru’n eistedd gyntaf yn 1999"),
    "Castle Rock Edinburgh.jpg": ("Scglossop1", "CC BY-SA 4.0", _BYSA + "4.0",
        "Castle Rock in Edinburgh, Din Eidyn, the stronghold of Mynyddog Mwynfawr and the Gododdin", "Craig y Castell yng Nghaeredin, Din Eidyn, cadarnle Mynyddog Mwynfawr a’r Gododdin"),
    "Dumbarton Castle from the south.JPG": ("Rosser1954", "CC BY-SA 4.0", _BYSA + "4.0",
        "Dumbarton Rock, Alt Clut, the Rock of the Clyde, seat of the kings of Ystrad Clud", "Craig Dumbarton, Alclud, Craig y Clud, sedd brenhinoedd Ystrad Clud"),
    "Dumbarton Castle and rock, south-east view.JPG": ("Rosser1954", "CC BY-SA 4.0", _BYSA + "4.0",
        "The twin peaks of Dumbarton Rock, Alt Clut, which King Arthgal defended against the Vikings in 870", "Dau gopa Craig Dumbarton, Alclud, a amddiffynnodd y Brenin Arthgal rhag y Llychlynwyr yn 870"),
    "Traprain Law from the north.JPG": ("Kim Traynor", "CC BY-SA 3.0", _BYSA + "3.0",
        "Traprain Law, the great hill fort of the Votadini, the Gododdin of Roman times", "Traprain Law, bryngaer fawr y Votadini, Gododdin oes Rhufain"),
    "LindisfarneCastleHolyIsland.jpg": ("Matthew Hunt", "CC BY 2.0", _BY + "2.0",
        "Lindisfarne, Ynys Metcaud, where Urien and the kings of the Britons besieged the Angles for three days and three nights", "Lindisfarne, Ynys Fedcawd, lle gwarchaeodd Urien a brenhinoedd y Brythoniaid ar yr Eingl am dri diwrnod a thair noson"),
    "Lindisfarne Castle, Holy Island, Northumberland MET DP821127.jpg": ("Thomas Girtin; Metropolitan Museum of Art", "CC0", "https://creativecommons.org/publicdomain/zero/1.0/",
        "Lindisfarne, Holy Island, drawn by Thomas Girtin in 1796–97", "Lindisfarne, Ynys Fedcawd, gan Thomas Girtin yn 1796–97"),
    "Arthuret Church and tower, Longtown, Cumbria, England.jpg": ("Rosser1954", "CC BY-SA 4.0", _BYSA + "4.0",
        "Arthuret church by the river Esk, near the field of Arfderydd", "Eglwys Arthuret ger afon Esk, ger maes Arfderydd"),
    "Carved sarcophagus in Govan Old Church.jpg": ("Joedkins", "CC BY-SA 3.0", _BYSA + "3.0",
        "The carved sarcophagus of Govan, made for a king or saint of Strathclyde in the age of its last kings", "Arch gerfiedig Govan, a wnaed i frenin neu sant o Ystrad Clud yn oes ei frenhinoedd olaf"),
    "Castle from pier, Dumbarton, Scotland-LCCN2001705975.jpg": ("Photochrom Print Collection, Library of Congress", "Public domain", _PD,
        "Dumbarton Rock, Alt Clut, from the pier, about 1895", "Craig Dumbarton, Alclud, o’r pier, tua 1895"),
})
PAGE.update({
    "story-hen-ogledd.html": "c:Castle Rock Edinburgh.jpg",
    "person-cynfarch-oer.html": "g:trea-book-taliesin",
    "person-rhun-ab-urien.html": "c:LindisfarneCastleHolyIsland.jpg",
    "person-rhiainfellt.html": "c:Lindisfarne Castle, Holy Island, Northumberland MET DP821127.jpg",
    "person-dyfnwal-hen.html": "c:Dumbarton Castle from the south.JPG",
    "person-nudd-hael.html": "g:trea-red-book",
    "person-mordaf-hael.html": "g:trea-red-book",
    "person-elidir-mwynfawr.html": "g:place-caernarfon",
    "person-dunod-fawr.html": "g:holy-bangor",
    "person-eliffer-gosgorddfawr.html": "c:Arthuret Church and tower, Longtown, Cumbria, England.jpg",
    "person-ceredig-ap-gwallog.html": "g:trea-book-taliesin",
    "person-owain-ap-beli.html": "c:Castle from pier, Dumbarton, Scotland-LCCN2001705975.jpg",
    "person-arthgal.html": "c:Dumbarton Castle and rock, south-east view.JPG",
    "person-owain-foel.html": "c:Carved sarcophagus in Govan Old Church.jpg",
    "person-talhaearn.html": "g:trea-book-taliesin",
    "person-gwenddolau.html": "c:Arthuret Church and tower, Longtown, Cumbria, England.jpg",
    "person-mynyddog-mwynfawr.html": "c:Castle Rock Edinburgh.jpg",
})

# Pages that keep the picture they already have at the top (nothing to replace).
SKIP = {"index.html"}


def _parse(ref):
    """A picture's files, size and credit. A ref may end in "@x% y%" to say where the subject sits in the frame."""
    ref, _, at = ref.partition("@")
    p = _parse1(ref)
    if at:
        p["pos"] = at
    return p


def _parse1(ref):
    kind, key = ref.split(":", 1)
    if kind == "g":
        f, by, lic, licu, en, cy, w, h = GP.GALLERY[key]
        return dict(src=f"gallery/{key}.webp", small=f"gallery/{key}-s.webp", w=w, h=h, file=f, by=by, lic=lic, licu=licu, en=en, cy=cy, pos="50% 30%" if h > w * .9 else "50% 50%")
    if kind == "p":
        ph = PH.PERSON_PHOTOS[key]
        f, en, cy = ph[:3]
        cr = ph[3] if len(ph) > 3 else ""
        loc = _LOCAL[f]
        return dict(src=f"photos/{loc[0]}.webp", small=f"photos/{loc[0]}-s.webp", w=loc[1], h=loc[2], file=f, by=cr, lic="", licu="", en=en, cy=cy, pos="50% 30%")
    if kind == "c":
        by, lic, licu, en, cy = EXTRA[key]
        loc = _LOCAL.get(key)
        if loc:
            return dict(src=f"photos/{loc[0]}.webp", small=f"photos/{loc[0]}-s.webp", w=loc[1], h=loc[2], file=key, by=by, lic=lic, licu=licu, en=en, cy=cy,
                        pos="50% 30%" if loc[2] > loc[1] * .9 else "50% 50%")
        u = COMMONS + "Special:FilePath/" + _q(key, safe="")  # until tools/fetch_photos.py has kept a copy on the site
        return dict(src=u + "?width=1280", small=u + "?width=600", w=1280, h=853, file=key, by=by, lic=lic, licu=licu, en=en, cy=cy, pos="50% 50%", remote=True)
    if kind == "q":
        ph = PH.PLACE_PHOTOS[key]
        f, en, cy = ph[:3]
        cr = ph[3] if len(ph) > 3 else ""
        loc = _LOCAL[f]
        return dict(src=f"photos/{loc[0]}.webp", small=f"photos/{loc[0]}-s.webp", w=loc[1], h=loc[2], file=f, by=cr, lic="", licu="", en=en, cy=cy,
                    pos="50% 30%" if loc[2] > loc[1] * .9 else "50% 50%")
    if kind == "t":
        pr = TN.BY_ID[key]
        t = pr["then"]
        return dict(src=f"thennow/{key}-then.webp", small=f"thennow/{key}-then-s.webp", w=1200, h=round(1200 / pr["ar"]), file=t[0], by=t[1], lic=t[2], licu=t[3],
                    en=f'{pr["en"]}, {t[4]}: {t[6]}', cy=f'{pr["cy"]}, {t[5]}: {t[7]}', pos="50% 50%")
    if kind == "l":
        ph = A.LEGEND_PHOTOS[key]
        return dict(src=f"legends/{key}.webp", small=f"legends/{key}-s.webp", w=1280, h=853, file=ph[0], by=ph[1], lic=ph[2], licu=ph[3], en=ph[4], cy=ph[5], pos=ph[6])
    raise KeyError(ref)


def check():
    """Stop the build if a picture named here is missing (a typo, or a gallery picture taken out)."""
    for ref in list(ERA.values()) + list(PAGE.values()) + W10:
        p = _parse(ref)
        if p.get("remote"):
            continue
        for f in (p["src"], p["small"]):
            if not os.path.exists(os.path.join(_HERE, "static", f)):
                raise SystemExit(f"src/pictures.py: {ref} has no file {f}")


def for_page(path, era=None):
    """The picture code for the top of a page, or None. era is no longer used to fill a gap: a page without a picture of
    its own gets none here, and dress() puts it on the MISSING list, which stops the build."""
    if path in SKIP:
        return None
    if path in PAGE:
        return PAGE[path]
    m = re.match(r"place-(.+)\.html$", path)
    if m:
        pid = m.group(1)
        if "place-" + pid in GP.GALLERY:
            return "g:place-" + pid
        ph = PH.PLACE_PHOTOS.get(pid)
        if ph and ph[0] in _LOCAL:
            return "q:" + pid
    m = re.match(r"person-(.+)\.html$", path)
    if m:  # their own portrait, or the place, church or manuscript tied to them (src/photos2.py PERSON_PHOTOS_MORE)
        slug = m.group(1)
        if "person-" + slug in GP.GALLERY:
            return "g:person-" + slug
        ph = PH.PERSON_PHOTOS.get(slug)
        if ph and ph[0] in _LOCAL:
            return "p:" + slug
    m = re.match(r"(?:era|pack)-(.+)\.html$", path)
    if m and m.group(1) in ERA:
        return ERA[m.group(1)]
    return None


# Pages built with a page-top band but no picture of their own (filled by dress(); build.py calls check_missing()).
MISSING = []


def check_missing():
    """Stop the build if any page has no picture of its own, rather than quietly showing an unrelated one."""
    if MISSING:
        raise SystemExit("src/pictures.py: these pages have no picture of their own. Give each a line in PAGE "
                         "(a picture of its subject, or a fitting stand-in), never its age's picture:\n  " + "\n  ".join(sorted(set(MISSING))))


def framed(path, ref):
    """A tall portrait at the top of a person's page is shown whole in a frame on the right (on a computer), in front of
    a soft copy of itself, rather than cut into a wide band through the face."""
    if not path.startswith("person-"):
        return False
    p = _parse(ref)
    real = SH.size(p["src"]) or (p["w"], p["h"])
    return real[1] > real[0] * 1.05


def _bi(en, cy):
    return f'<span class="l-en" lang="en">{en}</span><span class="l-cy" lang="cy">{cy}</span>'


def credit(ref, own=None):
    p = _parse(ref)
    if own:
        p["en"], p["cy"] = own
    who = _esc(p["by"]) if p["by"] else ""
    lic = f'<a href="{_esc(p["licu"])}" target="_blank" rel="noopener license">{_esc(p["lic"])}</a>' if p["lic"] else ""
    bits = ", ".join(x for x in (who, lic) if x)
    bits = _bi(bits, bits.replace("Public domain", "Parth cyhoeddus")) if bits else ""
    return (f'<p class="hero-credit">{_bi("Picture", "Llun")}: {_bi(_esc(p["en"]), _esc(p["cy"]))}'
            f'{" · " + bits if bits else ""} · <a href="{COMMONS}File:{_q(p["file"].replace(" ", "_"), safe="")}" target="_blank" rel="noopener">Wikimedia Commons</a></p>')


def hero_img(ref, frame=False, own=None):
    p = _parse(ref)
    if own:
        p["en"], p["cy"] = own
    real = SH.size(p["src"])
    if real:
        p["w"], p["h"] = real
    if (real and SH.hero_small(*real)) or (frame and real):
        # Too small to fill the band without blurring (Ifan, 16 November 2026): shown whole, at no more than its real
        # size, in a frame on the right, in front of a soft blurred copy of itself that fills the band.
        if SH.hero_small(*real):
            SH.SMALL.setdefault(p["src"], (real[0], real[0], "page top, shown framed"))
        phone = " framed-phone" if real[0] < 390 or real[1] < 240 else ""
        return (f'<img class="scene photo hero-blur{phone}" src="{p["small"]}" alt="" decoding="async" style="object-fit:cover;object-position:{p["pos"]}">'
                f'<img class="hero-frame{phone}" src="{p["src"]}" width="{p["w"]}" height="{p["h"]}" alt="{_alt(p)}" decoding="async" fetchpriority="high" '
                f'style="--fh:{p["h"]}px;--r:{p["h"] / p["w"]:.4f}">')
    return (f'<img class="scene photo" src="{p["src"]}" srcset="{p["small"]} 600w, {p["src"]} {p["w"]}w" sizes="100vw" '
            f'width="{p["w"]}" height="{p["h"]}" alt="{_alt(p)}" decoding="async" fetchpriority="high" style="object-fit:cover;object-position:{p["pos"]}">')


def _alt(p):
    """The page-top picture says what it shows (second review, 19 Nov 2026): its caption, "English‖Cymraeg", and each
    page keeps its own half (src/welshpages.py, attr_lang). Cards and blurred copies stay alt="": the words beside them say it."""
    en, cy = (_esc(p["en"]) or "").replace("‖", " "), (_esc(p["cy"] or p["en"]) or "").replace("‖", " ")
    return f"{en}‖{cy}" if en else ""


def card_img(path, era=None, sizes="(max-width: 700px) 100vw, 40vw", small=False):
    """The picture for a card that links to a page (a long read, a legend, an age), or None.
    sizes tells the browser how wide the card is drawn, so phones fetch the 600 px picture when that is enough."""
    ref = for_page(path, era) or (ERA.get(era) if era and not path else None)  # a card with no page of its own (quiz.html#game) may take its age's
    if not ref:
        return None
    p = _parse(ref)
    if small:   # only the 600 px copy, for pages of many cards (the 3D page, seventh site check, 25 Nov 2026)
        return (f'<img class="scene photo" src="{p["small"]}" alt="" loading="lazy" decoding="async" style="object-fit:cover;object-position:{p["pos"]}">')
    return (f'<img class="scene photo" src="{p["small"]}" srcset="{p["small"]} 600w, {p["src"]} {p["w"]}w" sizes="{sizes}" '
            f'width="{p["w"]}" height="{p["h"]}" alt="" loading="lazy" decoding="async" style="object-fit:cover;object-position:{p["pos"]}">')


_HDR = re.compile(r'<header class="era-hero([^"]*)"([^>]*)>')
_ART = re.compile(r'<div class="hero-art">.*?</svg></div>', re.S)
_ILL = re.compile(r'<svg class="ill"[^>]*>.*?</svg>', re.S)


# A picture shared by two pages can carry its own caption on one of them: page: (English, Cymraeg)
CAPTION = {
    "story-first-post-bus-llanidloes.html": ("The Old Market Hall in Llanidloes, the town where Britain’s Post Bus service began on 20 February 1967",
                                             "Yr Hen Neuadd Farchnad yn Llanidloes, y dref lle dechreuodd gwasanaeth Bws Post Prydain ar 20 Chwefror 1967"),
    "story-fireman-sam-tan-wales.html": ("The Old Bridge at Pontypridd, the town that gave the first half of its name to Pontypandy",
                                         "Yr Hen Bont ym Mhontypridd, y dref a roddodd hanner cyntaf enw Pontypandy"),
}


def dress(path, era, html):
    """Put the page's picture at the top of the page, in place of the drawn scene, with its credit."""
    m = _HDR.search(html)
    if not m:
        return html
    end = html.find("</header>", m.end())
    seg = html[m.start():end]
    h1 = re.search(r"<h1[^>]*>(.*?)</h1>", seg, re.S)
    word = max((len(w) for w in re.split(r"\s+|(?<=[-–])", re.sub(r"<[^>]+>|&\w+;", " ", h1.group(1)))), default=0) if h1 else 0
    if word > 14:   # a very long word in the title: the phone title is sized to hold it whole (src/v6.css)
        seg = seg.replace("<h1", f'<h1 style="--word:{word}"', 1)
    if 'class="scene photo"' in seg:  # a legend with its own photograph already: only its details are added
        own = re.search(r'src="legends/([\w-]+)\.webp"', seg)
        if own and own.group(1) in A.LEGEND_PHOTOS and "hero-credit" not in seg:
            k = seg.rfind("</div>")
            seg = seg[:k] + credit("l:" + own.group(1)) + seg[k:]
        return html[:m.start()] + seg + html[end:]
    ref = for_page(path, era)
    if not ref:
        MISSING.append(path)
        return html
    cred = credit(ref, CAPTION.get(path))
    pic = hero_img(ref, frame=framed(path, ref), own=CAPTION.get(path))
    pic, cut, frame = pic.partition('<img class="hero-frame')
    frame = cut + frame
    pic = f'<div class="hero-art{" framed" if frame else ""}">{pic}</div>'
    if '<div class="hero-art">' in seg:
        seg = _ART.sub(lambda _: pic, seg, count=1)
    else:
        seg = _ILL.sub("", seg, count=1)
        seg = seg.replace(m.group(0), f'<header class="era-hero has-art{m.group(1)}"{m.group(2)}>{pic}', 1)
    k = seg.rfind("</div>")
    if frame:   # the picture stands beside the words with its details straight under it (Ifan, 22 December 2026)
        w = seg.index('<div class="wrap">') + len('<div class="wrap">')
        seg = f'{seg[:w]}<div class="hero-words">{seg[w:k]}</div><div class="hero-fig">{frame}{cred}</div>{seg[k:]}'
    else:
        seg = seg[:k] + cred + seg[k:]
    return html[:m.start()] + seg + html[end:]


# The medieval manuscripts of Wales (src/manuscripts.py): page tops, with the credits from its FIGS.
import manuscripts as _MSS  # noqa: E402
EXTRA.update({f[0]: (f[1], f[2], f[3], f[4], f[5]) for f in _MSS.FIGS.values() if f[0] not in EXTRA})
PAGE.update({
    "manuscripts.html": "c:" + _MSS.FIGS["llb-king"][0] + "@50% 25%",
    "book-classbook.html": "c:" + _MSS.FIGS["classbook"][0] + "@50% 30%",
    "book-martianus.html": "c:Martianus Capella, Cosmography.jpg@50% 30%",  # a real manuscript of the book (Ifan, 16 November 2026)
    "book-computus.html": "c:" + _MSS.FIGS["computus-easter"][0] + "@50% 30%",
    "book-ricemarch-psalter.html": "c:Ricemarch Psalter, Psalm 1.JPG@50% 20%",
    "book-de-trinitate.html": "g:holy-llanbadarn",
    "book-annales.html": "c:Catgualart fili' catguolaum obiit.png",
    "book-vespasian.html": "g:place-llanilltud",
    "book-chirk.html": "c:ChirkCodex.png@50% 30%",
    "book-peniarth-28.html": "c:Laws of Hywel Dda (f.1.v) King Hywel cropped.jpg@50% 30%",
    "book-boston.html": "c:Boston Welsh Law Ms (f.6.v).jpg@50% 30%",
    "book-peniarth-6.html": "c:Branwen drudwy.JPG@50% 40%",
    "book-peniarth-16.html": "c:" + _MSS.FIGS["macsen"][0] + "@50% 30%",
    "book-peniarth-17.html": "g:person-gruffudd-ap-cynan",
    "book-llanstephan-1.html": "c:" + _MSS.FIGS["pen44"][0] + "@50% 30%",
    "book-jesus-20.html": "g:place-dinefwr",
    "book-talgarth.html": "g:trea-red-book",
    "book-myddfai.html": "g:land-llyn-y-fan",
    "book-llanbeblig.html": "c:" + _MSS.FIGS["llb-annunciation"][0] + "@50% 30%",
    "book-cwta-cyfarwydd.html": "c:" + _MSS.FIGS["cwta"][0] + "@50% 30%",
    "book-lewys-glyn-cothi.html": "g:place-rhaglan",
    "book-gwyn-hergest.html": "c:" + _MSS.FIGS["hergest"][0],
})


# Wales in 10 minutes: one picture on each of the seventeen steps.
W10 = ["g:land-yr-wyddfa", "g:place-pentreifan", "g:person-caratacus", "g:place-caerleon", "g:place-stdavids", "g:person-rhodri-mawr",
       "g:trea-laws-hywel", "g:place-mathrafal", "g:person-gruffudd-ap-llywelyn", "g:place-strataflorida", "g:person-llywelyn-ap-gruffudd",
       "g:place-cilmeri", "g:trea-pennal-letter", "g:trea-bible-1588", "g:place-merthyr", "g:place-celyn", "g:place-senedd"]


def small_fig(ref, cls="w10-pic"):
    """A small picture with its caption and credit, for inside a card or step."""
    p = _parse(ref)
    who = ", ".join(x for x in (_esc(p["by"]), _esc(p["lic"])) if x)
    return (f'<figure class="{cls}"><img src="{p["small"]}" width="{p["w"]}" height="{p["h"]}" alt="{_esc(p["en"] + "‖" + p["cy"])}" loading="lazy" decoding="async" '
            f'style="object-position:{p["pos"]}"><figcaption>{_bi(_esc(p["en"]), _esc(p["cy"]))} · '
            f'<a href="{COMMONS}File:{_q(p["file"].replace(" ", "_"), safe="")}" target="_blank" rel="noopener">{who + ", " if who else ""}Wikimedia Commons</a></figcaption></figure>')

# Yma o Hyd: how the Welsh language came back (src/welshrevival.py)
EXTRA["Dafydd Iwan, Caerfyrddin, 2023, Cymdeithas yr Iaith.jpg"] = ("Cwmcafit", "CC BY-SA 4.0", _BYSA + "4.0",
    "Dafydd Iwan sings Yma o Hyd to the Cymdeithas yr Iaith census rally in Carmarthen, January 2023",
    "Dafydd Iwan yn canu Yma o Hyd i rali cyfrifiad Cymdeithas yr Iaith yng Nghaerfyrddin, Ionawr 2023")
PAGE["story-welsh-revival.html"] = "c:Dafydd Iwan, Caerfyrddin, 2023, Cymdeithas yr Iaith.jpg@50% 40%"

# the photo of each town, for its own page (src/town_pics.py, src/townpages.py)
import town_pics as _TP  # noqa: E402
EXTRA.update({k: v for k, v in _TP.EXTRA.items() if k not in EXTRA})

# The Juvencus manuscript itself, for its book page and its card (Ifan, 16 November 2026)
EXTRA["Wallace Monument, Stirling, Scotland-LCCN2002695056.jpg"] = ("Detroit Publishing Company, Library of Congress", "Public domain", _PD,
    "The Wallace Monument above Stirling, a photochrom of about 1890 to 1900", "Cofeb Wallace uwchben Stirling, ffotocrom tua 1890 i 1900")
import losttribes as _LTP  # noqa: E402
EXTRA[_LTP.TOP] = _LTP.TOP_CREDIT
import cromwell as _OCWP  # noqa: E402  (Oliver Cromwell's Welsh roots: the Cooper portrait)
EXTRA[_OCWP.TOP] = _OCWP.TOP_CREDIT
PAGE["story-cromwell-welsh-roots.html"] = "c:" + _OCWP.TOP + "@50% 30%"
PAGE["story-lost-tribes.html"] = "c:" + _LTP.TOP + "@50% 40%"
EXTRA["Juvencus cryptogram.jpg"] = ("Cambridge University Library, MS Ff.4.42", "Public domain", _PD,
    "A page of the Juvencus manuscript, with a cryptogram naming Cymelliauc, thought to be Bishop Cyfeilliog, 9th century",
    "Tudalen o lawysgrif Juvencus, gyda chryptogram yn enwi Cymelliauc, y credir mai’r Esgob Cyfeilliog ydoedd, y nawfed ganrif")

# Martianus Capella's book in a medieval copy, for its book page and card (Ifan, 16 November 2026)
EXTRA["Martianus Capella, Cosmography.jpg"] = ("Biblioteca Medicea Laurenziana, Florence, San Marco 190", "Public domain", _PD,
    "Martianus Capella's book in another medieval copy, 11th century: the plan of the heavens",
    "Llyfr Martianus Capella mewn copi canoloesol arall, yr 11eg ganrif: cynllun y nefoedd")

# Silver in the hills (src/silver.py): an Aberystwyth shilling of Charles I with the feathers and Bushell's open book
import silver as _SILV
EXTRA[_SILV.TOP] = _SILV.TOP_CREDIT
PAGE["story-silver-and-lead.html"] = "c:" + _SILV.TOP + "@50% 50%"

# The Copper Kingdom (src/copper.py): the great pit of the Parys mine about 1790, after Julius Caesar Ibbetson
import copper as _COPP
EXTRA[_COPP.TOP] = _COPP.TOP_CREDIT
PAGE["story-copper-kingdom.html"] = "c:" + _COPP.TOP + "@50% 50%"
# Copperopolis (src/copperopolis.py): the Hafod works on the Tawe, painted by James Harris
import copperopolis as _CPOP
EXTRA[_CPOP.TOP] = _CPOP.TOP_CREDIT
PAGE["story-copperopolis.html"] = "c:" + _CPOP.TOP + "@50% 50%"
# Rebecca’s Roads (src/rebecca.py): Rebecca and her daughters at a gate, Illustrated London News, 1843
import rebecca as _RBP
EXTRA[_RBP.TOP] = _RBP.TOP_CREDIT
PAGE["story-rebecca-riots.html"] = "c:" + _RBP.TOP + "@50% 50%"
# The Eisteddfod (src/eisteddfod.py): the Maes from the air, Llŷn and Eifionydd, 2023
import eisteddfod as _EIP
EXTRA[_EIP.TOP] = _EIP.TOP_CREDIT
PAGE["story-eisteddfod.html"] = "c:" + _EIP.TOP + "@50% 50%"
# The Welsh longhouse (src/longhouse.py): Cilewent at St Fagans
import longhouse as _LHP
EXTRA[_LHP.TOP] = _LHP.TOP_CREDIT
PAGE["story-welsh-longhouse.html"] = "c:" + _LHP.TOP + "@50% 55%"
# The medieval hall-houses (src/hallhouse.py): Llwyn Celyn; the cottages (src/cottages.py): Nant Wallter
import hallhouse as _HHP
import cottages as _COTP
EXTRA[_HHP.TOP] = _HHP.TOP_CREDIT
PAGE["story-hall-houses.html"] = "c:" + _HHP.TOP + "@50% 45%"
EXTRA[_COTP.TOP] = _COTP.TOP_CREDIT
PAGE["story-cottages.html"] = "c:" + _COTP.TOP + "@50% 50%"
# The chapels (src/chapels.py): Maesyronnen; the ironworkers' terraces (src/terraces.py): Rhyd-y-car
import chapels as _CHPP
import terraces as _TERP
EXTRA[_CHPP.TOP] = _CHPP.TOP_CREDIT
PAGE["story-chapels.html"] = "c:" + _CHPP.TOP + "@50% 55%"
EXTRA[_TERP.TOP] = _TERP.TOP_CREDIT
PAGE["story-terraces.html"] = "c:" + _TERP.TOP + "@50% 50%"
# The gentry houses (src/gentry.py): Plas Mawr; the old churches (src/oldchurches.py): St Teilo's at St Fagans
import gentry as _GENP
import oldchurches as _OCHP
EXTRA[_GENP.TOP] = _GENP.TOP_CREDIT
PAGE["story-gentry-houses.html"] = "c:" + _GENP.TOP + "@50% 40%"
EXTRA[_OCHP.TOP] = _OCHP.TOP_CREDIT
PAGE["story-old-churches.html"] = "c:" + _OCHP.TOP + "@50% 40%"
_TRET_HALL = _HHP.FIGS["tret-hall"]
EXTRA[_TRET_HALL[0]] = _TRET_HALL[1:6]
PAGE["topic-buildings.html"] = "c:" + _TRET_HALL[0]

# ---------- pages that took their age's picture until 17 November 2026 (Ifan: "every page an appropriate picture") ----------
# The ready-made days out (src/visitplan.py): each shows the place its area is pictured by; the planner a castle day out.
import visitplan as _VP  # noqa: E402
for _a in _VP.AREAS:
    _r = for_page(f"place-{_a[6]}.html")
    if _r:
        PAGE.setdefault(f"visit-{_a[0]}.html", _r)
PAGE.update({
    "visit.html": "g:cast-carreg-cennen",
    # Which figure from history are you? Cardiff City Hall, home of the marble Heroes of Wales
    "hero.html": "g:buil-city-hall",
    # the Triads are kept in the Red Book of Hergest and other old books
    "triads.html": "g:trea-red-book@50% 30%",
    # the National Library of Wales keeps many of the old pictures on the site
    "picture-credits.html": "g:place-library",
    # Agricola took Môn in AD 77 and built the fort of Segontium across the Menai to hold it
    "battle-agricola-and-mon.html": "g:place-segontium",
})
# the pages split off the three longest lists (site review, 4 Dec 2026): each takes its list page's picture
for _m in ("january", "february", "march", "april", "may", "june", "july", "august", "september", "october", "november", "december"):
    PAGE.setdefault(f"onthisday-{_m}.html", PAGE["onthisday.html"])
for _k in "abcdefghijklmnopqrstuvwxyz":
    PAGE.setdefault(f"picture-credits-{_k}.html", PAGE["picture-credits.html"])
PAGE.setdefault("picture-credits-other.html", PAGE["picture-credits.html"])
EXTRA["Prosper Saint-Germain - Germanus of Auxerre against the army of Eocaric during the rebellion of Armorica, 440s.jpg"] = ("Prosper Saint-Germain", "Public domain", _PD,
    "Germanus of Auxerre, who led the Britons at the Alleluia victory, faces an army in Gaul in the 440s, in an old engraving",
    "Garmon o Auxerre, a arweiniodd y Brythoniaid ym muddugoliaeth Haleliwia, yn wynebu byddin yng Ngâl yn y 440au, mewn hen engrafiad")
PAGE["event-the-alleluia-victory.html"] = "c:Prosper Saint-Germain - Germanus of Auxerre against the army of Eocaric during the rebellion of Armorica, 440s.jpg@50% 40%"
# Trefeca: Coleg Trefeca, the house where Howell Harris gathered his community, the Teulu
EXTRA["Coleg Trefeca buildings - geograph.org.uk - 8403921.jpg"] = ("Joseph French", "CC BY-SA 2.0", _BYSA + "2.0",
    "Coleg Trefeca near Talgarth, the house where Howell Harris gathered his community, the Family of Trefeca, in 1752",
    "Coleg Trefeca ger Talgarth, y tŷ lle casglodd Howell Harris ei gymuned, Teulu Trefeca, yn 1752")
PAGE["place-trefeca.html"] = "c:Coleg Trefeca buildings - geograph.org.uk - 8403921.jpg@50% 45%"

# The Croes Naid (src/constantine.py): Conwy, where the abbey of Aberconwy stood
import constantine as _CONST
EXTRA[_CONST.TOP] = _CONST.TOP_CREDIT
PAGE["story-croes-naid.html"] = "c:" + _CONST.TOP + "@50% 50%"

# The Thirteen Treasures (src/treasures.py): Dumbarton Rock, the court of Rhydderch Hael
import treasures as _TT
EXTRA[_TT.TOP] = EXTRA.get(_TT.TOP, _TT.TOP_CREDIT)
PAGE["story-thirteen-treasures.html"] = "c:" + _TT.TOP + "@50% 50%"

# Water and the drowned valleys (src/drowned.py): the Cofiwch Dryweryn wall at Llanrhystud on the long read, and the
# pictures of its new places, people and events (shown from Commons until tools/fetch_photos.py keeps copies)
# Coins found in Wales (src/coins.py): the Llanfaches hoard at the top of the long read
import coins as _CNSP
EXTRA[_CNSP.TOP] = _CNSP.TOP_CREDIT
PAGE["story-coins.html"] = "c:" + _CNSP.TOP + "@50% 50%"

import drowned as _DRVP
EXTRA[_DRVP.TOP] = _DRVP.TOP_CREDIT
PAGE["story-drowned-valleys.html"] = "c:" + _DRVP.TOP + "@50% 55%"
import andragathius as _ANDRP, two_arthurs as _TWOAP
for _fx in (_ANDRP.FIGS["solidus"], _TWOAP.FIGS["llandaf"]):
    EXTRA.setdefault(_fx[0], (_fx[1], _fx[2], _fx[3], _fx[4], _fx[5]))
PAGE["story-andragathius.html"] = "c:" + _ANDRP.TOP + "@50% 50%"   # Andragathius, Arthur I (src/andragathius.py)
PAGE["story-two-king-arthurs.html"] = "c:" + _TWOAP.TOP + "@50% 30%"   # The Two King Arthurs (src/two_arthurs.py)
import arthur_ii as _ART2P
PAGE["story-arthur-ii.html"] = "c:" + _ART2P.TOP + "@50% 70%"
import arthurs_battles as _ABATP
EXTRA[_ABATP.TOP] = _ABATP.FIGS["baeden"][1:6]
PAGE["story-arthurs-battles.html"] = "c:" + _ABATP.TOP + "@50% 50%"   # Where were King Arthur's battles? (src/arthurs_battles.py)   # Arthur II: Athrwys son of Meurig (src/arthur_ii.py)
import earlier_madoc as _EMADP
EXTRA.setdefault(_EMADP.TOP, _EMADP.TOP_CREDIT)
PAGE["story-earlier-madoc.html"] = "c:" + _EMADP.TOP + "@50% 50%"   # The Earlier Madoc, AD 562 (src/earlier_madoc.py)
PAGE["story-cad-goddeu.html"] = "g:trea-book-taliesin"   # Cad Goddeu: the page of the Book of Taliesin with the end of the poem (src/cadgoddeu.py)
PAGE["story-llanwddyn.html"] = "c:" + _DRVP.FIGS["llanwddyn"][0] + "@50% 50%"   # The Drowning of Llanwddyn (src/llanwddyn.py)
for _pg, _k, _at in (("place-vyrnwy.html", "vyrnwy", "50% 50%"), ("place-elan.html", "caban-coch", "50% 50%"),
                     ("place-cofiwch-dryweryn.html", "wall-2008", "50% 55%"), ("person-james-mansergh.html", "mansergh", "50% 25%"),
                     ("person-meic-stephens.html", "wall-wide", "50% 55%"),
                     ("event-llanwddyn-drowned-for-liverpool.html", "llanwddyn", "50% 50%"),
                     ("event-the-elan-valley-water-opens.html", "garreg-ddu", "50% 50%")):
    _fig = _DRVP.FIGS[_k]
    EXTRA[_fig[0]] = (_fig[1], _fig[2], _fig[3], _fig[4], _fig[5])
    PAGE[_pg] = "c:" + _fig[0] + "@" + _at

import museums as _MUSP  # the museums of Wales (src/museums.py): pictures from the gallery
PAGE.update(_MUSP.PAGE_PICS)
PAGE["archives.html"] = "g:place-library"  # Archives and Sources hub (src/archives.py)
PAGE["local-stories.html"] = "g:place-epynt"  # Local Stories hub (src/localstories.py): Mynydd Epynt, where the stories begin
for _k, _fig in _MUSP.FIGS.items():  # the museums added 1 December 2026, one Commons picture each
    EXTRA[_fig[0]] = _fig[1:]
    PAGE["place-" + _k + ".html"] = "c:" + _fig[0] + "@50% 50%"

import unis as _UNIP  # the universities and colleges of Wales (src/unis.py): one Commons picture per college
PAGE["universities.html"] = "c:" + _UNIP.FIGS["aberystwyth-university"][0] + "@50% 50%" if "aberystwyth-university" in _UNIP.FIGS else "g:place-library"
for _k, _fig in _UNIP.FIGS.items():
    EXTRA[_fig[0]] = _fig[1:]
    PAGE["place-" + _k + ".html"] = "c:" + _fig[0] + "@50% 50%"

import cantrefs as _CFP  # the cantrefi of Wales (src/cantrefs.py): one Commons picture per cantref page
PAGE["cantrefi.html"] = "c:" + _CFP.FIGS["cantref-arfon"][0] + "@50% 50%" if "cantref-arfon" in _CFP.FIGS else "g:place-library"
for _k, _fig in _CFP.FIGS.items():
    EXTRA[_fig[0]] = _fig[1:]
    PAGE["place-" + _k + ".html"] = "c:" + _fig[0] + "@50% 50%"

import dams as _DAMP  # the dams and reservoirs of Wales: one picture per place page
for _k, _fig in _DAMP.FIGS.items():
    EXTRA[_fig[0]] = (_fig[1], _fig[2], _fig[3], _fig[4], _fig[5])
    PAGE["place-" + _k + ".html"] = "c:" + _fig[0] + "@50% 50%"

import letters as _LTRSP
EXTRA[_LTRSP.TOP] = _LTRSP.TOP_CREDIT
PAGE["story-lost-letters.html"] = "c:" + _LTRSP.TOP + "@50% 30%"
for _fig in _LTRSP.FIGS.values():
    EXTRA[_fig[0]] = (_fig[1], _fig[2], _fig[3], _fig[4], _fig[5])
import crymychfort as _CRYFP
EXTRA[_CRYFP.TOP] = _CRYFP.TOP_CREDIT
PAGE["story-crymych-fort.html"] = "c:" + _CRYFP.TOP + "@50% 50%"
for _fig in _CRYFP.FIGS.values():
    EXTRA[_fig[0]] = (_fig[1], _fig[2], _fig[3], _fig[4], _fig[5])
import dictionaries as _WDICTP
EXTRA[_WDICTP.TOP] = _WDICTP.TOP_CREDIT
PAGE["story-welsh-dictionaries.html"] = "c:" + _WDICTP.TOP + "@50% 50%"
for _fig in _WDICTP.FIGS.values():
    EXTRA[_fig[0]] = (_fig[1], _fig[2], _fig[3], _fig[4], _fig[5])
import glyndwrwar as _GWARP  # Glyndŵr’s War of Independence and the Pennal Letter: pictures already on the event pages
PAGE["story-glyndwr-war.html"] = "g:person-owain-glyndwr"
PAGE["story-pennal-letter.html"] = "c:" + _GWARP.FIGS["copy"][0] + "@50% 35%"
for _fig in _GWARP.FIGS.values():
    EXTRA.setdefault(_fig[0], (_fig[1], _fig[2], _fig[3], _fig[4], _fig[5]))
import readers as _RDRP
EXTRA[_RDRP.TOP] = _RDRP.TOP_CREDIT
PAGE["story-nation-of-readers.html"] = "c:" + _RDRP.TOP + "@50% 50%"
for _fig in _RDRP.FIGS.values():
    EXTRA[_fig[0]] = (_fig[1], _fig[2], _fig[3], _fig[4], _fig[5])
import hillforts as _HFP
EXTRA[_HFP.TOP] = _HFP.TOP_CREDIT
PAGE["story-hillforts.html"] = "c:" + _HFP.TOP + "@50% 50%"
for _fig in _HFP.FIGS.values():
    EXTRA[_fig[0]] = (_fig[1], _fig[2], _fig[3], _fig[4], _fig[5])
import dustveil as _DUSTVP
EXTRA[_DUSTVP.TOP] = _DUSTVP.TOP_CREDIT
PAGE["story-dust-veil.html"] = "c:" + _DUSTVP.TOP + "@50% 50%"
for _fig in _DUSTVP.FIGS.values():
    EXTRA[_fig[0]] = (_fig[1], _fig[2], _fig[3], _fig[4], _fig[5])
import sunstones as _SUNSP
EXTRA[_SUNSP.TOP] = _SUNSP.TOP_CREDIT
PAGE["story-sun-stones.html"] = "c:" + _SUNSP.TOP + "@50% 50%"
for _fig in _SUNSP.FIGS.values():
    EXTRA[_fig[0]] = (_fig[1], _fig[2], _fig[3], _fig[4], _fig[5])
import firstchurch as _FCHP
EXTRA[_FCHP.TOP] = _FCHP.TOP_CREDIT
PAGE["story-first-church.html"] = "c:" + _FCHP.TOP + "@50% 50%"
for _fig in _FCHP.FIGS.values():
    EXTRA[_fig[0]] = (_fig[1], _fig[2], _fig[3], _fig[4], _fig[5])
import firsthome as _FHP  # The first home of the faith (src/firsthome.py, 30 Nov 2026)
EXTRA[_FHP.TOP] = _FHP.TOP_CREDIT
PAGE["story-first-home.html"] = "c:" + _FHP.TOP + "@50% 50%"
for _fig in _FHP.FIGS.values():
    EXTRA[_fig[0]] = (_fig[1], _fig[2], _fig[3], _fig[4], _fig[5])
EXTRA["St Peters Church - geograph.org.uk - 3140531.jpg"] = ("John Finch", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0/",
    "The ruin of St Peter’s, Llanbedr-ar-fynydd, the church of St Peter on the mountain above Llanharan",
    "Adfail Eglwys Sant Pedr, Llanbedr-ar-fynydd, eglwys Sant Pedr ar y mynydd uwchben Llanharan")
PAGE["place-llanbedr-mynydd.html"] = "c:St Peters Church - geograph.org.uk - 3140531.jpg"
import pytheas as _PYTP
EXTRA[_PYTP.TOP] = _PYTP.TOP_CREDIT
PAGE["story-pytheas.html"] = "c:" + _PYTP.TOP + "@50% 50%"
for _fig in _PYTP.FIGS.values():
    EXTRA[_fig[0]] = (_fig[1], _fig[2], _fig[3], _fig[4], _fig[5])
import firstbritons as _FBRP
EXTRA[_FBRP.TOP] = _FBRP.TOP_CREDIT
PAGE["story-first-britons.html"] = "c:" + _FBRP.TOP + "@50% 50%"
for _fig in _FBRP.FIGS.values():
    EXTRA[_fig[0]] = (_fig[1], _fig[2], _fig[3], _fig[4], _fig[5])
import againstrome as _AGRP
EXTRA[_AGRP.TOP] = _AGRP.TOP_CREDIT
PAGE["story-wales-against-rome.html"] = "c:" + _AGRP.TOP + "@50% 50%"
for _fig in _AGRP.FIGS.values():
    EXTRA[_fig[0]] = (_fig[1], _fig[2], _fig[3], _fig[4], _fig[5])
import peace as _PEACEP
EXTRA[_PEACEP.TOP] = _PEACEP.TOP_CREDIT
PAGE["story-voice-for-peace.html"] = "c:" + _PEACEP.TOP + "@50% 50%"
for _fig in _PEACEP.FIGS.values():
    EXTRA[_fig[0]] = (_fig[1], _fig[2], _fig[3], _fig[4], _fig[5])
import petitionguide as _PGP
EXTRA[_PGP.TOP] = _PGP.TOP_CREDIT
PAGE["story-peace-petition-guide.html"] = "c:" + _PGP.TOP + "@50% 30%"
for _fig in _PGP.FIGS.values():
    EXTRA[_fig[0]] = (_fig[1], _fig[2], _fig[3], _fig[4], _fig[5])
import worldchangers as _WCHP
EXTRA[_WCHP.TOP] = _WCHP.TOP_CREDIT
PAGE["story-changed-the-world.html"] = "c:" + _WCHP.TOP + "@50% 50%"
for _fig in _WCHP.FIGS.values():
    EXTRA[_fig[0]] = (_fig[1], _fig[2], _fig[3], _fig[4], _fig[5])
import wool as _WOOLP
EXTRA[_WOOLP.TOP] = _WOOLP.TOP_CREDIT
PAGE["story-wool-and-the-looms.html"] = "c:" + _WOOLP.TOP + "@50% 45%"
for _pg, _k in (("place-wool-museum.html", "cambrian-mills"), ("place-newtown-textile-museum.html", "newtown"),
                ("person-j-geraint-jenkins.html", "cambrian-mills"), ("event-the-mills-of-the-west.html", "cambrian-mills"),
                ("event-the-national-wool-museum-is-founded.html", "cambrian-mills")):
    _fig = _WOOLP.FIGS[_k]
    EXTRA[_fig[0]] = (_fig[1], _fig[2], _fig[3], _fig[4], _fig[5])
    PAGE[_pg] = "c:" + _fig[0] + "@50% 50%"
for _k in ("station", "warehouse"):
    _fig = _WOOLP.FIGS[_k]
    EXTRA[_fig[0]] = (_fig[1], _fig[2], _fig[3], _fig[4], _fig[5])
PAGE["event-the-llanidloes-rising.html"] = "c:Llanidloes Great Oak Street.jpg"
import blackox as _BOXP  # The Black Ox Bank (src/blackox.py): the long read and David Jones of Llandovery
EXTRA[_BOXP.TOP] = _BOXP.TOP_CREDIT
PAGE["story-black-ox-bank.html"] = "c:" + _BOXP.TOP + "@50% 50%"
PAGE["story-llandovery-college.html"] = "c:Llandovery College (geograph 5927072).jpg@50% 40%"  # src/llandovery_college.py
PAGE["person-david-jones-llandovery.html"] = "c:" + _BOXP.FIGS["plaque"][0] + "@50% 40%"
for _fig in _BOXP.FIGS.values():
    EXTRA[_fig[0]] = (_fig[1], _fig[2], _fig[3], _fig[4], _fig[5])
import drovers as _DROVP  # The drovers (src/drovers.py): its three long reads
for _fig in _DROVP.FIGS.values():
    EXTRA[_fig[0]] = (_fig[1], _fig[2], _fig[3], _fig[4], _fig[5])
for _sid, _k in _DROVP.TOPS.items():
    PAGE["story-" + _sid + ".html"] = "c:" + _DROVP.FIGS[_k][0] + "@50% 50%"
import iron as _IRONP  # Iron and tinplate (src/iron.py): the long read and its new pages
EXTRA[_IRONP.TOP] = _IRONP.TOP_CREDIT
PAGE["story-iron-and-tinplate.html"] = "c:" + _IRONP.TOP + "@50% 50%"
for _pg, _k in (("person-richard-crawshay.html", "crawshay"), ("person-john-hanbury.html", "hanbury"),
                ("place-cyfarthfa-castle.html", "castle"), ("place-dowlais-ironworks.html", "engine"),
                ("place-kidwelly-tinplate.html", "kidwelly"), ("event-tinplate-at-pontypool.html", "treforest"),
                ("event-the-mckinley-tariff.html", "kidwelly")):
    _fig = _IRONP.FIGS[_k]
    EXTRA[_fig[0]] = (_fig[1], _fig[2], _fig[3], _fig[4], _fig[5])
    PAGE[_pg] = "c:" + _fig[0] + ("@50% 25%" if _k in ("crawshay", "hanbury") else "@50% 50%")
for _fig in _IRONP.FIGS.values():
    EXTRA[_fig[0]] = (_fig[1], _fig[2], _fig[3], _fig[4], _fig[5])

import bluebooks as _BBP  # The Blue Books of 1847 (src/bluebooks.py)
PAGE["story-blue-books.html"] = "c:" + _BBP.TOP + "@50% 30%"
for _pg, _fig, _pos in (("person-ieuan-gwynedd.html", _BBP.FIGS["ieuan"], "50% 25%"), ("person-jane-williams-ysgafell.html", _BBP.FIGS["jane"], "50% 20%"),
                       ("person-r-j-derfel.html", _BBP.FIGS["derfel"], "50% 30%")):
    PAGE[_pg] = "c:" + _fig[0] + "@" + _pos
for _fig in list(_BBP.FIGS.values()) + [_BBP.WN_FIG] + list(_BBP.PFIGS.values()):
    EXTRA[_fig[0]] = (_fig[1], _fig[2], _fig[3], _fig[4], _fig[5])

import lawsacts as _LWAP  # Law and union: the Laws in Wales Acts (src/lawsacts.py)
PAGE["story-laws-in-wales-acts.html"] = "c:" + _LWAP.TOP + "@50% 40%"
for _fig in _LWAP.FIGS.values():
    EXTRA[_fig[0]] = (_fig[1], _fig[2], _fig[3], _fig[4], _fig[5])

# Every Welsh saint with a page (src/saintpages.py): a church or holy well of the saint, shown from Commons.
import saintpages as _SPGP
for _k, _v in _SPGP.PICS.items():
    if isinstance(_v, str):  # a picture already on the site ("g:<gallery id>", "q:<place photo id>" ...)
        PAGE[f"person-{_k}.html"] = _v
        continue
    EXTRA[_v[0]] = tuple(_v[1:6])
    PAGE[f"person-{_k}.html"] = "c:" + _v[0]

import ww2 as _WW2P  # Wales at War and The Blitz on Wales (src/ww2.py)
for _fig in _WW2P.FIGS.values():
    EXTRA[_fig[0]] = (_fig[1], _fig[2], _fig[3], _fig[4], _fig[5])
PAGE["story-wales-at-war.html"] = "c:" + _WW2P.HUB_TOP + "@50% 50%"
PAGE["story-blitz-on-wales.html"] = "c:" + _WW2P.BLITZ_TOP + "@50% 40%"
PAGE["story-home-front-wales.html"] = "c:" + _WW2P.HOME_TOP + "@50% 50%"
PAGE["story-researching-the-war.html"] = "c:" + _WW2P.RESEARCH_TOP + "@50% 50%"
PAGE["place-henllan-chapel.html"] = "c:" + _WW2P.FIGS["henllan"][0] + "@50% 50%"
PAGE["person-lynette-roberts.html"] = "c:Beach and village houses at Llansteffan - geograph.org.uk - 4155352.jpg@50% 50%"
PAGE["story-welsh-regiments-1944.html"] = "c:" + _WW2P.DDAY_TOP + "@50% 30%"
PAGE["story-welsh-at-cassino.html"] = "c:" + _WW2P.CASSINO_TOP + "@50% 50%"

import civilwar as _CWP  # The Civil War in Wales (src/civilwar.py): four long reads, the place and event pages
import chapels as _CHPP
for _fig in _CWP.FIGS.values():
    EXTRA[_fig[0]] = (_fig[1], _fig[2], _fig[3], _fig[4], _fig[5])
for _pg, (_k, _pos) in _CWP.TOPS.items():
    PAGE[_pg] = "c:" + _CWP.FIGS[_k][0] + "@" + _pos
for _pg, _file in (("event-the-council-at-ludlow-falls-silent.html", _CWP.FIGS["ludlow"][0]), ("event-poyer-is-shot.html", _CWP.FIGS["pembroke"][0]),
                   ("event-the-propagation-act.html", _CHPP.TOP), ("event-the-act-of-uniformity.html", _CHPP.FIGS["maesint"][0])):
    PAGE[_pg] = "c:" + _file + "@50% 50%"
EXTRA[_CHPP.TOP] = _CHPP.TOP_CREDIT
EXTRA[_CHPP.FIGS["maesint"][0]] = tuple(_CHPP.FIGS["maesint"][1:6])
# The six Civil War people and Golden Grove: their pictures (src/civilwar.py PHOTOS), with credits
_CWLIC = {"Public domain": ("Public domain", _PD), "CC BY-SA 4.0": ("CC BY-SA 4.0", "https://creativecommons.org/licenses/by-sa/4.0"),
          "CC BY-SA 3.0": ("CC BY-SA 3.0", "https://creativecommons.org/licenses/by-sa/3.0")}
for _pid, (_file, _en, _cy, _credit) in _CWP.PHOTOS.items():
    _by, _, _lic = _credit.rpartition(", ")
    if _file not in EXTRA:
        EXTRA[_file] = (_by or "Unknown artist", _CWLIC[_lic][0], _CWLIC[_lic][1], _en, _cy)
    PAGE[f"person-{_pid}.html"] = "c:" + _file + "@50% 25%"
PAGE["place-golden-grove.html"] = "c:" + _CWP.PHOTOS["richard-vaughan-carbery"][0] + "@50% 25%"

import rowlandjones as _RJP  # Rowland Jones of Llŷn (src/rowlandjones.py): Llanbedrog church at the top of his page
PAGE["person-rowland-jones.html"] = "c:" + _RJP.TOP + "@50% 45%"
for _fig in _RJP.FIGS.values():
    EXTRA[_fig[0]] = (_fig[1], _fig[2], _fig[3], _fig[4], _fig[5])

import fivepeople as _FVP  # four new people, 23 November 2026 (src/fivepeople.py): a real place at the top of each page
for _pid, _file in _FVP.TOP.items():
    PAGE[f"person-{_pid}.html"] = "c:" + _file + "@50% 45%"
for _fig in _FVP.FIGS.values():
    if _fig[0] not in EXTRA:
        EXTRA[_fig[0]] = (_fig[1], _fig[2], _fig[3], _fig[4], _fig[5])

import eightpeople as _EPP  # eight new people, week of 30 November 2026 (src/eightpeople.py)
for _pid, _file in _EPP.TOP.items():
    PAGE[f"person-{_pid}.html"] = "c:" + _file + "@50% 30%"
for _fig in _EPP.FIGS.values():
    if _fig[0] not in EXTRA:
        EXTRA[_fig[0]] = (_fig[1], _fig[2], _fig[3], _fig[4], _fig[5])
import eight_a as _E8PA, eight_b as _E8PB, eight_c as _E8PC  # the other eight new people (src/eight_a.py, _b, _c)
import maredudd_rg as _MRGP  # Maredudd ap Rhys Gryg, 2 Dec 2026
import singers_a as _SGPA, singers_b as _SGPB, singers_c as _SGPC  # six singers, 14 Dec 2026
for _m8 in (_E8PA, _E8PB, _E8PC, _MRGP, _SGPA, _SGPB, _SGPC):
    for _pid, _file in _m8.TOP.items():
        PAGE[f"person-{_pid}.html"] = "c:" + _file + "@50% 25%"
    for _fig in _m8.FIGS.values():
        if _fig[0] not in EXTRA:
            EXTRA[_fig[0]] = (_fig[1], _fig[2], _fig[3], _fig[4], _fig[5])

# R. W. Morgan (src/person_long_industrial_n.py, 20 November 2026); shown from Commons until fetch_photos keeps a copy
PAGE["person-r-w-morgan.html"] = "c:Y Punch Cymraeg cartoon, April 1858.jpg"
EXTRA["Y Punch Cymraeg cartoon, April 1858.jpg"] = ("Ellis Owen Ellis, Y Punch Cymraeg, 1858 (National Library of Wales)", "Public domain", _PD,
    "Y Punch Cymraeg, April 1858: R. W. Morgan, champion of Welsh in the churches and schools of Wales, drives out three bishops who could not speak Welsh",
    "Y Punch Cymraeg, Ebrill 1858: R. W. Morgan, pencampwr y Gymraeg yn eglwysi ac ysgolion Cymru, yn gyrru allan dri esgob na fedrent siarad Cymraeg")

# The "Cymry not Celts" authors (src/person_long_industrial_o.py, src/person_long_today_o.py, 20 November 2026); shown from Commons
_SA4 = "https://creativecommons.org/licenses/by-sa/4.0/"
PAGE["person-william-betham.html"] = "c:Athenaeum Portraits (BM 1870,0514.1788).jpg"
EXTRA["Athenaeum Portraits (BM 1870,0514.1788).jpg"] = ("William Drummond after Daniel Maclise, Athenaeum Portraits, about 1836 (British Museum)", "Public domain", _PD,
    "Sir William Betham, Ulster King of Arms, drawn by Daniel Maclise", "Syr William Betham, Ulster King of Arms, wedi’i dynnu gan Daniel Maclise")
PAGE["person-sharon-turner.html"] = "c:Sharon Turner by Sir Martin Archer Shee.jpg"
EXTRA["Sharon Turner by Sir Martin Archer Shee.jpg"] = ("Sir Martin Archer Shee (National Portrait Gallery, London)", "Public domain", _PD,
    "Sharon Turner, historian of the first Britons", "Sharon Turner, hanesydd y Brythoniaid cyntaf")
PAGE["person-simon-james.html"] = "c:Simon James at Beaumont Hamel 1.jpg"
EXTRA["Simon James at Beaumont Hamel 1.jpg"] = ("Simon T. James", "CC BY-SA 4.0", _SA4,
    "Simon James, archaeologist, at Beaumont-Hamel, 2016", "Simon James, archaeolegydd, yn Beaumont-Hamel, 2016")
PAGE["person-john-collis.html"] = "c:Archæologia Britannica 6.jpg"
EXTRA["Archæologia Britannica 6.jpg"] = ("Edward Lhuyd, Archaeologia Britannica, 1707 (National Library of Scotland)", "CC BY-SA 2.5", "https://creativecommons.org/licenses/by-sa/2.5/",
    "The title page of Edward Lhuyd’s Archaeologia Britannica (1707), where the name ‘Celtic’ for the island languages began", "Wynebddalen Archaeologia Britannica Edward Lhuyd (1707), lle dechreuodd yr enw ‘Celtaidd’ ar ieithoedd yr ynysoedd")

# Johnny Owen's statue in Merthyr, for his page (src/person_long_boxers.py, 23 November 2026); loads from Commons until
# tools/fetch_photos.py keeps a copy on the site
EXTRA["Johnny Owen statue, Merthyr Tydfil.jpg"] = ("14GTR", "CC BY-SA 4.0", "https://creativecommons.org/licenses/by-sa/4.0",
    "The bronze statue of Johnny Owen by James Done in St Tydfil’s Shopping Centre, Merthyr Tydfil, unveiled in 2002",
    "Cerflun efydd Johnny Owen gan James Done yng Nghanolfan Siopa Tudful Sant, Merthyr Tudful, a ddadorchuddiwyd yn 2002")
PAGE["person-johnny-owen.html"] = "c:Johnny Owen statue, Merthyr Tydfil.jpg@50% 20%"

# Jim Driscoll, for his new page (src/person_long_boxers_b.py, 23 November 2026); loads from Commons until
# tools/fetch_photos.py keeps a copy on the site
EXTRA["Jim Driscoll Portrait.jpg"] = ("George Grantham Bain Collection, Library of Congress", "Public domain", _PD,
    "Peerless Jim Driscoll of Cardiff, featherweight champion of Britain and Europe",
    "Peerless Jim Driscoll o Gaerdydd, pencampwr pwysau plu Prydain ac Ewrop")
PAGE["person-jim-driscoll.html"] = "c:Jim Driscoll Portrait.jpg@50% 20%"

# The five boxers of batch 2 (src/person_long_boxers_c.py, _d.py, 23 November 2026); load from Commons until
# tools/fetch_photos.py keeps a copy on the site
EXTRA["Cardiff Arms Park (25551339775).jpg"] = ("Jeremy Segrott", "CC BY 2.0", _BY + "2.0",
    "Cardiff Arms Park, where Steve Robinson defended his world title in 1995",
    "Parc yr Arfau, lle amddiffynnodd Steve Robinson ei deitl byd yn 1995")
EXTRA["Enzo Maccarinelli.jpg"] = ("Vintagekits", "CC BY 3.0", _BY + "3.0",
    "Enzo Maccarinelli, Swansea’s first world champion",
    "Enzo Maccarinelli, pencampwr byd cyntaf Abertawe")
EXTRA["Nathan Cleverly 2010.jpg"] = ("Jon Candy", "CC BY-SA 2.0", _BYSA + "2.0",
    "Nathan Cleverly in 2010, the year he became champion of Europe",
    "Nathan Cleverly yn 2010, y flwyddyn y daeth yn bencampwr Ewrop")
PAGE["person-colin-jones.html"] = "c:A4240 Alexandra Road, Gorseinon - geograph.org.uk - 1480632.jpg"
PAGE["person-steve-robinson.html"] = "c:Cardiff Arms Park (25551339775).jpg"
PAGE["person-robbie-regan.html"] = "c:Blackwood from the air.jpg"
PAGE["person-enzo-maccarinelli.html"] = "c:Enzo Maccarinelli.jpg@50% 30%"
PAGE["person-nathan-cleverly.html"] = "c:Nathan Cleverly 2010.jpg@50% 20%"
EXTRA["Gavin Rees.jpg"] = ("Vintagekits", "CC BY 3.0", _BY + "3.0",
    "Gavin Rees of Newbridge, world light-welterweight champion in 2007",
    "Gavin Rees o Drecelyn, pencampwr pwysau welter ysgafn y byd yn 2007")
EXTRA["Lee Selby 2015 (cropped).png"] = ("Be Real TV", "CC BY 3.0", _BY + "3.0",
    "Lee Selby in 2015, the year he became champion of the world",
    "Lee Selby yn 2015, y flwyddyn y daeth yn bencampwr y byd")
EXTRA["Joe Cordina (2016).jpg"] = ("Senedd Cymru / Welsh Parliament", "CC BY 2.0", _BY + "2.0",
    "Joe Cordina in 2016, the year he boxed at the Rio Olympics",
    "Joe Cordina yn 2016, y flwyddyn y bocsiodd yng Ngemau Olympaidd Rio")
PAGE["person-gavin-rees.html"] = "c:Gavin Rees.jpg@50% 30%"
PAGE["person-lee-selby.html"] = "c:Lee Selby 2015 (cropped).png@50% 20%"
PAGE["person-joe-cordina.html"] = "c:Joe Cordina (2016).jpg@50% 20%"
EXTRA["View to Carmarthen Bay from Llansaint - geograph.org.uk - 7426785.jpg"] = ("Eirian Evans", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0/",
    "Carmarthen Bay from Llansaint", "Bae Caerfyrddin o Lansaint")
EXTRA["Pontypool Park rugby ground.jpg"] = ("Jaggery", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0/",
    "Pontypool Park, where Liza Burgess led Wales in their first women’s international in 1987",
    "Parc Pont-y-pŵl, lle arweiniodd Liza Burgess Gymru yn eu gêm ryngwladol gyntaf i fenywod yn 1987")
EXTRA["Cardiff Bay Rugby Codebreakers (3).jpg"] = ("Sionk", "CC BY-SA 4.0", _SA4,
    "The Rugby Codebreakers statue in Cardiff Bay: Gus Risman, Billy Boston and Clive Sullivan",
    "Cerflun y Torwyr Côd ym Mae Caerdydd: Gus Risman, Billy Boston a Clive Sullivan")
EXTRA["Cardiff Bay Rugby Codebreakers - geograph.org.uk - 8355595.jpg"] = ("Steve Barnes", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0/",
    "The Rugby Codebreakers statue in Cardiff Bay, unveiled in 2023",
    "Cerflun y Torwyr Côd ym Mae Caerdydd, a ddadorchuddiwyd yn 2023")
PAGE["person-gerald-davies.html"] = "c:View to Carmarthen Bay from Llansaint - geograph.org.uk - 7426785.jpg@50% 50%"
PAGE["person-liza-burgess.html"] = "c:Pontypool Park rugby ground.jpg@50% 50%"
PAGE["person-billy-boston.html"] = "c:Cardiff Bay Rugby Codebreakers (3).jpg@50% 20%"
EXTRA["Ryan Giggs vs Everton 2009.jpg"] = ("Gordon Flood", "CC BY 2.0", _BY + "2.0",
    "Ryan Giggs playing for Manchester United at Old Trafford, November 2009", "Ryan Giggs yn chwarae i Manchester United yn Old Trafford, Tachwedd 2009")
EXTRA["Sophie Ingle Lewes FC Women 1 Chelsea Women 2 Conti Cup 02 11 2019-222 (49005609968).jpg"] = ("James Boyes", "CC BY 2.0", _BY + "2.0",
    "Sophie Ingle playing for Chelsea against Lewes, November 2019", "Sophie Ingle yn chwarae i Chelsea yn erbyn Lewes, Tachwedd 2019")
PAGE["person-ryan-giggs.html"] = "c:Ryan Giggs vs Everton 2009.jpg@50% 20%"
PAGE["person-sophie-ingle.html"] = "c:Sophie Ingle Lewes FC Women 1 Chelsea Women 2 Conti Cup 02 11 2019-222 (49005609968).jpg@50% 20%"
EXTRA["Cardiff, County Cricket at Sophia Gardens - geograph.org.uk - 7229076.jpg"] = ("John Sutton", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0/",
    "County cricket at Sophia Gardens, Cardiff, home of Glamorgan, the club Maurice Turnbull saved", "Criced sirol yng Ngerddi Soffia, Caerdydd, cartref Morgannwg, y clwb a achubodd Maurice Turnbull")
EXTRA["Percy Jones 1914.png"] = ("Unknown photographer", "Public domain", "https://creativecommons.org/publicdomain/mark/1.0/",
    "Percy Jones in 1914, the year he became world flyweight champion", "Percy Jones yn 1914, y flwyddyn y daeth yn bencampwr pwysau pry’r byd")
PAGE["person-maurice-turnbull.html"] = "c:Cardiff, County Cricket at Sophia Gardens - geograph.org.uk - 7229076.jpg@50% 50%"
PAGE["person-percy-jones.html"] = "c:Percy Jones 1914.png@50% 20%"
EXTRA["Tredegar Clock and Former Town Hall - geograph.org.uk - 5487889.jpg"] = ("Chris Andrews", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0/",
    "The town clock and old town hall in Tredegar, where Steve Jones was born in 1955", "Cloc y dref a’r hen neuadd yn Nhredegar, lle ganed Steve Jones yn 1955")
EXTRA["Arthur Linton (vainqueur Bordeaux-Paris 1896).jpg"] = ("La Vie au Grand Air, 1898", "Public domain", "https://creativecommons.org/publicdomain/mark/1.0/",
    "Arthur Linton, first home in the Bordeaux to Paris race of 1896", "Arthur Linton, y cyntaf adref yn ras Bordeaux i Baris 1896")
PAGE["person-steve-jones-runner.html"] = "c:Tredegar Clock and Former Town Hall - geograph.org.uk - 5487889.jpg@50% 40%"
PAGE["person-arthur-linton.html"] = "c:Arthur Linton (vainqueur Bordeaux-Paris 1896).jpg@50% 20%"
EXTRA["Arms Park and National Stadium in 1972.jpg"] = ("Bettsy1970", "CC BY 2.0", "https://creativecommons.org/licenses/by/2.0/",
    "Cardiff Arms Park and the National Stadium in 1972, the ground of the 1976 Grand Slam", "Parc yr Arfau a’r Stadiwm Genedlaethol yn 1972, maes Camp Lawn 1976")
EXTRA["Stradey Park.jpg"] = ("AlexJ", "Public domain", "https://creativecommons.org/publicdomain/mark/1.0/",
    "Stradey Park, Llanelli", "Parc y Strade, Llanelli")
EXTRA["Millennium Stadium - Stadiwm y Mileniwm (8062048904).jpg"] = ("Peter Broster", "CC BY 2.0", "https://creativecommons.org/licenses/by/2.0/",
    "The Millennium Stadium, Cardiff", "Stadiwm y Mileniwm, Caerdydd")
EXTRA["Ieuan Evans (cropped).jpg"] = ("St John Cymru Wales (stjohnwales)", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0/",
    "Ieuan Evans", "Ieuan Evans")
EXTRA["Sardis Road - Pontypridd.jpg"] = ("John Lord", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0/",
    "Sardis Road, home of Pontypridd RFC", "Heol Sardis, cartref Clwb Rygbi Pontypridd")
EXTRA["Arthur 'Monkey' Gould portrait.jpg"] = ("Siedle Bros, Newport", "Public domain", "https://creativecommons.org/publicdomain/mark/1.0/",
    "Arthur “Monkey” Gould, captain of Wales and Newport, about 1895", "Arthur “Monkey” Gould, capten Cymru a Chasnewydd, tua 1895")
PAGE["person-mervyn-davies.html"] = "c:Arms Park and National Stadium in 1972.jpg@50% 40%"
PAGE["person-jonathan-davies.html"] = "c:Stradey Park.jpg@50% 50%"
PAGE["person-gareth-thomas-rugby.html"] = "c:Millennium Stadium - Stadiwm y Mileniwm (8062048904).jpg@50% 50%"
PAGE["person-ieuan-evans.html"] = "c:Ieuan Evans (cropped).jpg@50% 20%"
PAGE["person-neil-jenkins.html"] = "c:Sardis Road - Pontypridd.jpg@50% 40%"
PAGE["person-arthur-gould.html"] = "c:Arthur 'Monkey' Gould portrait.jpg@50% 20%"
EXTRA["Cardiff_Arms_Park_(25551339775).jpg"] = ("Jeremy Segrott", "CC BY 2.0", _BY + "2.0",
    "Cardiff Arms Park, home of Cardiff RFC, the club Jim Sullivan joined at sixteen in 1920",
    "Parc yr Arfau, cartref Clwb Rygbi Caerdydd, y clwb yr ymunodd Jim Sullivan ag ef yn un ar bymtheg oed yn 1920")
PAGE["person-jim-sullivan.html"] = "c:Cardiff_Arms_Park_(25551339775).jpg@50% 40%"
PAGE["person-scott-gibbs.html"] = "c:Millennium Stadium - Stadiwm y Mileniwm (8062048904).jpg@50% 50%"
EXTRA["George North.jpg"] = ("Liamwarrender", "CC BY-SA 3.0", "https://creativecommons.org/licenses/by-sa/3.0/",
    "George North at Folly Farm, Pembrokeshire", "George North yn Folly Farm, Sir Benfro")
PAGE["person-george-north.html"] = "c:George North.jpg@50% 20%"
EXTRA["St David's Cathedral and Bishop's Palace from the south-east - geograph.org.uk - 2824026.jpg"] = ("Christopher Hilton", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0/",
    "St Davids Cathedral and the Bishop’s Palace, in the home city of Jasmine Joyce", "Eglwys Gadeiriol Tyddewi a Llys yr Esgob, yn ninas enedigol Jasmine Joyce")
PAGE["person-jasmine-joyce.html"] = "c:St David's Cathedral and Bishop's Palace from the south-east - geograph.org.uk - 2824026.jpg@50% 40%"
PAGE["person-carwyn-james.html"] = "c:Stradey Park.jpg@50% 50%"
EXTRA["Bleddyn Williams 1950.jpg"] = ("Crown Studios, Wellington", "Public domain", "https://creativecommons.org/publicdomain/mark/1.0/",
    "Bleddyn Williams on the 1950 Lions tour of New Zealand and Australia", "Bleddyn Williams ar daith y Llewod i Seland Newydd ac Awstralia yn 1950")
PAGE["person-bleddyn-williams.html"] = "c:Bleddyn Williams 1950.jpg@50% 20%"
PAGE["person-jj-williams.html"] = "c:Stradey Park.jpg@50% 50%"
PAGE["person-gus-risman.html"] = "c:Cardiff Bay Rugby Codebreakers (3).jpg@50% 25%"
EXTRA["Dan Biggar 2015.jpg"] = ("Stefano Delfrate", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0/",
    "Dan Biggar playing for the Ospreys against Zebre in Parma, 6 December 2015", "Dan Biggar yn chwarae i’r Gweilch yn erbyn Zebre yn Parma, 6 Rhagfyr 2015")
PAGE["person-dan-biggar.html"] = "c:Dan Biggar 2015.jpg@50% 20%"
EXTRA["Wales team at RWC.jpg"] = ("Manuel", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0/",
    "The Wales team at the World Cup in Nantes, 9 September 2007, the day Colin Charvis came off the bench to score against Canada", "Tîm Cymru yng Nghwpan y Byd yn Nantes, 9 Medi 2007, y diwrnod y daeth Colin Charvis oddi ar y fainc i sgorio yn erbyn Canada")
PAGE["person-colin-charvis.html"] = "c:Wales team at RWC.jpg@30% 45%"
PAGE["person-jonathan-thomas-rugby.html"] = "c:Millennium Stadium - Stadiwm y Mileniwm (8062048904).jpg@50% 50%"
PAGE["person-rob-howley.html"] = "c:Millennium Stadium - Stadiwm y Mileniwm (8062048904).jpg@50% 50%"
EXTRA["Liberty Stadium, Swansea - geograph.org.uk - 4996438.jpg"] = ("Bill Boaden", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0/",
    "The Liberty Stadium, Swansea, home of the Ospreys, the region Adam Jones played 195 games for between 2003 and 2014", "Stadiwm Liberty, Abertawe, cartref y Gweilch, y rhanbarth y chwaraeodd Adam Jones 195 o gemau iddo rhwng 2003 a 2014")
PAGE["person-adam-jones-rugby.html"] = "c:Liberty Stadium, Swansea - geograph.org.uk - 4996438.jpg@50% 50%"
EXTRA["A4240 Alexandra Road, Gorseinon - geograph.org.uk - 1480632.jpg"] = ("Ruth Sharville", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0/",
    "Alexandra Road, Gorseinon, the town where Lewis Jones was born and where he signed for Leeds in 1952", "Heol Alexandra, Gorseinon, y dref lle ganed Lewis Jones ac lle arwyddodd i Leeds yn 1952")
PAGE["person-lewis-jones-rugby.html"] = "c:A4240 Alexandra Road, Gorseinon - geograph.org.uk - 1480632.jpg@50% 50%"
EXTRA["Rodney Parade Newport 2020.jpg"] = ("COYB01", "CC BY-SA 4.0", "https://creativecommons.org/licenses/by-sa/4.0/",
    "Rodney Parade, Newport, in 2020", "Rodney Parade, Casnewydd, yn 2020")
PAGE["person-jamie-roberts.html"] = "c:Rodney Parade Newport 2020.jpg@50% 50%"
EXTRA["Wales v France rugby at the Principality Stadium - geograph.org.uk - 7726760.jpg"] = ("Peter Evans", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0/",
    "Wales at home in the national stadium in Cardiff, where Gethin Jenkins scored a try in the win over Ireland that sealed the 2005 Grand Slam and captained Wales to a 30–3 win over England in 2013", "Cymru gartref yn y stadiwm cenedlaethol yng Nghaerdydd, lle sgoriodd Gethin Jenkins gais yn y fuddugoliaeth dros Iwerddon a seliodd Gamp Lawn 2005 ac y bu’n gapten ar Gymru yn y fuddugoliaeth o 30–3 dros Loegr yn 2013")
PAGE["person-gethin-jenkins.html"] = "c:Wales v France rugby at the Principality Stadium - geograph.org.uk - 7726760.jpg@50% 40%"
EXTRA["Pen-clawdd - geograph.org.uk - 1417180.jpg"] = ("Colin Smith", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0/",
    "Penclawdd on Gower, the cockling village where Haydn Tanner was born in 1917", "Pen-clawdd ar Benrhyn Gŵyr, y pentref cocos lle ganed Haydn Tanner yn 1917")
PAGE["person-haydn-tanner.html"] = "c:Pen-clawdd - geograph.org.uk - 1417180.jpg@50% 40%"
EXTRA["Pontarddulais, St Teilo Street - geograph.org.uk - 184974.jpg"] = ("Martin Bodman", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0/",
    "St Teilo Street, Pontarddulais, the village where Non Evans grew up and first took up judo at the village club", "Stryd Teilo, Pontarddulais, y pentref lle magwyd Non Evans ac y dechreuodd jiwdo yng nghlwb y pentref")
PAGE["person-non-evans.html"] = "c:Pontarddulais, St Teilo Street - geograph.org.uk - 184974.jpg@50% 50%"
EXTRA["Pont Calzaghe, Newbridge - geograph.org.uk - 6788361.jpg"] = ("M J Roscoe", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0/",
    "Newbridge in the Ebbw valley, home of the club where John Dawes began his first-class career", "Trecelyn yng Nghwm Ebwy, cartref y clwb lle dechreuodd John Dawes ei yrfa dosbarth cyntaf")
PAGE["person-john-dawes.html"] = "c:Pont Calzaghe, Newbridge - geograph.org.uk - 6788361.jpg@50% 50%"
EXTRA["Dominic Dale at Snooker German Masters (Martin Rulsch) 2014-01-30 05.jpg"] = ("Martin Rulsch", "CC BY-SA 4.0", "https://creativecommons.org/licenses/by-sa/4.0/", "Dominic Dale at the German Masters in Berlin, January 2014, the season he won the Snooker Shoot Out and reached the Crucible quarter-finals for the second time", "Dominic Dale yn y German Masters yn Berlin, Ionawr 2014, y tymor yr enillodd y Shoot Out Snwcer a chyrraedd rownd go-gynderfynol y Crucible am yr eildro")
PAGE["person-dominic-dale.html"] = "c:Dominic Dale at Snooker German Masters (Martin Rulsch) 2014-01-30 05.jpg@50% 25%"
EXTRA["Pontypool Rugby Ground - geograph.org.uk - 1760922.jpg"] = ("David Roberts", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0/", "Pontypool rugby ground in Pontypool Park, the home of Graham Price’s club, where he played 567 games and formed the famous front row with Bobby Windsor and Charlie Faulkner", "Maes rygbi Pont-y-pŵl ym Mharc Pont-y-pŵl, cartref clwb Graham Price, lle chwaraeodd 567 o gemau a ffurfio’r rheng flaen enwog gyda Bobby Windsor a Charlie Faulkner")
PAGE["person-graham-price.html"] = "c:Pontypool Rugby Ground - geograph.org.uk - 1760922.jpg@50% 65%"
EXTRA["Statue of Ken Jones - geograph.org.uk - 6924917.jpg"] = ("Philip Halling", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0/", "The statue of Ken Jones in Blaenavon, the town where he was born in 1921; it was raised by public subscription and unveiled in 2013, with his widow Irene and son Philip present", "Cerflun Ken Jones ym Mlaenafon, y dref lle ganed ef yn 1921; fe’i codwyd drwy gasgliad cyhoeddus a’i ddadorchuddio yn 2013, gyda’i weddw Irene a’i fab Philip yno")
PAGE["person-ken-jones-rugby.html"] = "c:Statue of Ken Jones - geograph.org.uk - 6924917.jpg@50% 30%"
EXTRA["Upper Cwmtwrch - geograph.org.uk - 3205400.jpg"] = ("David Lewis", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0/", "Upper Cwmtwrch in the Swansea Valley (2012), the village where Clive Rowlands, captain of Wales in all 14 of his Tests and coach of the 1971 Grand Slam team, was born in 1938 and lived above for the rest of his life", "Cwmtwrch Uchaf yng Nghwm Tawe (2012), y pentref lle ganed Clive Rowlands, capten Cymru ym mhob un o’i 14 gêm brawf a hyfforddwr tîm Camp Lawn 1971, yn 1938, ac uwch ei ben y bu’n byw weddill ei oes")
PAGE["person-clive-rowlands.html"] = "c:Upper Cwmtwrch - geograph.org.uk - 3205400.jpg@50% 50%"
EXTRA["Blaina Rugby Club - geograph.org.uk - 497761.jpg"] = ("Andy Dolman", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0/", "The rugby field at Blaina, where David Watkins, born in the town on 5 March 1942, played for Blaina before Newport, Wales, the Lions and Salford", "Maes rygbi Blaenau (Blaina), lle chwaraeodd David Watkins, a aned yn y dref ar 5 Mawrth 1942, i Flaenau cyn Casnewydd, Cymru, y Llewod a Salford")
PAGE["person-david-watkins-rugby.html"] = "c:Blaina Rugby Club - geograph.org.uk - 497761.jpg@50% 50%"
EXTRA["Aberaeron Harbour - geograph.org.uk - 4575238.jpg"] = ("Stephen McKay", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0/", "The harbour at Aberaeron in Ceredigion, where Sioned Harries, from nearby Pennant, went to school and began the rugby that took her to 78 caps and four World Cups for Wales", "Yr harbwr yn Aberaeron, Ceredigion, lle’r aeth Sioned Harries, o Bennant gerllaw, i’r ysgol a dechrau’r rygbi a’i harweiniodd at 78 o gapiau a phedwar Cwpan y Byd i Gymru")
PAGE["person-sioned-harries.html"] = "c:Aberaeron Harbour - geograph.org.uk - 4575238.jpg@50% 50%"
EXTRA["The Old Bridge, Pontypridd.jpg"] = ("Varitek", "CC BY-SA 3.0", "https://creativecommons.org/licenses/by-sa/3.0/", "The Old Bridge at Pontypridd, the town where Martyn Williams was born in 1975 and learned the rugby at Sardis Road that took him to 100 caps for Wales and three Lions tours", "Yr Hen Bont ym Mhontypridd, y dref lle ganed Martyn Williams yn 1975 ac y dysgodd y rygbi ar Heol Sardis a’i harweiniodd at 100 o gapiau i Gymru a thair taith gyda’r Llewod")
PAGE["person-martyn-williams-rugby.html"] = "c:The Old Bridge, Pontypridd.jpg@50% 50%"
EXTRA["Mike Phillips 2016.jpg"] = ("Helene Brasseur", "CC BY 2.0", "https://creativecommons.org/licenses/by/2.0/", "Mike Phillips training with Racing 92 in April 2016, near the end of a career that brought him 94 caps for Wales, two Grand Slams and five Tests for the British and Irish Lions", "Mike Phillips yn ymarfer gyda Racing 92 ym mis Ebrill 2016, tua diwedd gyrfa a roddodd iddo 94 cap i Gymru, dwy Gamp Lawn a phum gêm brawf i Lewod Prydain ac Iwerddon")
PAGE["person-mike-phillips-rugby.html"] = "c:Mike Phillips 2016.jpg@50% 20%"
EXTRA["Odsal Stadium - geograph.org.uk - 5432047.jpg"] = ("Chris Heaton", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0/", "Odsal Stadium in Bradford, where Trevor Foster of Newport made his Bradford Northern debut in 1938 and served the club as player, coach and friend for the rest of his life", "Stadiwm Odsal yn Bradford, lle chwaraeodd Trevor Foster o Gasnewydd ei gêm gyntaf i Bradford Northern yn 1938 ac y gwasanaethodd y clwb fel chwaraewr, hyfforddwr a chyfaill am weddill ei oes")
PAGE["person-trevor-foster.html"] = "c:Odsal Stadium - geograph.org.uk - 5432047.jpg@50% 50%"
PAGE["sport.html"] = "c:Cardiff Bay Rugby Codebreakers - geograph.org.uk - 8355595.jpg@50% 40%"
PAGE["person-jay-harris.html"] = "g:buil-swansea-guildhall"
PAGE["person-liam-williams.html"] = "g:place-tonypandy"
import defenders as _DFP  # noqa: E402  the more defenders of the old records (src/defenders.py WIRE)
PAGE.update({"story-%s.html" % _k: _w["picture"] for _k, _w in _DFP.WIRE.items()})
EXTRA.update({  # night run v34 (2 Jan 2027): top pictures of two new long reads
    "Portrait of Thomas Edward Ellis (4674372).jpg": ("Forshaw & Coles, Oxford; National Library of Wales", "Public domain", "https://creativecommons.org/publicdomain/mark/1.0/",
        "Tom Ellis, member for Merioneth, who won the Welsh Land Commission in 1893", "Tom Ellis, aelod dros Feirionnydd, a enillodd Gomisiwn Tir Cymru yn 1893"),
    "Rusty old colliery dram in Seven Sisters - geograph.org.uk - 6431740.jpg": ("Jaggery", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0/",
        "An old colliery dram kept at Seven Sisters, like the drams the children of the Gilfach Level drew in 1842", "Hen dram glofa a gedwir yn Nyffryn Cellwen, fel y dramiau a dynnai plant Lefel y Gilfach yn 1842"),
})
import kings_before_rome as _KBRP  # noqa: E402  the kings of the Britons before Rome (src/kings_before_rome.py WIRE)
PAGE.update({"story-%s.html" % _k: _w["picture"] for _k, _w in _KBRP.WIRE.items()})

# Newport Cathedral, St Woolos (28 Nov 2026): TuK Bassler's photograph on Wikimedia Commons, August 2017
EXTRA["St Woolos Cathedral, Newport.jpg"] = ("TuK Bassler", "CC BY-SA 4.0", _BYSA + "4.0",
    "Newport Cathedral, the church of St Woolos, on Stow Hill",
    "Eglwys Gadeiriol Casnewydd, eglwys Gwynllyw, ar Allt Stow")
PAGE["place-newport-cathedral.html"] = "c:St Woolos Cathedral, Newport.jpg@50% 45%"

# The Royal Palaces of Wales (30 Nov 2026, src/palaces.py): the new palace and court pages, photographs on Wikimedia Commons
EXTRA["Old Castle Dynas Powis (4641427).jpg"] = ("Unknown artist; National Library of Wales", "Public domain", _PD,
    "The old castle of Dinas Powys, in an old print: the stronghold of the lords of Dinas Powys, in the woods below the hill of the early court",
    "Hen gastell Dinas Powys, mewn hen brint: cadarnle arglwyddi Dinas Powys, yn y coed islaw bryn y llys cynnar")
EXTRA["Trwyn Y Witch (19098563456).jpg"] = ("Reading Tom", "CC BY 2.0", _BY + "2.0",
    "Trwyn y Witch above Dunraven Bay, the headland of Dindryfan",
    "Trwyn y Witch uwchben Bae Dunraven, pentir Dindryfan")
EXTRA["Mathern Palace.jpg"] = ("Martinevans123", "CC BY-SA 4.0", _BYSA + "4.0",
    "Mathern Palace, the house of the bishops of Llandaf at Merthyr Tewdrig, where King Tewdrig died",
    "Plas Mathern, tŷ esgobion Llandaf ym Merthyr Tewdrig, lle bu farw’r Brenin Tewdrig")
EXTRA["Sudbrook Camp - geograph.org.uk - 7316516.jpg"] = ("M J Roscoe", "CC BY-SA 2.0", _BYSA + "2.0",
    "Sudbrook Camp, the great fort of the Silures on the shore of the Severn by Portskewett",
    "Gwersyll Sudbrook, caer fawr y Silwriaid ar lan Hafren ger Porthsgiwed")
EXTRA["Boverton manor house.jpg"] = ("Mick Lobb", "CC BY-SA 2.0", _BYSA + "2.0",
    "The old manor house at Boverton, Trebeferad, beside Llanilltud Fawr",
    "Yr hen faenordy yn Nhrebeferad, ger Llanilltud Fawr")
EXTRA["Shrewsbury, English Bridge and the River Severn - geograph.org.uk - 6342649.jpg"] = ("Michael Garlick", "CC BY-SA 2.0", _BYSA + "2.0",
    "The Severn at Shrewsbury, Amwythig, which tradition holds was Pengwern, the court of Cynddylan",
    "Hafren yn Amwythig, y mae traddodiad yn dweud mai Pengwern ydoedd, llys Cynddylan")
EXTRA["Castell Caer Seion hillfort, Conwy Mountain - geograph.org.uk - 6596617.jpg"] = ("Kevin Williams", "CC BY-SA 2.0", _BYSA + "2.0",
    "The stone walls of Caer Seion on Conwy Mountain, Mynydd y Dref",
    "Muriau carreg Caer Seion ar Fynydd y Dref, Conwy")
PAGE["place-dinaspowys-fort.html"] = "c:Old Castle Dynas Powis (4641427).jpg"
PAGE["place-dindryfan.html"] = "c:Trwyn Y Witch (19098563456).jpg"
PAGE["place-mathern.html"] = "c:Mathern Palace.jpg"
PAGE["place-portskewett.html"] = "c:Sudbrook Camp - geograph.org.uk - 7316516.jpg"
PAGE["place-caerwrgan.html"] = "c:Boverton manor house.jpg"
PAGE["place-pengwern.html"] = "c:Shrewsbury, English Bridge and the River Severn - geograph.org.uk - 6342649.jpg"
PAGE["place-caerseion.html"] = "c:Castell Caer Seion hillfort, Conwy Mountain - geograph.org.uk - 6596617.jpg"

# The Catholic cathedrals (30 Nov 2026): photographs on Wikimedia Commons, found by the PC's research job
EXTRA["Cardiff Metropolitan Cathedral.jpg"] = ("TuK Bassler", "CC BY-SA 4.0", _BYSA + "4.0",
    "Inside St David’s Metropolitan Cathedral, Cardiff, rebuilt after the bombs of 1941",
    "Y tu mewn i Eglwys Gadeiriol Fetropolitan Dewi Sant, Caerdydd, a ailgodwyd wedi bomiau 1941")
PAGE["place-cardiff-rc-cathedral.html"] = "c:Cardiff Metropolitan Cathedral.jpg"
EXTRA["Eglwys Babyddol Wrecsam The Cathedral Church of Our Lady of Sorrows Wrexham 09.JPG"] = ("Llywelyn2000", "CC BY-SA 3.0", _BYSA + "3.0",
    "The Cathedral of Our Lady of Sorrows, Wrexham, E. W. Pugin’s church of 1857",
    "Eglwys Gadeiriol Mair Ofidus, Wrecsam, eglwys E. W. Pugin o 1857")
PAGE["place-wrexham-rc-cathedral.html"] = "c:Eglwys Babyddol Wrecsam The Cathedral Church of Our Lady of Sorrows Wrexham 09.JPG"
EXTRA["Saint Josephs Cathedral swansea.JPG"] = ("Wiccasha", "Public domain", "https://creativecommons.org/publicdomain/mark/1.0/",
    "St Joseph’s Cathedral on Greenhill, Swansea, built by the Benedictines in 1886–88",
    "Eglwys Gadeiriol Sant Joseff ar Greenhill, Abertawe, a godwyd gan y Benedictiaid yn 1886–88")
PAGE["place-swansea-rc-cathedral.html"] = "c:Saint Josephs Cathedral swansea.JPG"

# The new symbol and lawbook long reads (src/lr_*.py, 3 December 2026): their top pictures from Commons.
EXTRA.update({
    "Leek (Allium ampeloprasum var. porrum) ready for harvesting - geograph.org.uk - 584750.jpg": ("Evelyn Simak", "CC BY-SA 2.0", _BYSA + "2.0/",
        "Leeks ready for harvesting, the green emblem of Wales", "Cennin yn barod i’w codi, arwyddlun gwyrdd Cymru"),
    "Narcissus pseudonarcissus Aberystwyth 26 Landscape.jpg": ("Kieran Roy Powell", "CC BY 4.0", _BY + "4.0/",
        "Wild daffodils in flower at Aberystwyth", "Cennin Pedr gwyllt yn eu blodau yn Aberystwyth"),
    "Welsh Triple Harp MET DT267636.jpg": ("John Richards of Llanrwst; Metropolitan Museum of Art, New York", "CC0", "https://creativecommons.org/publicdomain/zero/1.0/",
        "A Welsh triple harp, the telyn deires, made by John Richards of Llanrwst", "Telyn deires Gymreig, gwaith John Richards o Lanrwst"),
    "Mari Lwyd at Llangynwyd in the early 20th century.jpg": ("Frederic Evans, about 1904–10", "Public domain", _PD,
        "The Mari Lwyd at Llangynwyd in Glamorgan", "Y Fari Lwyd yn Llangynwyd, Morgannwg"),
    "Salem (5141231).jpg": ("Sydney Curnow Vosper, 1908; National Library of Wales", "Public domain", _PD,
        "Salem, Curnow Vosper’s painting of 1908: Siân Owen in her Welsh shawl and tall hat at Capel Salem, Cefncymerau",
        "Salem, darlun Curnow Vosper o 1908: Siân Owen yn ei siôl a’i het Gymreig yng Nghapel Salem, Cefncymerau"),
    "Old photographs of the Moelwyn Male Voice Party, 1907, and a Blaenau Ffestiniog choir (1472334).jpg": ("Geoff Charles; National Library of Wales", "CC BY-SA 4.0", _BYSA + "4.0/",
        "Old photographs of the Moelwyn Male Voice Party, 1907, and a Blaenau Ffestiniog choir, copied by Geoff Charles in 1959", "Hen ffotograffau o Barti Meibion y Moelwyn, 1907, a chôr o Flaenau Ffestiniog. Copi ffotograffig gan Geoff Charles, 1959"),
})
EXTRA.setdefault("Distain, Peniarth MS 28 f. 3v.png", ("Medieval scribe; National Library of Wales, Peniarth MS 28", "Public domain", _PD,
    "The steward of the court, from the Latin lawbook Peniarth MS 28", "Distain y llys, o’r llyfr cyfraith Lladin Peniarth MS 28"))
EXTRA["Cwm Gwaun, from above Cwm Bach - geograph.org.uk - 2979964.jpg"] = ("Christopher Hilton", "CC BY-SA 2.0", _BYSA + "2.0/",
    "Cwm Gwaun in Pembrokeshire, where the Hen Galan is still kept on 13 January", "Cwm Gwaun yn sir Benfro, lle cedwir yr Hen Galan o hyd ar 13 Ionawr")
EXTRA["Llanerch Y Cawr - geograph.org.uk - 562733.jpg"] = ("Philip Halling", "CC BY-SA 2.0", _BYSA + "2.0/",
    "Llannerch-y-cawr, the finest longhouse of the Builth hills", "Llannerch-y-cawr, tŷ hir gorau bryniau Buallt")
EXTRA["Salem Chapel, Corris - geograph.org.uk - 5899527.jpg"] = ("John Lucas", "CC BY-SA 2.0", _BYSA + "2.0/",
    "Capel Salem, the Independent chapel of 1868 at Corris, with its front of slate pilasters", "Capel Salem, capel yr Annibynwyr o 1868 yng Nghorris, gyda’i ffasâd o bilastrau llechfaen")
EXTRA["Portrait of Theophilus Jones (4671549).jpg"] = ("Thomas Price (Carnhuanawc), National Library of Wales", "Public domain", _PD,
    "Theophilus Jones, drawn by his young friend Thomas Price a short time before his death", "Theophilus Jones, wedi’i dynnu gan ei gyfaill ifanc Thomas Price ychydig cyn ei farw")
PAGE["person-theophilus-jones.html"] = "c:Portrait of Theophilus Jones (4671549).jpg@50% 25%"
PAGE["person-john-williams-ab-ithel.html"] = "c:Llanymawddwy Church - 2007-08-27.jpg@50% 50%"
PAGE["person-w-llewelyn-williams.html"] = "c:W. Llewelyn Williams (5254833).jpg@50% 25%"
EXTRA["Llanymawddwy Church - 2007-08-27.jpg"] = ("Voice of Clam", "Public domain", _PD,
    "The church of Saint Tydecho at Llanymawddwy, which ab Ithel rebuilt in 1855", "Eglwys Tydecho Sant yn Llanymawddwy, a ailgododd ab Ithel yn 1855")
EXTRA["W. Llewelyn Williams (5254833).jpg"] = ("Henry Alfred Chapman, 1912; National Library of Wales", "Public domain", _PD,
    "W. Llewelyn Williams, photographed in 1912", "W. Llewelyn Williams, tynnwyd yn 1912")
EXTRA["Drych_y_Prif_Oesoedd_1902_(page_1_crop).jpg"] = ("Theophilus Evans; Internet Archive", "Public domain", _PD,
    "Drych y Prif Oesoedd, in which Theophilus Evans traced the Cymry to Gomer son of Japheth", "Drych y Prif Oesoedd, lle olrheiniodd Theophilus Evans y Cymry i Gomer fab Jaffeth")
EXTRA["Neale(1827) p4.068 - Kentchurch Park, Herefordshire.jpg"] = ("John Preston Neale (British Library)", "Public domain", "https://creativecommons.org/publicdomain/mark/1.0/",
    "Kentchurch, home of the Scudamores, in J. P. Neale’s Views of the Seats of Noblemen and Gentlemen (1820s)",
    "Llan-gain, cartref y Scudamores, yn Views of the Seats of Noblemen and Gentlemen gan J. P. Neale (1820au)")

# Sutton Hoo long read (src/lr_sutton_hoo.py, 14 December 2026)
EXTRA["Sutton Hoo (5).JPG"] = ("Jononmac46", "CC BY-SA 3.0", _BYSA + "3.0/",
    "The gold shoulder clasps from the Sutton Hoo ship burial, set with garnets and millefiori glass, in the British Museum",
    "Claspiau ysgwydd aur claddedigaeth long Sutton Hoo, wedi’u gosod â garnedau a gwydr millefiori, yn yr Amgueddfa Brydeinig")

# The Lifeboats of Anglesey and the Nafsiporos (src/lr_anglesey_lifeboats.py, 14 December 2026)
EXTRA["Moelfre Seawatch Centre and Lifeboat Station - geograph.org.uk - 8357.jpg"] = ("Keith Williamson", "CC BY-SA 2.0", _BYSA + "2.0/",
    "The lifeboat station at Moelfre, with the statue of Coxswain Richard Evans looking out to sea",
    "Gorsaf y bad achub ym Moelfre, a cherflun y llywiwr Richard Evans yn edrych allan i’r môr")

# Abbeys night 2 (14–15 Dec 2026): the two new abbey place pages (src/place_long_cathedral_<id>.py)
EXTRA.update({
    "Remains of Whitland Abbey - geograph.org.uk - 3709080.jpg": ("Philip Halling", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0/",
        "What is left of Whitland Abbey, the mother of the Cistercian abbeys of Wales", "Yr hyn sy’n weddill o Abaty Hendy-gwyn, mam abatai Sistersaidd Cymru"),
    "NLW Wynnstay Estate , Ystrad Marchell Charters 58 (seal 1) front (8633592701).jpg": ("National Library of Wales", "CC0", _CC0,
        "The seal of Llywelyn ab Iorwerth on one of the charters of Strata Marcella, kept at the National Library of Wales", "Sêl Llywelyn ab Iorwerth ar un o siarteri Ystrad Marchell, yn y Llyfrgell Genedlaethol"),
})
PAGE["place-whitland-abbey.html"] = "c:Remains of Whitland Abbey - geograph.org.uk - 3709080.jpg"
PAGE["place-strata-marcella.html"] = "c:NLW Wynnstay Estate , Ystrad Marchell Charters 58 (seal 1) front (8633592701).jpg@50% 40%"

# Abbeys night 3 (16 Dec 2026): Aberconwy and Llantarnam (src/place_long_cathedral_<id>.py)
EXTRA.update({
    "Statue of Llywelyn the Great, Conwy - geograph.org.uk - 1964892.jpg": ("Jeremy Bolwell", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0/",
        "The statue of Llywelyn the Great in Lancaster Square, Conwy, the town that grew on the site of his abbey of Aberconwy", "Cerflun Llywelyn Fawr yn Sgwâr Lancaster, Conwy, y dref a dyfodd ar safle ei abaty yn Aberconwy"),
    "Entrance to Llantarnam Abbey - geograph.org.uk - 1595825.jpg": ("John Grayson", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0/",
        "The entrance to Llantarnam Abbey near Cwmbran, on the site of the Cistercian abbey of Caerleon", "Mynedfa Abaty Llantarnam ger Cwmbrân, ar safle abaty Sistersaidd Caerllion"),
})
PAGE["place-aberconwy-abbey.html"] = "c:Statue of Llywelyn the Great, Conwy - geograph.org.uk - 1964892.jpg@50% 30%"
PAGE["place-llantarnam-abbey.html"] = "c:Entrance to Llantarnam Abbey - geograph.org.uk - 1595825.jpg"

# Abbeys night 4 (21 Dec 2026): Caldey and Llanllugan/Llanllyr (src/place_long_cathedral_<id>.py)
EXTRA.update({
    "Caldey Monastery.jpg": ("Natalie-S", "CC BY-SA 4.0", "https://creativecommons.org/licenses/by-sa/4.0/",
        "The monastery on Caldey, Ynys Bŷr, off Tenby, where Cistercian monks live today", "Y fynachlog ar Ynys Bŷr, ger Dinbych-y-pysgod, lle mae mynaich Sistersaidd yn byw heddiw"),
    "Llanllugan church (geograph 5805970).jpg": ("Philip Halling", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0/",
        "Llanllugan church, the church of the Cistercian nuns of Llanllugan, which keeps their fifteenth-century glass", "Eglwys Llanllugan, eglwys lleianod Sistersaidd Llanllugan, sy’n cadw eu gwydr o’r bymthegfed ganrif"),
})
PAGE["place-caldey-island.html"] = "c:Caldey Monastery.jpg"
PAGE["place-llanllugan-llanllyr.html"] = "c:Llanllugan church (geograph 5805970).jpg"

# The Cymry: Wales and the Welsh (src/lr_the_cymry.py, 21 December 2026): top picture, the flag over the Menai (already on the site)
EXTRA["Y Ddraig Goch ar y Fenai - National banner of Wales (Y Ddraig Goch) on the Fenai, Cymru (Wales) 02.jpg"] = (
    "Llywelyn2000", "CC BY-SA 4.0", "https://creativecommons.org/licenses/by-sa/4.0/",
    "Y Ddraig Goch, the flag of Wales, flying over the Menai", "Y Ddraig Goch, baner Cymru, yn chwifio uwchben y Fenai")

# 22 December story pages (22 Dec 2026): Leigh Halfpenny, Phil Woosnam, Shoni and Dai, Vale of Rheidol Railway
EXTRA["Six Nations 2013 Italy v Wales - 8501070979.jpg"] = ("Simone Ramella", "CC BY 2.0", "https://creativecommons.org/licenses/by/2.0/",
    "Leigh Halfpenny playing for Wales against Italy in Rome, February 2013", "Leigh Halfpenny yn chwarae i Gymru yn erbyn yr Eidal yn Rhufain, Chwefror 2013")
EXTRA["Embankment, Roman Fort, Caersws - geograph.org.uk - 4623774.jpg"] = ("N Chadwick", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0/",
    "A bank of the Roman fort in Caersws, where Phil Woosnam was born in 1932", "Clawdd y gaer Rufeinig yng Nghaersŵs, lle ganed Phil Woosnam yn 1932")
EXTRA["Rebecca Riots, drawing from the Illustrated London News.png"] = ("Illustrated London News (artist unknown)", "Public domain", "https://creativecommons.org/publicdomain/mark/1.0/",
    "Rebecca and her daughters at a tollgate, a drawing from the Illustrated London News, 1843", "Beca a’i merched wrth dollborth, llun o’r Illustrated London News, 1843")
EXTRA["Locomotive 8 'Llywelyn' at Aberystwyth, Vale of Rheidol Railway - geograph.org.uk - 7944294.jpg"] = ("Rod Grealish", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0/",
    "No. 8 Llywelyn at Aberystwyth, Vale of Rheidol Railway", "Rhif 8 Llywelyn yn Aberystwyth, Rheilffordd Cwm Rheidol")
PAGE["person-leigh-halfpenny.html"] = "c:Six Nations 2013 Italy v Wales - 8501070979.jpg@50% 20%"
PAGE["person-phil-woosnam.html"] = "c:Embankment, Roman Fort, Caersws - geograph.org.uk - 4623774.jpg@50% 40%"

# Abbeys night 5 (25 Dec 2026): Beddgelert Priory and Ynys Seiriol (src/place_long_cathedral_<id>.py)
EXTRA.update({
    "Beddgelert from Mynydd Sygun.jpg": ("Andrea Hope", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0/",
        "Beddgelert from Mynydd Sygun, the village that grew around the priory of the Valley of St Mary of Snowdon", "Beddgelert o Fynydd Sygun, y pentref a dyfodd o gwmpas priordy Dyffryn y Santes Fair yn Eryri"),
    "Puffin Island (Ynys Seiriol), Anglesey.JPG": ("Bencherlite", "CC BY-SA 3.0", "https://creativecommons.org/licenses/by-sa/3.0/",
        "Ynys Seiriol off Penmon, with the tower of Saint Seiriol’s church on its top", "Ynys Seiriol ger Penmon, a thŵr eglwys Seiriol Sant ar ei chopa"),
})
PAGE["place-beddgelert-priory.html"] = "c:Beddgelert from Mynydd Sygun.jpg"
PAGE["place-ynys-seiriol.html"] = "c:Puffin Island (Ynys Seiriol), Anglesey.JPG"

# Abbeys night 6 (28 Dec 2026): St Mary's Priory, Abergavenny (src/place_long_cathedral_abergavenny_priory.py)
EXTRA.update({
    "Abergavenny, St. Mary's Priory Church, Sir William ap Thomas (d.1446) and his wife, Gwladys memorial - geograph.org.uk - 7056808.jpg": ("Michael Garlick", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0/",
        "Sir William ap Thomas and Gwladys ferch Dafydd Gam, the star of Abergavenny, on their tomb in St Mary’s Priory Church", "Syr Wiliam ap Thomas a Gwladys ferch Dafydd Gam, seren y Fenni, ar eu bedd yn Eglwys Priordy’r Santes Fair"),
})
PAGE["place-abergavenny-priory.html"] = "c:Abergavenny, St. Mary's Priory Church, Sir William ap Thomas (d.1446) and his wife, Gwladys memorial - geograph.org.uk - 7056808.jpg"

# Abbeys night 7 (30 Dec 2026): Usk Priory and Monmouth Priory (src/place_long_cathedral_<id>.py)
EXTRA.update({
    "Usk Priory Church, from the Castle.jpg": ("WelshDave", "CC BY-SA 4.0", "https://creativecommons.org/licenses/by-sa/4.0/",
        "The priory church of St Mary at Usk, seen from the castle", "Eglwys priordy’r Santes Fair ym Mrynbuga, o’r castell"),
    "Geoffrey of Monmouth, Historia regum Britanniae, dedication.jpg": ("Unknown medieval scribe", "Public domain", "https://creativecommons.org/publicdomain/mark/1.0/",
        "The opening of the History of the Kings of Britain by Geoffrey of Monmouth, the town's most famous son, in a manuscript now at Bern", "Dechrau Hanes Brenhinoedd Prydain gan Sieffre o Fynwy, mab enwocaf y dref, mewn llawysgrif sydd yn awr yn Bern"),
})
PAGE["place-usk-priory.html"] = "c:Usk Priory Church, from the Castle.jpg"
PAGE["place-monmouth-priory.html"] = "c:Geoffrey of Monmouth, Historia regum Britanniae, dedication.jpg@50% 30%"

# Abbeys night 8 (1 Jan 2027): Haverfordwest, Llangennith, Carmarthen priories and the friaries
EXTRA.update({
    "Haverford West castle, (with the Priory) Pembrokeshire Octr 1 1824.jpeg": ("William Woolnoth, after Henry Gastineau (National Library of Wales)", "Public domain", "https://creativecommons.org/publicdomain/mark/1.0/",
        "Haverfordwest from the Cleddau in 1824: the ruined priory on the left, the town climbing the hill and the castle keep above the river", "Hwlffordd o’r Cleddau yn 1824: y priordy adfeiliedig ar y chwith, y dref yn dringo’r bryn a gorthwr y castell uwchben yr afon"),
    "St Cenydd's Church, Llangennith - geograph.org.uk - 7407463.jpg": ("Eirian Evans", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0/",
        "St Cenydd's church at Llangennith, the largest church in Gower", "Eglwys Sant Cenydd yn Llangynydd, yr eglwys fwyaf yng Ngŵyr"),
    "Black Book of Carmarthen (f.29.v).jpg": ("Unknown medieval scribe", "CC0", "https://creativecommons.org/publicdomain/zero/1.0/",
        "A page of the Black Book of Carmarthen, written at the priory of St John in the thirteenth century", "Tudalen o Lyfr Du Caerfyrddin, a ysgrifennwyd ym mhriordy Sant Ioan yn y drydedd ganrif ar ddeg"),
    "The Sarcophagus of Siwan - geograph.org.uk - 915206.jpg": ("Eric Jones", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0/",
        "The stone coffin of Siwan, brought from the friary at Llanfaes, now in the porch of Beaumaris church", "Arch garreg Siwan, a ddaeth o frodordy Llan-faes, sydd heddiw yng nghyntedd eglwys Biwmares"),
})
PAGE["place-haverfordwest-priory.html"] = "c:Haverford West castle, (with the Priory) Pembrokeshire Octr 1 1824.jpeg"
PAGE["place-llangennith-priory.html"] = "c:St Cenydd's Church, Llangennith - geograph.org.uk - 7407463.jpg"
PAGE["place-carmarthen-priory.html"] = "c:Black Book of Carmarthen (f.29.v).jpg"
PAGE["place-friaries-of-wales.html"] = "c:The Sarcophagus of Siwan - geograph.org.uk - 915206.jpg"
