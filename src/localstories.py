"""Local Stories, Straeon Lleol: the long reads of one place, county by county (Ifan, 4 December 2026, "Keep Facebook
readers on the site": people come from local Facebook history groups, so everything near them is in one place).
Hub rule: the cards at the top, with chips to narrow them ("All" first, then the counties, Powys first), and a short story
below. The page is local-stories.html (/en/local-stories, /cy/straeon-lleol), in the Menu under Places and Maps.

Every new Epynt-style long read (the list in /mnt/project-files/epynt-style/story-list.md, three a day) gets a line in
STORIES with its county; a county not in COUNTIES stops the build. Each long read listed here gets a "More local stories"
button at the end (backlinks()).
"""

g = {}


def setup(glob):
    g.update(glob)


# (key, English, Cymraeg): the 22 counties of Wales, Powys first (where the Epynt stories begin), then A to Z.
# A county with no story yet shows "Coming soon" (Ifan, 4 Dec 2026).
COUNTIES = [("powys", "Powys", "Powys"), ("anglesey", "Anglesey", "Ynys Môn"), ("blaenau-gwent", "Blaenau Gwent", "Blaenau Gwent"),
            ("bridgend", "Bridgend", "Pen-y-bont ar Ogwr"), ("caerphilly", "Caerphilly", "Caerffili"), ("cardiff", "Cardiff", "Caerdydd"),
            ("carmarthenshire", "Carmarthenshire", "Sir Gaerfyrddin"), ("ceredigion", "Ceredigion", "Ceredigion"), ("conwy", "Conwy", "Conwy"),
            ("denbighshire", "Denbighshire", "Sir Ddinbych"), ("flintshire", "Flintshire", "Sir y Fflint"), ("gwynedd", "Gwynedd", "Gwynedd"),
            ("merthyr", "Merthyr Tydfil", "Merthyr Tudful"), ("monmouthshire", "Monmouthshire", "Sir Fynwy"),
            ("neath-port-talbot", "Neath Port Talbot", "Castell-nedd Port Talbot"), ("newport", "Newport", "Casnewydd"),
            ("pembrokeshire", "Pembrokeshire", "Sir Benfro"), ("rhondda", "Rhondda Cynon Taf", "Rhondda Cynon Taf"), ("swansea", "Swansea", "Abertawe"),
            ("torfaen", "Torfaen", "Torfaen"), ("vale", "Vale of Glamorgan", "Bro Morgannwg"), ("wrexham", "Wrexham", "Wrecsam")]

