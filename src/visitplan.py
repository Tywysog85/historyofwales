"""Plan a day out (visit.html) and the ready-made days out (visit-<area>.html). Ifan, 14 November 2026.

Pick a town, an area or your own location, say how long you have and what you like, and the planner makes a day's
route of historic places you can visit: the order to see them in, the drive between each, how long to spend at each,
who looks after it, how you get in, and a link to the official page for opening times. It prints, with its map.

Where the stops come from
  - every place on the map that has a Visiting box (src/data.py places, src/visit.py), linked to its own page;
  - the sites Cadw looks after that have no place page yet (tools/data/sites_guardian.json), linked to Cadw's own page
    (CADW_SLUG below; the slugs come from cadw.gov.wales/visit/places-to-visit/find-a-place-to-visit/map);
  - a few great houses, castles and museums run by others (EXTRA below).
Opening times and prices are never copied (they change): every stop links its official page.

How a day is made (the same steps in plan() here and in src/static/visitplan.js; tools/visit_check.js checks they agree)
  1. Drive times are estimates: the straight-line distance times 1.3 for winding roads, at 48 km/h, plus 5 minutes to park,
     rounded to 5 minutes. An estuary with no bridge near its mouth (BARRIERS) sends the line round by its first bridge.
  2. Candidates are the sites within reach (RADIUS) that match the chosen interests and entry.
  3. Stops are added one at a time where they cost least: each try scores weight^1.5 / (minutes there + 3 x extra driving + 20), and the best
     that still fits the day is kept, until the day is full or has its most stops.
  4. The order is then tidied (2-opt) so the drive is as short as it can be, and the day ends back at the start.
A ready-made day (AREAS) is the plan for a full day from the area's town, with every interest, starting at 10:00.
"""
import json
import math
import os
from treiglo import o_lle
import visit_gsd as VG  # the story behind a day out, five-minute top-ups (src/visit_gsd.py)

g = {}


def setup(build_globals):
    g.update(build_globals)


# ---------- what people like: the interest chips ----------
KINDS = [
    ("castles", "Castles and courts", "Cestyll a llysoedd", "castle"),
    ("faith", "Saints, churches and abbeys", "Seintiau, eglwysi ac abatai", "cross"),
    ("early", "Tombs, stones and hillforts", "Beddrodau, meini a bryngaerau", "dolmen"),
    ("roman", "Roman Wales", "Cymru Rufeinig", "arches"),
    ("work", "Industry, slate and coal", "Diwydiant, llechi a glo", "wheel"),
    ("culture", "Great houses, museums and modern Wales", "Plastai, amgueddfeydd a Chymru fodern", "harp"),
]
KIX = {k[0]: i for i, k in enumerate(KINDS)}

LENGTHS = {  # key: (English, Welsh, minutes of driving and visiting, most stops, how far to look in km, lunch)
    "half": ("Half a day", "Hanner diwrnod", 210, 3, 25, False),
    "day": ("A full day", "Diwrnod cyfan", 360, 5, 40, True),
    "long": ("A long day", "Diwrnod hir", 480, 7, 55, True),
}
LUNCH = 45
ROAD, KMH, PARK = 1.3, 48.0, 5.0

# Estuaries with no road across near the mouth: (lat, lon of the mouth), (lat, lon of the head), and the bridges round it.
BARRIERS = [
    ((52.530, -4.075), (52.586, -3.870), [(52.596, -3.855)]),                      # Dyfi: round by Machynlleth
    ((52.712, -4.060), (52.745, -3.945), [(52.7465, -3.937), (52.743, -3.886)]),   # Mawddach: Penmaenpool or Dolgellau
    ((52.900, -4.140), (52.940, -4.010), [(52.931, -4.066)]),                      # Dwyryd: Pont Briwet
    ((51.735, -4.380), (51.848, -4.305), [(51.854, -4.305)]),                      # Tywi: Carmarthen
    ((51.745, -4.430), (51.815, -4.495), [(51.818, -4.497)]),                      # Taf: St Clears
    ((51.620, -4.300), (51.660, -4.080), [(51.664, -4.076)]),                      # Llwchwr: Loughor
    ((51.695, -5.160), (51.708, -4.945), [(51.709, -4.943)]),                      # Milford Haven: the Cleddau Bridge
    ((52.115, -4.700), (52.084, -4.663), [(52.083, -4.660)]),                      # Teifi: Cardigan
    ((53.300, -3.850), (53.226, -3.817), [(53.281, -3.827), (53.226, -3.812)]),    # Conwy: Conwy or Tal-y-cafn
    ((53.300, -3.850), (53.336, -3.870), [(53.281, -3.827), (53.226, -3.812)]),    # and west of the Great Orme: Llandudno from the west goes by Conwy too
    # Menai: the two bridges. In three pieces, so Beaumaris and Penmon are on the Anglesey side (site check, 27 Nov 2026:
    # one straight line put Beaumaris on the mainland side and sent the 4-mile trip to Penmon round by the bridges)
    ((53.130, -4.330), (53.222, -4.163), [(53.222, -4.163), (53.216, -4.186)]),
    ((53.222, -4.163), (53.252, -4.090), [(53.222, -4.163), (53.216, -4.186)]),
    ((53.252, -4.090), (53.285, -3.930), [(53.222, -4.163), (53.216, -4.186)]),
    # and on out to sea past Puffin Island, or Conwy and Llandudno to Penmon and Beaumaris went over the open water (audit 22 Dec 2026, F001)
    ((53.285, -3.930), (53.420, -3.950), [(53.222, -4.163), (53.216, -4.186)]),
    # Uplands with no road across (outside audit, 21 Dec 2026, D02: Strata Florida to Claerwen was "25 min, 10 miles"; the
    # road is about 34 miles and 92 minutes, round by Rhayader). An upland line also carries a mountain-road factor on the
    # distance and extra minutes for slow single-track roads: (mouth, head, bridges, factor, extra minutes).
    ((52.330, -3.720), (52.190, -3.700), [(52.302, -3.511)], 1.2, 24),   # Elan and Claerwen uplands: round by Rhayader
    # The Black Mountains ridge between the Grwyne Fawr and the Vale of Ewyas (audit 21 Dec 2026, E01: Blaen-y-Cwm car park to
    # Llanthony is about 12.4 miles by road, round by Forest Coal Pit and the Gaer, not 5 miles over the hill)
    ((51.910, -3.058), (51.995, -3.075), [(51.893, -3.055)], 1.2, 0),
    # The Sugar Loaf: the Grwyne Fawr road comes out east of it, so the way south is round by Abergavenny (audit 22 Dec 2026, F001:
    # Blaen-y-Cwm car park to Big Pit is about 22 miles by road, not 16)
    ((51.870, -3.120), (51.862, -3.078), [(51.818, -3.025)], 1.2, 0),
]


def _via(a, b, done=()):
    """The straight-line distance a journey must cover (round every barrier it meets) and the extra minutes for slow mountain roads.
    Each part of the way round one barrier is checked against the others (audit 22 Dec 2026, F001: Conwy to Penmon went round by
    Conwy bridge, then straight over the Menai Strait: 16 miles for a road of 29)."""
    for br in BARRIERS:
        if br[2] not in done and _cross(a, b, br[0], br[1]):   # pieces of one strait share their bridges
            legs = [(_via(a, x, (*done, br[2])), _via(x, b, (*done, br[2]))) for x in br[2]]
            (d1, m1), (d2, m2) = min(legs, key=lambda q: q[0][0] + q[1][0])
            return (d1 + d2) * (br[3] if len(br) > 3 else 1.0), m1 + m2 + (br[4] if len(br) > 4 else 0)
    return _km(a, b), 0


# ---------- the Cadw sites with no place page yet: Cadw's own page for each ----------
CADW_SLUG = {
    "Bodowyr Burial Chamber": "bodowyr-chambered-tomb", "Bronllys Castle": "castell-bronllys", "Bryntail Lead Mine": "bryn-tail-leadworks",
    "Bulwarks Camp": "bulwarks-prehistoric-enclosure", "Caer Leb": "caer-leb-romano-british-farm", "Caergwrle Castle": "castell-caergwrle",
    "Capel Garmon Burial Chamber": "capel-garmon-chambered-tomb", "Carreg Coetan Burial Chamber": "carreg-coetan-arthur-chambered-tomb",
    "Carswell Old House": "carswell-medieval-house", "Castell Bryn-Gwyn": "castell-bryngwyn-prehistoric-enclosure", "Castell Coch": "castell-coch",
    "Churchyard Cross, Derwen": "derwen-cross", "Cilgerran Castle": "castell-cilgerran", "Coity Castle": "castell-coety",
    "Denbigh Castle and Medieval Town": "denbigh-castle", "Denbigh Friary": "denbigh-friary-church", "Denbigh Town Wall": "denbigh-town-walls",
    "Din Dryfol Burial Chamber": "din-dryfol-chambered-tomb", "Dyffryn Burial Chamber": "dyffryn-ardudwy-chambered-tomb",
    "Dyfi Blast Furnace and Charcoal Store": "dyfi-furnace", "Ewenny Priory": "ewenni-priory", "Ffynnon Gybi": "st-cybis-well",
    "Flint Castle": "flint-castle", "Grosmont Castle": "grosmont-castle", "Gwydir Uchaf Chapel": "capel-gwydir-uchaf",
    "Hafoty Old Farm House": "hafoty-medieval-house", "Haverfordwest Priory": "haverfordwest-priory", "Hen Gwrt Moated Site": "hen-gwrt-medieval-moated-site",
    "Lamphey Palace": "lamphey-bishops-palace", "Leicester's Church": "earl-leicesters-church", "Llangar Old Parish Church & Churchyard": "llangar-old-church",
    "Llansteffan Castle": "castell-llansteffan", "Llawhaden Castle": "llawhaden-castle", "Loughor Castle": "loughor-castle",
    "Monmouth Castle": "monmouth-castle", "Montgomery Castle": "montgomery-castle", "Newcastle Castle": "newcastle-castle", "Ogmore Castle": "ogmore-castle",
    "Old Beaupre Castle": "old-beaupre-castle", "Oxwich Castle": "castell-oxwich", "Penarth Fawr Medieval Hall": "pennarth-fawr",
    "Penrhos Feilw Standing Stones": "penrhosfeilw-standing-stones", "Pen-y-Wyrlod Long Barrow": "", "Pont Minllyn": "pont-minllyn",
    "Presaddfed Burial Chamber": "presaddfed-chambered-tomb", "Rug Chapel": "rug-chapel", "Runston Medieval Village Site & Runston Chapel": "runston-church",
    "Skenfrith Castle": "skenfrith-castle", "St Dogmaels Abbey": "st-dogmaels-abbey-and-coach-house", "St Hilary's Chapel Tower": "st-hilarys-chapel",
    "St Lythan's Burial Chamber": "st-lythans-chambered-tomb", "St Quintin's Castle": "llanblethian-castle", "Swansea Castle": "swansea-castle",
    "Trefignath Burial Chamber": "trefignath-chambered-tomb", "Tregwehelydd Standing Stone": "tregwehelydd-standing-stone",
    "Ty-Mawr Standing Stone": "ty-mawr-standing-stone", "Ty-Newydd Burial Chamber": "ty-newydd-chambered-tomb", "Castell Weobley": "weobley-castle",
    "White Castle": "white-castle", "Wiston Castle": "wiston-castle", "Cae'r Gors": "caer-gors",
}
# Cadw sites already on the map under another name, or not open (left out)
CADW_SKIP = {"Dyfi Blast Furnace and Charcoal Store", "Cymer Abbey", "Maen Achwyfan", "The Gaer, Brecon", "Heritage Cottage", "Caerau Roman Site", "Ogmore Stepping Stones", "Fedw-Deg Old House"}
# Cadw sites that are not simply free or paid (audit, 11 Dec 2026, items 1 and 3): entry key, minutes, a note (en, cy)
CADW_VISIT = {
    # audit, 12 Dec 2026, items 1 and 2: closed for now, tour dates only, or by appointment (Cadw's pages, 12 Dec 2026)
    "Denbigh Friary": ("closed", 25, "Cadw has closed Denbigh Friary church for now. Check Cadw’s page for news before you travel.",
                       "Mae Cadw wedi cau eglwys Brodordy Dinbych am y tro. Gwiriwch dudalen Cadw am newyddion cyn teithio."),
    "Carswell Old House": ("closed", 25, "Cadw has closed Carswell Medieval House for now while it makes the visit safe. Check Cadw’s page for news before you travel.",
                           "Mae Cadw wedi cau Tŷ Canoloesol Carswell am y tro er mwyn gwneud yr ymweliad yn ddiogel. Gwiriwch dudalen Cadw am newyddion cyn teithio."),
    "Rug Chapel": ("tour", 45, "Guided tours on selected dates only: Cadw opens Rug Chapel for booked tours from May to August. Check the dates and book on Cadw’s page.",
                   "Teithiau tywys ar ddyddiau penodol yn unig: mae Cadw yn agor Capel y Rug ar gyfer teithiau wedi’u harchebu rhwng mis Mai a mis Awst. Gwiriwch y dyddiadau ac archebwch ar dudalen Cadw."),
    "Llangar Old Parish Church & Churchyard": ("tour", 45, "Guided tours on selected dates only: Cadw opens Llangar Old Church for booked tours from May to August. Check the dates and book on Cadw’s page.",
                                               "Teithiau tywys ar ddyddiau penodol yn unig: mae Cadw yn agor Hen Eglwys Llangar ar gyfer teithiau wedi’u harchebu rhwng mis Mai a mis Awst. Gwiriwch y dyddiadau ac archebwch ar dudalen Cadw."),
    "Cae'r Gors": ("tour", 45, "Guided tours on selected dates only: Cadw opens Cae’r Gors for booked tours from May to August. Check the dates and book on Cadw’s page.",
                   "Teithiau tywys ar ddyddiau penodol yn unig: mae Cadw yn agor Cae’r Gors ar gyfer teithiau wedi’u harchebu rhwng mis Mai a mis Awst. Gwiriwch y dyddiadau ac archebwch ar dudalen Cadw."),
    "Gwydir Uchaf Chapel": ("appt", 30, "By appointment only: Cadw opens the chapel from 10 AM to 4 PM by appointment. Arrange your visit before you go.",
                            "Drwy apwyntiad yn unig: mae Cadw yn agor y capel o 10 y bore hyd 4 y prynhawn drwy apwyntiad. Trefnwch eich ymweliad cyn mynd."),
    "Oxwich Castle": ("tour", 45,
                      "Cadw opens Oxwich Castle only on selected dates from May to August, for guided tours booked ahead; on other days it is closed. Check the dates and book on Cadw’s page.",
                      "Dim ond ar ddyddiau penodol rhwng mis Mai a mis Awst y mae Cadw yn agor Castell Oxwich, ar gyfer teithiau tywys i’w harchebu ymlaen llaw; ar ddyddiau eraill mae ar gau. Gwiriwch y dyddiadau ac archebwch ar dudalen Cadw."),
    "Hafoty Old Farm House": ("exterior", 20,
                              "Seen from outside only, except on Cadw’s guided tour dates from May to August (book ahead). Drivers: park at Cadw’s roadside pull-in on the right of the Llanddona lane, about three-quarters of a mile from the B5109, before the farm lane.",
                              "I’w weld o’r tu allan yn unig, ac eithrio ar ddyddiau teithiau tywys Cadw rhwng mis Mai a mis Awst (archebwch ymlaen llaw). Gyrwyr: parciwch yn y man aros ar ochr y ffordd, ar y dde ar lôn Llanddona, tua thri chwarter milltir o’r B5109, cyn lôn y fferm."),
}
# their pictures, from the gallery (src/gallery_photos.py)
CADW_PIC = {"Castell Coch": "cast-castell-coch", "Cilgerran Castle": "cast-cilgerran", "Denbigh Castle and Medieval Town": "cast-denbigh",
            "Flint Castle": "cast-flint", "Llansteffan Castle": "cast-llansteffan", "White Castle": "cast-white-castle", "Presaddfed Burial Chamber": "anci-presaddfed"}
