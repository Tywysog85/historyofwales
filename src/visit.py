# Visiting: who looks after each place, its official page, postcode and how to get in (November 2026).
# Ifan asked that people can visit these places. Each place page shows a "Visiting" box, and the map card shows
# a short line with the official link and directions.
#
# We never copy opening times or prices: they change. We link the official page instead, and say only what is
# stable (free, ticketed, open land, private). Postcodes come from the official pages; leave pc="" when there is none.
#
# V(who, url, pc, entry, also=[...], note=(en, cy))
#   who    a key of WHO below, or (English, Welsh) for anyone else
#   url    the official page for opening times and prices ("" if there is none)
#   pc     postcode for satnav
#   entry  a key of ENTRY below
#   also   other bodies on the same site: [(who, url, what en, what cy)]
#   note   one short line that helps a visitor (optional)

WHO = {
    "cadw": ("Cadw", "Cadw"),
    "nt": ("the National Trust", "yr Ymddiriedolaeth Genedlaethol"),
    "amg": ("Amgueddfa Cymru – Museum Wales", "Amgueddfa Cymru"),
    "church": ("the parish church", "yr eglwys blwyf"),
    "council": ("the local council", "y cyngor lleol"),
    "nrw": ("Natural Resources Wales", "Cyfoeth Naturiol Cymru"),
    "private": ("private owners", "perchnogion preifat"),
    "town": ("the town, open to all", "y dref, yn agored i bawb"),
    "land": ("open land; the monument is protected by Cadw", "tir agored; mae’r heneb wedi’i gwarchod gan Cadw"),
    # whole-site audit, 16 Dec 2026, H03: reservoirs and other places that are not towns no longer say "the town, open to all"
    "dcww": ("Dŵr Cymru Welsh Water", "Dŵr Cymru"),
    "local": ("local owners and managers", "perchnogion a rheolwyr lleol"),
}

ENTRY = {
    "free": ("Free entry", "Mynediad am ddim"),
    "ticket": ("Paid entry: see the official page for prices", "Tâl mynediad: gweler y dudalen swyddogol am brisiau"),
    "daylight": ("Free entry during reasonable daylight hours. The steep path from the small car park can take up to 20 minutes on foot.", "Mynediad am ddim yn ystod oriau golau dydd rhesymol. Gall y daith gerdded i fyny’r llwybr serth o’r maes parcio bach gymryd hyd at 20 munud."),
    "open": ("Open land: free, at any reasonable time", "Tir agored: am ddim, ar unrhyw adeg resymol"),
    "openday": ("Open land: free, all year during reasonable daylight hours", "Tir agored: am ddim, drwy’r flwyddyn yn ystod oriau rhesymol o olau dydd"),
    "paths": ("Free on public rights of way", "Am ddim ar hawliau tramwy cyhoeddus"),
    "check": ("Check local access arrangements before visiting.", "Gwiriwch y trefniadau mynediad lleol cyn ymweld."),
    "outside": ("Private land: see it from the road or public footpath", "Tir preifat: gwelwch ef o’r ffordd neu’r llwybr cyhoeddus"),
    "partfree": ("Grounds free; some parts paid", "Y tir am ddim; tâl am rai rhannau"),
    "estate": ("Wider estate free; admission required for the castle and garden", "Yr ystâd ehangach am ddim; tâl mynediad i’r castell a’r ardd"),
    "church": ("Free; open in daytime, services permitting", "Am ddim; ar agor yn ystod y dydd, pan nad oes gwasanaeth"),
    "appt": ("By appointment only: arrange your visit before you go", "Drwy apwyntiad yn unig: trefnwch eich ymweliad cyn mynd"),
    # outside audit, 21 Dec 2026, D04 and D05: Sycharth (permissive access) and the Mold cape findspot (a plaque)
    "permissive": ("Private land. Public access by permission of the estate.", "Tir preifat. Caniateir mynediad i’r cyhoedd drwy gytundeb â’r ystad."),
    "plaque": ("The mound is gone. A plaque in a wall marks the find. View it from the public road.", "Nid yw’r twmpath yn bodoli mwyach. Mae plac mewn wal yn nodi safle’r darganfyddiad. Edrychwch arno o’r ffordd gyhoeddus."),
}

CADW = "https://cadw.gov.wales/visit/places-to-visit/"
NT = "https://www.nationaltrust.org.uk/visit/wales/"


# Places closed to visitors for now. Stored once: the Visiting box, the museum cards and Plan a Day Out all read it,
# and the day planner leaves these places out (their history pages stay). Take a place off when it reopens.
#   status (en, cy), the official page for news, the day it was last checked (en, cy)
STATUS = {
    "slate-museum": dict(status=("Closed for redevelopment; check Museum Wales for reopening updates",
                                 "Ar gau i’w hailddatblygu; gwiriwch Amgueddfa Cymru am newyddion am ailagor"),
                         url="https://museum.wales/slate/", checked=("30 November 2026", "30 Tachwedd 2026")),
    # site check, 3 Dec 2026: the castle is closed while its wooden access bridge is replaced
    "caerffili": dict(status=("Closed for bridge replacement from 30 November 2026; reopening planned for Easter 2027. Check Cadw for the confirmed date",
                              "Ar gau i newid y bont o 30 Tachwedd 2026; bwriedir ailagor erbyn y Pasg 2027. Gwiriwch Cadw am y dyddiad pendant"),
                      url="https://cadw.gov.wales/visit/places-to-visit/caerphilly-castle", by=("Cadw", "Cadw"), checked=("3 December 2026", "3 Rhagfyr 2026")),
    # audit, 12 Dec 2026, item 1: mothballed by the council in 2024; talks on its future still under way in November 2026
    # 22 Dec 2026 (Ifan): its site has a certificate for another host, so the notice names it without a link.
    # second audit, 14 Dec 2026: the Silver Mountain Experience at Llywernog has closed for now (operator's site; Visit Mid Wales listing)
    "llywernog": dict(status=("The Silver Mountain Experience is temporarily closed. Check the operator’s website for reopening news",
                              "Mae Profiad y Mynydd Arian ar gau dros dro. Gwiriwch wefan y gweithredwr am newyddion am ailagor"),
                      url=None, by=("The Silver Mountain Experience", "Profiad y Mynydd Arian"), checked=("14 December 2026", "14 Rhagfyr 2026")),
    # 21 Dec 2026: silvermountainexperience.co.uk serves a certificate for another host (*.stackcp.com), so it is no longer
    # a booking link in VISIT below; this STATUS link still needs a working page (build.py status_line needs one).
    # 21 Dec 2026 (Ifan): the old llancaiachfawr.co.uk domain now carries gambling adverts, so it is never linked again
    # (src/bad_domains.py stops the build if it comes back). Preferred operator withdrew, Caerphilly Observer 18 Dec 2026.
    "llancaiach-fawr": dict(status=("Closed to regular visitors. No reopening date has been confirmed",
                                    "Ar gau i ymwelwyr ar hyn o bryd. Nid oes dyddiad ailagor wedi’i gadarnhau"),
                            url="https://caerphilly.observer/news/1065381/llancaiach-fawr-takeover-plans-fall-through/",
                            by=("Caerphilly Observer", "Caerphilly Observer (Saesneg)"), checked=("21 December 2026", "21 Rhagfyr 2026")),
}


def V(who, url, pc, entry, also=(), note=None):
    return dict(who=who, url=url, pc=pc, entry=entry, also=list(also), note=note)