# (long read id, county key): the order within a county is the order of the cards
STORIES = [
    ("cardiff-blitz-1941", "cardiff"), ("nicholas-owen-antiquary-anglesey", "anglesey"), ("linton-vc-hms-turbulent", "newport"), ("johnny-morris-newport-animal-magic", "newport"),
    ("allan-bateman-maesteg", "bridgend"), ("flintshire-bridge-dee", "flintshire"), ("harold-lloyd-welsh-descent", "torfaen"), ("timothy-evans-merthyr-vale", "merthyr"), ("llandow-air-disaster-1950", "vale"),
    ("george-latham-newtown", "powys"), ("charlotte-mason-bangor", "gwynedd"), ("kilvert-diary-clyro", "powys"), ("saint-maelrhys-llanfaelrhys", "gwynedd"), ("towyn-floods-1990", "conwy"), ("joseph-jenkins-welsh-swagman", "ceredigion"), ("nimrod-wreck-st-davids-head-1860", "pembrokeshire"), ("flag-of-st-david", "pembrokeshire"), ("doris-hare-bargoed", "caerphilly"), ("parry-thomas-babs-pendine", "carmarthenshire"),
    ("horace-lyne-newport", "newport"), ("gop-cairn-trelawnyd", "flintshire"), ("lower-duffryn-colliery-explosion-1858", "rhondda"), ("welsh-mormons-1849", "merthyr"),
    ("john-houghton-dyserth", "denbighshire"), ("resurgam-submarine-rhyl", "denbighshire"), ("kenneth-williams-welsh-roots", "torfaen"), ("enid-charles-denbigh", "denbighshire"), ("joan-curran-swansea", "swansea"),
    ("cecil-griffiths-neath", "neath-port-talbot"), ("first-post-bus-llanidloes", "powys"), ("pentre-colliery-explosion-1871", "rhondda"), ("richard-tecwyn-williams", "blaenau-gwent"), ("sir-william-james-thomas", "rhondda"), ("crwys", "swansea"),
    ("andy-powell-rugby", "powys"), ("leslie-hardman-belsen", "neath-port-talbot"), ("morfa-colliery-explosion-1870", "neath-port-talbot"), ("sea-empress-oil-spill-1996", "pembrokeshire"), ("operation-julie", "ceredigion"),
    ("megan-watts-hughes", "merthyr"), ("john-graham-chambers", "carmarthenshire"), ("elizabeth-mortimer-usk", "monmouthshire"), ("benbow-phillips-brazil", "ceredigion"),
    ("gipsy-daniels-boxer", "carmarthenshire"), ("joe-erskine-boxer", "cardiff"), ("rachel-thomas-actress", "neath-port-talbot"), ("chaz-davies-racer", "powys"),
    ("geraint-watkins-pianist", "caerphilly"), ("llanerch-colliery-explosion-1890", "torfaen"), ("kenny-morgans-munich", "swansea"), ("jonathan-rogers-gc", "wrexham"),
    ("ice-storm-1940", "powys"), ("amlwch-riots-1817", "anglesey"), ("christian-bale-haverfordwest", "pembrokeshire"), ("ken-rees-great-escape", "wrexham"), ("david-jason-welsh-mother", "merthyr"), ("graham-sutton-weather", "caerphilly"), ("maria-leijerstam-south-pole", "vale"),
    ("glyndwr-michael-man-who-never-was", "caerphilly"), ("richard-davies-actor-dowlais", "merthyr"), ("rhyl-lifeboat-disaster-1853", "denbighshire"),
    ("jack-anthony-grand-national-jockey", "carmarthenshire"), ("berwyn-mountain-1974", "denbighshire"), ("william-davies-evans-gambit", "pembrokeshire"),
    ("leighton-rees-darts-champion", "rhondda"), ("rhayader-coldest-night-1940", "powys"), ("lucy-herbert-powis-castle-bruges", "powys"),
    ("boyd-dawkins-cave-hunter", "powys"), ("ted-lewis-machynlleth-baseball", "powys"), ("william-jones-monmouth-almshouses", "monmouthshire"),
    ("agatha-christie-wales", "vale"), ("dinas-colliery-explosion-1879", "rhondda"), ("dr-richard-griffiths-rhondda-coal", "rhondda"),
    ("smallpox-south-wales-1962", "bridgend"), ("aberystwyth-storm-1938", "ceredigion"),
    ("terry-cobner-pontypool-captain", "torfaen"), ("terry-williams-drummer", "swansea"), ("leslie-dilley-star-wars-oscars", "rhondda"),
    ("barry-flanagan-hare-sculptor", "denbighshire"), ("cardiff-last-trolleybus-1970", "cardiff"),
    ("gary-jones-stargate-actor", "swansea"), ("john-sparkes-comedian", "swansea"), ("eleanor-vachell-botanist", "cardiff"),
    ("nick-evans-painter", "rhondda"), ("aer-lingus-st-kevin-eryri-1952", "conwy"),
    ("grindell-matthews-tor-clawdd", "swansea"), ("george-auger-cardiff-giant", "cardiff"), ("alan-david-actor", "merthyr"), ("rhys-williams-hollywood-actor", "swansea"),
    ("richard-maybery-flying-ace", "powys"), ("griffith-park-griffith-j-griffith", "bridgend"), ("red-bandits-of-mawddwy", "gwynedd"), ("miles-of-gloucester", "powys"),
    ("nos-galan-races", "rhondda"), ("patricia-wiltshire", "caerphilly"), ("gilfach-colliery-bargoed", "caerphilly"),
    ("john-williams-ystrad-meurig", "ceredigion"), ("cadrawd", "bridgend"), ("william-fuller-vc", "carmarthenshire"), ("nantlais", "carmarthenshire"), ("ww-price-aberdare", "rhondda"), ("sion-llewelyn", "merthyr"),
    ("epynt", "powys"), ("dan-yr-ogof-caves", "powys"), ("kerry-hill-dykes", "powys"), ("grange-of-cwmdeuddwr", "powys"), ("old-radnor-church", "powys"), ("radnorshire-bronze-tools", "powys"), ("pryces-of-gunley", "powys"), ("tomen-castle-radnor-forest", "powys"), ("epynt-inns", "powys"), ("epynt-last-week", "powys"), ("ynys-hir", "powys"), ("radnorshire-cymraeg", "powys"), ("bleddyn-ap-maenarch", "powys"), ("llywel-stone", "powys"), ("ty-illtud", "powys"), ("penrhys", "rhondda"), ("hen-dre-r-gelli", "rhondda"), ("ystafell-fach-stone", "powys"), ("llangurig", "powys"), ("llyfr-silin", "powys"), ("morris-kyffin", "powys"), ("hiring-fairs", "powys"), ("brecknock-agricultural-society", "powys"), ("builth-longhouses", "powys"), ("llanwrtyd-wells", "powys"), ("llanafan-fawr", "powys"), ("abergwesyn", "powys"), ("erwood", "powys"), ("brecon-forest-tramroad", "powys"), ("red-kites", "powys"), ("mid-wales-railway", "powys"), ("maesyronnen", "powys"), ("radnor-forest-churches", "powys"), ("nansi-richards", "powys"), ("valleys-to-the-wells", "powys"), ("llanwddyn", "powys"), ("drowned-valleys", "powys"), ("drovers-roads", "powys"),
    ("timber-houses-powys", "powys"), ("wool-and-the-looms", "powys"), ("llywarch-hens-dyke", "powys"),
    # the seven discoveries of 22 December 2026
    ("ceredigion-lead-ingots", "ceredigion"), ("goodwick-wreck", "pembrokeshire"), ("vairdre-book-george-owen", "pembrokeshire"), ("gladstones-library-hawarden", "flintshire"), ("mancot-roman-settlement", "flintshire"), ("rossett-roman-villa", "wrexham"),
    ("llanddulas-fish-trap", "conwy"), ("little-orme-roman-hoard", "conwy"), ("llancadle-cemetery", "vale"), ("bryneglwys-ring-cairn", "denbighshire"), ("church-of-mael-and-sulien-cwm", "denbighshire"),
    ("silver-and-lead", "ceredigion"), ("soar-y-mynydd", "ceredigion"), ("hafod-uchtryd", "ceredigion"), ("vale-of-rheidol-railway", "ceredigion"),   # review list 8, no. 176
    ("black-ox-bank", "carmarthenshire"), ("cwrt-bryn-y-beirdd", "carmarthenshire"), ("cwmbrwyn-roman-farmstead", "carmarthenshire"), ("burnt-mounds-of-south-wales", "carmarthenshire"), ("menvendanus-stone", "carmarthenshire"), ("rebecca-riots", "carmarthenshire"),
    ("crymych-fort", "pembrokeshire"), ("william-marshal-and-his-five-sons", "pembrokeshire"), ("monkton-priory-pembroke", "pembrokeshire"), ("elizabethan-pembrokeshire", "pembrokeshire"), ("slebech-commandery", "pembrokeshire"), ("mayors-of-tenby", "pembrokeshire"), ("old-quay-house-penally", "pembrokeshire"), ("tudor-forts-milford-haven", "pembrokeshire"), ("pembrokeshire-cliff-castles", "pembrokeshire"), ("plague-at-haverfordwest", "pembrokeshire"), ("clegyr-boia", "pembrokeshire"), ("chariot-burial", "pembrokeshire"), ("star-map-of-west-wales", "pembrokeshire"), ("vaulted-halls-pembrokeshire", "pembrokeshire"),
    ("ann-francis", "neath-port-talbot"), ("coelbren-roman-fort", "neath-port-talbot"), ("sir-robert-mansell", "neath-port-talbot"), ("lords-of-afan", "neath-port-talbot"),
    ("newport-ship", "newport"), ("langstone-hoard", "newport"),
    ("caerau-hillfort", "cardiff"), ("the-van-and-the-lewises", "caerphilly"), ("manor-of-roath-keynsham", "cardiff"), ("black-friars-of-cardiff", "cardiff"), ("william-hall", "cardiff"), ("farmers-dirty-taff", "cardiff"),
    ("copperopolis", "swansea"), ("welsh-copper-chile", "swansea"),
    ("trellech-lost-town", "monmouthshire"), ("skenfrith-cope", "monmouthshire"),
    ("kenfig-under-the-sand", "bridgend"), ("newton-nottage", "bridgend"),
    ("llanwonno", "rhondda"), ("minera-lead-mountain", "wrexham"), ("emral-and-the-pulestons", "wrexham"), ("hafod-adam-dyffryn-ceiriog", "wrexham"), ("rhosnesni-hoard", "wrexham"),
    ("ffynnon-fair-cefn", "denbighshire"), ("tremeirchion-and-dafydd-ddu", "denbighshire"), ("owain-glyndwr-arms-and-seals", "denbighshire"),
    ("first-welsh-town-charters", "flintshire"), ("ednowain-bendew", "flintshire"), ("holy-wells-1846", "flintshire"),
    ("cosmeston-lost-village", "vale"),
    ("pontypool-folly", "torfaen"),
    ("point-of-ayr-talacre", "flintshire"),
    ("nine-mile-point-stay-down", "caerphilly"),
    ("penrhosllugwy-villagers", "anglesey"),
    ("mwnt-sailors-chapel", "ceredigion"),
    ("ynyslas-borth-sunken-forest", "ceredigion"),
    ("brinore-tramroad", "powys"),
    ("dylife-lead-village", "powys"),
    ("glyn-valley-tramway", "wrexham"),
    ("loggerheads-and-the-leete", "denbighshire"),
    ("moel-famau-jubilee-tower", "denbighshire"),
    ("porth-wen-brickworks", "anglesey"),
    ("abergynolwyn-bryn-eglwys", "gwynedd"),
    ("varteg-british-ironworks", "torfaen"),
    ("vaynor-taf-fechan", "merthyr"),
    ("cwmorthin-lost-quarry-village", "gwynedd"),
    ("tintern-wireworks", "monmouthshire"),
    ("st-illtyds-llanhilleth", "blaenau-gwent"),
    ("tynewydd-inundation-1877", "rhondda"),
    ("dunraven-castle-on-the-cliff", "vale"),
    ("albion-colliery-cilfynydd-1894", "rhondda"),
    ("halkyn-mountain", "flintshire"),
    ("dolgarrog-1925", "conwy"),
    ("nantyglo-round-towers", "blaenau-gwent"),
    ("aberfan", "merthyr"), ("merthyr-rising", "merthyr"),
    ("frongoch-camp", "gwynedd"), ("tryweryn", "gwynedd"), ("cochwillan-hall", "gwynedd"), ("caernarfon-gold-talisman", "gwynedd"), ("llanegryn-and-its-rood-screen", "gwynedd"), ("roman-coins-of-caernarfonshire", "gwynedd"), ("extent-of-merioneth", "gwynedd"), ("arvona-antiqua", "gwynedd"), ("hengwrt-library", "gwynedd"), ("civil-war-north-wales", "gwynedd"), ("vaughans-of-corsygedol", "gwynedd"), ("gesail-gyfarch-stone", "gwynedd"), ("nant-gwrtheyrn-village", "gwynedd"), ("penrhyn-dispute", "gwynedd"), ("snowdonia-house", "gwynedd"),
    ("copper-kingdom", "anglesey"), ("llangwyllog-hoard", "anglesey"), ("bulkeley-papers-baron-hill", "anglesey"), ("merddyn-gwyn-barrow", "anglesey"), ("cae-mickney-and-presaddfed-urns", "anglesey"),
]