CADW_KIND = {"burial": "early", "stones": "early", "forts": "early", "roman": "roman", "crosses": "faith", "faith": "faith", "castles": "castles",
             "dykes": "early", "industry": "work", "war": "culture", "other": "culture"}
# Cadw sites whose record puts them in the wrong interest (audit, 12 Dec 2026, item 7: Runston's church is early 12th century)
CADW_KIND_FIX = {"Runston Medieval Village Site & Runston Chapel": "faith"}
CADW_NAME_FIX = {"Runston Medieval Village Site & Runston Chapel": ("Runston Church", "Eglwys Runston"),"Castell Weobley": ("Weobley Castle", "Castell Weble"), "Leicester's Church": ("The Earl of Leicester’s Church, Denbigh", None),
                 "Churchyard Cross, Derwen": ("Derwen Cross", "Croes Derwen"), "Denbigh Castle and Medieval Town": ("Denbigh Castle", None)}

# ---------- great houses, castles and museums run by others ----------
NT = "https://www.nationaltrust.org.uk/visit/wales/"
# id: (English, Welsh, lat, lon, kind, who (en, cy), official page, postcode, entry, line en, line cy, gallery picture, minutes, weight)
EXTRA = {
    "x-cardiffcastle": ("Cardiff Castle", "Castell Caerdydd", 51.4822, -3.1812, "castles", ("Cardiff Council", "Cyngor Caerdydd"), "https://www.cardiffcastle.com/",
                        "CF10 3RB", "ticket", "A Roman fort, a Norman keep and a Victorian dream palace in the heart of the capital.",
                        "Caer Rufeinig, gorthwr Normanaidd a phalas breuddwydiol o oes Victoria yng nghanol y brifddinas.", "cast-cardiff-castle", 120, 4),
    # "x-tredegar" stood here: since day 7 (7 Dec 2026) Tredegar House has its own place page (place-tredegar-house.html)
    # and Visiting box (src/visit.py), so the planner takes it from there, linked to the page, instead of twice.
    "x-carew": ("Carew Castle", "Castell Caeriw", 51.6985, -4.8302, "castles", ("the Pembrokeshire Coast National Park", "Parc Cenedlaethol Arfordir Penfro"),
                "https://www.pembrokeshirecoast.wales/carew-castle/", "SA70 8SL", "ticket",
                "A castle that became a great Tudor house: Sir Rhys ap Thomas held his famous tournament here in 1507.",
                "Castell a ddaeth yn blasty Tuduraidd mawr: cynhaliodd Syr Rhys ap Thomas ei dwrnamaint enwog yma yn 1507.", "cast-carew", 90, 3),
    "x-manorbier": ("Manorbier Castle", "Castell Maenorbŷr", 51.6451, -4.7987, "castles", ("private owners", "perchnogion preifat"), "https://www.manorbiercastle.co.uk/",
                    "SA70 7SY", "ticket", "The birthplace of Gerald of Wales, who called it the pleasantest spot in all Wales.",
                    "Man geni Gerallt Gymro, a’i galwodd y llecyn mwyaf dymunol yng Nghymru gyfan.", "cast-manorbier", 75, 3),
    "x-wool": ("National Wool Museum", "Amgueddfa Wlân Cymru", 52.0283, -4.3929, "work", ("Amgueddfa Cymru – Museum Wales", "Amgueddfa Cymru"),
               "https://museum.wales/wool/", "SA44 5UP", "free", "In the Teifi valley, once the heart of the Welsh woollen trade, in a mill that still weaves.",
               "Yn nyffryn Teifi, a fu’n galon y fasnach wlân Gymreig, mewn melin sy’n dal i wehyddu.", None, 75, 2.5),
}

# Places on the map that a day out cannot include (a boat to book, private land with nothing to see, no visit at all)
# Places the rules above put under the wrong interest (audit, 12 Dec 2026, item 7: all 240 records checked)
KIND_FIX = {"celyn": "culture", "pontypridd-old-bridge": "work", "mold": "early", "plas-newydd-llangollen": "culture",
            "caer-leb-romano-british-farm": "roman", "castell-bryngwyn-prehistoric-enclosure": "early", "botanic": "culture",
            "brianne": "work", "claerwen": "work", "clywedog": "work", "brenig": "work", "tenby-museum": "culture", "cardigan": "castles",
            "c-old-beaupre-castle": "castles", "c-pont-minllyn": "work", "c-st-hilarys-chapel": "faith"}
# Old stop ids kept for shared links: the same place under its one id (audit, 12 Dec 2026, item 3)
ALIASES = {"x-museumcardiff": "national-museum-cardiff", "x-aberdulais": "aberdulais-tin-works", "x-waterfront": "waterfront-museum",
           "c-dyfi-furnace": "dyfi-furnace", "x-plasnewydd": "plas-newydd-anglesey", "x-llanerchaeron": "llanerchaeron"}
NOT_A_STOP = {"enlli", "epynt", "penygwryd", "cerrigbach", "pontnewydd", "offasdyke",
              "electric-mountain"}   # the visitor centre closed in 2018 and was demolished (whole-site audit, 16 Dec 2026, H06)
# How long to spend, where the rule of thumb is wrong (minutes)
MINS = {"dinefwr": 90,   # 20 minutes up through the woods, time at the castle, 20 back (whole-site audit, 16 Dec 2026, I01)
        "dinasemrys": 75, "trerceiri": 90, "caerytwr": 75, "carregcennen": 90, "stfagans": 180, "bigpit": 150, "caernarfon": 105, "conwy": 105,
        "caerffili": 105, "treffynnon": 45, "rhaglan": 90, "tintern": 75, "stdavids": 90, "blaenavon": 75, "orme": 75, "dolaucothi": 105, "castellhenllys": 90,
        "botanic": 120, "library": 60, "dinorwig": 60, "senedd": 45, "wmc": 30, "stadiwm": 75, "dinasbran": 120, "druids-circle-penmaenmawr": 150, "eliseg": 15, "pontcysyllte": 45, "yrysgwrn": 75, "llanystumdwy": 45,
        "rhondda-heritage-park": 90, "tenby-museum": 90, "aberconwy-house": 40,
        "grwyne-fawr": 90}   # the walk from Blaen-y-Cwm car park to the dam and back takes just over an hour (Visit Mid Wales; audit 21 Dec 2026, E01)
# Hilltops reached on foot: the planner drives to the car park the walk starts from (the stop's note names it), so the
# drive time and the Directions button lead there, not to the summit (audit, 28 Nov 2026, item 3).
PARK_AT = {"dinasbran": (52.97029, -3.17211),   # East Street car park, Llangollen (OpenStreetMap)
           "druids-circle-penmaenmawr": (53.26771, -3.92213),   # Fernbrook Road car park, Penmaenmawr, start of Conwy council's upland walk (OpenStreetMap; audit, 11 Dec 2026)
           "grwyne-fawr": (51.94977, -3.08917)}   # Blaen-y-Cwm car park, head of the Grwyne Fawr road (Geograph 3590513; audit 21 Dec 2026, E01)
# the car park's name, for the Directions button ("Directions to Blaen-y-Cwm car park")
PARK_NAME = {"grwyne-fawr": ("Blaen-y-Cwm car park", "faes parcio Blaen-y-Cwm")}   # the Cymraeg follows "i", so it is mutated

# The best known: these win a place in a day before smaller sites nearby
FLAGSHIP = {"caernarfon", "conwy", "harlech", "beaumaris", "caerffili", "stdavids", "tintern", "rhaglan", "stfagans", "bigpit", "pentreifan",
            "brynceliddu", "chepstow", "pembroke", "penfro", "carregcennen", "strataflorida", "powis", "chirk", "penrhyn", "kidwelly", "caerleon",
            "dinefwr", "llandaf", "valle", "vallecrucis", "dolwyddelan", "ybere", "plasmawr", "blaenavon", "pontcysyllte", "segontium", "tinkinswood"}

# ---------- the ready-made days out ----------
# id, English, Welsh, start (English, Welsh, lat, lon), a line about the area (en, cy), its picture (a place id), its stops (stop ids;
# the planner puts them in the best order and works out the times)
# Places that close early, as the latest time (minutes after midnight) to be leaving: Cadw's winter hours (27 Nov 2026)
CLOSES = {"blaenavon": 16 * 60, "penmon": 16 * 60, "bigpit": 16 * 60, "orme": 16 * 60 + 45,
          "dinasbran": 16 * 60,   # a hilltop walk: down again before a winter dusk
          "druids-circle-penmaenmawr": 16 * 60,   # a moorland walk: down again before a winter dusk
          "deganwy": 16 * 60,   # the summit paths: down again before a winter dusk (audit, 11 Dec 2026)
          "chirk": 16 * 60}   # Chirk: castle and garden shut at 4 PM in winter (National Trust; audits, 28 Nov and 12 Dec 2026)

# Opening hours for Plan a Day Out (outside recheck, 8 Dec 2026: a 1 PM start from Cardiff put Tinkinswood after it shut, and
# from Blaenavon put Big Pit after its last entry). Each stop gets (opens, last entry, closes) in minutes after midnight, for
# March to October and for November to February; visitplan.js picks by the month and never plans an arrival after last entry.
# Cadw's unstaffed sites: 10 AM to 4 PM all year, last admission 30 minutes before closing (Cadw, Tinkinswood page, 8 Dec 2026).
# Cadw's staffed sites: 9:30 AM to 5 PM in summer, 10 AM to 4 PM from November to February. Others: the safe common hours.
# None = no set hours (a town, a church path, a site seen from the road).
HOURS = {
    "bigpit": ((570, 900, 960), (570, 900, 960)),     # open 9:30 AM to 4 PM, last entry 3 PM (museum.wales/bigpit, 8 Dec 2026)
    "x-carew": ((600, 930, 1020), (660, 870, 900)),   # 11 AM to 3 PM in winter
    # audit, 12 Dec 2026, items 2 and 5: Plas Mawr closed 2 November to 28 February (Cadw); Amgueddfa Cymru 10 AM to 4 PM in
    # winter, National Museum Cardiff's galleries close at 3:45; Chirk Castle and garden close at 4 PM in December (National Trust)
    "plasmawr": ((570, 990, 1020), (600, 0, 0)),      # (opens, 0, 0) = closed in that season
    "national-museum-cardiff": ((600, 960, 1020), (600, 900, 945)),
    "chirk": ((600, 960, 1020), (600, 900, 960)),
    # audit, 14 Dec 2026: Castell Henllys 10 AM to 3 PM in winter, last admission 2 PM (pembrokeshirecoast.wales); Valle Crucis
    # 10 AM to 4 PM all year, last admission 3:30 (Cadw)
    "castellhenllys": ((600, 930, 960), (600, 840, 900)),
    "vallecrucis": ((600, 930, 960), (600, 930, 960)),
    # second audit, 14 Dec 2026: Cardigan Castle 11 AM to 4 PM, Wednesday to Saturday (cardigancastle.com), a 90-minute
    # visit started by 2:30; Powis Castle 11 AM, in winter to 3:30, last entry 3 PM (National Trust, 28 Nov 2026 to
    # 3 Jan 2027); Weobley 9:30 AM to 6 PM in summer, to 5 PM from November to March (Cadw); Manorbier closed from
    # 1 November for the winter (manorbiercastle.co.uk); Yr Ysgwrn closed to the public from 2 November, 10:30 to 4 when open (yrysgwrn.com)
    "cardigan": ((660, 870, 960), (660, 870, 960)),
    "powis": ((660, 930, 960), (660, 900, 930)),
    "c-weobley-castle": ((570, 1050, 1080), (570, 990, 1020)),
    "x-manorbier": ((600, 930, 960), (600, 0, 0)),
    "yrysgwrn": ((630, 900, 960), (630, 0, 0)),
    # evening audit, 14 Dec 2026 (official pages checked that day): Denbigh Castle 10 to 4 in winter, Friday to Sunday (Cadw;
    # weekdays in WINTER_SHUT); the National Trust's Aberdulais, Penrhyn Castle, Plas Newydd (Anglesey) and Llanerchaeron
    # houses and gardens closed in winter; Tenby Museum 1 November to 31 March Tuesday to Friday 10 to 3:30, last entry 3, so
    # a 90-minute visit starts by 2 (tenbymuseum.org.uk); Rhondda Heritage Park open Tuesday to Saturday, underground tours
    # hourly from 10 to 3, up to 90 minutes (rctcbc.gov.uk)
    "c-denbigh-castle": ((570, 990, 1020), (600, 930, 960)),
    "aberdulais-tin-works": ((600, 930, 1020), (600, 0, 0)),
    "penrhyn": ((600, 930, 1020), (600, 0, 0)),
    "plas-newydd-anglesey": ((600, 930, 1020), (600, 0, 0)),
    "llanerchaeron": ((600, 930, 1020), (600, 0, 0)),
    "tenby-museum": ((600, 900, 960), (600, 840, 930)),
    "rhondda-heritage-park": ((600, 900, 990), (600, 900, 990)),
    # whole-site audit, 16 Dec 2026, H01 (official pages checked that day): Dolaucothi gold mine closed for the winter
    # (National Trust); Penarth Fawr open 1 April to 30 September only (Cadw); Great Orme Mines shut in winter except a few
    # December weekends (greatormemines.info), so the planner never picks them in winter (the Conwy winter plan names the dates)
    "dolaucothi": ((600, 930, 1020), (600, 0, 0)),
    "penarth-fawr": ((600, 990, 1020), (600, 0, 0)),
    "orme": ((570, 930, 1020), (570, 0, 0)),
    # second whole-site audit, 16 Dec 2026, H01: Aberconwy House is now the National Trust's second-hand bookshop, 10 AM to
    # 4 PM; in December open Thursday to Saturday only (National Trust calendar, read 16 Dec 2026; weekdays in WINTER_SHUT)
    "aberconwy-house": ((600, 930, 960), (600, 930, 960)),
    "margam": ((600, 870, 900), (600, 0, 0)),   # Margam Stones Museum: April to September, 10 AM to 3 PM (Cadw); closed October to March
}
_DAY = ((600, 930, 960), (600, 930, 960))
# Hill walks that start in a town: daylight only, like open land (audit, 11 Dec 2026: a 1 PM start from Conwy put the
# Deganwy summit paths at 6:20 PM in December, after dark); the planner leaves such a walk out rather than plan it after dusk.
DAYLIGHT = {"deganwy", "eigiau"}