VISIT = {
    # ---------- royal seats and castles of the princes ----------
    "dinefwr": V("cadw", CADW + "castell-dinefwr", "SA19 6RT", "free",
                 also=[("nt", NT + "dinefwr", "the park, the car park and Newton House (paid)", "y parc, y maes parcio a Thŷ Newton (tâl)")],
                 note=("Park near Newton House. Parking charges apply unless you qualify for free parking. Allow about 20 minutes to walk up through the woods, plus time for the castle and the walk back. Parts of the path are steep.", "Parciwch ger Tŷ Newton. Codir tâl am barcio oni bai eich bod yn gymwys i barcio am ddim. Caniatewch tua 20 munud i gerdded i fyny drwy’r coed, yn ogystal ag amser i weld y castell a cherdded yn ôl. Mae rhannau o’r llwybr yn serth.")),
    "aberffraw": V("town", "", "", "open", note=("The court has gone; walk to the old bridge and St Beuno’s church.", "Mae’r llys wedi mynd; cerddwch at yr hen bont ac eglwys Beuno.")),
    "mathrafal": V("private", "", "", "outside", note=("The earthworks are by the junction of the A495 and B4389, near Meifod.", "Mae’r cloddiau ger cyffordd yr A495 a’r B4389, ger Meifod.")),
    "garthcelyn": V("town", "", "", "open", note=("Pen y Bryn is a private house. The village and the path to Aber Falls are open to all.", "Tŷ preifat yw Pen y Bryn. Mae’r pentref a’r llwybr i Raeadr Fawr yn agored i bawb.")),
    "llysrhosyr": V("cadw", CADW + "llys-rhosyr", "LL61 6SG", "free"),
    "dolbadarn": V("cadw", CADW + "castell-dolbadarn", "LL55 4UB", "free"),
    "ybere": V("cadw", CADW + "castell-y-bere", "LL36 9TS", "free"),
    "dolwyddelan": V("cadw", CADW + "castell-dolwyddelan", "LL25 0JD", "free",
                     note=("The keep is open on set days; the grounds belong to the farm below.", "Mae’r gorthwr ar agor ar ddyddiau penodol; mae’r tir yn eiddo i’r fferm islaw.")),
    "dinasemrys": V("nt", NT + "craflwyn-and-beddgelert", "LL55 4NG", "open",
                    note=("Start from the National Trust car park at Craflwyn; the path is steep and rough.", "Dechreuwch o faes parcio’r Ymddiriedolaeth Genedlaethol yng Nghraflwyn; mae’r llwybr yn serth ac yn arw.")),
    "cricieth": V("cadw", CADW + "castell-cricieth", "LL52 0DP", "ticket",
                  note=("From November to March the castle opens only from Friday to Sunday, 10 AM to 4 PM; from the end of March to the start of November it is closed on Tuesdays and Wednesdays. Check Cadw before travelling.", "O fis Tachwedd hyd fis Mawrth dim ond o ddydd Gwener i ddydd Sul y mae’r castell ar agor, 10 y bore hyd 4 y prynhawn; o ddiwedd mis Mawrth hyd ddechrau mis Tachwedd mae ar gau ar ddydd Mawrth a dydd Mercher. Gwiriwch gyda Cadw cyn teithio.")),   # Cadw, checked 14 Dec 2026 (audit)
    "dolforwyn": V("cadw", CADW + "castell-dolforwyn", "", "daylight"),
    "dryslwyn": V("cadw", CADW + "castell-dryslwyn", "", "free"),
    "carregcennen": V("cadw", CADW + "castell-carreg-cennen", "SA19 6UA", "ticket",
                      note=("Tickets from Castell Farm at the foot of the hill, which runs the site with Cadw.", "Tocynnau o Fferm y Castell wrth droed y bryn, sy’n rhedeg y safle gyda Cadw.")),
    "ewloe": V("cadw", CADW + "castell-ewloe", "CH5 3BZ", "free"),
    "deganwy": V("town", "", "", "open", note=("Footpaths climb to the two summits from the town.", "Mae llwybrau’n dringo i’r ddau gopa o’r dref.")),
    "dinasbran": V(("Denbighshire County Council, with Cadw", "Cyngor Sir Ddinbych, gyda Cadw"), "", "", "open",
                   note=("Park at East Street car park in Llangollen (long stay), walk over the Dee bridge and up Wharf Hill to the canal, and take the signed footpath up from the canal bridge: about 45 minutes of steep, exposed climbing, so allow about two hours there and back with time at the top. Wear good shoes.", "Parciwch ym maes parcio Stryd y Dwyrain yn Llangollen (arhosiad hir), cerddwch dros bont Dyfrdwy ac i fyny Wharf Hill at y gamlas, a chymerwch y llwybr ag arwyddion o bont y gamlas: tua 45 munud o ddringo serth ac agored, felly caniatewch tua dwy awr yno ac yn ôl gydag amser ar y copa. Gwisgwch esgidiau da.")),
    "cwmhir": V(("Abbey Cwmhir Hall and the village", "Neuadd Abaty Cwm-hir a’r pentref"), "", "", "open"),
    "powis": V("nt", NT + "powis-castle-and-garden", "SY21 8RF", "ticket",
               note=("The castle opens at 11 AM; the garden opens earlier. From 28 November 2026 to 3 January 2027 the castle is open 11 AM to 3:30 PM, last entry 3 PM, and closed on 25 and 26 December. Check the National Trust before travelling.",
                     "Mae’r castell yn agor am 11 y bore; mae’r ardd yn agor yn gynt. O 28 Tachwedd 2026 hyd 3 Ionawr 2027 mae’r castell ar agor 11 y bore hyd 3:30 y prynhawn, mynediad olaf 3 y prynhawn, ac ar gau ar 25 a 26 Rhagfyr. Gwiriwch gyda’r Ymddiriedolaeth Genedlaethol cyn teithio.")),   # nationaltrust.org.uk, checked 14 Dec 2026 (second audit)
    "kidwelly": V("cadw", CADW + "kidwelly-castle", "SA17 5BQ", "ticket"),
    "llanymddyfri": V("town", "", "", "open", note=("The castle mound and the statue are beside the main car park.", "Mae tomen y castell a’r cerflun wrth ymyl y prif faes parcio.")),
    "cilmeri": V("town", "", "", "open", note=("The memorial is beside the A483 at Cilmeri, west of Builth Wells.", "Mae’r gofeb wrth ymyl yr A483 yng Nghilmeri, i’r gorllewin o Lanfair-ym-Muallt.")),
    "cardigan": V(("Cardigan Castle (Cadwgan Building Preservation Trust)", "Castell Aberteifi (Ymddiriedolaeth Cadwgan)"), "https://www.cardigancastle.com", "SA43 1JA", "ticket",
                  note=("The castle opens Wednesday to Saturday, 11 AM to 4 PM: start a 90-minute visit by 2:30. Check its website before travelling.",
                        "Mae’r castell ar agor o ddydd Mercher i ddydd Sadwrn, 11 y bore hyd 4 y prynhawn: dechreuwch ymweliad 90 munud erbyn 2:30. Gwiriwch ei wefan cyn teithio.")),   # cardigancastle.com, checked 14 Dec 2026 (second audit)

    # ---------- saints, abbeys and holy places ----------
    "strataflorida": V("cadw", CADW + "strata-florida-abbey", "SY25 6ES", "free",
                       note=("The princes of Deheubarth lie here; Dafydd ap Gwilym is said to lie under a yew in the churchyard next door.", "Yma y gorwedd tywysogion Deheubarth; dywedir bod Dafydd ap Gwilym yn gorwedd dan ywen ym mynwent yr eglwys drws nesaf.")),
    "vallecrucis": V("cadw", CADW + "valle-crucis-abbey", "LL20 8DD", "free",
                     note=("Eliseg’s Pillar stands in a field a short walk up the valley.", "Saif Colofn Eliseg mewn cae ychydig i fyny’r cwm.")),
    "eliseg": V("cadw", CADW + "elisegs-pillar", "LL20 8DD", "free",
                note=("A short walk from Valle Crucis Abbey; see both in one visit.", "Taith gerdded fer o Abaty Glyn y Groes; gwelwch y ddau mewn un ymweliad.")),
    "penmon": V("cadw", CADW + "penmon-priory-cross-and-st-seiriols-well", "LL58 8RW", "free",
                note=("The priory church is still used for worship; Seiriol’s well is a short walk behind it.", "Mae eglwys y priordy’n dal i gael ei defnyddio i addoli; mae ffynnon Seiriol ychydig gamau y tu ôl iddi.")),
    "talley": V("cadw", CADW + "talley-abbey", "SA19 7YY", "free"),
    "basingwerk": V("cadw", CADW + "basingwerk-abbey", "CH8 7GH", "free",
                    note=("The abbey sits in Greenfield Valley; a path leads up the valley to St Winefride’s Well.", "Mae’r abaty yn Nyffryn Maes Glas; mae llwybr yn arwain i fyny’r cwm i Ffynnon Gwenffrewi.")),
    "treffynnon": V("cadw", CADW + "st-winefrides-chapel-and-well", "CH8 7PN", "ticket",
                    note=("A living place of pilgrimage, cared for day to day by St Winefride’s Shrine.", "Man pererindod byw, sy’n cael ei warchod o ddydd i ddydd gan Gysegrfa Gwenffrewi.")),
    "maenachwyfan": V("cadw", CADW + "maen-achwyfan-cross", "CH8 9DD", "free"),
    "margam": V("cadw", CADW + "margam-stones-museum", "SA13 2TA", "free",
                note=("Margam Stones Museum is closed from October to March. From April to September it opens on Wednesdays, Saturdays, Sundays and bank holidays, 10 AM to 3 PM (Cadw). The abbey church beside it is still a parish church.", "Mae Amgueddfa Meini Margam ar gau o fis Hydref hyd fis Mawrth. O fis Ebrill hyd fis Medi mae ar agor ar ddydd Mercher, dydd Sadwrn, dydd Sul a gwyliau banc, 10 y bore hyd 3 y prynhawn (Cadw). Mae eglwys yr abaty wrth ei hymyl yn dal yn eglwys blwyf.")),
    "neathabbey": V("cadw", CADW + "neath-abbey", "SA10 7DW", "free"),
    "tintern": V("cadw", CADW + "tintern-abbey", "NP16 6SE", "ticket"),
    "llanthony": V("cadw", CADW + "llanthony-priory", "NP7 7NN", "free",
                   note=("Deep in the Black Mountains; the road up the Vale of Ewyas is narrow.", "Yn ddwfn yn y Mynyddoedd Duon; mae’r ffordd i fyny Dyffryn Ewias yn gul.")),
    "cymer": V("cadw", CADW + "cymer-abbey", "LL40 2HE", "free"),
    "stnons": V("cadw", CADW + "st-nons-chapel", "SA62 6BN", "open",
                note=("A short walk from St Davids along the coast path; St Non’s holy well is beside the chapel.", "Taith gerdded fer o Dyddewi ar hyd llwybr yr arfordir; mae ffynnon Non wrth ymyl y capel.")),
    "carewcross": V("cadw", CADW + "carew-cross", "", "open",
                    note=("The cross stands by the road at the entrance to Carew Castle.", "Saif y groes wrth y ffordd wrth fynedfa Castell Caeriw.")),
    "caergybi": V("cadw", CADW + "caer-gybi-roman-fort", "LL65 1UB", "free",
                  note=("The Roman walls wrap round St Cybi’s church in the middle of Holyhead.", "Mae’r muriau Rhufeinig yn amgylchynu eglwys Cybi yng nghanol Caergybi.")),
    "enlli": V(("the Bardsey Island Trust", "Ymddiriedolaeth Ynys Enlli"), "https://enlli.org/visit", "", "ticket",
               note=("Boats run from Porth Meudwy, April to October, when the weather allows; there is a landing fee.", "Mae cychod yn mynd o Borth Meudwy, Ebrill i Hydref, pan fydd y tywydd yn caniatáu; mae tâl glanio.")),
    "pennantmelangell": V("church", "https://stmelangell.org/the-shrine-church-of-saint-melangell/", "SY10 0HQ", "church",
                          note=("At the head of the Tanat valley beyond Llangynog; the road ends at the church.", "Ym mhen draw Cwm Tanad y tu hwnt i Langynog; mae’r ffordd yn gorffen wrth yr eglwys.")),
    "llandaf": V(("Llandaff Cathedral", "Eglwys Gadeiriol Llandaf"), "https://www.llandaffcathedral.org.uk", "", "church"),
    "llanelwy": V(("St Asaph Cathedral", "Eglwys Gadeiriol Llanelwy"), "https://stasaphcathedral.wales/", "", "church"),
    "bangor": V(("Bangor Cathedral", "Eglwys Gadeiriol Bangor"), "", "", "church"),
    "llanilltud": V("church", "", "", "church",
                    note=("St Illtud’s church keeps the carved stones of the old monastery in its Galilee chapel.", "Mae eglwys Illtud yn cadw cerrig cerfiedig yr hen fynachlog yn ei chapel Galilea.")),
    "nanhyfer": V("church", "", "", "church",
                  note=("See the great cross and the bleeding yew in the churchyard.", "Gwelwch y groes fawr a’r ywen waedlyd yn y fynwent.")),
    "clynnog": V("church", "", "", "church"),
    "llanddewibrefi": V("church", "", "", "church"),
    "llancarfan": V("church", "", "", "church"),
    "llanbadarn": V("church", "", "", "church"),

    # ---------- Roman Wales, hillforts and tombs ----------
    "caerleon": V("cadw", CADW + "caerleon-roman-fortress-and-baths", "NP18 1AE", "ticket",
                  also=[("amg", "https://museum.wales/roman/", "the National Roman Legion Museum (free)", "Amgueddfa Lleng Rufeinig Cymru (am ddim)")],
                  note=("The amphitheatre and barracks are free to walk round; the baths are paid.", "Mae’r amffitheatr a’r barics am ddim; mae tâl am y baddonau.")),
    "caerwent": V("cadw", CADW + "caerwent-roman-town", "NP26 5BA", "free"),
    "segontium": V("cadw", CADW + "segontium-roman-fort", "LL55 2LN", "free",
                   note=("Parking is limited to a few spaces on the main road beside the fort.", "Dim ond ychydig o leoedd parcio sydd ar y brif ffordd wrth ymyl y gaer.")),
    "dolaucothi": V("nt", NT + "dolaucothi", "SA19 8US", "ticket",
                    note=("The mine closes in winter; the woodland walks stay open all year.", "Mae’r gloddfa ar gau yn y gaeaf; mae’r llwybrau coed ar agor drwy’r flwyddyn.")),
    "ygaer": V("cadw", CADW + "brecon-gaer-roman-fort", "LD3 9NT", "free",
               note=("On a working farm with no car park: walk in along the lane.", "Ar fferm weithiol heb faes parcio: cerddwch i mewn ar hyd y lôn.")),
    "tomenymur": V("land", "", "", "open",
                   note=("A one-mile waymarked walk starts from the small car park on a lane off the A487.", "Mae taith filltir ag arwyddion yn dechrau o’r maes parcio bach ar lôn oddi ar yr A487.")),
    "moridunum": V("council", "", "", "open", note=("The amphitheatre is on Priory Street, east of the town centre.", "Mae’r amffitheatr ar Heol y Prior, i’r dwyrain o ganol y dref.")),
    "dinlligwy": V("cadw", CADW + "din-lligwy-hut-group", "", "free",
                   note=("Off the A5025 about a mile north of Llanallgo; Capel Lligwy and the Lligwy tomb are a few minutes’ walk.", "Oddi ar yr A5025 tua milltir i’r gogledd o Lanallgo; mae Capel Lligwy a siambr Lligwy ychydig funudau o gerdded.")),
    "llanmelin": V("cadw", CADW + "llanmelin-wood-hillfort", "NP16 6LN", "free"),
    "caerytwr": V("cadw", CADW + "caer-y-twr", "", "openday",
                  note=("A climb to the summit of Holyhead Mountain from the South Stack road.", "Dringfa i gopa Mynydd Twr o ffordd Ynys Lawd.")),
    "tymawr": V("cadw", CADW + "holyhead-mountain-hut-circles", "LL65 1YH", "free"),
    "caerdrewyn": V("private", "", "", "outside"),
    "trerceiri": V("land", "", "", "open",
                   note=("A steep path from the B4417 between Llanaelhaearn and Llithfaen. Please don’t move any stones.", "Llwybr serth o’r B4417 rhwng Llanaelhaearn a Llithfaen. Peidiwch â symud cerrig, os gwelwch yn dda.")),
    "castellhenllys": V(("the Pembrokeshire Coast National Park Authority", "Awdurdod Parc Cenedlaethol Arfordir Penfro"),
                        "https://www.pembrokeshirecoast.wales/castell-henllys/about-castell-henllys", "SA41 3UR", "ticket",
                        note=("From November to March the village opens from Wednesday to Sunday, 10 AM to 3 PM, last admission 2 PM, and is closed on Mondays and Tuesdays. Check the National Park’s page before travelling.", "O fis Tachwedd hyd fis Mawrth mae’r pentref ar agor o ddydd Mercher i ddydd Sul, 10 y bore hyd 3 y prynhawn, mynediad olaf 2 y prynhawn, ac ar gau ar ddydd Llun a dydd Mawrth. Gwiriwch dudalen y Parc Cenedlaethol cyn teithio.")),   # pembrokeshirecoast.wales, checked 14 Dec 2026 (audit)
    "brynceliddu": V("cadw", CADW + "bryn-celli-ddu-burial-chamber", "LL61 6EQ", "free"),
    "pentreifan": V("cadw", CADW + "pentre-ifan-burial-chamber", "SA41 3TZ", "free"),
    "barclodiad": V("cadw", CADW + "barclodiad-y-gawres-burial-chamber", "LL63 5TE", "free",
                    note=("Park at Porth Trecastell. You can see the tomb from outside all year; Cadw opens it for guided tours on some summer days.", "Parciwch ym Mhorth Trecastell. Gallwch weld y siambr o’r tu allan drwy’r flwyddyn; mae Cadw’n ei hagor ar gyfer teithiau tywys ar rai dyddiau yn yr haf.")),
    "tinkinswood": V("cadw", CADW + "tinkinswood-burial-chamber", "CF5 6TA", "free"),
    "parclebreos": V("cadw", CADW + "parc-le-breos-burial-chamber", "SA3 2HA", "free"),
    "maenceti": V("land", "", "", "open", note=("On common land on Cefn Bryn, a short walk north from the Reynoldston road.", "Ar dir comin ar Gefn Bryn, taith fer i’r gogledd o ffordd Reynoldston.")),
    "carregsamson": V("private", "", "", "open", note=("Near the Coast Path, about half a mile west of Abercastle.", "Ger Llwybr yr Arfordir, tua hanner milltir i’r gorllewin o Abercastell.")),
    "mold": V(("Private owners", "Perchnogion preifat"), "", "", "plaque",
              note=("The cape is in the British Museum in London; small pieces are at the Daniel Owen Centre in Mold.", "Mae’r fantell yn yr Amgueddfa Brydeinig yn Llundain; mae darnau bach yng Nghanolfan Daniel Owen yn yr Wyddgrug.")),
    "cerrigbach": V("amg", "", "", "outside",
                    note=("The finds are at National Museum Cardiff (free).", "Mae’r darganfyddiadau yn Amgueddfa Genedlaethol Caerdydd (am ddim).")),

    # ---------- Glyndŵr, the Tudors, industry and today ----------
    "sycharth": V(("Llangedwyn Estate, working with Cadw", "Ystad Llangedwyn, mewn partneriaeth â Cadw"), "", "", "permissive",
                  note=("A small car park with information boards on the lane near the B4580, south of Llansilin.", "Maes parcio bach gyda byrddau gwybodaeth ar y lôn ger y B4580, i’r de o Lansilin.")),
    "glyndyfrdwy": V("private", "", "", "outside",
                     note=("Owain Glyndŵr’s Mount stands beside the A5 between Corwen and Glyndyfrdwy, with a small lay-by and a Cadw board; the field is private, so look from the stile.", "Saif Mwnt Owain Glyndŵr wrth ymyl yr A5 rhwng Corwen a Glyndyfrdwy, â chilfan fach a bwrdd Cadw; mae’r cae yn breifat, felly edrychwch o’r sticil.")),
    "pilleth": V("church", "", "", "church",
                 note=("The Wellingtonia trees on the hillside mark where the dead of Bryn Glas are said to lie.", "Mae’r coed Wellingtonia ar y llethr yn nodi lle dywedir bod meirw Bryn Glas yn gorwedd.")),
    "pennal": V("church", "", "", "church"),
    "conwy": V("cadw", CADW + "conwy-castle", "LL32 8AY", "ticket",
               note=("You can walk long stretches of the town walls.", "Gallwch gerdded darnau hir o furiau’r dref.")),
    "plasmawr": V("cadw", CADW + "plas-mawr", "LL32 8DE", "ticket",
                  note=("Closed in winter: open from March to the start of November.", "Ar gau yn y gaeaf: ar agor o fis Mawrth hyd ddechrau Tachwedd.")),
    "beaumaris": V("cadw", CADW + "beaumaris-castle", "LL58 8AP", "ticket"),
    "caernarfon": V("cadw", CADW + "caernarfon-castle", "LL55 2AY", "ticket"),
    "harlech": V("cadw", CADW + "harlech-castle", "LL46 2YH", "ticket"),
    "rhuddlan": V("cadw", CADW + "rhuddlan-castle", "LL18 5AB", "ticket", note=("Closed in winter, from 2 November to 24 March: you can still see its towers from the bridge. The Denbigh and Vale of Clwyd day out has its own plan for winter weekdays.", "Ar gau yn y gaeaf, o 2 Tachwedd hyd 24 Mawrth: gallwch weld ei thyrau o’r bont o hyd. Mae gan ddiwrnod allan Dinbych a Dyffryn Clwyd ei gynllun ei hun ar gyfer dyddiau gwaith yn y gaeaf.")),
    "caerffili": V("cadw", CADW + "caerphilly-castle", "CF83 1JD", "ticket"),
    "rhaglan": V("cadw", CADW + "raglan-castle", "NP15 2BT", "ticket"),
    "chepstow": V("cadw", CADW + "chepstow-castle", "NP16 5EY", "ticket"),
    "tretower": V("cadw", CADW + "tretower-court-and-castle", "NP8 1RF", "ticket",
                  note=("From November to March it opens from Wednesday to Sunday, 10 AM to 4 PM, and is closed on Mondays and Tuesdays. Check Cadw before travelling.", "O fis Tachwedd hyd fis Mawrth mae ar agor o ddydd Mercher i ddydd Sul, 10 y bore hyd 4 y prynhawn, ac ar gau ar ddydd Llun a dydd Mawrth. Gwiriwch gyda Cadw cyn teithio.")),   # Cadw, checked 14 Dec 2026 (audit)
    "blaenavon": V("cadw", CADW + "blaenavon-ironworks", "NP4 9RN", "ticket",
                   note=("In winter (2 November to 29 March) open 10am to 4pm on Friday to Sunday only, closed Monday to Thursday. The Valleys day out has its own plan for winter weekdays.", "Yn y gaeaf (2 Tachwedd hyd 29 Mawrth) ar agor 10am hyd 4pm o ddydd Gwener i ddydd Sul yn unig, ar gau o ddydd Llun i ddydd Iau. Mae gan ddiwrnod allan y Cymoedd ei gynllun ei hun ar gyfer dyddiau gwaith yn y gaeaf."),
                   also=[("amg", "https://museum.wales/bigpit/", "Big Pit National Coal Museum (free)", "Amgueddfa Lofaol Cymru, y Pwll Mawr (am ddim)")]),
    "penfro": V(("Pembroke Castle Trust", "Ymddiriedolaeth Castell Penfro"), "https://pembrokecastle.co.uk/opening-times-prices/", "SA71 4LA", "ticket",
                note=("Free guided tours at 11am and 1pm.", "Teithiau tywys am ddim am 11am ac 1pm.")),
    "penmynydd": V("private", "", "", "outside", note=("Plas Penmynydd is a private house; the church and almshouses are in the village.", "Tŷ preifat yw Plas Penmynydd; mae’r eglwys a’r elusendai yn y pentref.")),
    "chirk": V("nt", NT + "chirk-castle", "LL14 5AF", "estate"),
    "erddig": V("nt", NT + "erddig", "LL13 0YT", "partfree"),
    "penrhyn": V("nt", NT + "penrhyn-castle-and-garden", "LL57 4HT", "ticket"),
    "tymawrwybrnant": V("nt", NT + "ty-mawr-wybrnant", "LL25 0HJ", "free",
                        note=("Satnav: use LL24 0UG for Penmachno and follow the brown signs. The house opens on set days, April to September.", "Llywio lloeren: defnyddiwch LL24 0UG ar gyfer Penmachno a dilynwch yr arwyddion brown. Mae’r tŷ ar agor ar ddyddiau penodol, Ebrill i Fedi.")),
    "bigpit": V("amg", "https://museum.wales/bigpit/", "NP4 9XP", "free",
                note=("For sat nav, use NP4 9RL and follow the brown signs in Blaenavon. Entry is free; parking is paid on arrival. Book the underground tour ahead in busy times.", "Ar gyfer llywio â lloeren, defnyddiwch NP4 9RL a dilynwch yr arwyddion brown ym Mlaenafon. Mae mynediad am ddim; codir tâl am barcio wrth gyrraedd. Archebwch y daith dan ddaear ymlaen llaw ar adegau prysur.")),
    "stfagans": V("amg", "https://museum.wales/stfagans/", "CF5 6XB", "free"),
    "llanystumdwy": V("council", "https://www.gwynedd.llyw.cymru/en-gb/libraries-archives-and-culture/museums-and-the-arts/the-lloyd-george-museum", "LL52 0SH", "partfree",
                      # audit, 11 Dec 2026, item 2: the museum and Highgate are separate, and the museum shuts in winter
                      note=("The village, Lloyd George’s grave by the Dwyfor and the outside of Highgate, his boyhood home, are free to see all year. The Lloyd George Museum (paid) opens from April to October; Highgate is a separate building from the museum, so check with Gwynedd Council whether it is open.",
                            "Mae’r pentref, bedd Lloyd George ger afon Dwyfor a thu allan Highgate, cartref ei fachgendod, i’w gweld am ddim drwy’r flwyddyn. Mae Amgueddfa Lloyd George (tâl mynediad) ar agor o Ebrill i Hydref; mae Highgate yn adeilad ar wahân i’r amgueddfa, felly gwiriwch gyda Chyngor Gwynedd a yw ar agor.")),
    "yrysgwrn": V(("the Eryri National Park Authority", "Awdurdod Parc Cenedlaethol Eryri"), "https://yrysgwrn.com/en/visit/opening-hours/", "", "partfree",
                  note=("Closed to the public from 2 November for the winter; groups can ask about a visit. When open (10:30 AM to 4 PM, Tuesday to Sunday), the grounds and exhibition are free; book the farmhouse tour ahead.",
                        "Ar gau i’r cyhoedd o 2 Tachwedd dros y gaeaf; gall grwpiau holi am ymweliad. Pan fydd ar agor (10:30 y bore hyd 4 y prynhawn, dydd Mawrth i ddydd Sul), mae’r tiroedd a’r arddangosfa am ddim; archebwch y daith o amgylch y ffermdy ymlaen llaw.")),   # yrysgwrn.com, checked 14 Dec 2026 (second audit)
    "wmc": V(("Wales Millennium Centre", "Canolfan Mileniwm Cymru"), "https://www.wmc.org.uk/en/what-we-do/our-building-and-people/our-building", "CF10 5AL", "free",
             note=("The building is open to walk into; shows are ticketed.", "Gallwch gerdded i mewn i’r adeilad; mae tocynnau i’r sioeau.")),
    "botanic": V(("the National Botanic Garden of Wales", "Gardd Fotaneg Genedlaethol Cymru"), "", "", "ticket"),
    # ---------- the other places on the map ----------
    "pontnewydd": V("private", "", "", "outside", note=("The cave is not open to visitors.", "Nid yw’r ogof ar agor i ymwelwyr.")),
    "paviland": V("land", "", "", "open", note=("The approach involves a steep scramble over rocks at a very low tide. Cadw advises against direct public access to the cave.", "Rhaid dringo dros greigiau serth i gyrraedd yr ogof, a hynny pan fo’r llanw’n isel iawn. Mae Cadw yn cynghori’r cyhoedd i beidio â mynd at yr ogof.")),
    "orme": V(("Great Orme Mines", "Mwyngloddiau’r Gogarth"), "https://www.greatormemines.info/", "LL30 2XG", "ticket", note=("The mines are on the Great Orme above Llandudno; the tramway stops nearby. They close for the winter except a few December weekends, last entry 3:30 PM: check the opening dates on the mines’ own page.", "Mae’r mwyngloddiau ar y Gogarth uwchben Llandudno; mae’r dramffordd yn aros gerllaw. Maen nhw’n cau dros y gaeaf ac eithrio ambell benwythnos ym mis Rhagfyr, mynediad olaf 3:30 y prynhawn: gwelwch y dyddiadau agor ar dudalen y mwyngloddiau eu hunain.")),
    "stdavids": V(("St Davids Cathedral", "Eglwys Gadeiriol Tyddewi"), "https://stdavidscathedral.org.uk/visit-us", "", "church",
                  also=[("cadw", CADW + "st-davids-bishops-palace", "the Bishop’s Palace next door (paid)", "Llys yr Esgob drws nesaf (tâl)")]),
    "machynlleth": V("town", "", "", "open", note=("Owain Glyndŵr’s Parliament House is on Heol Maengwyn in the town centre.", "Mae Senedd-dy Owain Glyndŵr ar Heol Maengwyn yng nghanol y dref.")),
    "dale": V("land", "", "", "open", note=("Walk to Mill Bay on the Pembrokeshire Coast Path from Dale.", "Cerddwch i Fae’r Felin ar Lwybr Arfordir Penfro o Dale.")),
    "llanrhaeadr": V("church", "", "", "church", note=("William Morgan was vicar here while he translated the Bible. Pistyll Rhaeadr is four miles up the valley.", "Roedd William Morgan yn ficer yma tra oedd yn cyfieithu’r Beibl. Mae Pistyll Rhaeadr bedair milltir i fyny’r cwm.")),
    "fishguard": V("land", "", "", "open", note=("A memorial stone stands on the headland, on the Pembrokeshire Coast Path.", "Saif carreg goffa ar y pentir, ar Lwybr Arfordir Penfro.")),
    "pontcysyllte": V("local", "", "", "check", note=("Free to walk across on the towpath; boats cross it too.", "Am ddim i’w groesi ar y llwybr tynnu; mae cychod yn ei groesi hefyd.")),
    "merthyr": V("town", "", "", "open"),
    "penrhyn-quarry": V("private", "", "", "outside", note=("The quarry is still worked and is not open to wander in. See it from the roads above Bethesda; the Great Strike memorial is at Jerusalem Chapel in the town.", "Mae’r chwarel yn dal i weithio ac nid yw’n agored i grwydro ynddi. Gwelwch hi o’r ffyrdd uwchben Bethesda; mae cofeb y Streic Fawr wrth Gapel Jerusalem yn y dref.")),
    "aberystwyth-castle": V("council", "", "SY23 2AU", "free", note=("The ruins stand in a public park on the headland; Ceredigion Museum (SY23 2AQ) on Terrace Road shows mining tools and local coins.", "Saif yr adfeilion mewn parc cyhoeddus ar y pentir; mae Amgueddfa Ceredigion (SY23 2AQ) ar Ffordd y Môr yn dangos offer mwyngloddio a darnau arian lleol.")),
    "dyfi-furnace": V("cadw", CADW + "dyfi-furnace", "SY20 8PH", "free"),
    "llywernog": V(("The Silver Mountain Experience", "Profiad y Mynydd Arian"), "", "SY23 3AB", "ticket", note=("A visitor attraction in the old silver-lead mine; check opening times before you go.", "Atyniad i ymwelwyr yn yr hen fwynfa arian a phlwm; gwiriwch yr amseroedd agor cyn mynd.")),
    "cwmystwyth": V("land", "", "", "open", note=("The old mine workings line the mountain road from Cwmystwyth towards Rhayader; keep to the paths, as the old shafts and tips are dangerous.", "Mae’r hen weithfeydd ar hyd ffordd y mynydd o Gwmystwyth tua Rhaeadr Gwy; cadwch at y llwybrau, gan fod yr hen siafftiau a’r tomenni’n beryglus.")),
    "llechwedd": V(("Llechwedd", "Llechwedd"), "https://www.zipworld.co.uk/adventures/deep-mine-tour", "", "ticket", note=("Underground tours of the slate mine, now run by Zip World as the Deep Mine Tour; check times and book on its page before you go.", "Teithiau dan ddaear yn y gloddfa lechi, a gynhelir bellach gan Zip World fel y Deep Mine Tour; gwiriwch yr amseroedd ac archebwch ar ei dudalen cyn mynd.")),
    "dinorwig": V(("Padarn Country Park", "Parc Gwledig Padarn"), "https://www.visitsnowdonia.info/padarn-country-park", "", "free", note=("The National Slate Museum at Llanberis is closed for redevelopment, so spend the hour in Padarn Country Park beside it: free and open all year, with paths up through the Dinorwig quarry terraces and the old quarry buildings.", "Mae Amgueddfa Lechi Cymru yn Llanberis ar gau i’w hailddatblygu, felly treuliwch yr awr ym Mharc Gwledig Padarn wrth ei hymyl: am ddim ac ar agor drwy’r flwyddyn, gyda llwybrau i fyny drwy bonciau chwarel Dinorwig a hen adeiladau’r chwarel.")),
    "celyn": V("local", "", "", "check", note=("The memorial chapel stands on the shore of Llyn Celyn beside the A4212.", "Saif y capel coffa ar lan Llyn Celyn wrth ymyl yr A4212.")),
    "brianne": V("local", "", "", "check", note=("Open hillside and a car park by the dam, up the narrow road from Rhandirmwyn; the RSPB reserve at Ystrad-ffin is on the way.", "Bryniau agored a maes parcio wrth yr argae, i fyny’r ffordd gul o Randirmwyn; mae gwarchodfa’r RSPB yn Ystrad-ffin ar y ffordd.")),
    "claerwen": V("local", "", "", "check", note=("A car park below the dam at the end of the Claerwen road from the Elan Valley, with short walks to the foot of the dam, a waterfall and Craig Cwplau.", "Maes parcio islaw’r argae ar ddiwedd ffordd Claerwen o Gwm Elan, gyda theithiau byr at droed yr argae, rhaeadr a Chraig Cwplau.")),
    "clywedog": V("local", "", "", "check", note=("Car parks and viewpoints above the dam off the B4518, three miles north-west of Llanidloes; the Bryntail lead mine (Cadw, free) is a short walk below the dam.", "Meysydd parcio a golygfannau uwchben yr argae oddi ar y B4518, tair milltir i’r gogledd-orllewin o Lanidloes; mae mwynglawdd plwm Bryntail (Cadw, am ddim) dro byr islaw’r argae.")),
    "brenig": V("local", "", "", "check", note=("The visitor centre is at the south end by the dam, off the B4501; the archaeology trail starts from the car park on the north-east shore.", "Mae’r ganolfan ymwelwyr yn y pen deheuol wrth yr argae, oddi ar y B4501; mae’r llwybr archaeoleg yn cychwyn o’r maes parcio ar y lan ogledd-ddwyreiniol.")),
    "eigiau": V("local", "", "", "check", note=("The memorial trail starts in Dolgarrog on the B5106; the broken dam is a walk up the valley from the end of the mountain road from Tal-y-bont.", "Mae’r llwybr coffa yn cychwyn yn Nolgarrog ar y B5106; mae’r argae toredig yn daith gerdded i fyny’r cwm o ddiwedd y ffordd fynydd o Dal-y-bont.")),
    "electric-mountain": V("local", "", "", "outside", note=("Minibuses once took visitors from the Electric Mountain visitor centre in Llanberis into the tunnels of Dinorwig power station. The centre closed in late 2018 and the building has since been demolished; the power station is not open to visitors. Dolbadarn Castle and Padarn Country Park are close by in Llanberis.", "Ar un adeg roedd bysiau mini’n mynd ag ymwelwyr o ganolfan ymwelwyr y Mynydd Trydan yn Llanberis i dwneli gorsaf bŵer Dinorwig. Caeodd y ganolfan ddiwedd 2018 ac mae’r adeilad wedi’i ddymchwel ers hynny; nid yw’r orsaf bŵer ar agor i ymwelwyr. Mae Castell Dolbadarn a Pharc Gwledig Padarn gerllaw yn Llanberis.")),
    "cardiff-bay-barrage": V("local", "", "", "check", note=("Open to walkers and cyclists, from the Cardiff Bay side or from Penarth; Barrage Control is on the Penarth side.", "Ar agor i gerddwyr a beicwyr, o ochr Bae Caerdydd neu o Benarth; mae Rheolfa’r Morglawdd ar ochr Penarth.")),
    "llys-y-fran": V("dcww", "https://llys-y-fran.co.uk/opening-times/", "", "check", note=("About 11 miles north-east of Haverfordwest, signed from the A40 (SA63 4RR); free to enter, pay-and-display parking, visitor centre and café. Closed 24–26 December.", "Tua 11 milltir i’r gogledd-ddwyrain o Hwlffordd, gydag arwyddion o’r A40 (SA63 4RR); mynediad am ddim, parcio talu ac arddangos, canolfan ymwelwyr a chaffi. Ar gau 24–26 Rhagfyr.")),
    "llandegfedd": V("dcww", "https://llandegfedd.co.uk/opening-times/", "", "check", note=("Llandegfedd Lake is between Pontypool and Usk; come by New Inn and Sluvad Road and cross the dam to the visitor centre car park (NP4 0SY). It closes at 2 PM on 24 December and is closed on 25 and 26 December and 1 January.", "Mae Llyn Llandegfedd rhwng Pont-y-pŵl a Brynbuga; dewch drwy’r Dafarn Newydd a Heol Sluvad a chroesi’r argae i faes parcio’r ganolfan ymwelwyr (NP4 0SY). Mae’n cau am 2 y prynhawn ar 24 Rhagfyr ac ar gau ar 25 a 26 Rhagfyr ac 1 Ionawr.")),
    "taf-fawr": V("local", "", "", "check", note=("All three dams are beside the A470 between Merthyr Tydfil and Brecon; the Llwyn-on dam stands right beside it, and Garwnant Visitor Centre above it has parking and walks.", "Mae’r tri argae wrth yr A470 rhwng Merthyr Tudful ac Aberhonddu; mae argae Llwyn-on yn union wrth ei ymyl, ac mae gan Ganolfan Ymwelwyr Garwnant uwch ei ben le parcio a llwybrau.")),
    "taf-fechan": V("local", "", "", "check", note=("A minor road runs along the west shore and over the dam, just under four miles from Merthyr; the Brecon Mountain Railway runs from Pant beside the lake to Torpantau.", "Rhed ffordd fach ar hyd y lan orllewinol a thros yr argae, ychydig o dan bedair milltir o Ferthyr; mae Rheilffordd Mynydd Brycheiniog yn rhedeg o Bant wrth ochr y llyn i Dorpantau.")),
    "neuadd-reservoirs": V("local", "", "", "check", note=("From the Neuadd car park in the Taf Fechan Forest, a lane and track lead north to the Lower Neuadd and the Upper Neuadd dam; the Horseshoe Walk over Pen y Fan starts here.", "O faes parcio Neuadd yng Nghoedwig Taf Fechan, mae lôn a llwybr yn arwain tua’r gogledd at Neuadd Isaf ac argae Neuadd Uchaf; mae Taith y Bedol dros Ben y Fan yn cychwyn yma.")),
    "talybont-reservoir": V("local", "", "", "check", note=("Just south of Talybont-on-Usk; the valley road runs along the shore. The Taff Trail follows the old railway above the water, and there are free car parks at Blaen y Glyn for the waterfalls.", "Ychydig i’r de o Dalybont-ar-Wysg; mae ffordd y cwm yn rhedeg ar hyd y lan. Mae Taith Taf yn dilyn yr hen reilffordd uwchben y dŵr, ac mae meysydd parcio am ddim ym Mlaen y Glyn i’r rhaeadrau.")),
    "usk-reservoir": V("local", "", "", "check", note=("Turn off the A40 at Trecastle and follow the signs; there is a free Glasfynydd Forest car park, or the Welsh Water car park by the dam. A 5.4-mile trail goes round the lake.", "Trowch oddi ar yr A40 yn Nhrecastell a dilyn yr arwyddion; mae maes parcio Coedwig Glasfynydd am ddim, neu faes parcio Dŵr Cymru wrth yr argae. Mae llwybr 5.4 milltir o amgylch y llyn.")),
    "crai-reservoir": V("local", "", "", "open", note=("Beside the A4067 between Sennybridge and the upper Tawe valley, a short way south of Crai village; the road runs along the lake. A path climbs to the stone tower above the water across the Cnewr Estate, which asks walkers to respect the sheep at lambing. Fly fishing April to September with day permits from Cnewr Farm.", "Wrth ymyl yr A4067 rhwng Pontsenni a chwm Tawe uchaf, ychydig i’r de o bentref Crai; mae’r ffordd yn rhedeg ar hyd y llyn. Mae llwybr yn dringo at y tŵr carreg uwchben y dŵr ar draws Ystâd Cnewr, sy’n gofyn i gerddwyr barchu’r defaid adeg ŵyna. Pysgota â phluen o Ebrill hyd Fedi gyda thrwyddedau dydd o Fferm Cnewr.")),
    "grwyne-fawr": V("dcww", "", "", "open", note=("Park at Blaen-y-Cwm car park at the head of the Grwyne Fawr valley road. Follow the track up the valley on the line of the old construction railway, past the concrete bases of Tin Town, to the dam, which you can cross. Allow 1 hour 30 minutes for the walk to the dam and back.", "Parciwch ym maes parcio Blaen-y-Cwm ym mhen ffordd cwm Grwyne Fawr. Dilynwch y llwybr i fyny’r cwm ar hyd hen reilffordd y gwaith, heibio i seiliau concrit Tin Town, at yr argae, y gellir ei groesi. Caniatewch awr a hanner i gerdded at yr argae ac yn ôl.")),
    "lliw-reservoirs": V("dcww", "", "", "open", note=("Car park, café and toilets at the Lower Lliw, above Felindre north of Swansea; an easy 3-mile walk round the lower lake, and a gated road on foot to the Upper Lliw valve tower.", "Maes parcio, caffi a thoiledau wrth Lliw Isaf, uwchben Felindre i’r gogledd o Abertawe; taith hawdd 3 milltir o amgylch y llyn isaf, a ffordd â giât i’w cherdded at dŵr falfiau Lliw Uchaf.")),
    "llyn-fawr": V("dcww", "", "", "open", note=("Beside the A4061 Rhigos road between Treherbert and Hirwaun; the viewpoint lay-by near the top looks over the lake and cliffs, and forestry tracks lead to Llyn Fach. The road can close for repairs, so check with Rhondda Cynon Taf Council first. The hoard is in the National Museum, Cardiff.", "Wrth ymyl yr A4061, ffordd y Rhigos, rhwng Treherbert a Hirwaun; mae’r gilfan wylio ger y copa yn edrych dros y llyn a’r clogwyni, ac mae traciau coedwig yn arwain at Lyn Fach. Gall y ffordd gau ar gyfer atgyweiriadau, felly holwch Gyngor Rhondda Cynon Taf yn gyntaf. Mae’r celc yn yr Amgueddfa Genedlaethol, Caerdydd.")),
    "ystradfellte-reservoir": V("dcww", "", "", "open", note=("On the open moor north of Ystradfellte, in Bannau Brycheiniog National Park, where the mountain road climbs past Castell Coch towards Maen Llia. South of the village is Waterfall Country. From Gwaun Hepste the Four Falls Trail is about 5 miles (3–4 hours). Gwaun Hepste car park closes on 4 January 2027; after that, join the trail at Cwm Porth. Car parks are small and fill early; keep to waymarked paths.", "Ar y rhos agored i’r gogledd o Ystradfellte, ym Mharc Cenedlaethol Bannau Brycheiniog, lle mae ffordd y mynydd yn dringo heibio i Gastell Coch tua Maen Llia. I’r de o’r pentref mae Gwlad y Rhaeadrau. O Waun Hepste mae Llwybr y Pedair Rhaeadr tua 5 milltir (3–4 awr). Mae maes parcio Gwaun Hepste yn cau ar 4 Ionawr 2027; wedi hynny, ymunwch â’r llwybr yng Nghwm Porth. Mae’r meysydd parcio’n fach ac yn llenwi’n gynnar; cadwch at y llwybrau sydd wedi’u marcio.")),
    "lluest-wen": V("dcww", "", "", "paths", note=("The reservoirs lie on the open hill above Maerdy, at the head of the Rhondda Fach. The dams, spillways and works are closed to the public; see the lakes from the public paths on the moorland and keep clear of the water.", "Mae’r cronfeydd ar y mynydd agored uwchben Maerdy, ym mhen y Rhondda Fach. Mae’r argaeau, y gorlifannau a’r gweithfeydd ar gau i’r cyhoedd; gwelwch y llynnoedd o’r llwybrau cyhoeddus ar y gweundir a chadwch draw o’r dŵr.")),
    "llanishen-lisvane": V("dcww", "https://www.lisvane-llanishen.com/", "CF14 0BB", "free", note=("Visitor centre and café on Lisvane Road, Lisvane, a short walk east of Llanishen station; free entry, paid parking; about 3 miles of paths round both reservoirs; water activities must be booked.", "Canolfan ymwelwyr a chaffi ar Heol Llys-faen, Llys-faen, daith gerdded fer i’r dwyrain o orsaf Llanisien; mynediad am ddim, tâl am barcio; tua 3 milltir o lwybrau o gwmpas y ddwy gronfa; rhaid archebu’r gweithgareddau dŵr.")),
    "eglwys-nunydd": V("local", "", "", "open", note=("The reservoir belongs to the steelworks and is private; Water Street, the old road between Margam and Kenfig, runs beside it; and visit the abbey church, Stones Museum and Margam Country Park nearby.", "Mae’r gronfa’n eiddo i’r gwaith dur ac yn breifat; mae Heol-y-Troedwyr, yr hen ffordd rhwng Margam a Chynffig, yn rhedeg wrth ei hymyl; ac ewch i eglwys yr abaty, Amgueddfa’r Meini a Pharc Gwledig Margam gerllaw.")),
    "llyn-y-fan-fach-reservoir": V("town", "", "SA19 9UN", "open", note=("Free car park at the end of the narrow road from Llanddeusant (about 30 cars); a track climbs nearly 800 feet beside the Sawdde to the dam, about four miles there and back. A mountain walk: come prepared, and keep dogs on a lead.", "Maes parcio am ddim ym mhen draw’r ffordd gul o Landdeusant (tua 30 o geir); mae trac yn dringo bron 800 troedfedd wrth ochr y Sawdde at yr argae, tua phedair milltir yno ac yn ôl. Taith fynydd: dewch yn barod, a chadwch gŵn ar dennyn.")),
    "alwen-reservoir": V("town", "", "", "open", note=("11 miles south-west of Denbigh on the B4501: a mile past the Llyn Brenig visitor centre, turn right down a stoned track to the Dŵr Cymru car park (SH 956 529, pay in cash); trails of 6.8 to 14.1 miles start there.", "11 milltir i’r de-orllewin o Ddinbych ar y B4501: filltir heibio i ganolfan ymwelwyr Llyn Brenig, trowch i’r dde ar hyd trac caregog i faes parcio Dŵr Cymru (SH 956 529, talu ag arian parod); mae llwybrau o 6.8 i 14.1 milltir yn cychwyn yno.")),
    "aled-isaf-reservoir": V("town", "", "", "open", note=("The minor moorland road between the A543 and Llansannan crosses the dam; the lake and Llyn Aled above it can be seen from the roadside at any time. Llyn Aled is used for sailing and fishing.", "Mae’r ffordd fach dros y rhos rhwng yr A543 a Llansannan yn croesi’r argae; gellir gweld y llyn, a Llyn Aled uwch ei ben, o ochr y ffordd unrhyw bryd. Defnyddir Llyn Aled i hwylio a physgota.")),
    "nant-y-moch": V("local", "", "", "check", note=("Take the mountain road north from Ponterwyd on the A44 to the car park by the dam and the Hyddgen memorial; the Rheidol visitor centre at Cwmrheidol is free, with tours booked ahead. The visitor centre opens daily from 10.30am to 4pm between 1 May and 30 September.", "Dilynwch y ffordd fynydd tua’r gogledd o Bonterwyd ar yr A44 i’r maes parcio wrth yr argae a chofeb Hyddgen; mae canolfan ymwelwyr Rheidol yng Nghwmrheidol am ddim, a rhaid trefnu teithiau ymlaen llaw. Mae’r ganolfan ymwelwyr ar agor bob dydd rhwng 10:30 a 16:00 o 1 Mai hyd 30 Medi.")),
    "trawsfynydd": V("local", "", "", "check", note=("View the lake from Bryn y Gofeb in Trawsfynydd village; walk or cycle National Cycle Network route 82 (4.6 miles) along the shore to Gellilydan; Yr Ysgwrn by guided tour (closed in winter); Tomen y Mur off the A470.", "Gwelwch y llyn o Fryn y Gofeb ym mhentref Trawsfynydd; cerddwch neu feiciwch Lwybr 82 y Rhwydwaith Beicio Cenedlaethol (4.6 milltir) ar hyd y lan i Gellilydan; Yr Ysgwrn ar daith dywys (ar gau yn y gaeaf); Tomen y Mur oddi ar yr A470.")),
    "ffestiniog-stwlan": V("local", "", "", "check", note=("Take the Ffestiniog Railway from Porthmadog round the Dduallt spiral to Tanygrisiau (request stop, small free car park); the dam is seen from the Moelwynion paths.", "Cymerwch Reilffordd Ffestiniog o Borthmadog rownd troell Dduallt i Danygrisiau (arhosfa ar gais, maes parcio bach am ddim); gwelir yr argae o lwybrau’r Moelwynion.")),
    "aberfan": V("town", "", "", "open", note=("The memorial garden and the cemetery are in the village. Please visit quietly.", "Mae’r ardd goffa a’r fynwent yn y pentref. Ymwelwch yn dawel, os gwelwch yn dda.")),
    "menai": V("local", "", "", "check", note=("Walk across the bridge on its footpaths.", "Cerddwch dros y bont ar ei llwybrau troed.")),
    "library": V(("the National Library of Wales", "Llyfrgell Genedlaethol Cymru"), "https://www.library.wales", "", "free"),
    "epynt": V("private", "", "", "outside", note=("Much of Epynt is an army training range: keep to the public roads.", "Mae llawer o Epynt yn faes ymarfer y fyddin: cadwch at y ffyrdd cyhoeddus.")),
    "llangollen": V("town", "", "", "open"),
    "offasdyke": V("land", "", "", "open", note=("The Offa’s Dyke Path National Trail follows it from Chepstow to Prestatyn.", "Mae Llwybr Cenedlaethol Clawdd Offa yn ei ddilyn o Gas-gwent i Brestatyn.")),
    "hendygwyn": V("town", "", "", "open", note=("The Hywel Dda Centre and its garden are in the town.", "Mae Canolfan Hywel Dda a’i gardd yn y dref.")),
    "llanfaches": V("town", "", "", "open"),
    "ybala": V("town", "", "", "open"),
    "parys": V("land", "", "", "open", note=("Waymarked trails cross the copper mountain: keep to the paths.", "Mae llwybrau ag arwyddion yn croesi’r mynydd copr: cadwch at y llwybrau.")),
    "hafod": V("local", "", "", "check", note=("Paths run among the ruins of the copperworks by the river Tawe.", "Mae llwybrau’n rhedeg ymysg adfeilion y gwaith copr ger afon Tawe.")),
    "amlwch-port": V("town", "", "LL68 9DB", "open", note=("The harbour, its quays and the old copper bins are open to walk round; the Copper Kingdom museum here closed in 2022, and a new centre is planned on Mynydd Parys.", "Mae’r harbwr, ei geiau a’r hen finiau copr yn agored i gerdded o’u cwmpas; caeodd amgueddfa Teyrnas y Copr yma yn 2022, ac mae canolfan newydd yn cael ei chynllunio ar Fynydd Parys.")),
    "waterfront-museum": V("amg", "https://museum.wales/swansea/", "SA1 3RD", "free"),
    "roman-legion-museum": V("amg", "https://museum.wales/roman/", "NP18 1AE", "free"),
    "swansea-museum": V(("Swansea Council", "Cyngor Abertawe"), "https://www.visitswanseabay.com/listing/swansea-museum/48582101/", "SA1 1SN", "free"),
    "tenby-museum": V(("Tenby Museum and Art Gallery, a charity", "Amgueddfa ac Oriel Gelf Dinbych-y-pysgod, elusen"), "https://www.tenbymuseum.org.uk/", "SA70 7BP", "ticket"),
    "oriel-ynys-mon": V(("Isle of Anglesey County Council", "Cyngor Sir Ynys Môn"), "https://www.orielmon.org/", "LL77 7TQ", "free"),
    "national-museum-cardiff": V("amg", "https://museum.wales/cardiff/", "CF10 3NP", "free"),
    "slate-museum": V("amg", "https://museum.wales/slate/", "LL55 4TY", "free", note=("Padarn Country Park round it is open all year, with the Dinorwig quarry terraces above.", "Mae Parc Gwledig Padarn o’i hamgylch ar agor drwy’r flwyddyn, gyda phonciau chwarel Dinorwig uwchben.")),
    "greenfield": V(("Greenfield Valley Heritage Park, a charity", "Parc Treftadaeth Dyffryn Maes-glas, elusen"), "https://www.greenfieldvalley.com/", "CH8 7GR", "ticket",
                    note=("The ruins of the Battery Works and the Meadow Mill are on the woodland walks, between Basingwerk Abbey and Holywell.", "Mae adfeilion y Battery Works a’r Meadow Mill ar y llwybrau drwy’r coed, rhwng Abaty Dinas Basing a Threffynnon.")),
    "westgate": V("town", "", "", "open"),
    "tonypandy": V("town", "", "", "open"),
    "senghennydd": V("town", "", "", "open", note=("The Welsh National Mining Memorial stands in the village.", "Saif Cofeb Genedlaethol Glowyr Cymru yn y pentref.")),
    "penyberth": V("private", "", "", "outside"),
    "talacharn": V("town", "", "", "open", note=("Dylan Thomas’s Boathouse and writing shed are on the cliff path above the estuary.", "Mae Tŷ Cychod Dylan Thomas a’i sied ysgrifennu ar lwybr y clogwyn uwchben yr aber.")),
    "stadiwm": V(("the Principality Stadium", "Stadiwm Principality"), "https://principalitystadium.wales/tours", "CF10 1NS", "ticket", note=("Matches and stadium tours are ticketed, and there are no tours on match and event days.", "Mae tocynnau i’r gemau a’r teithiau o amgylch y stadiwm, a does dim teithiau ar ddiwrnodau gemau a digwyddiadau.")),
    "trefflemin": V("church", "", "", "church"),
    "llanfairpwll": V("town", "", "", "open"),
    "bethlehem": V("town", "", "", "open"),
    "lavernock": V("land", "", "", "open"),
    "ewenny-priory": V("cadw", CADW + "ewenni-priory", "", "church",
                       note=("Ewenny Priory house beside the church is a private home, not in Cadw’s care: please respect the privacy of the people who live there.", "Cartref preifat yw tŷ Ewenny Priory wrth ymyl yr eglwys, nid yng ngofal Cadw: parchwch breifatrwydd y bobl sy’n byw yno, os gwelwch yn dda.")),
    "st-dogmaels-abbey": V("cadw", CADW + "st-dogmaels-abbey-and-coach-house", "", "free",
                           also=[(("St Dogmaels Abbey Coach House", "Tŷ Coets Abaty Llandudoch"), "https://www.stdogmaelsabbey.org.uk", "the museum and visitor centre in the Coach House, run independently", "yr amgueddfa a’r ganolfan ymwelwyr yn y Tŷ Coets, dan reolaeth annibynnol")]),
    "newport-cathedral": V(("Newport Cathedral", "Eglwys Gadeiriol Casnewydd"), "https://www.newportcathedral.org.uk/", "NP20 4ED", "church",
                           note=("At the top of Stow Hill, a steep walk up from the Westgate.", "Ar ben Allt Stow, taith gerdded serth i fyny o’r Westgate.")),
    "brecon-cathedral": V(("Brecon Cathedral", "Eglwys Gadeiriol Aberhonddu"), "https://www.breconcathedral.org.uk/", "", "church",
                          note=("The Pilgrims Café is in the old Tithe Barn in the cathedral close.", "Mae Caffi’r Pererinion yn yr hen Ysgubor Ddegwm yng nghlos yr eglwys gadeiriol.")),
    "senedd": V(("the Senedd", "y Senedd"), "https://senedd.wales/visit/our-estate/plan-your-visit/", "", "free",
                note=("Open to visitors, with security checks at the door.", "Ar agor i ymwelwyr, gyda gwiriadau diogelwch wrth y drws.")),
    "dyffryn-ardudwy-chambered-tomb": V("cadw", CADW + "dyffryn-ardudwy-chambered-tomb", "LL44 2EP", "free",
                                        note=("In the village beside the A496, half a mile from Dyffryn Ardudwy station; no car park of its own.", "Yn y pentref wrth ymyl yr A496, hanner milltir o orsaf Dyffryn Ardudwy; dim maes parcio penodol.")),
    "capel-garmon-chambered-tomb": V("cadw", CADW + "capel-garmon-chambered-tomb", "", "free",
                                     note=("Reached only by the public footpath across farmland (05/99), from Capel Garmon village or the A5. There is limited parking. Cadw has received reports of aggressive dogs loose on the land and path. Cadw advises visitors to exercise extreme caution or defer their visit until further notice.", "Dim ond ar hyd llwybr cyhoeddus (05/99) dros dir fferm y gellir ei gyrraedd, o bentref Capel Garmon neu’r A5. Prin yw’r lle parcio. Mae Cadw wedi cael adroddiadau am gŵn ymosodol yn rhydd ar y tir a’r llwybr. Mae Cadw yn cynghori ymwelwyr i fod yn hynod ofalus neu ohirio eu hymweliad hyd nes y ceir rhybudd pellach.")),
    "st-lythans-chambered-tomb": V("cadw", CADW + "st-lythans-chambered-tomb", "", "free",
                                   note=("Off the A48, 1½ miles south of St Nicholas; no car park of its own, and livestock in the fields, so dogs on leads.", "Oddi ar yr A48, 1½ milltir i’r de o Sain Nicolas; dim maes parcio penodol, ac anifeiliaid yn y caeau, felly cŵn ar dennyn.")),
    "carreg-coetan-arthur-chambered-tomb": V("cadw", CADW + "carreg-coetan-arthur-chambered-tomb", "SA42 0LT", "free",
                                             note=("On private land among houses in Newport, on foot only; park about 0.2 miles away.", "Ar dir preifat ymhlith tai yn Nhrefdraeth, ar droed yn unig; parciwch tua 0.2 milltir i ffwrdd.")),
    "trefignath-chambered-tomb": V("cadw", CADW + "trefignath-chambered-tomb", "", "free",
                                   note=("On the Parc Cybi road off the A5153, 1.5 miles south-south-east of Holyhead; no car park of its own; dogs on short leads.", "Ar ffordd Parc Cybi oddi ar yr A5153, 1.5 milltir i’r de-dde-ddwyrain o Gaergybi; dim maes parcio penodol; cŵn ar dennyn byr.")),
    "lligwy-burial-chamber": V("cadw", CADW + "llugwy-chambered-tomb", "LL72 8NH", "free",
                               note=("Three quarters of a mile north of Llanallgo, off the A5025, a short walk from Din Lligwy and Capel Lligwy; no car park of its own.", "Tri chwarter milltir i’r gogledd o Lanallgo, oddi ar yr A5025, taith fer o Din Llugwy a Chapel Llugwy; dim maes parcio penodol.")),
    "bodowyr-chambered-tomb": V("cadw", CADW + "bodowyr-chambered-tomb", "", "free",
                                note=("Near Bodowyr farm, 1¼ miles east of Llangaffo off the B4419, about 5 miles from Llanfair Pwllgwyngyll; moderate ground.", "Ger fferm Bodowyr, 1¼ milltir i’r dwyrain o Langaffo oddi ar y B4419, tua 5 milltir o Lanfair Pwllgwyngyll; tir cymedrol.")),
    "presaddfed-chambered-tomb": V("cadw", CADW + "presaddfed-chambered-tomb", "", "free",
                                   note=("In a field at the southern end of Llyn Llywenan, 1 mile north-east of Bodedern off the B5109; moderate ground.", "Mewn cae ym mhen deheuol Llyn Llywenan, milltir i’r gogledd-ddwyrain o Fodedern oddi ar y B5109; tir cymedrol.")),
    "din-dryfol-chambered-tomb": V("cadw", CADW + "din-dryfol-chambered-tomb", "", "free",
                                   note=("2 miles north of Bethel, off the B4422, near Rhosydd farm; moderate ground.", "2 filltir i’r gogledd o Fethel, oddi ar y B4422, ger fferm Rhosydd; tir cymedrol.")),
    "ty-newydd-chambered-tomb": V("cadw", CADW + "ty-newydd-chambered-tomb", "", "free",
                                  note=("0.7 miles north-east of Llanfaelog, off the A4080; moderate ground.", "0.7 milltir i’r gogledd-ddwyrain o Lanfaelog, oddi ar yr A4080; tir cymedrol.")),
    "caer-leb-romano-british-farm": V("cadw", CADW + "caer-leb-romano-british-farm", "", "free",
                                      note=("¾ mile west-north-west of Brynsiencyn, off the A4080; park in the lay-by on the road outside; moderate ground.", "¾ milltir i’r gorllewin-ogledd-orllewin o Frynsiencyn, oddi ar yr A4080; parciwch yn y gilfan ar y ffordd y tu allan; tir cymedrol.")),
    "castell-bryngwyn-prehistoric-enclosure": V("cadw", CADW + "castell-bryngwyn-prehistoric-enclosure", "", "free",
                                                note=("1¼ miles west of Brynsiencyn, off the A4080; moderate ground.", "1¼ milltir i’r gorllewin o Frynsiencyn, oddi ar yr A4080; tir cymedrol.")),
    "ty-mawr-standing-stone": V("cadw", CADW + "ty-mawr-standing-stone", "", "free",
                                note=("1 mile south-east of Holyhead, off the B4545, near Trefignath; easy ground. The Tregwehelydd stone, also Cadw’s, is 1¾ miles north-east of Bodedern off the B5109.", "Milltir i’r de-ddwyrain o Gaergybi, oddi ar y B4545, ger Trefignath; tir hawdd. Mae maen Tregwehelydd, hefyd yng ngofal Cadw, 1¾ milltir i’r gogledd-ddwyrain o Fodedern oddi ar y B5109.")),
    "gors-fawr-stone-circle": V("land", "https://www.pembrokeshirecoast.wales/about-the-national-park/archaeology/gors-fawr/", "", "open",
                                note=("On open common land near Mynachlog-ddu; a scheduled monument, so please leave the stones as you find them.", "Ar dir comin agored ger Mynachlog-ddu; heneb gofrestredig, felly gadewch y meini fel y cawsoch hwy.")),
    "carn-menyn-bluestones": V(("open moorland in the Pembrokeshire Coast National Park", "rhostir agored ym Mharc Cenedlaethol Arfordir Penfro"),
                               "https://www.pembrokeshirecoast.wales/things-to-do/walking-in-the-park/web-walks/foel-drygarn-carn-menyn/", "", "open",
                               note=("The National Park’s 2.5-mile walk from near Foel Drygarn (grid reference SN165331); no public transport and no signposts on the moor, so take a map.", "Taith 2.5 milltir y Parc Cenedlaethol o ymyl Foel Drigarn (cyfeirnod grid SN165331); dim trafnidiaeth gyhoeddus na dim arwyddion ar y rhostir, felly ewch â map.")),
    # day 4 (2 December 2026), from the Coflein and Cadw records in _research/day4/
    "druids-circle-penmaenmawr": V("land", "", "", "open",
                                   note=("Park at the Fernbrook Road car park in Penmaenmawr, by the library. From there the way goes up Y Berllan and across a field to Graiglwyd Road, past Graiglwyd Farm, then up the North Wales Path onto the moor: about an hour and a quarter of steep climbing to the circle, about 1,300 feet up (grid reference SH 722 746), and nearly an hour back down, so allow about two and a half hours there and back with time at the stones. Wear walking boots and take a map, as the signs are few. It is a scheduled monument with other circles and cairns around it, so please leave every stone as you find it.",
                                         "Parciwch ym maes parcio Ffordd Fernbrook ym Mhenmaenmawr, wrth y llyfrgell. Oddi yno mae’r ffordd yn mynd i fyny Y Berllan ac ar draws cae at Ffordd Graiglwyd, heibio Fferm Graiglwyd, yna i fyny Llwybr Gogledd Cymru i’r rhos: tua awr a chwarter o ddringo serth at y cylch, tua 1,300 troedfedd i fyny (cyfeirnod grid SH 722 746), a bron i awr yn ôl i lawr, felly caniatewch tua dwy awr a hanner yno ac yn ôl gydag amser wrth y meini. Gwisgwch esgidiau cerdded ac ewch â map, gan mai prin yw’r arwyddion. Heneb gofrestredig yw hi gyda chylchoedd a charneddau eraill o’i chwmpas, felly gadewch bob maen fel y cawsoch ef.")),
    "harolds-stones-trellech": V("private", "", "", "outside",
                                 note=("In a field at the edge of Trellech, beside the road; Lady Probert’s Sundial in St Nicholas’s Church shows the stones too.", "Mewn cae ar gyrion Tryleg, wrth ymyl y ffordd; mae Deial Haul yr Arglwyddes Probert yn Eglwys Sant Nicolas yn dangos y meini hefyd.")),
    "penrhosfeilw-standing-stones": V("cadw", CADW + "penrhos-feilw-standing-stones", "", "free",
                                      note=("1¾ miles south-west of Holyhead (grid reference SH227809); no car park of its own; ground can be muddy; please don’t climb the stones.", "1¾ milltir i’r de-orllewin o Gaergybi (cyfeirnod grid SH227809); dim maes parcio penodol; gall y tir fod yn fwdlyd; peidiwch â dringo’r meini.")),
    "castell-collen": V("private", "", "", "outside",
                        note=("On a spur above the River Ithon just north of Llandrindod Wells; a scheduled monument, not in Cadw’s care.", "Ar ysgwydd uwchben afon Ieithon ychydig i’r gogledd o Landrindod; heneb gofrestredig, nid yng ngofal Cadw.")),
    # day 5 (3 December 2026), from the Coflein, Cadw and council records in _research/day5/
    "caer-gai": V("private", "", "", "outside",
                  note=("A farm and private house a little over a mile north of Llanuwchllyn, reached by a private track from the main road; the fort is a scheduled monument and the house listed Grade II*, so please look from the public way.", "Fferm a thŷ preifat ychydig dros filltir i’r gogledd o Lanuwchllyn, a gyrhaeddir ar hyd llwybr preifat o’r briffordd; mae’r gaer yn heneb gofrestredig a’r tŷ yn rhestredig Gradd II*, felly edrychwch o’r ffordd gyhoeddus.")),
    "bersham-ironworks": V(("Wrexham County Borough Council, as part of the Bersham Heritage Centre", "Cyngor Bwrdeistref Sirol Wrecsam, yn rhan o Ganolfan Dreftadaeth y Bers"), "", "", "free",
                           note=("In Bersham village, about 2 miles west of Wrexham; the octagonal cannon foundry and the excavated furnaces are a scheduled monument, and the restored mill holds the display.", "Ym mhentref y Bers, tua 2 filltir i’r gorllewin o Wrecsam; mae’r ffowndri ganonau wythonglog a’r ffwrneisi a gloddiwyd yn heneb gofrestredig, ac mae’r arddangosfa yn y felin a adferwyd.")),
    "rhondda-heritage-park": V(("Rhondda Cynon Taf Council", "Cyngor Rhondda Cynon Taf"), "https://www.rctcbc.gov.uk/EN/Tourism/RhonddaHeritagePark/Aboutus/Aboutus.aspx", "", "partfree",
                               note=("At Trehafod, between Pontypridd and Porth; the Black Gold underground tour, led by former miners, runs at set times and is booked online.", "Yn Nhrehafod, rhwng Pontypridd a’r Porth; mae taith danddaearol y Glo Du, dan arweiniad cyn-lowyr, yn rhedeg ar adegau penodol ac yn cael ei harchebu ar-lein.")),
    "pontypridd-old-bridge": V("town", "", "", "open",
                               note=("In the centre of Pontypridd, beside the Victoria Bridge; now a footbridge, open to all.", "Yng nghanol Pontypridd, wrth ymyl Pont Victoria; pont i gerddwyr bellach, yn agored i bawb.")),
    # day 6 (4 December 2026), from the National Trust, Nant Gwrtheyrn, Coflein and Cadw pages in _research/day6/
    "aberdulais-tin-works": V("nt", NT + "aberdulais", "SA10 8EU", "ticket",
                              note=("At Aberdulais on the edge of Neath; the falls are at their most dramatic after heavy rain or in winter.", "Yn Aberdulais ar gyrion Castell-nedd; mae’r rhaeadr ar ei mwyaf trawiadol wedi glaw trwm neu yn y gaeaf.")),
    "nant-gwrtheyrn": V(("Ymddiriedolaeth Nant Gwrtheyrn, the trust that runs the National Language Centre", "Ymddiriedolaeth Nant Gwrtheyrn, sy’n rhedeg y Ganolfan Iaith Genedlaethol"), "https://nantgwrtheyrn.org/", "", "free",
                        note=("At the foot of Yr Eifl, down a steep road from Llithfaen; the heritage centre in Capel Seilo and the café are in the village, and courses in Cymraeg are booked with the centre.", "Wrth droed yr Eifl, i lawr ffordd serth o Lithfaen; mae’r ganolfan dreftadaeth yng Nghapel Seilo a’r caffi yn y pentref, a threfnir cyrsiau Cymraeg gyda’r ganolfan.")),
    "plas-newydd-llangollen": V(("Denbighshire County Council", "Cyngor Sir Ddinbych"), "", "", "partfree",
                                note=("On the south-east edge of Llangollen; the house is a museum, and its gardens are a public park with the Gorsedd circle of 1908.", "Ar gyrion de-ddwyreiniol Llangollen; amgueddfa yw’r tŷ, ac mae ei erddi’n barc cyhoeddus gyda chylch yr Orsedd o 1908.")),
    # day 7 (7 December 2026), from the Cadw records and the National Trust page in _research/day7/
    "llancaiach-fawr": V(("Caerphilly County Borough Council", "Cyngor Bwrdeistref Sirol Caerffili"), "", "", "check",
                         note=("A short distance north-east of Nelson. Check for a confirmed reopening before travelling.", "Ychydig i’r gogledd-ddwyrain o Nelson. Gwiriwch fod y safle wedi ailagor cyn teithio.")),
    "tredegar-house": V("nt", NT + "tredegar-house", "NP10 8YW", "ticket",
                        note=("On the edge of Newport; the National Trust cares for the house, its gardens and its parkland, with the Stables across the courtyard.", "Ar gyrion Casnewydd; mae’r Ymddiriedolaeth Genedlaethol yn gofalu am y tŷ, ei erddi a’i barcdir, a’r Stablau ar draws y cwrt.")),
    "national-war-memorial-cardiff": V(("Cardiff Council", "Cyngor Caerdydd"), "", "", "open",
                                       note=("In the centre of Alexandra Gardens, Cathays Park, near City Hall and the National Museum; the Book of Remembrance is in the Temple of Peace in the same park.", "Yng nghanol Gerddi Alexandra, Parc Cathays, ger Neuadd y Ddinas a’r Amgueddfa Genedlaethol; mae’r Llyfr Cofio yn y Deml Heddwch yn yr un parc.")),
    "penarth-fawr": V("cadw", CADW + "pennarth-fawr", "", "free",
                      note=("1.9 miles south-west of Chwilog off the B4354 (grid reference SH419376); Cadw opens it in the summer months only, so check its page for the season.", "1.9 milltir i’r de-orllewin o Chwilog oddi ar y B4354 (cyfeirnod grid SH419376); dim ond yn ystod misoedd yr haf y mae Cadw yn ei agor, felly gwiriwch ei dudalen am y tymor.")),
    # day 10 (9 December 2026), from the Cadw scheduled-monument records in _research/day10/
    "bryn-cader-faner-cairn-circle": V("land", "", "", "open",
                                       note=("On open moorland in the hills east of Talsarnau, reached only on foot (grid reference SH648353); a scheduled monument but not in Cadw’s care, so take a map, and never climb on or move the leaning stones.", "Ar rostir agored yn y bryniau i’r dwyrain o Dalsarnau, ar droed yn unig (cyfeirnod grid SH648353); heneb gofrestredig ond nid yng ngofal Cadw, felly ewch â map, a pheidiwch byth â dringo ar y meini gogwydd na’u symud.")),
    "maen-llia-standing-stone": V("land", "", "", "open",
                                  note=("On the open hill north of Ystradfellte (grid reference SN924191); Maen Madoc stands about two miles south beside the line of Sarn Helen (SN918157). Both are scheduled monuments: please don’t climb them or add to the old marks.", "Ar y bryn agored i’r gogledd o Ystradfellte (cyfeirnod grid SN924191); saif Maen Madog tua dwy filltir i’r de wrth linell Sarn Helen (SN918157). Mae’r ddau’n henebion cofrestredig: peidiwch â’u dringo nac ychwanegu at yr hen farciau.")),
    "cerrig-duon-stone-circle": V("land", "", "", "open",
                                  note=("On open moorland in the upper Tawe valley, 380 metres up (grid reference SN851206); look for the tall stone, Maen Mawr, with the low ring just south of it. A scheduled monument: please leave every stone as you find it.", "Ar rostir agored yng nghwm Tawe uchaf, 380 metr i fyny (cyfeirnod grid SN851206); chwiliwch am y maen tal, y Maen Mawr, a’r cylch isel ychydig i’r de ohono. Heneb gofrestredig: gadewch bob maen fel y cawsoch ef.")),
    # day 11 (14 December 2026), the Roman forts, from the Coflein and Cadw records in _research/day11/
    "canovium-roman-fort": V("private", "", "", "outside",
                             note=("On the ridge above the west bank of the Conwy at Caerhun (grid reference SH776704); the fort is buried under farmland, with traces of the bath-house at the foot of the river cliff. A scheduled monument (CN001), not in Cadw’s care, so please look from the public way.", "Ar y grib uwchben glan orllewinol afon Conwy yng Nghaerhun (cyfeirnod grid SH776704); mae’r gaer wedi’i chladdu dan dir fferm, ag olion y baddondy wrth droed clogwyn yr afon. Heneb gofrestredig (CN001), nid yng ngofal Cadw, felly edrychwch o’r ffordd gyhoeddus.")),
    "nidum-roman-fort": V("town", "", "", "open",
                          note=("On the west bank of the river in Neath (grid reference SS747977): the stone footings of the south-east and south-west gateways are on show south of the modern road, and the north-west rampart is a low ridge across the playing fields opposite. A scheduled monument (GM215); please don’t climb on the stones.", "Ar lan orllewinol yr afon yng Nghastell-nedd (cyfeirnod grid SS747977): mae sylfeini carreg pyrth y de-ddwyrain a’r de-orllewin i’w gweld i’r de o’r ffordd fodern, a rhagfur y gogledd-orllewin yn grib isel ar draws y caeau chwarae gyferbyn. Heneb gofrestredig (GM215); peidiwch â dringo ar y cerrig.")),
    "caersws-roman-fort": V("private", "", "", "outside",
                            note=("The fort’s banks rise among the houses and fields of Caersws (grid reference SO029920); its south-west corner is by Caersws station and the B4569. The earlier fort at Llwyn-y-Brain (SO041925) cannot be seen on the ground. Scheduled monuments MG001, MG161, MG222 and MG244.", "Mae cloddiau’r gaer yn codi ymhlith tai a chaeau Caersŵs (cyfeirnod grid SO029920); mae ei chornel dde-orllewinol ger gorsaf Caersŵs a’r B4569. Ni ellir gweld y gaer gynharach yn Llwyn-y-Brain (SO041925) ar y tir. Henebion cofrestredig MG001, MG161, MG222 ac MG244.")),
    # day 12 (16 December 2026), the houses, from the Coflein and Cadw records in _research/day12/
    "plas-newydd-anglesey": V("nt", NT + "plas-newydd-house-and-garden", "LL61 6DQ", "ticket",
                              note=("On the Anglesey shore of the Menai Strait, about a mile south-west of Llanfairpwll on the A4080; the National Trust cares for the house, and the Plas Newydd burial chambers stand in its park. Check the official page for the season before you go.", "Ar lan Môn i Afon Menai, tua milltir i’r de-orllewin o Lanfairpwll ar yr A4080; mae’r Ymddiriedolaeth Genedlaethol yn gofalu am y tŷ, a saif siambrau claddu Plas Newydd yn ei barc. Gwiriwch y dudalen swyddogol am y tymor cyn mynd.")),
    "aberconwy-house": V("nt", NT + "aberconwy-house", "", "ticket",
                         note=("At 2 Castle Street, on the corner of High Street inside Conwy’s town walls, near the castle and Plas Mawr; the National Trust runs it as a second-hand bookshop, open 10 AM to 4 PM, in winter Thursday to Saturday only, so check its page before you go.", "Yn 2 Stryd y Castell, ar gornel y Stryd Fawr o fewn muriau tref Conwy, ger y castell a Phlas Mawr; mae’r Ymddiriedolaeth Genedlaethol yn ei rhedeg yn siop lyfrau ail-law, ar agor 10 y bore tan 4 y prynhawn, yn y gaeaf o ddydd Iau i ddydd Sadwrn yn unig, felly gwiriwch ei thudalen cyn mynd.")),
    "tudor-merchants-house-tenby": V("nt", NT + "tudor-merchants-house", "", "ticket",
                         note=("On the west side of Quay Hill inside Tenby’s old town, facing down Bridge Street, a short walk from the harbour, the castle headland and Tenby Museum; the National Trust cares for the house, so check its page for the season before you go.", "Ar ochr orllewinol Quay Hill yn hen dref Dinbych-y-pysgod, yn wynebu i lawr Bridge Street, dafliad carreg o’r harbwr, pentir y castell ac Amgueddfa Dinbych-y-pysgod; mae’r Ymddiriedolaeth Genedlaethol yn gofalu am y tŷ, felly gwiriwch ei thudalen am y tymor cyn mynd.")),
    "llanerchaeron": V("nt", NT + "llanerchaeron", "SA48 8DG", "ticket",
                         note=("In the Aeron valley about 2 miles south-east of Aberaeron, reached off the A482; the National Trust cares for the house, the service court, the walled garden and the home farm. Check the official page for the season before you go.", "Yn nyffryn Aeron tua 2 filltir i’r de-ddwyrain o Aberaeron, oddi ar yr A482; mae’r Ymddiriedolaeth Genedlaethol yn gofalu am y tŷ, y cwrt gwasanaeth, yr ardd furiog a’r fferm. Gwiriwch y dudalen swyddogol am y tymor cyn mynd.")),
    # day 14 (23 December 2026), from the Coflein and Cadw records in _research/day14/
    "nanteos": V("private", "", "", "check",
                 note=("At the end of a long private drive that leads north-east from the B4340 near Rhydyfelin, about 3 miles south-east of Aberystwyth. The house is privately owned, so check with the owners before you go.", "Ar ben dreif breifat hir sy’n arwain i’r gogledd-ddwyrain o’r B4340 ger Rhydyfelin, tua 3 milltir i’r de-ddwyrain o Aberystwyth. Mae’r tŷ mewn perchnogaeth breifat, felly gwiriwch gyda’r perchnogion cyn mynd.")),
    "aberglasney": V(("the Aberglasney Restoration Trust", "Ymddiriedolaeth Adfer Aberglasne"), "https://aberglasney.org/", "", "ticket",
                     note=("A few hundred yards west of Llangathen church, on the minor road between Llangathen and the A40 at Broad Oak, about 3½ miles west of Llandeilo. Check the official page for the season before you go.", "Ychydig gannoedd o lathenni i’r gorllewin o eglwys Llangathen, ar y ffordd fach rhwng Llangathen a’r A40 yn Broad Oak, tua 3½ milltir i’r gorllewin o Landeilo. Gwiriwch y dudalen swyddogol am y tymor cyn mynd.")),
    # day 15 (25 December 2026), from the Coflein and Cadw records in _research/day15/
    "gregynog": V(("the Gregynog Trust", "Ymddiriedolaeth Gregynog"), "", "", "check",
                  note=("In a large park about a mile south-west of St Cynon’s church in Tregynon, near Newtown. Check the arrangements for visiting the house and grounds before you go.", "Mewn parc mawr tua milltir i’r de-orllewin o eglwys Sant Cynon yn Nhregynon, ger y Drenewydd. Gwiriwch y trefniadau ar gyfer ymweld â’r tŷ a’r tiroedd cyn mynd.")),
    "plas-yn-rhiw": V("nt", "", "", "check",
                      note=("On the hillside some two-thirds of a mile east-north-east of Rhiw, just off the road down to Porth Neigwl, in the community of Aberdaron. The National Trust cares for the house, so check its arrangements for the season before you go.", "Ar y llethr rhyw ddwy ran o dair o filltir i’r dwyrain-ogledd-ddwyrain o’r Rhiw, ychydig oddi ar y ffordd i lawr i Borth Neigwl, yng nghymuned Aberdaron. Mae’r Ymddiriedolaeth Genedlaethol yn gofalu am y tŷ, felly gwiriwch ei threfniadau am y tymor cyn mynd.")),
    # day 16 (28 December 2026), from the Coflein and Cadw records in _research/day16/ (no visit address in those files)
    "portmeirion": V(("Portmeirion village", "pentref Portmeirion"), "https://portmeirion.wales/visit/plan-your-visit/opening-times", "LL48 6ER", "ticket",
                     note=("On the peninsula south-west of Penrhyndeudraeth, on the north side of the Traeth Bach estuary near Porthmadog in Gwynedd. Day visitors need a ticket, bought in advance or at the toll booth on arrival. The car park is free, and only guide and assistance dogs are admitted.", "Ar y penrhyn i’r de-orllewin o Benrhyndeudraeth, ar ochr ogleddol aber y Traeth Bach ger Porthmadog yng Ngwynedd. Mae angen tocyn ar ymwelwyr dydd, ymlaen llaw neu wrth y tollborth ar ôl cyrraedd. Mae’r maes parcio am ddim, a dim ond cŵn tywys a chŵn cymorth a ganiateir.")),
    "bodnant": V("nt", NT + "bodnant-garden", "LL28 5RE", "ticket",
                 note=("On the east side of the Conwy valley above Tal-y-cafn, in the community of Llansanffraid Glan Conwy; the National Trust car park is on the east side of the Eglwysbach road, and some of its spaces are on a slope.", "Ar ochr ddwyreiniol dyffryn Conwy uwchben Tal-y-cafn, yng nghymuned Llansanffraid Glan Conwy; mae maes parcio’r Ymddiriedolaeth Genedlaethol ar ochr ddwyreiniol ffordd Eglwys-bach, ac mae rhai o’i fannau parcio ar lethr.")),
    # day 17 (30 December 2026), from the Coflein and Cadw records in _research/day17/ (no visit page in those files)
    "dyffryn-gardens": V("nt", NT + "dyffryn-gardens", "", "check",
                         note=("About a mile and a quarter south of St Nicholas, the village on the road between Cardiff and Cowbridge, in the community of Wenvoe; the National Trust runs the house and gardens for the Vale of Glamorgan Council. A circular walk of five and three-quarter miles from St Nicholas passes the gardens on its way to the tombs of Tinkinswood and St Lythans. Check the arrangements for visiting before you go.", "Tua milltir a chwarter i’r de o Sain Nicolas, y pentref ar y ffordd rhwng Caerdydd a’r Bont-faen, yng nghymuned Gwenfô; yr Ymddiriedolaeth Genedlaethol sy’n rhedeg y tŷ a’r gerddi i Gyngor Bro Morgannwg. Mae taith gerdded gylch o bum milltir a thri chwarter o Sain Nicolas yn mynd heibio i’r gerddi ar ei ffordd i siambrau Tinkinswood a Llwyneliddon. Gwiriwch y trefniadau ar gyfer ymweld cyn mynd.")),
    "chirk-aqueduct": V(("the Canal & River Trust", "Ymddiriedolaeth Camlesi ac Afonydd"), "", "", "paths",
                        note=("The aqueduct crosses the Ceiriog valley about 60 yards south-west of Chirk parish church and is reached by a footpath from Castle Road; walkers can cross on the towpath, into England at its south end. The Horseshoe Falls lie on the Dee at Llantysilio, about a mile and a quarter upstream from Llangollen.", "Mae’r draphont yn croesi dyffryn Ceiriog tua 60 llath i’r de-orllewin o eglwys blwyf y Waun, ac fe’i cyrhaeddir ar lwybr troed o Castle Road; gall cerddwyr groesi ar y llwybr halio, i Loegr yn ei phen deheuol. Mae Rhaeadr y Bedol ar Ddyfrdwy yn Llantysilio, tua milltir a chwarter i fyny’r afon o Langollen.")),
}