STORY_EN = [
    "## Why Local Stories",
    "The history of Wales is not only kings and battles. It is the farm on the mountain that the army took, the chapel under the reservoir, the bank in the back of an inn at Llandovery, the quarry village that stood out for three years. These are the stories people tell in their own valley, and the ones I am asked about most.",
    "So here they are together, county by county, starting in Powys, where Mynydd Epynt was emptied in 1940. Tap a county above to see only the stories near you. Each one is a full long read, with its sources beside the facts and a list of the books and records it comes from at the end.",
    "## More on the Way",
    "New local stories go up every day: the inns and drovers of old Epynt, Llanwrtyd and its wells, the emptied valley of Abergwesyn, the lost Mid-Wales Railway, the farmers who saved the red kite, and then further out, beyond Powys, county by county. Each new one appears here as soon as it is written.",
    "If you know a story from your own parish that should be told, the forum is the place to say so. Many of the best stories of Wales were kept alive by one family, one chapel or one village, and I would like to tell them.",
]
STORY_CY = [
    "## Pam Straeon Lleol",
    "Nid brenhinoedd a brwydrau yn unig yw hanes Cymru. Y fferm ar y mynydd a gymerodd y fyddin yw hi, y capel dan y gronfa ddŵr, y banc yng nghefn tafarn yn Llanymddyfri, y pentref chwarel a safodd yn gadarn am dair blynedd. Dyma’r straeon y mae pobl yn eu hadrodd yn eu cwm eu hunain, a’r rhai y caf fy holi amdanynt fwyaf.",
    "Felly dyma nhw gyda’i gilydd, sir wrth sir, gan ddechrau ym Mhowys, lle gwagiwyd Mynydd Epynt yn 1940. Dewiswch sir uchod i weld y straeon sy’n agos atoch chi yn unig. Erthygl lawn yw pob un, gyda’i ffynonellau wrth ochr y ffeithiau a rhestr o’r llyfrau a’r cofnodion y daw ohonynt ar y diwedd.",
    "## Rhagor ar y Ffordd",
    "Daw straeon lleol newydd bob dydd: tafarnau a phorthmyn yr hen Epynt, Llanwrtyd a’i ffynhonnau, cwm gwag Abergwesyn, Rheilffordd Canolbarth Cymru a gollwyd, y ffermwyr a achubodd y barcud coch, ac yna ymhellach, y tu hwnt i Bowys, sir wrth sir. Bydd pob un newydd yn ymddangos yma cyn gynted ag y caiff ei hysgrifennu.",
    "Os gwyddoch am stori o’ch plwyf eich hun a ddylai gael ei hadrodd, y fforwm yw’r lle i ddweud. Cadwyd llawer o straeon gorau Cymru yn fyw gan un teulu, un capel neu un pentref, a hoffwn eu hadrodd.",
]