# Weekdays a place is shut from November to March (0 = Sunday, as JavaScript's getDay): visitplan.js warns when today is
# one of them (audit, 14 Dec 2026; Cadw and pembrokeshirecoast.wales, checked that day). The stop's note in visit.py says it too.
WINTER_SHUT = {"castellhenllys": [1, 2], "tretower": [1, 2], "cricieth": [1, 2, 3, 4], "cardigan": [0, 1, 2],
               # evening audit, 14 Dec 2026: Denbigh Castle closed Monday to Thursday (Cadw, 2 Nov to 29 Mar); Rhuddlan Castle
               # closed every day (Cadw, 2 Nov to 24 Mar); National Wool Museum closed Mondays in winter (Museum Wales);
               # Tenby Museum open Tuesday to Friday (1 Nov to 31 Mar)
               "c-denbigh-castle": [1, 2, 3, 4], "rhuddlan": [0, 1, 2, 3, 4, 5, 6], "x-wool": [1], "tenby-museum": [0, 1, 6],
               # whole-site audit, 16 Dec 2026, H01: Blaenavon Ironworks and Denbigh Town Walls closed Monday to Thursday in winter (Cadw)
               "blaenavon": [1, 2, 3, 4], "c-denbigh-town-walls": [1, 2, 3, 4], "margam": [0, 1, 2, 3, 4, 5, 6],
               # second whole-site audit, 16 Dec 2026, H01: Aberconwy House bookshop shut Sunday to Wednesday (National Trust)
               "aberconwy-house": [0, 1, 2, 3]}
# Weekdays a place is shut all year (0 = Sunday): Swansea Museum and National Museum Cardiff on Mondays (except bank
# holidays), Rhondda Heritage Park on Sundays and Mondays (evening audit, 14 Dec 2026; official pages checked that day).
# The National Library and the Senedd open Monday to Saturday (their own visit pages, 26 Dec 2026).
WEEK_SHUT = {"library": [0], "senedd": [0], "margam": [1, 2, 4, 5], "swansea-museum": [1], "national-museum-cardiff": [1], "rhondda-heritage-park": [0, 1]}


# Places open only in some months (1 = January), from the same official pages as HOURS above: the planner's winter runs
# November to February, so October and March need saying here (review list 4, no. 39, 22 Dec 2026). Margam Stones Museum:
# April to September (Cadw); Penarth Fawr: 1 April to 30 September (Cadw).
OPEN_MONTHS = {"margam": [4, 5, 6, 7, 8, 9], "penarth-fawr": [4, 5, 6, 7, 8, 9]}


# Dates a place is shut whatever the weekday (audit, 26 Dec 2026, H01: the planner sent people to Blaenavon Ironworks and
# Llanthony Priory on 26 December, when Cadw shuts them). "MM-DD" = that date every year; "YYYY-MM-DD..YYYY-MM-DD" = one closed
# spell. Read on each place's official page on 26 Dec 2026. A Cadw site that says "Open all year" with no closed dates is not listed.
_CADW_SHUT = ["12-24", "12-25", "12-26", "01-01"]   # "Closed 24, 25, 26 December and 1 January"
SHUT_DATES = {i: _CADW_SHUT for i in """
pentreifan caernarfon harlech blaenavon caerleon chepstow tintern strataflorida conwy beaumaris caerwent
segontium dinefwr ybere rhaglan ewenny-priory capel-garmon-chambered-tomb lligwy-burial-chamber
din-dryfol-chambered-tomb ty-newydd-chambered-tomb castell-bryngwyn-prehistoric-enclosure dolwyddelan
cricieth dryslwyn kidwelly vallecrucis neathabbey llanthony cymer ygaer dinlligwy tinkinswood tretower
c-castell-bronllys c-castell-caergwrle c-castell-coch c-castell-cilgerran c-castell-coety c-denbigh-castle
c-denbigh-friary-church c-denbigh-town-walls c-flint-castle c-grosmont-castle c-lamphey-bishops-palace
c-castell-llansteffan c-llawhaden-castle c-montgomery-castle c-newcastle-castle c-ogmore-castle
c-old-beaupre-castle c-llanblethian-castle c-tregwehelydd-standing-stone c-weobley-castle c-white-castle
c-wiston-castle
""".split()}
SHUT_DATES.update({
    "carregcennen": ["12-25"],   # Cadw: closed Christmas Day only
    # Amgueddfa Cymru: closed 24 to 26 December and 1 January (its winter notices for Big Pit, St Fagans and the Wool Museum)
    **{i: _CADW_SHUT for i in ("bigpit", "stfagans", "waterfront-museum", "national-museum-cardiff", "roman-legion-museum", "x-wool")},
    # the National Trust's day-by-day calendars
    "erddig": ["12-25", "12-26"], "powis": ["12-25", "12-26"],
    "chirk": ["12-25", "12-26", "01-01", "2027-01-04..2027-01-22"],
    "tredegar-house": ["12-24", "12-25", "12-26", "2027-01-01..2027-02-05"],
    "tymawrwybrnant": ["12-25", "2026-12-24..2027-03-25"],
    "tudor-merchants-house-tenby": ["12-25", "12-26", "2026-12-24..2027-02-10"],
    "plas-yn-rhiw": ["12-25", "12-26", "2026-12-24..2027-03-16"],
    "x-cardiffcastle": ["12-25", "12-26", "01-01", "2027-01-04..2027-01-10"],
    "x-carew": ["12-25", "12-26", "2026-12-19..2026-12-27",   # and shut at weekends from 4 January to 5 February
                "2027-01-09..2027-01-10", "2027-01-16..2027-01-17", "2027-01-23..2027-01-24", "2027-01-30..2027-01-31"],
    "penfro": ["12-25", "12-26", "01-01"],
    "botanic": ["12-24", "12-25"], "aberglasney": ["12-25"], "llechwedd": ["12-25", "12-26"],
    "library": ["12-25", "12-26", "01-01"], "senedd": ["12-25", "12-26", "01-01"],
})


def hours(pid, who, entry):
    """(summer, winter) opening hours as (opens, last entry, closes), plus the closed weekdays, open months and closed dates
    where there are any, or None when the place has no set hours."""
    h = _hours(pid, who, entry)
    shut = SHUT_DATES.get(pid, [])
    if h and not shut and LIKE.get(entry, entry) in ("ticket", "partfree", "estate"):
        shut = ["12-25"]   # a staffed place with no dates of its own given: never planned for Christmas Day
    if h and (shut or pid in WINTER_SHUT or pid in WEEK_SHUT or pid in OPEN_MONTHS):   # [2] winter closed weekdays, [3] closed weekdays all year, [4] open months, [5] closed dates (visitplan.js)
        return h + (WINTER_SHUT.get(pid, []), WEEK_SHUT.get(pid, []), OPEN_MONTHS.get(pid, []), shut)
    return h


LIKE = {"daylight": "free", "paths": "open", "permissive": "open", "plaque": "outside", "openday": "open"}   # entries planned like another (src/visit.py; audit 21 Dec 2026, D04/D05)


def _hours(pid, who, entry):
    entry = LIKE.get(entry, entry)
    if pid in HOURS:
        return HOURS[pid]
    if pid in DAYLIGHT:
        return ((0, 1170, 1230), (0, 930, 975))   # a hill walk from a town: in daylight
    if entry in ("outside",) or who in ("town", "local", "dcww"):
        return None
    if entry == "open" or who in ("land", "nrw"):
        return ((0, 1170, 1230), (0, 930, 975))   # open land: in daylight (a winter dusk comes soon after 4 PM)
    if who == "cadw" and entry in ("ticket", "partfree", "estate"):
        return ((570, 990, 1020), (600, 930, 960))
    if who == "amg":
        return ((600, 960, 1020), (600, 900, 960))   # Amgueddfa Cymru: 10 AM to 5 PM; 10 AM to 4 PM in winter
    return _DAY


# A second day for a winter weekday (Monday to Thursday, November to March), where a ready-made day's sites close then
# (27 Nov 2026 site check): every stop open on those days, each visited once, with its own times and map links.
WINTER = {
    "clwyd": ("llanelwy treffynnon basingwerk c-flint-castle",
              "From November to March, Rhuddlan Castle is closed and Denbigh Castle opens only from Friday to Sunday, and Denbigh Friary church is closed for now. On a weekday, this day visits Flint, the first of Edward I’s castles in Wales, free and open all year, the abbey of Basingwerk and St Winefride’s Well at Holywell, and the cathedral of St Asaph, said to be the smallest ancient cathedral in Britain. Rhuddlan’s towers can be seen from the bridge on the A525 as you pass.",
              "O fis Tachwedd hyd fis Mawrth, mae Castell Rhuddlan ar gau a Chastell Dinbych ar agor o ddydd Gwener i ddydd Sul yn unig, ac mae eglwys Brodordy Dinbych ar gau am y tro. Ar ddiwrnod gwaith, mae’r diwrnod hwn yn ymweld â’r Fflint, y cyntaf o gestyll Edward I yng Nghymru, sydd am ddim ac ar agor drwy’r flwyddyn, abaty Dinas Basing a Ffynnon Gwenfrewi yn Nhreffynnon, ac eglwys gadeiriol Llanelwy, y dywedir mai hi yw’r eglwys gadeiriol hynafol leiaf ym Mhrydain. Gallwch weld tyrau Rhuddlan o’r bont ar yr A525 wrth basio."),
    "conwy": ("conwy deganwy garthcelyn capel-garmon-chambered-tomb",
              "From November to March, the Great Orme Mines are closed except on a few weekends (in December 2026: the 4th to 6th, 11th to 13th and 18th to 20th, from 9:30 AM, last entry 3:30 PM), and Plas Mawr is closed until March, except on Saturday 12 and Sunday 13 December, when Cadw opens it to visitors. Those are the only two winter days when the day above works in full, the mines and Plas Mawr both: go to the mines first, so you are in by 3:30. On the other December mine days (the 4th to 6th, the 11th and the 18th to 20th), follow the December plan below, which visits Conwy Castle and the mines while they are open and gives the afternoon to the hill of Deganwy. On any other winter day, this day keeps Conwy Castle, open all year, and adds the hill of Deganwy, the court of Maelgwn Gwynedd, Garth Celyn and the great stone tomb of Capel Garmon above Llanrwst.",
              "O fis Tachwedd hyd fis Mawrth, mae Mwyngloddiau’r Gogarth ar gau ac eithrio ambell benwythnos (ym mis Rhagfyr 2026: y 4ydd i’r 6ed, yr 11eg i’r 13eg a’r 18fed i’r 20fed, o 9:30 y bore, mynediad olaf 3:30 y prynhawn), ac mae Plas Mawr ar gau hyd fis Mawrth, ac eithrio ddydd Sadwrn 12 a dydd Sul 13 Rhagfyr, pan fydd Cadw yn ei agor i ymwelwyr. Dyna’r unig ddau ddiwrnod yn y gaeaf pan fydd y diwrnod uchod yn gweithio’n llawn, y mwyngloddiau a Phlas Mawr ill dau: ewch i’r mwyngloddiau yn gyntaf, er mwyn bod i mewn erbyn 3:30. Ar ddyddiau eraill y mwyngloddiau ym mis Rhagfyr (y 4ydd i’r 6ed, yr 11eg a’r 18fed i’r 20fed), dilynwch gynllun mis Rhagfyr isod, sy’n ymweld â Chastell Conwy a’r mwyngloddiau tra byddant ar agor ac yn rhoi’r prynhawn i fryn Degannwy. Ar unrhyw ddiwrnod arall yn y gaeaf, mae’r diwrnod hwn yn cadw Castell Conwy, sydd ar agor drwy’r flwyddyn, ac yn ychwanegu bryn Degannwy, llys Maelgwn Gwynedd, Garth Celyn a beddrod mawr Capel Garmon uwchben Llanrwst.",
              ("In Winter", "Yn y Gaeaf")),
    "penfro": ("penfro c-lamphey-bishops-palace x-carew",
               "Manorbier Castle closes for the winter on 1 November, and Carew Castle opens from 11 AM to 3 PM in winter. So in winter this day keeps Pembroke Castle and the bishops’ palace at Lamphey for the morning and gives the afternoon to Carew Castle, with the Carew Cross by the road at its entrance, while the castle is open. Lamphey, the country palace of the bishops of St Davids, is free and open all year from 10 AM to 4 PM. Manorbier’s walls can still be seen from the beach and the coast path below them.",
               "Mae Castell Maenorbŷr yn cau am y gaeaf ar 1 Tachwedd, ac mae Castell Caeriw ar agor o 11 y bore hyd 3 y prynhawn yn y gaeaf. Felly yn y gaeaf mae’r diwrnod hwn yn cadw Castell Penfro a llys yr esgobion yn Llandyfái ar gyfer y bore ac yn rhoi’r prynhawn i Gastell Caeriw, gyda Chroes Caeriw wrth y ffordd ger ei fynedfa, tra bo’r castell ar agor. Mae Llandyfái, plas gwledig esgobion Tyddewi, am ddim ac ar agor drwy’r flwyddyn o 10 y bore hyd 4 y prynhawn. Gallwch weld muriau Maenorbŷr o hyd o’r traeth a llwybr yr arfordir islaw iddynt.",
               ("In Winter", "Yn y Gaeaf")),
    "valleys": ("merthyr aberfan bigpit",
                "From November to March, Blaenavon Ironworks opens only from Friday to Sunday. On a weekday, keep Merthyr Tydfil and Aberfan for the morning and give the afternoon to Big Pit, which is open all year: there is time for the underground tour, and the furnaces of the ironworks can be seen from the road beside them on the way.",
                "O fis Tachwedd hyd fis Mawrth, mae Gwaith Haearn Blaenafon ar agor o ddydd Gwener i ddydd Sul yn unig. Ar ddiwrnod gwaith, cadwch Ferthyr Tudful ac Aberfan ar gyfer y bore a rhowch y prynhawn i’r Pwll Mawr, sydd ar agor drwy’r flwyddyn: mae amser i’r daith dan ddaear, a gallwch weld ffwrneisi’r gwaith haearn o’r ffordd wrth eu hymyl wrth basio."),
}