import ages12 as _A12  # the places of the Age of Revival (src/ages12.py)
for _k, (_who, _url, _pc, _entry, _note) in _A12.VISIT.items():
    VISIT[_k] = V(_who, _url, _pc, _entry, note=_note)


CSS = """
.visit-box{margin:2rem 0 0;padding:1.2rem 1.3rem 1rem;border:1px solid var(--edge);border-left:4px solid var(--gold);border-radius:14px;background:var(--card)}
.visit-box h2{margin:0 0 .7rem;font-size:1.2rem}
.visit-box dl{margin:0;display:grid;gap:.55rem}
.visit-box dl>div{display:grid;grid-template-columns:9.5rem 1fr;gap:.2rem 1rem}
.visit-box dt{font-weight:700;color:var(--muted);font-size:.9rem}
.visit-box dd{margin:0}
.visit-box a{color:var(--gold)}
.visit-box b{letter-spacing:.03em}
.visit-note{margin:.8rem 0 0}
.visit-status b{color:var(--gold,#e0b85a)}
.visit-status small{opacity:.8}
.visit-small{margin:.6rem 0 0;font-size:.85rem;color:var(--muted)}
@media(max-width:560px){.visit-box dl>div{grid-template-columns:1fr}}
.pl-links{margin-top:1.6rem;display:grid;gap:.5rem}
.pl-links .eyebrow{margin:0}
.pl-people{display:flex;flex-wrap:wrap;gap:.5rem;margin:0}
.pl-people a{display:inline-flex;padding:.45rem .8rem;border:1px solid var(--line);border-radius:999px;color:var(--ink);text-decoration:none;font-size:.9rem;font-weight:600;background:var(--card)}
.pl-people a:hover{border-color:var(--gold);color:var(--gold)}
.pc-visit{font-size:.88rem;margin:.2rem 0 .6rem;color:var(--muted)}
.pc-visit a{color:var(--gold)}
"""