CSS = """<style>
.ls-chips{display:flex;flex-wrap:wrap;gap:.5rem;margin:0 0 1.2rem}
.ls-block[hidden]{display:none}
.ls-block{margin:0 0 2rem}
.ls-h{margin:0 0 .8rem;font-size:1.5rem}
.ls-soon{background:var(--card);border:1px solid var(--edge);border-left:4px solid var(--gold);border-radius:0 14px 14px 0;padding:1rem 1.2rem}
.ls-soon p{margin:0}
.ls-soon p:first-child{font-weight:600}
.ls-county{font-family:var(--f-mono);font-size:.74rem;letter-spacing:.06em;text-transform:uppercase;color:var(--muted)}
</style>"""

JS = """<script>(function(){var r=document.querySelector(".ls-chips");if(!r)return;var cs=document.querySelectorAll(".ls-block");
r.addEventListener("click",function(ev){var b=ev.target.closest(".chip");if(!b)return;var v=b.getAttribute("data-v");
r.querySelectorAll(".chip").forEach(function(x){x.setAttribute("aria-pressed",x===b?"true":"false")});
cs.forEach(function(c){c.hidden=!(v==="all"||c.getAttribute("data-k")===v)})})})()</script>"""


def _stories():
    by = {x["id"]: x for x in g["F"].STORIES}
    keys = {k for k, _, _ in COUNTIES}
    out = []
    for sid, k in STORIES:
        if k not in keys:
            raise SystemExit(f"src/localstories.py: county {k!r} for {sid} is not in COUNTIES")
        if sid in by:  # a long read not built yet is left out, so the list can run ahead of the writing
            out.append((by[sid], k))
    return out