# Another day for days when one stop opens but another is shut (audit, 29 Nov 2026; Oxwich tour days, 11 Dec 2026): Conwy on the December mine days
# other than 12 and 13 December, when Plas Mawr is closed (Cadw notice; greatormemines.info dates).
DECEMBER = {
    "conwy": ("orme conwy deganwy",
              "The Great Orme Mines open on the 4th to 6th, 11th to 13th and 18th to 20th of December 2026, from 9:30 AM, last entry 3:30 PM. Plas Mawr is open only on the 12th and 13th, so on the other mine days this plan puts Conwy Castle, open all year, and the mines first, well before the last entry at 3:30, and gives the afternoon to the hill of Deganwy, the court of Maelgwn Gwynedd, with its view over the river to the castle.",
              "Mae Mwyngloddiau’r Gogarth ar agor ar y 4ydd i’r 6ed, yr 11eg i’r 13eg a’r 18fed i’r 20fed o Ragfyr 2026, o 9:30 y bore, mynediad olaf 3:30 y prynhawn. Dim ond ar y 12fed a’r 13eg y mae Plas Mawr ar agor, felly ar ddyddiau eraill y mwyngloddiau mae’r cynllun hwn yn rhoi Castell Conwy, sydd ar agor drwy’r flwyddyn, a’r mwyngloddiau yn gyntaf, ymhell cyn y mynediad olaf am 3:30, ac yn rhoi’r prynhawn i fryn Degannwy, llys Maelgwn Gwynedd, gyda’i olygfa dros yr afon at y castell.",
              ("On the Other December Mine Days", "Ar Ddyddiau Eraill y Mwyngloddiau ym Mis Rhagfyr")),
    # Oxwich Castle is closed except on Cadw's booked guided-tour dates, May to August (audit, 11 Dec 2026, item 1): the
    # ready-made day visits the Waterfront Museum instead, and this day keeps Oxwich for a tour date
    "gower": ("hafod parclebreos maenceti c-weobley-castle c-castell-oxwich",
              "Cadw opens Oxwich Castle only on selected dates from May to August, for guided tours that must be booked ahead; on every other day it is closed. On a tour date, book with Cadw first, and this day takes the tour in place of the National Waterfront Museum.",
              "Dim ond ar ddyddiau penodol rhwng mis Mai a mis Awst y mae Cadw yn agor Castell Oxwich, ar gyfer teithiau tywys y mae’n rhaid eu harchebu ymlaen llaw; ar bob diwrnod arall mae ar gau. Ar ddiwrnod taith, archebwch gyda Cadw yn gyntaf, ac mae’r diwrnod hwn yn cynnwys y daith yn lle Amgueddfa Genedlaethol y Glannau.",
              ("On an Oxwich Castle Tour Day", "Ar Ddiwrnod Taith yng Nghastell Oxwich")),
}

AREAS = [
    ("mon", "Anglesey", "Ynys Môn", ("Llangefni", "Llangefni", 53.256, -4.311),
     "Môn Mam Cymru: tombs older than the pyramids, the courts of the princes of Gwynedd and the last of Edward I’s castles.",
     "Môn Mam Cymru: beddrodau hŷn na’r pyramidiau, llysoedd tywysogion Gwynedd a’r olaf o gestyll Edward I.", "brynceliddu", "brynceliddu llysrhosyr beaumaris penmon"),
    ("eryri", "Caernarfon and Eryri", "Caernarfon ac Eryri", ("Caernarfon", "Caernarfon", 53.140, -4.273),
     "The Roman fort of Segontium, the castles of the princes in the mountains, and the slate that roofed the world.",
     "Caer Rufeinig Segontium, cestyll y tywysogion yn y mynyddoedd, a’r llechi a roddodd do ar y byd.", "dolbadarn", "caernarfon segontium dolbadarn dinorwig"),
    ("llyn", "Llŷn and Eifionydd", "Llŷn ac Eifionydd", ("Criccieth", "Cricieth", 52.918, -4.233),
     "The pilgrims’ road to Enlli, the hillfort town of Tre’r Ceiri, and Cricieth on its rock above the bay.",
     "Ffordd y pererinion i Enlli, tref fryngaer Tre’r Ceiri, a Chricieth ar ei chraig uwchben y bae.", "cricieth", "cricieth llanystumdwy clynnog trerceiri"),
    ("conwy", "Conwy and the north coast", "Conwy a’r arfordir", ("Conwy", "Conwy", 53.280, -3.829),
     "A walled town and its castle, Plas Mawr, the court of Garth Celyn and the Bronze Age mines of the Great Orme.",
     "Tref gaerog a’i chastell, Plas Mawr, llys Garth Celyn a mwyngloddiau Oes yr Efydd ar y Gogarth.", "conwy", "conwy plasmawr garthcelyn orme"),
    ("clwyd", "Denbigh and the Vale of Clwyd", "Dinbych a Dyffryn Clwyd", ("Denbigh", "Dinbych", 53.184, -3.420),
     "Dafydd ap Gruffudd’s Denbigh, the cathedral of St Asaph, Rhuddlan and the holy well of St Winefride.",
     "Dinbych Dafydd ap Gruffudd, eglwys gadeiriol Llanelwy, Rhuddlan a ffynnon sanctaidd Gwenfrewi.", "rhuddlan", "c-denbigh-castle llanelwy rhuddlan treffynnon basingwerk"),
    ("llangollen", "Llangollen and the Dee", "Llangollen a’r Ddyfrdwy", ("Llangollen", "Llangollen", 52.970, -3.170),
     "Castell Dinas Brân, the Pillar of Eliseg, Valle Crucis, Telford’s aqueduct and Chirk Castle, with Glyndŵr’s Sycharth as an extra detour.",
     "Castell Dinas Brân, Piler Eliseg, Glyn y Groes, traphont ddŵr Telford a Chastell y Waun, gyda Sycharth Glyndŵr yn ddargyfeiriad ychwanegol.", "dinasbran", "dinasbran vallecrucis eliseg pontcysyllte chirk"),
    ("meirionnydd", "Meirionnydd", "Meirionnydd", ("Dolgellau", "Dolgellau", 52.743, -3.885),
     "Harlech and Castell y Bere, the abbey of Cymer, and the old farmhouses and tombs of Ardudwy.",
     "Harlech a Chastell y Bere, abaty Cymer, a hen ffermdai a beddrodau Ardudwy.", "ybere", "cymer ybere harlech dyffryn-ardudwy-chambered-tomb"),
    ("maldwyn", "Montgomeryshire", "Maldwyn", ("Welshpool", "Y Trallwng", 52.660, -3.147),
     "Powis Castle, Montgomery Castle and Dolforwyn of Llywelyn ap Gruffudd, three castles that fit a short winter day.",
     "Castell Powis, Castell Trefaldwyn a Dolforwyn Llywelyn ap Gruffudd, tri chastell sy’n ffitio diwrnod byr o aeaf.", "powis", "powis c-montgomery-castle dolforwyn"),
    ("ceredigion", "Aberystwyth and Ceredigion", "Aberystwyth a Cheredigion", ("Aberystwyth", "Aberystwyth", 52.415, -4.083),
     "The National Library, Llanbadarn Fawr, Strata Florida of the princes and poets, and Llangeitho of the Revival.",
     "Y Llyfrgell Genedlaethol, Llanbadarn Fawr, Ystrad Fflur y tywysogion a’r beirdd, a Llangeitho’r Diwygiad.", "strataflorida", "library llanbadarn strataflorida llangeitho"),
    ("teifi", "Cardigan and the Teifi", "Aberteifi a Dyffryn Teifi", ("Cardigan", "Aberteifi", 52.083, -4.660),
     "Where the earliest recorded eisteddfod was held in 1176, with Cilgerran, St Dogmaels and the great tomb of Pentre Ifan.",
     "Lle cynhaliwyd yr eisteddfod gyntaf y mae cofnod ohoni, yn 1176, gyda Chilgerran, Llandudoch a beddrod mawr Pentre Ifan.", "cardigan", "cardigan c-castell-cilgerran st-dogmaels-abbey pentreifan"),
    ("stdavids", "St Davids and north Pembrokeshire", "Tyddewi a gogledd Sir Benfro", ("St Davids", "Tyddewi", 51.882, -5.266),
     "The city of Dewi Sant, St Non’s chapel, Carreg Samson and the coast where the last invasion of Britain landed.",
     "Dinas Dewi Sant, capel Non, Carreg Samson a’r arfordir lle glaniodd y goresgyniad olaf ar Brydain.", "stdavids", "stdavids stnons carregsamson fishguard"),
    ("penfro", "Pembroke and the south", "Penfro a’r de", ("Pembroke", "Penfro", 51.674, -4.915),
     "Pembroke, where Henry Tudor was born, the Carew Cross of King Maredudd, Manorbier and the bishops’ palace at Lamphey.",
     "Penfro, lle ganwyd Harri Tudur, Croes Caeriw y Brenin Maredudd, Maenorbŷr a llys yr esgobion yn Llandyfái.", "penfro", "penfro c-lamphey-bishops-palace carewcross x-carew x-manorbier"),
    ("tywi", "Llandeilo and the Tywi valley", "Llandeilo a Dyffryn Tywi", ("Llandeilo", "Llandeilo", 51.884, -3.993),
     "Dinefwr, the seat of the princes of Deheubarth, with Dryslwyn, Carreg Cennen and the abbey of Talley.",
     "Dinefwr, llys tywysogion Deheubarth, gyda Dryslwyn, Carreg Cennen ac abaty Talyllychau.", "dinefwr", "dinefwr dryslwyn carregcennen talley"),
    ("brecon", "Brecon and the Black Mountains", "Aberhonddu a’r Mynyddoedd Duon", ("Brecon", "Aberhonddu", 51.947, -3.391),
     "The Roman fort of Y Gaer, Tretower Court, Llanthony Priory and Trefeca of Howell Harris.",
     "Caer Rufeinig Y Gaer, Llys Tretŵr, Priordy Llanddewi Nant Hodni a Threfeca Howell Harris.", "tretower", "ygaer tretower llanthony trefeca"),
    ("gower", "Swansea and Gower", "Abertawe a Gŵyr", ("Swansea", "Abertawe", 51.620, -3.944),
     "Maen Ceti and Parc le Breos, Weobley Castle and the copperworks that made Swansea ‘Copperopolis’.",
     "Maen Ceti a Pharc le Breos, Castell Weble a’r gweithfeydd copr a wnaeth Abertawe’n ‘Copperopolis’.", "maenceti", "hafod parclebreos maenceti c-weobley-castle waterfront-museum"),
    ("cardiff", "Cardiff and the Vale", "Caerdydd a’r Fro", ("Cardiff", "Caerdydd", 51.481, -3.179),
     "Cardiff Castle, Llandaff Cathedral and St Fagans, with Tinkinswood among the historic places nearby.",
     "Castell Caerdydd, Eglwys Gadeiriol Llandaf a Sain Ffagan, gyda Tinkinswood ymhlith y lleoedd hanesyddol gerllaw.", "stfagans", "x-cardiffcastle llandaf stfagans"),
    ("valleys", "The Valleys", "Y Cymoedd", ("Merthyr Tydfil", "Merthyr Tudful", 51.746, -3.378),
     "The iron and coal that made the modern world: Blaenavon Ironworks, Big Pit, Aberfan and Merthyr Tydfil.",
     "Yr haearn a’r glo a wnaeth y byd modern: Gwaith Haearn Blaenafon, y Pwll Mawr, Aberfan a Merthyr Tudful.", "bigpit", "merthyr aberfan bigpit blaenavon"),
    ("gwent", "Monmouth and the Wye", "Trefynwy a Gwy", ("Monmouth", "Trefynwy", 51.811, -2.716),
     "Skenfrith Castle, White Castle, Raglan Castle and Tintern Abbey, with Grosmont, Chepstow and Roman Caerwent nearby.",
     "Castell Ynysgynwraidd, y Castell Gwyn, Castell Rhaglan ac Abaty Tyndyrn, gyda’r Grysmwnt, Cas-gwent a Chaer-went Rufeinig gerllaw.", "rhaglan", "rhaglan tintern c-white-castle c-skenfrith-castle"),
]


# ---------- the planner: the same steps as src/static/visitplan.js ----------
def _km(a, b):
    """Great-circle distance in km between (lat, lon) pairs."""
    la1, lo1, la2, lo2 = (math.radians(x) for x in (a[0], a[1], b[0], b[1]))
    h = math.sin((la2 - la1) / 2) ** 2 + math.cos(la1) * math.cos(la2) * math.sin((lo2 - lo1) / 2) ** 2
    return 12742.0 * math.asin(min(1.0, math.sqrt(h)))


def _cross(p, q, r, s):
    """Do the segments p-q and r-s cross? (on a flat map with longitude squeezed)"""
    def o(a, b, c):
        return (b[1] * .61 - a[1] * .61) * (c[0] - a[0]) - (b[0] - a[0]) * (c[1] * .61 - a[1] * .61)
    return (o(p, q, r) > 0) != (o(p, q, s) > 0) and (o(r, s, p) > 0) != (o(r, s, q) > 0)


def road_km(a, b):
    return _via(a, b)[0] * ROAD


def r5(x):
    return math.floor(x / 5.0 + 0.5) * 5


def drive(a, b):
    return r5(road_km(a, b) / KMH * 60.0 + PARK + _via(a, b)[1])


def plan(sites, start, length="day", kinds=None, free=False, outside=False, exclude=(), first=None, pins=(), fill=True):
    """The stops of a day (indexes into sites, in order). sites: dicts with lat, lon, k (kind), m (minutes), w (weight),
    e (entry key), id. start: (lat, lon). first: a site that is the start and the first stop. pins: sites the day must
    include (a ready-made day, or the stops kept when one is swapped). fill: add more stops while the day has room."""
    budget, most, radius, _ = LENGTHS[length][2:]
    kinds = set(kinds) if kinds else set(range(len(KINDS)))
    ex = set(exclude)
    pos = [(s["lat"], s["lon"]) for s in sites]
    route = [first] if first is not None else []
    for j in pins:
        if j not in route and sites[j]["id"] not in ex:
            route.append(j)
    cand = []
    for i, s in enumerate(sites):
        if i in route or s["id"] in ex or s["k"] not in kinds:
            continue
        if s["e"] in ("outside", "plaque") and not outside:
            continue
        if s["e"] in ("tour", "appt", "closed"):   # tour dates, by appointment or closed: never added by the planner (audits, 11 and 12 Dec 2026)
            continue
        if free and s["e"] == "ticket":
            continue
        if _km(start, pos[i]) > radius:
            continue
        cand.append(i)
    P = lambda j: start if j < 0 else pos[j]
    lo = 1 if first is not None else 0

    def total(rt):
        t, prev = 0, -1
        for j in rt:
            t += drive(P(prev), P(j)) + sites[j]["m"]
            prev = j
        return t + drive(P(prev), start)

    def tidy(rt):   # 2-opt: reverse a stretch whenever that makes the day shorter
        better = True
        while better:
            better = False
            for i in range(lo, len(rt) - 1):
                for j in range(i + 1, len(rt)):
                    r2 = rt[:i] + rt[i:j + 1][::-1] + rt[j + 1:]
                    if total(r2) < total(rt):
                        rt, better = r2, True
        return rt

    route = tidy(route)
    cur = total(route)
    while fill and len(route) < most:
        best, bs = None, -1.0
        for c in cand:
            if c in route:
                continue
            for k in range(lo, len(route) + 1):
                a = P(route[k - 1]) if k > 0 else start
                b = P(route[k]) if k < len(route) else start
                dd = drive(a, P(c)) + drive(P(c), b) - drive(a, b)
                add = dd + sites[c]["m"]
                if cur + add > budget:
                    continue
                w = sites[c]["w"]
                sc = w * math.sqrt(w) / (sites[c]["m"] + 3.0 * dd + 20.0)
                if sc > bs + 1e-9:
                    best, bs = (c, k, add), sc
        if not best:
            break
        route.insert(best[1], best[0])
        cur += best[2]
    return tidy(route)


# ---------- the stops ----------
def _place_kind(p):
    i, era = p["ill"], p["era"]
    if era == "roman":
        return "roman"
    if p["id"] == "roman-legion-museum":   # audit, 12 Dec 2026, item 7
        return "roman"
    if p["id"] == "eigiau":   # a dam disaster: industrial history (audit, 12 Dec 2026, item 7)
        return "work"
    if p["id"] in ("plasmawr", "erddig", "penmynydd", "penrhyn", "library", "stfagans", "tymawrwybrnant", "llanystumdwy", "yrysgwrn"):
        return "culture"
    if i in ("castle", "crown"):
        return "castles"
    if i in ("cross", "chapel") or (i == "arches" and era != "industrial"):
        return "faith"
    if i in ("dolmen", "cave", "stone", "mtn") and era in ("ancient", "britons"):
        return "early"
    if i in ("wheel", "slate", "ship") or era == "industrial":
        return "work"
    if p["id"] in ("dinasemrys", "eliseg", "carewcross", "margam", "maenachwyfan"):
        return "faith" if p["id"] != "dinasemrys" else "castles"
    return "culture"


def _mins_weight(pid, who, entry, kind):
    entry = LIKE.get(entry, entry)
    big = who in ("cadw", "nt", "amg") or (isinstance(who, tuple))
    if entry == "outside":
        m, w = 10, .6
    elif entry == "ticket":
        m, w = (120, 3) if who in ("nt", "amg") else (90, 3)
    elif entry == "church":
        m, w = 30, 1.5
    elif entry in ("free", "partfree", "estate"):
        m, w = (45, 2) if big else (40, 1.5)
        if who in ("nt", "amg"):
            m, w = 120, 3
    elif who in ("town", "local", "dcww"):
        m, w = 40, 1.2
    else:  # open land
        m, w = (30, 1.5) if kind == "early" else (40, 1.5)
    if pid in MINS:
        m = MINS[pid]
    if pid in FLAGSHIP:
        w = 4
    return m, w


def stops():
    """Every place a day out can include: [dict] with what the planner, the page and the map need."""
    D, VS, ST = g["D"], g["VS"], g["ST"]
    card_pic, TH, e = g["card_pic"], g["TH"], g["e"]
    out = []
    for p in D.PLACES:
        pid = p["id"]
        v = VS.VISIT.get(pid)
        if not v or pid in NOT_A_STOP or pid in VS.STATUS:   # closed for now (src/visit.py STATUS): never in a day out
            continue
        who = v["who"]
        wn = who if isinstance(who, tuple) else VS.WHO[who]
        kind = _place_kind(p)
        m, w = _mins_weight(pid, who, v["entry"], kind)
        pic = card_pic(f"place-{pid}.html")
        la, lo = PARK_AT.get(pid, (p["lat"], p["lon"]))   # a hilltop you walk up to: drive to its car park
        out.append(dict(id=pid, en=p["en"], cy=p["cy"], lat=la, lon=lo, k=KIX[kind], m=m, w=w + .3, e=v["entry"],
                        who=list(wn), url=v["url"], pc=v["pc"], href=f"place-{pid}.html", dEn=p["dEn"], dCy=p["dCy"],
                        pic=TH.thumb(pic[0]) if pic else "", ill=p["ill"], pk=list(PARK_NAME[pid]) if pid in PARK_NAME else None, note=list(v["note"]) if v.get("note") else None, h=hours(pid, who if isinstance(who, str) else "other", v["entry"])))
    # the Cadw sites with no place page yet
    root = os.path.dirname(g["SRC"])
    gp = os.path.join(root, "tools", "data", "sites_guardian.json")
    cadw_rows = {}
    cp = os.path.join(root, "tools", "data", "sites_cadw.json")
    if os.path.exists(cp):
        for x in json.load(open(cp, encoding="utf-8")):
            cadw_rows[str(x["p"].get("SAMNumber", "")).strip()] = x["p"]
    taken = [(s["lat"], s["lon"]) for s in out]
    if os.path.exists(gp):
        for x in json.load(open(gp, encoding="utf-8")):
            n = x["n"]
            if n in CADW_SKIP or n not in CADW_SLUG:
                continue
            if any(abs(a - x["lat"]) < .005 and abs(b - x["lon"]) < .008 for a, b in taken):
                continue
            pp = x["p"]
            row = cadw_rows.get(str(pp.get("sm_number", "")).strip(), {})
            typ, per = row.get("SiteType", pp.get("site_type", "")), row.get("Period", "")
            typ_cy = row.get("SiteType_cy") or typ
            cat = ST.classify(typ, per, row.get("BroadClass") or pp.get("broad_clas"))
            kind = CADW_KIND.get(cat, "culture")
            if n in CADW_KIND_FIX:
                kind = CADW_KIND_FIX[n]
            en, cy = CADW_NAME_FIX.get(n, (n, None))
            cy = cy or pp.get("name_cy") or en
            cy = cy.replace("Casdell ", "Castell ")  # Cadw data misspells Castell Dinefwr
            free = "Free" in str(pp.get("paidstatus", ""))
            entry = "free" if free else "ticket"
            big = typ in ("Castle", "Abbey", "Priory", "Palace") or "Castle" in en
            m = (75 if not free else 45) if big else 25
            w = (3 if not free else 2.2) if big else 1.2
            note = None
            if n in CADW_VISIT:
                entry, m, ne, nc = CADW_VISIT[n]
                note = [ne, nc]
            pk = CADW_PIC.get(n)
            pic = TH.thumb(f"gallery/{pk}-s.webp") if pk and pk in g["GP"].GALLERY else ""
            per_cy = ST.PERIOD_CY.get(per, per)
            line_en = f"{typ}{', ' + per.lower() if per and per != 'Unknown' else ''}, in the care of Cadw."
            line_cy = f"{typ_cy}{', ' + per_cy.lower() if per and per != 'Unknown' else ''}, yng ngofal Cadw."
            slug = CADW_SLUG[n]
            out.append(dict(id="c-" + slug if slug else "c-" + str(pp.get("sm_number", "")).lower(), en=en, cy=cy, lat=x["lat"], lon=x["lon"], k=KIX[kind], m=m, w=w,
                            e=entry, who=["Cadw", "Cadw"], url=("https://cadw.gov.wales/visit/places-to-visit/" + slug) if slug else "", pc="",
                            href="", dEn=line_en, dCy=line_cy, pic=pic, ill=KINDS[KIX[kind]][3], note=note, h=hours("c-" + slug, "cadw", entry)))
    for xid, x in EXTRA.items():
        en, cy, la, lo, kind, who, url, pc, entry, den, dcy, pk, m, w = x
        pic = TH.thumb(f"gallery/{pk}-s.webp") if pk and pk in g["GP"].GALLERY else ""
        out.append(dict(id=xid, en=en, cy=cy, lat=la, lon=lo, k=KIX[kind], m=m, w=w, e=entry, who=list(who), url=url, pc=pc, href="",
                        dEn=den, dCy=dcy, pic=pic, ill=KINDS[KIX[kind]][3], note=None, h=hours(xid, "other", entry)))
    for s in out:   # each place under the interest it belongs to (audit, 12 Dec 2026, item 7: every record checked)
        if s["id"] in KIND_FIX:
            s["k"] = KIX[KIND_FIX[s["id"]]]
            s["ill"] = s["ill"] if s["href"] else KINDS[s["k"]][3]
    ids = [s["id"] for s in out]
    dup = {i for i in ids if ids.count(i) > 1}
    if dup:
        raise SystemExit(f"visitplan: the same stop id twice: {sorted(dup)}")
    return out


def towns():
    """Every town a day can start from: [English, Welsh, lat, lon], from the place-name pages and src/towns.py."""
    RT, TW = g["RT"], g["TW"]
    geo = json.load(open(os.path.join(g["SRC"], "towns_geo.json"), encoding="utf-8"))
    seen, out = set(), []
    for _la, ts in RT.TOWNS.items():
        for t in ts:
            ll = t["geo"] or geo.get(t["en"])
            if ll and t["en"] not in seen:
                seen.add(t["en"])
                out.append([t["en"], t["cy"], round(ll[0], 4), round(ll[1], 4)])
    for t in TW.TOWNS:
        if t[0] not in seen:
            seen.add(t[0])
            out.append([t[0], t[1], t[2], t[3]])
    for a in AREAS:
        s = a[3]
        if s[0] not in seen:
            seen.add(s[0])
            out.append([s[0], s[1], s[2], s[3]])
    return sorted(out, key=lambda t: t[0])


# ---------- a day, laid out (the same rows as render() in src/static/visitplan.js) ----------
ENTRY = {"free": ("Free entry", "Mynediad am ddim"), "daylight": ("Free entry in daylight; steep path from the car park", "Mynediad am ddim yng ngolau dydd; llwybr serth o’r maes parcio"), "ticket": ("Paid entry", "Tâl mynediad"), "open": ("Open land, free", "Tir agored, am ddim"), "openday": ("Open land, free in daylight", "Tir agored, am ddim yng ngolau dydd"), "paths": ("Free on public paths", "Am ddim ar lwybrau cyhoeddus"), "check": ("Check local access arrangements", "Gwiriwch y trefniadau mynediad lleol"),
         "outside": ("Seen from the road or path", "I’w weld o’r ffordd neu’r llwybr"),
         "permissive": ("Permissive access", "Mynediad drwy ganiatâd"), "plaque": ("View the plaque from the road", "Gwelwch y plac o’r ffordd"), "partfree": ("Grounds free, some parts paid", "Y tir am ddim, tâl am rai rhannau"),
         "estate": ("Wider estate free. Admission required for the castle and garden", "Yr ystâd ehangach am ddim. Tâl mynediad i’r castell a’r ardd"),
         "church": ("Free, open in daytime", "Am ddim, ar agor yn ystod y dydd"),
         "tour": ("Guided tours only, on selected dates: book ahead", "Teithiau tywys yn unig, ar ddyddiau penodol: archebwch ymlaen llaw"),
         "appt": ("By appointment only", "Drwy apwyntiad yn unig"),
         "closed": ("Closed for now", "Ar gau am y tro"),
         "exterior": ("Free to see from outside; inside on guided tour dates", "Am ddim i’w weld o’r tu allan; y tu mewn ar ddyddiau teithiau tywys")}


def hm(t):
    return f"{t // 60:02d}:{t % 60:02d}"


def dur(m, cy=False):
    h, mm = divmod(int(m), 60)
    if cy:
        return (f"{h} awr" if h else "") + (" " if h and mm else "") + (f"{mm} munud" if mm or not h else "")
    return (f"{h} h" if h else "") + (" " if h and mm else "") + (f"{mm} min" if mm or not h else "")


def miles(km):
    return 0 if km < 0.3 else max(1, int(math.floor(km / 1.609344 + .5)))