def page():
    bi, section = g["bi"], g["section"]
    items = _stories()
    names = {k: (en, cy) for k, en, cy in COUNTIES}
    n = {k: sum(1 for _, c in items if c == k) for k, _, _ in COUNTIES}
    main = g["hero"]("modern", f'<a href="index.html">{g["SITE"]}</a> / <a href="explore-places.html">{bi("Places and Maps", "Lleoedd a Mapiau")}</a>', "book",
                     "Places and Maps", "Lleoedd a Mapiau", "Local Stories", "Straeon Lleol",
                     "The stories of one place, county by county, starting in Powys: lost farms and drowned villages, drovers and banks, "
                     "quarries and copper towns. Choose your county to see the stories near you.",
                     "Straeon un lle, sir wrth sir, gan ddechrau ym Mhowys: ffermydd coll a phentrefi dan ddŵr, porthmyn a banciau, "
                     "chwareli a threfi copr. Dewiswch eich sir i weld y straeon sy’n agos atoch.", art="book")
    chips = (f'<div class="chips ls-chips" role="group" aria-label="Show‖Dangos"><button type="button" class="chip" data-v="all" aria-pressed="true">{bi("All", "Y Cyfan")}</button>'
             + "".join(f'<button type="button" class="chip" data-v="{k}" aria-pressed="false">{bi(en, cy)}{f" <span class={chr(34)}n{chr(34)}>{n[k]}</span>" if n[k] else ""}</button>' for k, en, cy in COUNTIES) + "</div>")
    soon = (f'<div class="ls-soon"><p>{bi("Coming soon", "Yn dod cyn bo hir")}</p>'
            f'<p class="muted">{bi("Stories from here are being written now, county by county.", "Mae straeon o’r fan hon yn cael eu hysgrifennu nawr, sir wrth sir.")}</p></div>')
    blocks = ""
    for k, en, cy in COUNTIES:
        cards = "".join(g["story_card"](x, why=names[k]) for x, c in items if c == k)
        blocks += (f'<div class="ls-block" data-k="{k}" id="{k}"><h3 class="ls-h">{bi(en, cy)}</h3>'
                   + (f'<div class="s-grid ls-grid">{cards}</div>' if cards else soon) + '</div>')
    main += CSS + section(chips + blocks, "The Stories", "Y Straeon", top=True)
    main += section(f'<div class="hub-read" id="read">{g["prose_bi"](STORY_EN, STORY_CY, "story prose")}</div>', "About These Stories", "Am y Straeon Hyn")
    return g["page"]("local-stories.html", "Local Stories of Wales, County by County · History of Wales",
                     "Local history stories of Wales by county, starting in Powys: Epynt, Llanwddyn, the drovers, Aberfan, Tryweryn, Merthyr, Bethesda and more.",
                     main, era="modern", og_type="website", track="page:local-stories", extra=JS,
                     cy=("Straeon Lleol Cymru, Sir wrth Sir · Hanes Cymru",
                         "Straeon hanes lleol Cymru fesul sir, gan ddechrau ym Mhowys: Epynt, Llanwddyn, y porthmyn, Aberfan, Tryweryn, Merthyr, Bethesda a mwy."))


def backlinks(pages):
    """A "More local stories" button at the end of every long read on the hub. Runs before the English and Welsh pages are
    split, so bi() works."""
    bi = g["bi"]
    box = (f'<section class="tight locs-back"><div class="wrap"><p class="l-links"><a class="btn" href="local-stories.html">'
           f'{bi("More local stories, county by county", "Rhagor o straeon lleol, sir wrth sir")} →</a></p></div></section>')
    done = 0
    for x, _ in _stories():
        href = f'story-{x["id"]}.html'
        t = pages.get(href)
        if isinstance(t, str) and t.count("</main>") == 1 and "locs-back" not in t:
            pages[href] = t.replace("</main>", box + "</main>")
            done += 1
    print(f"Local Stories hub: link back added to {done} long reads")
    return pages