def timeline(sites, route, start, t0=600, length="day"):
    """The day as rows: ("leave", t), ("stop", i, arrive, leave, drive min, miles), ("lunch", t), ("back", t, drive, miles),
    plus the total minutes on the road and miles."""
    rows, t, prev = [("leave", t0)], t0, start
    road, mi, lunch = 0, 0, LENGTHS[length][5]
    for j in route:
        p = (sites[j]["lat"], sites[j]["lon"])
        d, k = drive(prev, p), road_km(prev, p)
        if k < 0.3:   # the first stop is the start itself: no drive (audit, 14 Dec 2026, item 8; keep in step with visitplan.js)
            d, k = 0, 0
        t += d
        road += d
        mi += miles(k)
        if lunch and t >= 690 and t + sites[j]["m"] > 810:   # a long visit across lunchtime: eat first (outside review, 20 Nov 2026)
            rows.append(("lunch", t, "pre"))   # shown after the drive to this stop, as visitplan.js does (site check, 27 Nov 2026)
            t += LUNCH
            lunch = False
        rows.append(("stop", j, t, t + sites[j]["m"], d, miles(k)))
        t += sites[j]["m"]
        if lunch and t >= 735:
            rows.append(("lunch", t))
            t += LUNCH
            lunch = False
        prev = p
    d, k = drive(prev, start), road_km(prev, start)
    if k < 0.3:   # the last stop is the start itself (Merthyr): no drive back (site check, 27 Nov 2026)
        d, k = 0, 0
    t += d
    road += d
    mi += miles(k)
    rows.append(("back", t, d, miles(k)))
    return rows, road, mi


LATE_ENTRY = []   # ready-made days that reach a gated place after last entry or before it opens, in winter: the build stops
LATE_DAYS = []   # ready-made days still past a winter closing (printed by the build, so the next run sees them)


def day_late(S, rt, start):
    """Minutes a ready-made day runs past closing or last entry, in winter (CLOSES and HOURS; audit, 12 Dec 2026, item 5)."""
    n = 0
    for r in timeline(S, rt, start)[0]:
        if r[0] != "stop":
            continue
        s = S[r[1]]
        if s["id"] in CLOSES:
            n += max(0, r[3] - CLOSES[s["id"]])
        if s["h"] and s["h"][1][2]:
            # arriving after last entry at a place with a door (Valle Crucis) is worse than a late look at open land in the dusk
            # (the aqueduct): weigh it five times, so the day reaches the staffed and gated places in time (audit, 14 Dec 2026)
            w = 1 if s["h"][1][0] == 0 else 5
            n += w * max(0, r[2] - s["h"][1][1]) + max(0, r[3] - s["h"][1][2])
            n += w * max(0, s["h"][1][0] - r[2])   # before it opens (Cardigan Castle, 11 AM: second audit, 14 Dec 2026)
    return n


def in_time(S, route, start):
    """A stop that shuts early is reached in time: the same loop the other way round if that helps (site check, 27 Nov 2026),
    else the in-time order that keeps most of the planned start, then least driving."""
    late = lambda rt: day_late(S, rt, start)
    if late(route) and late(route[::-1]) < late(route):
        route = route[::-1]
    if late(route) and len(route) <= 6:
        import itertools
        def keep(rt):
            n = 0
            while n < len(rt) and rt[n] == route[n]:
                n += 1
            return n
        best = min(itertools.permutations(route), key=lambda rt: (late(list(rt)), -keep(rt), timeline(S, list(rt), start)[1]))
        if late(list(best)) < late(route):
            route = list(best)
    return route


def winter_cut(S, route, start):
    """A stop the day still reaches in time but leaves after its winter closing gets a shorter visit, ending at closing time,
    with a note (audit, 12 Dec 2026, item 5: the Waterfront Museum, St Fagans, Chirk and Harlech ran past 4 PM). Never under
    30 minutes: such a stop keeps its time and the "check the hours" line on its official page."""
    S2 = list(S)
    for _ in route:
        changed = False
        for r in timeline(S2, route, start)[0]:
            if r[0] != "stop":
                continue
            j, ta, tl = r[1], r[2], r[3]
            s = S2[j]
            h = s["h"][1] if s["h"] else None
            close = min(h[2] if h and h[2] else 9999, CLOSES.get(s["id"], 9999))
            if tl > close and ta <= (h[1] if h else close) and close - ta >= 30:
                m = close - ta
                ne = f"In winter it closes at {hm(close)}, so this day gives it {dur(m)}; in summer there is time to stay longer."
                nc = f"Yn y gaeaf mae’n cau am {hm(close)}, felly mae’r diwrnod hwn yn rhoi {dur(m, True)} iddo; yn yr haf mae amser i aros yn hirach."
                if len(WINTER_SHUT.get(s["id"], [])) == 7:   # shut all winter, seen from outside (Rhuddlan; evening audit, 14 Dec 2026, M9)
                    ne = f"In winter, allow {dur(m)} to see the castle from the bridge."
                    nc = f"Yn y gaeaf, caniatewch {dur(m, True)} i weld y castell o’r bont."
                old = s.get("note") or ["", ""]
                S2[j] = dict(s, m=m, note=[(old[0] + " " + ne).strip(), (old[1] + " " + nc).strip()])
                changed = True
                break
        if not changed:
            break
    return S2


def gmaps(start, pts):
    o = f"{start[0]:.5f},{start[1]:.5f}"
    w = "|".join(f"{a:.5f},{b:.5f}" for a, b in pts[:9])
    return f"https://www.google.com/maps/dir/?api=1&origin={o}&destination={o}&travelmode=driving" + (f"&waypoints={w.replace('|', '%7C')}" if w else "")


def gmaps_leg(a, b, pts):
    """One Google Maps link from a to b through pts (at most three, the limit in phone browsers)."""
    f = lambda x: f"{x[0]:.5f},{x[1]:.5f}"
    w = "%7C".join(f(x) for x in pts[:3])
    return f"https://www.google.com/maps/dir/?api=1&origin={f(a)}&destination={f(b)}&travelmode=driving" + (f"&waypoints={w}" if w else "")


def gmaps_halves(start, pts):
    """Morning and afternoon links that meet at the same stop, for days with more than three stops between home and home
    (Google allows only three waypoints in phone browsers; site check, 27 Nov 2026)."""
    k = (len(pts) - 1) // 2
    return gmaps_leg(start, pts[k], pts[:k]), gmaps_leg(pts[k], start, pts[k + 1:])


def directions(s):
    return f'https://www.google.com/maps/dir/?api=1&destination={s["lat"]},{s["lon"]}'


def map_svg(sites, route, start, start_name, town_list):
    """A map of the day: the relief of Wales, nearby towns, the order of the stops (straight lines) and numbered pins."""
    geo, e = g["geo"], g["e"]
    sc, k, minx, maxy, W, H = geo["sc"], geo["k"], geo["minx"], geo["maxy"], geo["W"], geo["H"]
    X = lambda lon: (lon - minx) * k * sc
    Y = lambda lat: (maxy - lat) * sc
    pts = [(X(start[1]), Y(start[0]))] + [(X(sites[j]["lon"]), Y(sites[j]["lat"])) for j in route]
    x0, x1 = min(p[0] for p in pts), max(p[0] for p in pts)
    y0, y1 = min(p[1] for p in pts), max(p[1] for p in pts)
    w, h = max(x1 - x0, 30) * 1.3 + 10, max(y1 - y0, 22) * 1.3 + 10
    if w / h < 4 / 3:
        w = h * 4 / 3
    else:
        h = w * 3 / 4
    cx, cy_ = (x0 + x1) / 2, (y0 + y1) / 2
    vx, vy = cx - w / 2, cy_ - h / 2
    u = w / 100.0   # one hundredth of the width: sizes scale with the view
    out = [f'<svg class="vp-svg" viewBox="{vx:.1f} {vy:.1f} {w:.1f} {h:.1f}" role="img" aria-label="Map of the day‖Map o’r diwrnod" preserveAspectRatio="xMidYMid slice">',
           f'<rect x="{vx - w:.1f}" y="{vy - h:.1f}" width="{w * 3:.1f}" height="{h * 3:.1f}" fill="#121a2a"/>',
           f'<image href="relief-3600.webp" x="0" y="0" width="{W}" height="{H}" preserveAspectRatio="none"/>']
    labels = []
    for t in town_list:
        tx, ty = X(t[3]), Y(t[2])
        if vx + 4 * u < tx < vx + w - 4 * u and vy + 3 * u < ty < vy + h - 2 * u and (t[0] != start_name[0]):
            if all((tx - p[0]) ** 2 + (ty - p[1]) ** 2 > (6 * u) ** 2 for p in pts) and all(abs(tx - a) > 16 * u or abs(ty - b) > 3.4 * u for a, b in labels):
                labels.append((tx, ty))
                out.append(f'<g class="vp-town"><circle cx="{tx:.1f}" cy="{ty:.1f}" r="{.5 * u:.2f}"/><text x="{tx + u:.1f}" y="{ty + .9 * u:.1f}" font-size="{2.4 * u:.2f}">'
                           f'{g["bi"](t[0], t[1], "tspan")}</text></g>')
    d = "M" + " L".join(f"{p[0]:.1f} {p[1]:.1f}" for p in pts + [pts[0]])
    out.append(f'<path class="vp-line" d="{d}" stroke-width="{.55 * u:.2f}" stroke-dasharray="{1.6 * u:.2f} {1.1 * u:.2f}"/>')
    sx, sy = pts[0]
    out.append(f'<g class="vp-home"><rect x="{sx - 2.1 * u:.1f}" y="{sy - 2.1 * u:.1f}" width="{4.2 * u:.1f}" height="{4.2 * u:.1f}" rx="{.8 * u:.1f}" stroke-width="{.4 * u:.2f}"/>'
               f'<path d="M{sx - 1.2 * u:.1f} {sy + .1 * u:.1f} L{sx:.1f} {sy - 1.1 * u:.1f} L{sx + 1.2 * u:.1f} {sy + .1 * u:.1f} M{sx - .8 * u:.1f} {sy - .2 * u:.1f} V{sy + 1.2 * u:.1f} H{sx + .8 * u:.1f} V{sy - .2 * u:.1f}" stroke-width="{.35 * u:.2f}"/></g>')
    placed = [pts[0]]
    for n, (px, py) in enumerate(pts[1:], 1):
        tx_, ty_ = px, py   # a pin on top of another moves aside, with a short line back to the real spot
        for ang in (0, -45, 45, -135, 135, -90, 90, 180):
            if ang:
                tx_, ty_ = px + 4.8 * u * math.sin(math.radians(ang)), py - 4.8 * u * math.cos(math.radians(ang))
            if all((tx_ - a) ** 2 + (ty_ - b) ** 2 >= (4.4 * u) ** 2 for a, b in placed):
                break
        placed.append((tx_, ty_))
        if (tx_, ty_) != (px, py):
            out.append(f'<path class="vp-lead" d="M{px:.1f} {py:.1f} L{tx_:.1f} {ty_:.1f}" stroke-width="{.3 * u:.2f}"/><circle class="vp-dot" cx="{px:.1f}" cy="{py:.1f}" r="{.7 * u:.2f}"/>')
            px, py = tx_, ty_
        out.append(f'<g class="vp-pin"><circle cx="{px:.1f}" cy="{py:.1f}" r="{2.3 * u:.2f}" stroke-width="{.4 * u:.2f}"/>'
                   f'<text x="{px:.1f}" y="{py + .95 * u:.1f}" font-size="{2.7 * u:.2f}">{n}</text></g>')
    out.append("</svg>")
    return "".join(out)


def day_html(sites, route, start, start_name, t0=600, length="day", town_list=()):
    """The finished day: summary, map and the list of stops, as on a ready-made day's page."""
    bi, e, row_pic, TH = g["bi"], g["e"], g["row_pic"], g["TH"]
    rows, road, mi = timeline(sites, route, start, t0, length)
    n = len(route)
    back = rows[-1][1]
    summ = (f'<p class="vp-sum"><b>{bi(f"{n} stops", f"{n} arhosfan")}</b><span>{bi(f"{dur(road)} on the road, about {mi} miles", f"{dur(road, True)} ar y ffordd, tua {mi} milltir")}</span>'
            f'<span>{bi(f"Leave at {hm(t0)}, back by about {hm(back)}", f"Gadael am {hm(t0)}, yn ôl erbyn tua {hm(back)}")}</span></p>')
    lis = []
    pre = None
    for r in rows:
        if r[0] == "leave":
            lis.append(f'<li class="vp-mark"><time>{hm(r[1])}</time><span>{bi(f"Leave {start_name[0]}", f"Gadael {start_name[1]}")}</span></li>')
        elif r[0] == "lunch" and len(r) > 2:
            pre = r
        elif r[0] == "lunch":
            lis.append(f'<li class="vp-mark vp-lunch"><time>{hm(r[1])}</time><span>{bi(f"Lunch break, {LUNCH} min", f"Egwyl ginio, {LUNCH} munud")}</span></li>')
        elif r[0] == "back" and r[2] == 0:
            lis.append(f'<li class="vp-mark"><time>{hm(r[1])}</time><span>{bi(f"Finish in {start_name[0]}", f"Gorffen yn {start_name[1]}")}</span></li>')
        elif r[0] == "back":
            lis.append(f'<li class="vp-drive">{bi(f"{r[2]} min drive, about {r[3]} mile{'s' if r[3] > 1 else ''}", f"{r[2]} munud yn y car, tua {r[3]} milltir")}</li>'
                       f'<li class="vp-mark"><time>{hm(r[1])}</time><span>{bi(f"Back at {start_name[0]}", f"Yn ôl i’r man cychwyn, {start_name[1]}")}</span></li>')
        else:
            _, j, ta, tl, d, m = r
            s = sites[j]
            if d:
                lis.append(f'<li class="vp-drive">{bi(f"{d} min drive, about {m} mile{'s' if m > 1 else ''}", f"{d} munud yn y car, tua {m} milltir")}</li>')
            if pre:
                lis.append(f'<li class="vp-mark vp-lunch"><time>{hm(pre[1])}</time><span>{bi(f"Lunch break, {LUNCH} min", f"Egwyl ginio, {LUNCH} munud")}</span></li>')
                pre = None
            lis.append(stop_li(s, route.index(j) + 1, ta, tl))
    return (f'<div class="vp-day">{summ}<div class="vp-cols"><figure class="vp-map">{map_svg(sites, route, start, start_name, town_list)}'
            f'<figcaption>{bi("The lines show the order of the day, not the roads.", "Mae’r llinellau’n dangos trefn y diwrnod, nid y ffyrdd.")}</figcaption></figure>'
            f'<ul class="vp-plan">{"".join(lis)}</ul></div></div>'), [(sites[j]["lat"], sites[j]["lon"]) for j in route]


def stop_li(s, n, ta, tl):
    bi, e, TH = g["bi"], g["e"], g["TH"]
    ent = ENTRY[s["e"]]
    who = s["who"]
    meta = bi(f'{who[0][0].upper() + who[0][1:]} · {ent[0]}', f'{who[1][0].upper() + who[1][1:]} · {ent[1]}') + (f' · <b>{e(s["pc"])}</b>' if s["pc"] else "")
    links = ((f'<a href="{e(s["url"])}" target="_blank" rel="noopener">{bi("Opening times and prices", "Amseroedd agor a phrisiau")} ↗</a>' if s["url"] else "")
             + f'<a href="{directions(s)}" target="_blank" rel="noopener">{bi("Directions to " + s["pk"][0], "Cyfarwyddiadau i " + s["pk"][1]) if s.get("pk") else bi("Directions", "Cyfarwyddiadau")} ↗</a>')
    note = f'<p class="vp-note">{bi(s["note"][0], s["note"][1])}</p>' if s.get("note") else ""
    if s["href"]:
        wl = f'<a class="wl" href="{s["href"]}">{bi(s["en"], s["cy"])}</a>'
    elif s["url"]:
        wl = f'<a class="wl" href="{e(s["url"])}" target="_blank" rel="noopener">{bi(s["en"], s["cy"])}</a>'
    else:
        wl = ""
    pic = (f'<span class="vp-pic" aria-hidden="true"><img src="{e(s["pic"])}" alt="" width="96" height="96" loading="lazy" decoding="async"></span>' if s["pic"]
           else f'<span class="vp-pic ic" aria-hidden="true"><svg><use href="#i-{s["ill"]}"/></svg></span>')
    return (f'<li class="vp-stop{" wl-card" if wl else ""}" data-k="{s["k"]}"><span class="vp-n">{n}</span><div class="vp-b">'
            f'<p class="vp-time"><time>{hm(ta)}</time> – <time>{hm(tl)}</time> · {bi(f"about {dur(s["m"])} here", f"tua {dur(s["m"], True)} yma")}</p>'
            f'<h3>{bi(s["en"], s["cy"])}</h3><p class="vp-d">{bi(s["dEn"], s["dCy"])}</p><p class="vp-meta">{meta}</p>{note}<p class="vp-links">{links}</p></div>{pic}{wl}</li>')


# ---------- the pages ----------
NOTE_EN = ("I estimate drive times from the distance, assuming travel in an ordinary car on Welsh roads. Allow more time in summer and on mountain roads. "
           "I use each place’s published opening times and last entry to plan the day (winter hours from November to February). "
           "Some places close on particular weekdays or keep different hours by season, so check the official opening times for your chosen date before travelling.")
NOTE_CY = ("Rwy’n amcangyfrif yr amseroedd gyrru ar sail y pellter, gan dybio eich bod yn teithio mewn car cyffredin ar ffyrdd Cymru. Caniatewch fwy o amser yn yr haf ac ar ffyrdd mynydd. "
           "Rwy’n defnyddio amseroedd agor cyhoeddedig pob lle a’r mynediad olaf i gynllunio’r diwrnod (oriau’r gaeaf o fis Tachwedd hyd fis Chwefror). "
           "Mae rhai lleoedd ar gau ar ddiwrnodau penodol o’r wythnos neu’n cadw oriau gwahanol yn ôl y tymor, felly gwiriwch yr amseroedd agor swyddogol ar gyfer dyddiad eich ymweliad cyn teithio.")


def _area_pic(a):
    pic = g["card_pic"](f"place-{a[6]}.html")
    return pic


def area_cards(skip=None):
    bi, ban_pic = g["bi"], g["ban_pic"]
    out = ""
    for a in AREAS:
        if a[0] == skip:
            continue
        n = len(a[7].split())
        out += (f'<a class="chap vp-area" href="visit-{a[0]}.html" data-ll="{a[3][2]},{a[3][3]}">{ban_pic(_area_pic(a))}<span class="span">{bi(f"From {a[3][0]} · {n} stops", "O" + o_lle(a[3][1])[1:] + f" · {n} arhosfan")}</span>'
                f'<h3>{bi(a[1], a[2])}</h3><p>{bi(a[4], a[5])}</p></a>')
    return f'<div class="chapters vp-areas">{out}</div>'


def _payload(S, T):
    geo = g["geo"]
    return dict(s=[[s["id"], s["en"], s["cy"], s["lat"], s["lon"], s["k"], s["m"], s["w"], s["e"], s["who"][0], s["who"][1], s["url"], s["pc"], s["href"],
                    s["dEn"], s["dCy"], s["pic"], s["ill"], *(s["note"] or ["", ""]), s["h"] and [list(x) for x in s["h"]], s.get("pk")] for s in S],
                t=T, K=[[k[1], k[2]] for k in KINDS], L={k: list(v) for k, v in LENGTHS.items()}, B=[[list(x[0]), list(x[1]), [list(y) for y in x[2]], x[3] if len(x) > 3 else 1.0, x[4] if len(x) > 4 else 0] for x in BARRIERS],
                E={k: list(v) for k, v in ENTRY.items()}, G=[geo["minx"], geo["maxy"], geo["k"], geo["sc"], geo["W"], geo["H"]],
                sp=g.get("SPRITE_URL", "sprite.svg"), C=[ROAD, KMH, PARK, LUNCH], X=ALIASES, A=[[a[0], a[1], a[2], a[3][0]] for a in AREAS])


def pages():
    bi, e, section, hero, SITE, page = g["bi"], g["e"], g["section"], g["hero"], g["SITE"], g["page"]
    S = stops()
    T = towns()
    ix = {s["id"]: i for i, s in enumerate(S)}
    out = {}
    crumbs = f'<a href="index.html">{SITE}</a> / <a href="map.html">{bi("Places and Kingdoms", "Lleoedd a Theyrnasoedd")}</a>'
    # the planner
    kinds = "".join(f'<label class="vp-chip"><input type="checkbox" name="k" value="{i}"><span><svg aria-hidden="true"><use href="#i-{k[3]}"/></svg>{bi(k[1], k[2])}</span></label>'
                    for i, k in enumerate(KINDS))
    lens = "".join(f'<label class="vp-chip"><input type="radio" name="len" value="{k}"{" checked" if k == "day" else ""}><span>{bi(v[0], v[1])}</span></label>'
                   for k, v in LENGTHS.items())
    times = "".join(f'<option value="{t}"{" selected" if t == 600 else ""}>{hm(t)}</option>' for t in (540, 570, 600, 630, 660, 720, 780))
    opts = "".join(f'<option value="{e(t[0])}">' + (f'<option value="{e(t[1])}">' if t[1] != t[0] else "") for t in T)
    opts += "".join(f'<option value="{e(s["en"])}">' + (f'<option value="{e(s["cy"])}">' if s["cy"] != s["en"] else "") for s in S)
    form = (f'<form class="vp-form" id="vp-form" autocomplete="off"><div class="vp-from"><label for="vp-q">{bi("Where will you start?", "O ble byddwch chi’n cychwyn?")}</label>'
            f'<div class="vp-in"><input id="vp-q" name="from" list="vp-list" type="text" required placeholder="A town, or a historic place‖Tref, neu le hanesyddol" data-ph-cy="Tref, neu le hanesyddol" data-ph-en="A town, or a historic place">'
            f'<button type="button" class="btn" id="vp-loc">{bi("Use my location", "Defnyddio fy lleoliad")}</button></div><datalist id="vp-list">{opts}</datalist>'
            f'<p class="vp-err" id="vp-err" role="alert" hidden></p><p class="vp-geo" id="vp-geo" role="status" hidden></p></div>'
            f'<fieldset><legend>{bi("How long have you got?", "Faint o amser sydd gennych chi?")}</legend><div class="vp-chips">{lens}</div></fieldset>'
            f'<fieldset><legend>{bi("What would you like to see?", "Beth hoffech chi ei weld?")}</legend><div class="vp-chips"><button type="button" class="vp-kall" aria-pressed="true">{bi("All", "Y cyfan")}</button>{kinds}</div></fieldset>'
            f'<div class="vp-opts"><label><input type="checkbox" name="free"> {bi("Free entry only", "Mynediad am ddim yn unig")}</label>'
            f'<label><input type="checkbox" name="out"> {bi("Include places you can only see from the road", "Cynnwys lleoedd y gallwch eu gweld o’r ffordd yn unig")}</label>'
            f'<label>{bi("Set off at", "Cychwyn am")} <select name="t">{times}</select></label>'
            # an optional visit date: the opening hours and closures are worked out for it (review list 9, 3rd list no. 24)
            f'<label>{bi("Visit date", "Dyddiad yr ymweliad")} <input type="date" name="d"></label></div>'
            f'<p class="vp-go"><button type="submit" class="btn solid">{bi("Plan my day", "Cynllunio fy niwrnod")} →</button></p></form>'
            f'<noscript><p class="muted">{bi("The planner needs JavaScript. The ready-made days below work without it.", "Mae angen JavaScript ar y cynlluniwr. Mae’r diwrnodau parod isod yn gweithio hebddo.")}</p></noscript>'
            f'<div id="vp-out" class="vp-out" aria-live="polite"></div>')
    n_all = len(S)
    intro = bi(f"Choose where you start and how long you have, and I will plan a day among {n_all} castles, courts, abbeys, tombs, Roman forts and museums you can visit: the best order, an estimated driving time between stops, how long to spend, how you get in, and the official page for opening times. Print it, or open the route in your maps app.",
               f"Dewiswch o ble rydych chi’n cychwyn a faint o amser sydd gennych, ac fe gynllunia i ddiwrnod i chi ymhlith {n_all} o gestyll, llysoedd, abatai, beddrodau, caerau Rhufeinig ac amgueddfeydd y gallwch ymweld â nhw: y drefn orau, amcan o’r amser gyrru rhwng pob arhosfan, faint o amser i’w dreulio, sut i fynd i mewn, a’r dudalen swyddogol am amseroedd agor. Argraffwch ef, neu agorwch y daith yn eich ap mapiau.")
    main = (hero("medieval", crumbs, "castle", "Plan a visit", "Cynllunio ymweliad", "Plan a day out", "Cynlluniwch ddiwrnod allan",
                 "A day among the castles, courts and holy places of Wales, planned for you.", "Diwrnod ymhlith cestyll, llysoedd a mannau sanctaidd Cymru, wedi’i gynllunio i chi.", art="castle")
            + section(f'<h2 class="vh">{bi("Plan your day", "Cynlluniwch eich diwrnod")}</h2><p class="lede vp-intro">{intro}</p>{form}<p class="muted vp-small">{bi(NOTE_EN, NOTE_CY)}</p>', top=True)
            + section(area_cards(), "Ready-made days out", "Diwrnodau allan parod"))
    data = json.dumps(_payload(S, T), ensure_ascii=False, separators=(",", ":"))
    extra = f'<script>var VPD={data};</script>\n<script src="visitplan.js?v={g["_static_fp"]("visitplan.js")}" defer></script>\n'
    out["visit.html"] = page("visit.html", "Plan a day out: castles and historic places of Wales · History of Wales",
                             f"Plan a day out among {n_all} castles, courts, abbeys, tombs and museums of Wales: the best order, drive times, how to get in and a printable map, in English and Welsh.",
                             main, era="medieval", og_type="website", active="visit.html", extra=extra)
    # the ready-made days
    for a in AREAS:
        aid, en, cy, st, len_, lcy, _pic, picks = a
        start = (st[2], st[3])
        bad = [x for x in picks.split() if x not in ix]
        if bad:
            raise SystemExit(f"visitplan: area {aid} names stops that do not exist: {bad}")
        def one_day(pk):
            for x in pk.split():
                if x not in ix:
                    raise SystemExit(f"visitplan: area {aid} names a stop that does not exist: {x}")
            route = plan(S, start, "day", pins=[ix[x] for x in pk.split()], fill=False)
            route = in_time(S, route, start)
            if day_late(S, route, start):
                LATE_DAYS.append(f"{aid}: " + ", ".join(S[j]["id"] for j in route))
            for r in timeline(winter_cut(S, route, start), route, start)[0]:   # the build stops on these (second audit, 14 Dec 2026, item 13)
                if r[0] == "stop":
                    h = S[r[1]]["h"][1] if S[r[1]]["h"] else None
                    if h and h[0] and h[2] and r[2] > h[1]:
                        LATE_ENTRY.append(f"visit-{aid}.html: {S[r[1]]['id']} reached at {hm(r[2])}, after its winter last entry {hm(h[1])}")
                    if h and h[0] and r[2] < h[0]:
                        LATE_ENTRY.append(f"visit-{aid}.html: {S[r[1]]['id']} reached at {hm(r[2])}, before it opens at {hm(h[0])}")
            day, pts = day_html(winter_cut(S, route, start), route, start, (st[0], st[1]), 600, "day", T)
            ids = ",".join(S[j]["id"] for j in route)
            from_q = st[0].replace(" ", "+")
            if len(pts) > 3:
                am, pm = gmaps_halves(start, pts)
                meet = S[route[(len(pts) - 1) // 2]]
                gm = (f'<a class="btn solid" href="{e(am)}" target="_blank" rel="noopener">{bi("First leg in Google Maps", "Rhan gyntaf y daith yn Google Maps")} ↗</a>'
                      f'<a class="btn solid" href="{e(pm)}" target="_blank" rel="noopener">{bi("Second leg, from " + meet["en"], "Ail ran y daith: " + meet["cy"])} ↗</a>')
            else:
                gm = f'<a class="btn solid" href="{e(gmaps(start, pts))}" target="_blank" rel="noopener">{bi("Open the route in Google Maps", "Agor y daith yn Google Maps")} ↗</a>'
            acts = (f'<p class="vp-acts no-print">{gm}'
                    f'<button type="button" class="btn" data-print="day">{bi("Print this day", "Argraffu’r diwrnod")}</button>'
                    f'<a class="btn" href="visit.html?from={e(from_q)}&amp;p={ids}&amp;nf=1">{bi("Change this day", "Newid y diwrnod")} →</a></p>')
            return route, day, acts
        route, day, acts = one_day(picks)
        winter = ""
        if aid in WINTER:
            w_route, w_day, w_acts = one_day(WINTER[aid][0])
            w_head = WINTER[aid][3] if len(WINTER[aid]) > 3 else ("On a Winter Weekday", "Ar Ddiwrnod Gwaith yn y Gaeaf")
            winter = section(f'<p class="lede">{bi(WINTER[aid][1], WINTER[aid][2])}</p>{w_day}{w_acts}', *w_head)
        w_in = set(w_route) if aid in WINTER else set()
        if aid in DECEMBER:
            d_route, d_day, d_acts = one_day(DECEMBER[aid][0])
            winter += section(f'<p class="lede">{bi(DECEMBER[aid][1], DECEMBER[aid][2])}</p>{d_day}{d_acts}', *DECEMBER[aid][3])
            w_in |= set(d_route)
        others = sorted((i for i, s in enumerate(S) if i not in route and i not in w_in and s["e"] not in ("outside", "plaque", "tour", "appt", "closed") and _km(start, (s["lat"], s["lon"])) <= 30),
                        key=lambda i: _km(start, (S[i]["lat"], S[i]["lon"])))[:12]
        more = "".join(f'<li class="vp-near{" wl-card" if (S[i]["href"] or S[i]["url"]) else ""}"><b>{bi(S[i]["en"], S[i]["cy"])}</b><span>{bi(f"{miles(road_km(start, (S[i]["lat"], S[i]["lon"])))} mile{"" if miles(road_km(start, (S[i]["lat"], S[i]["lon"]))) == 1 else "s"} · {ENTRY[S[i]["e"]][0]}", f"{miles(road_km(start, (S[i]["lat"], S[i]["lon"])))} milltir · {ENTRY[S[i]["e"]][1]}")}</span>'
                       + (f'<a class="wl" href="{S[i]["href"]}">{bi(S[i]["en"], S[i]["cy"])}</a>' if S[i]["href"] else
                          f'<a class="wl" href="{e(S[i]["url"])}" target="_blank" rel="noopener">{bi(S[i]["en"], S[i]["cy"])}</a>' if S[i]["url"] else "") + "</li>" for i in others)
        lede_en = f"A day out from {st[0]}: {len(route)} historic places in the best order, with drive times, how to get in, and a map to print."
        lede_cy = f"Diwrnod allan {o_lle(st[1])}: {len(route)} o leoedd hanesyddol yn y drefn orau, gydag amseroedd gyrru, sut i fynd i mewn, a map i’w argraffu."
        body = (hero("medieval", f'{crumbs} / <a href="visit.html">{bi("Plan a day out", "Cynllunio diwrnod allan")}</a>', "castle", "A day out", "Diwrnod allan", en, cy, len_, lcy, art="castle")
                + section(f'<h2 class="vh">{bi("The day, stop by stop", "Y diwrnod, fesul lle")}</h2><p class="lede">{bi(lede_en, lede_cy)}</p>{day}{acts}<p class="muted vp-small">{bi(NOTE_EN, NOTE_CY)}</p>', top=True)
                + winter
                + VG.html(aid, section, g["prose_bi"])  # the story behind the day (src/visit_gsd.py)
                + (section(f'<ul class="vp-nears">{more}</ul>', "More to see nearby", "Mwy i’w weld gerllaw") if more else "")
                + section(area_cards(skip=aid), "More days out", "Mwy o ddiwrnodau allan"))
        ld = {"@context": "https://schema.org", "@type": "TouristTrip", "name": f"A day out in {en}", "description": len_,
              "itinerary": {"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": n + 1, "item": {"@type": "TouristAttraction", "name": S[j]["en"],
                                                                     "geo": {"@type": "GeoCoordinates", "latitude": S[j]["lat"], "longitude": S[j]["lon"]}}} for n, j in enumerate(route)]}}
        out[f"visit-{aid}.html"] = page(f"visit-{aid}.html", f"A day out in {en}: historic places to visit · History of Wales",
                                        f"A day out among the historic places of {en}, from {st[0]}: " + ", ".join(S[j]["en"] for j in route) + ". Drive times, entry and a printable map.",
                                        body, era="medieval", ld=ld, active="visit.html", track=f"visit:{aid}")
    return out


CSS = """
.vp-intro { max-width: 46rem; margin-bottom: 1.4rem }
.vp-small { font-size: .85rem; max-width: 46rem; margin-top: 1rem }
.vp-form { display: grid; gap: 1.1rem; background: var(--slate); border: 1px solid var(--line); border-radius: 14px; padding: 1.3rem 1.4rem }
.vp-form fieldset { border: 0; padding: 0; margin: 0; min-width: 0 }
.vp-form legend, .vp-from > label { font-family: var(--f-mono); font-size: .75rem; letter-spacing: .08em; text-transform: uppercase; color: var(--muted); margin-bottom: .5rem; display: block }
.vp-in { display: flex; gap: .6rem; flex-wrap: wrap }
.vp-in input { flex: 1 1 16rem; min-width: 0; font: inherit; font-size: 1.05rem; padding: .7rem .9rem; border-radius: 10px; border: 1px solid var(--line); background: var(--night); color: var(--ink) }
.vp-in input:focus-visible { outline: 2px solid var(--gold); outline-offset: 2px }
.vp-err { color: #f2a19b; margin: .5rem 0 0 }
.vp-geo { color: var(--muted); margin: .5rem 0 0 }
.vp-chips { display: flex; flex-wrap: wrap; gap: .5rem }
.vp-kall { flex: none; min-height: 44px; padding: .45rem 1.1rem; border-radius: 999px; border: 1px solid var(--line); background: transparent; color: var(--muted); font: inherit; font-size: .95rem; cursor: pointer }
.vp-kall[aria-pressed="true"] { background: var(--ink); border-color: var(--ink); color: var(--night) }
.vp-kall:focus-visible { outline: 2px solid var(--gold); outline-offset: 2px }
.vp-far { color: var(--gold) }
.vp-chip { position: relative; cursor: pointer }
.vp-chip input { position: absolute; opacity: 0; inset: 0; margin: 0; cursor: pointer }
.vp-chip > span { display: inline-flex; align-items: center; gap: .45rem; min-height: 44px; padding: .45rem .95rem; border-radius: 999px; border: 1px solid var(--line); color: var(--muted); font-size: .95rem; transition: background-color .2s, color .2s, border-color .2s }
.vp-chip > span > svg { width: 1.1rem; height: 1.1rem; flex: none }
.vp-chip input:checked + span { background: color-mix(in srgb, var(--gold) 18%, transparent); border-color: var(--gold); color: var(--ink) }
.vp-chip input:focus-visible + span { outline: 2px solid var(--gold); outline-offset: 2px }
.vp-opts { display: flex; flex-wrap: wrap; gap: .7rem 1.6rem; color: var(--muted); font-size: .95rem }
.vp-opts label { display: inline-flex; align-items: center; gap: .45rem; min-height: 44px }
.vp-opts input[type=checkbox] { width: 1.15rem; height: 1.15rem; accent-color: var(--gold) }
.vp-opts select, .vp-opts input[type=date] { font: inherit; padding: .35rem .5rem; border-radius: 8px; background: var(--night); color: var(--ink); border: 1px solid var(--line) }
.vp-go { margin: 0 }
.vp-out:empty { display: none }
.vp-out { margin-top: 1.6rem; scroll-margin-top: 5rem }
.vp-day { display: grid; gap: 1rem }
.vp-day > .vp-note { margin: -.4rem 0 0 }
.vp-sum { display: flex; flex-wrap: wrap; gap: .3rem 1.4rem; align-items: baseline; margin: 0; font-size: 1.02rem }
.vp-sum b { font-family: var(--f-display, inherit); font-size: 1.5rem; color: var(--gold) }
.vp-sum span { color: var(--muted) }
.vp-cols { display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1.1fr); gap: 1.6rem; align-items: start }
.vp-map { margin: 0; position: sticky; top: 5rem }
.vp-svg { display: block; width: 100%; aspect-ratio: 4 / 3; border-radius: 14px; border: 1px solid var(--line); background: #121a2a }
.vp-map figcaption { font-size: .8rem; color: var(--muted); margin-top: .45rem }
.vp-line { fill: none; stroke: #f0c75e; stroke-linecap: round; stroke-linejoin: round; opacity: .9 }
.vp-pin circle { fill: #e2453d; stroke: #fff }
.vp-pin text { fill: #fff; text-anchor: middle; font-family: var(--f-mono, monospace); font-weight: 700 }
.vp-lead { stroke: #fff; opacity: .8 } .vp-dot { fill: #fff }
.vp-home rect { fill: #10141d; stroke: #f0c75e }
.vp-home path { fill: none; stroke: #f0c75e; stroke-linecap: round; stroke-linejoin: round }
.vp-town circle { fill: rgba(236,233,225,.75) }
.vp-town text { fill: rgba(236,233,225,.85); paint-order: stroke; stroke: rgba(10,13,20,.85); stroke-width: .35px; font-family: var(--f-body, sans-serif) }
html.cy .vp-town .l-en, html:not(.cy) .vp-town .l-cy { display: none }
.vp-plan { list-style: none; margin: 0; padding: 0; display: grid; gap: .35rem }
.vp-mark { display: flex; gap: .8rem; align-items: baseline; padding: .55rem .2rem; font-weight: 600 }
.vp-mark time, .vp-time time { font-family: var(--f-mono, monospace); color: var(--gold) }
.vp-lunch { color: var(--muted); font-weight: 400 }
.vp-drive { font-size: .85rem; color: var(--muted); padding: .1rem 0 .1rem 2.6rem; position: relative }
.vp-drive::before { content: ""; position: absolute; left: 1.05rem; top: -.35rem; bottom: -.35rem; border-left: 2px dashed color-mix(in srgb, var(--gold) 55%, transparent) }
.vp-stop { display: grid; grid-template-columns: 2.2rem minmax(0, 1fr) auto; gap: .8rem; align-items: start; background: var(--slate); border: 1px solid var(--line); border-radius: 14px; padding: .95rem 1rem; transition: box-shadow .25s }
.vp-stop.wl-card:hover { box-shadow: 0 0 0 1px color-mix(in srgb, var(--gold) 55%, transparent) }
.vp-n { width: 2.2rem; height: 2.2rem; border-radius: 50%; background: #e2453d; color: #fff; display: grid; place-items: center; font-family: var(--f-mono, monospace); font-weight: 700 }
.vp-b > * { margin: 0 } .vp-b { display: grid; gap: .3rem }
.vp-b h3 { font-size: 1.35rem; line-height: 1.2 }
.vp-time { font-size: .85rem; color: var(--muted) }
.vp-d { color: #cfd2d8; font-size: .95rem }
.vp-meta { font-size: .85rem; color: var(--muted) } .vp-meta b { color: var(--ink); font-family: var(--f-mono, monospace); font-weight: 500 }
.vp-note { font-size: .85rem; color: #f0c75e }
.vp-links { display: flex; flex-wrap: wrap; gap: .2rem 1.1rem; font-size: .9rem }
.vp-links a, .vp-links button { color: var(--ink); min-height: 44px; display: inline-flex; align-items: center }
.vp-links button { background: none; border: 0; padding: 0; font: inherit; text-decoration: underline; text-underline-offset: 3px; cursor: pointer; color: var(--muted) }
.vp-pic { width: 76px; height: 76px; border-radius: 10px; overflow: hidden; flex: none; background: var(--slate-2) }
.vp-pic img { width: 100%; height: 100%; object-fit: cover; display: block }
.vp-pic.ic { display: grid; place-items: center } .vp-pic.ic svg { width: 2.2rem; height: 2.2rem; color: var(--muted) }
.vp-acts { display: flex; flex-wrap: wrap; gap: .6rem; margin: 1.4rem 0 0 }
.vp-add { display: flex; flex-wrap: wrap; gap: .6rem; align-items: center; margin-top: 1rem }
.vp-add input { flex: 1 1 14rem; min-width: 0; font: inherit; padding: .6rem .8rem; border-radius: 10px; border: 1px solid var(--line); background: var(--night); color: var(--ink) }
.vp-nears { list-style: none; margin: 0; padding: 0; display: grid; grid-template-columns: repeat(auto-fill, minmax(min(100%, 16rem), 1fr)); gap: .6rem }
.vp-near { background: var(--slate); border: 1px solid var(--line); border-radius: 12px; padding: .75rem .9rem; display: grid; gap: .15rem }
.vp-near span { font-size: .85rem; color: var(--muted) }
.vp-near.wl-card:hover { box-shadow: 0 0 0 1px color-mix(in srgb, var(--gold) 55%, transparent) }
.vp-areas .card-ban { aspect-ratio: 16 / 8 }
@media (max-width: 860px) {
  .vp-cols { grid-template-columns: 1fr }
  .vp-map { position: static }
  .vp-stop { grid-template-columns: 2rem minmax(0, 1fr); padding: .85rem .85rem }
  .vp-n { width: 2rem; height: 2rem }
  .vp-pic { display: none }
  .vp-form { padding: 1.05rem 1rem }
  /* phones: two choices a row going down the page, never a row that scrolls sideways (Ifan, 25 Nov 2026) */
  .vp-chips { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: .4rem }
  .vp-kall, .vp-chip > span { width: 100%; box-sizing: border-box; border-radius: 16px; text-align: left; justify-content: flex-start; font-size: .88rem; padding: .45rem .75rem }
  .vp-chip { display: flex }
}
@media print {
  /* "Print this day" prints only its own plan, under its own heading (follow-up audit, 29 Nov 2026) */
  body.print-one section:not(.print-me) { display: none !important }
  body.print-one .print-me h2.vh { position: static; width: auto; height: auto; overflow: visible; clip: auto; white-space: normal; margin: 0 0 .4rem }
  .vp-form, .vp-acts, .vp-add, .vp-links button, .vp-areas, .vp-nears, .share-row, .vp-intro, section:has(.vp-areas), section:has(.vp-nears) { display: none !important }
  section:has(.vp-day), section:has(.vp-form) { break-inside: auto }
  .vp-cols { grid-template-columns: 1fr }
  .vp-map { position: static; break-inside: avoid }
  .vp-svg { aspect-ratio: 4 / 3; max-height: 12cm; border-color: #999 }
  .vp-stop { break-inside: avoid; border-color: #bbb; background: #fff }
  .vp-pic img { print-color-adjust: exact; -webkit-print-color-adjust: exact }
  .vp-n, .vp-pin circle { print-color-adjust: exact; -webkit-print-color-adjust: exact }
  .vp-links a { text-decoration: none }
  .vp-links a::after { content: none }
  .vp-sum b, .vp-mark time, .vp-time time { color: #111 }
  .vp-d, .vp-note { color: #333 }
  .vp-drive::before { border-color: #999 }
  .era-hero { padding-block: 0 !important; min-height: 0 !important }
  .era-hero .hero-art { display: none }
}
"""
