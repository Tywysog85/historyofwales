"""A page of its own for every battle (Ifan, 17 November 2026: "i want every known battle to be on the site" and
"The Battle of Bryn Glas etc, all of them"): battle-<slug>.html, at /en/battles/<slug> and /cy/brwydrau/<slug>.

build.py calls setup(globals()) once, then pages(have) for the HTML and search_items() for search.json.
Every battle in src/ref_battles.py gets a page. The battles list (battles.html) stays where it was, and each card and each
cross on its map opens the battle's own page. Any link elsewhere to a card on the list ("battles.html#b-<id>") is turned
into a link to the page by relink(), so the timeline, document, map, town and topic pages all lead to the battles.

Each page gathers what the site knows: the date, the age, who fought and who against, how it ended, a small map, the
place and its Visiting box, the people, the timeline event that tells it, and the battles just before and after.
A battle written up in full (src/battle_long_*.py, see src/battle_long.py) is laid out like a long read, with sources
beside the claims and its own reading list.
"""
import os
import re
import unicodedata

import ref_battles as BT
import battle_long as BL

g = {}  # build.py's helpers, filled by setup()

# A battle's page name comes from its English name. A battle renamed later keeps its old page name here.
KEEP_SLUG = {"cefndigoll": "cefn-digoll", "maesgarmon": "maes-garmon", "denbigh1294": "denbigh-1294"}  # shorter addresses than the full names give


def _slugify(s):
    s = unicodedata.normalize("NFKD", s.replace("’", "").replace("'", "")).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")[:60].strip("-")


def _make_slugs():
    out, seen = {}, set()
    for b in sorted(BT.BATTLES, key=lambda b: (b["year"], b["id"])):
        if b["id"] in BT.SHORT:   # told in full on its card on the list: no page of its own
            continue
        s = KEEP_SLUG.get(b["id"]) or _slugify(b["en"]) or b["id"]
        if s in seen:
            s = f'{s}-{b["year"]}'
        n = 2
        while s in seen:
            s, n = f"{s}-{n}", n + 1
        seen.add(s)
        out[b["id"]] = s
    return out


SLUG = _make_slugs()
BY_ID = {b["id"]: b for b in BT.BATTLES}
_MONTHS = ["january", "february", "march", "april", "may", "june", "july", "august", "september", "october", "november", "december"]
_SEASONS = {"spring": 4, "summer": 7, "autumn": 10, "winter": 12}


def _when(b):
    """(year, month, day) for putting battles of the same year in order; a year alone counts as midsummer."""
    d = b["dEn"].lower().split(" ·")[0]
    m = next((i + 1 for i, x in enumerate(_MONTHS) if x in d), None) or next((v for k, v in _SEASONS.items() if k in d), 6.5)
    day = re.match(r"(\d{1,2})[ –-]", d)
    return (b["year"], m, int(day.group(1)) if day else 15)


ROWS = sorted(BT.BATTLES, key=lambda b: (_when(b), b["id"]))
PAGED = [b for b in ROWS if b["id"] not in BT.SHORT]   # the battles with a page of their own
POS = {b["id"]: i for i, b in enumerate(PAGED)}

# The timeline event whose own page tells the same battle (src/data.py titles).
EVENT = {
    "caradog": "Caratacus’s last stand", "silures52": "The Silures defeat a legion", "mon60": "Rome attacks Ynys Môn",
    "camlan": "Camlann", "arfderydd": "The battle of Arfderydd", "metcaut": "Urien besieges Lindisfarne", "catraeth": "Y Gododdin",
    "chester": "Battle of Chester", "meigen": "Cadwallon defeats Northumbria", "mon856": "Rhodri Mawr defeats the Vikings",
    "conwy881": "Revenge for Rhodri", "abergwili": "Llywelyn ap Seisyll wins at Abergwili", "rhydygroes": "Victory at Rhyd-y-groes",
    "leominster": "Victory at Leominster", "glasbury": "Victory at Glasbury", "mynyddcarn": "Battle of Mynydd Carn",
    "llandudoch": "Victory at Llandudoch", "coedysbys": "The Welsh rise against the Normans", "maesgarmon": "The Alleluia victory", "badon": "The victory at Badon", "crugmawr": "Victory at Crug Mawr",
    "maesgwenllian": "Gwenllian and the Great Revolt", "ewloe": "The ambush at Coed Eulo", "crogen": "Henry II turned back",
    "aberconwy1194": "Llywelyn wins at Aberconwy", "bryn-derwin": "Victory at Bryn Derwin", "cymerau": "Victory at Cadfan",
    "moelydon": "Victory at Moel-y-don", "cilmeri": "Death at Cilmeri", "hawarden1282": "The war of 1282 begins",
    "dryslwyn1287": "The rising of Rhys ap Maredudd", "caernarfon1294": "Madog ap Llywelyn’s revolt", "caerphilly1316": "Llywelyn Bren rises",
    "crecy": "Green and white at Crécy", "guernsey": "Owain Lawgoch sails", "hyddgen": "Victory at Hyddgen",
    "conwy1401": "Conwy taken on Good Friday", "brynglas": "Battle of Bryn Glas", "harlech1468": "The siege of Harlech",
    "bosworth": "Victory at Bosworth", "stfagans": "Battle of St Fagans", "fishguard": "The last invasion of Britain",
    "merthyr": "The Merthyr Rising", "newport": "Newport and Rebecca", "rebecca": "Newport and Rebecca", "tonypandy": "Tonypandy riots",
    "llanelli1911": "The Llanelli riots", "mametz": "Mametz Wood",
}


def href(bid):
    if bid in BT.SHORT:
        return f"battles.html#b-{bid}"
    return f"battle-{SLUG[bid]}.html"


def setup(build_globals):
    g.update(build_globals)
    BL.check(BY_ID)


def bi(en, cy, *a, **k):
    return g["bi"](en, cy, *a, **k)


def e(s):
    return g["e"](s)


def age_of(b):
    """The age a battle belongs to, from its year (the twelve ages of the site)."""
    y = b["year"]
    for top, age in ((410, "roman"), (800, "saints"), (1100, "kings"), (1283, "medieval"), (1485, "glyndwr"), (1700, "tudor"),
                     (1800, "revival"), (1914, "industrial"), (1997, "modern")):
        if y < top:
            return age
    return "today"


# Battles known only from local tradition: their result badge (Ifan, 3 Dec 2026, site check item 14)
LOCAL_TRADITION = {"stalling": ("Welsh victory in local tradition", "Buddugoliaeth Gymreig yn nhraddodiad yr ardal")}


def evidence_kind(b):
    """How we know (EDITORIAL.md, Evidence labels): Rome's wars from Tacitus are recorded; the battles of the Welsh Annals
    and the early Brut are early chronicle; later ones are recorded."""
    if b["year"] < 410:
        return "r"
    return "c" if b["year"] < 1100 else "r"


def _event(b):
    t = EVENT.get(b["id"])
    if not t:
        return None
    return next((ev for ev in g["D"].EVENTS if ev[5] == t), None)


def _see(b, pre):
    return [h.split("#")[0][len(pre):-5] for h in b["see"] if h.startswith(pre) and h.endswith(".html")]


NOT_SITE = {"pilckem", "bosworth", "edgecote"}  # fought outside Wales: the place they name (a poet's home, a march, a lord's castle) is not the battlefield


# Where each battle was fought, in words, when the place page it links to is only a related place (audit, 21 Dec 2026, D01:
# Campstone Hill was sending visitors to Machynlleth). The location row shows this; the related place keeps its own card.
WHERE = {
    "denbigh1294": ("Near Denbigh; neither chronicler names the field", "Ger Dinbych; nid yw’r naill groniclwr na’r llall yn enwi maes y frwydr"),
    "campstone": ("Campstone Hill, near Grosmont", "Bryn Campstone, ger y Grysmwnt"),
    "mon987": ("Anglesey", "Môn"),
    "colbymoor": ("Colby Moor, near Wiston", "Rhos Colby, ger Cas-wis"),
    "ynyslannog": ("Puffin Island", "Ynys Seiriol"),
    "moelydon": ("Menai Strait", "Y Fenai"),
    "flemings1108": ("The cantref of Rhos, Dyfed", "Cantref Rhos, Dyfed"),
    "rhydygroes": ("A ford of the Severn near Welshpool", "Rhyd ar afon Hafren ger y Trallwng"),
    "rebecca": ("Tollgates in west Wales", "Tollbyrth yng ngorllewin Cymru"),
    "hereford": ("Hereford", "Henffordd"), "hereford760": ("Hereford", "Henffordd"),
    "aberystwyth1282": ("Aberystwyth Castle and the town", "Castell Aberystwyth a’r dref"),
}
NEAR = 0.075   # a linked place counts as the battlefield only within about 5 miles of where the battle was fought


def _dist(b, p):
    lat, lon = b["geo"]
    return ((p["lat"] - lat) ** 2 + ((p["lon"] - lon) * 0.61) ** 2) ** .5


def place_of(b):
    """The place page where a battle was fought: one it names within about 5 miles, else the nearest place within about
    2 miles. A named place further off (or any, for a battle with no known spot) is only related: see related_of()."""
    P = g["PLACE"]
    if b["id"] in NOT_SITE or b["id"] in BATTLE_SITE or not b["geo"]:
        return None
    for pid in _see(b, "place-"):
        if pid in P and _dist(b, P[pid]) < NEAR:
            return P[pid]
    best = min(P.values(), key=lambda p: _dist(b, p))
    return best if _dist(b, best) < 0.027 else None


def related_of(b):
    """Place pages a battle names that are not where it was fought (shown as "Related place", with no directions)."""
    P, here = g["PLACE"], place_of(b)
    return [P[pid] for pid in _see(b, "place-") if pid in P and P[pid] is not here]


def people_of(b):
    P = g["PERSON"]
    out = [P[s] for s in _see(b, "person-") if s in P]
    long = BL.LONG.get(b["id"]) or {}
    out += [P[s] for s in long.get("people", []) if s in P and P[s] not in out]
    return out[:6]


def picture_ref(b):
    """The picture behind the title (src/pictures.py code): the write-up's own, else its place's, its event's or a person's."""
    PX, GP = g["PX"], g["GP"]
    long = BL.LONG.get(b["id"])
    if long:
        top = long.get("top") or next(iter(long.get("figs") or {}), None)
        if top and top in (long.get("figs") or {}):
            f = long["figs"][top]
            PX.EXTRA.setdefault(f[0], (f[1], f[2], f[3], f[4], f[5]))
            return "c:" + f[0] + (("@" + long["top_at"]) if long.get("top_at") else "")
        if top:
            return top
    pl = place_of(b)
    if pl and "place-" + pl["id"] in GP.GALLERY:
        return "g:place-" + pl["id"]
    for pid in _see(b, "place-"):
        if "place-" + pid in GP.GALLERY:
            return "g:place-" + pid
    ev = _event(b)
    if ev:
        r = PX.for_page(g["EP"].href(ev))
        if r:
            return r
    for p in people_of(b):
        try:
            PX._parse("p:" + p[0])
            return "p:" + p[0]
        except Exception:  # noqa: BLE001  (no kept copy of the portrait)
            continue
    return stand_in(b)


# A picture of the battle itself, for battles with no write-up, place or person picture of their own (mostly battles abroad).
# (Commons file, author, licence, licence link, caption EN, caption CY, width, height)
_PD = "https://creativecommons.org/publicdomain/mark/1.0/"
_CC0 = "https://creativecommons.org/publicdomain/zero/1.0/"
_RWF = ("Colour of the Royal Welch Fusiliers.jpg", "Jza84", "CC BY-SA 3.0", "https://creativecommons.org/licenses/by-sa/3.0",
        "The colour of the Royal Welch Fusiliers, with its battle honours, in the regiment’s museum at Caernarfon Castle",
        "Lliw’r Ffiwsilwyr Cymreig Brenhinol, gyda’i anrhydeddau brwydr, yn amgueddfa’r gatrawd yng Nghastell Caernarfon")
PICS = {
    "rorkes": ("Alphonse de Neuville - The defence of Rorke's Drift 1879 - Google Art Project.jpg", "Alphonse de Neuville", "Public domain", _PD,
               "The Defence of Rorke’s Drift, painted by Alphonse de Neuville in 1880 from the accounts of men who were there",
               "Amddiffyn Rorke’s Drift, a baentiwyd gan Alphonse de Neuville yn 1880 o hanesion gwŷr a fu yno"),
    "isandlwana1879": ("Unknown artist - Portrait of an Officer in Full Dress, 24th Foot - 1956.307 - Royal Welsh Museum.jpg",
                       "Unknown artist; Royal Welsh Museum, Brecon", "Public domain", _PD,
                       "An officer of the 24th Foot in full dress, painted about 1845 (Royal Welsh Museum, Brecon)",
                       "Swyddog o’r 24ain Gatrawd Droed yn ei lifrai llawn, wedi’i baentio tua 1845 (Amgueddfa’r Cymry Brenhinol, Aberhonddu)"),
    "namur1695": ("Huchtenburgh Belagerung Namur 1695.jpg", "Jan van Huchtenburgh", "Public domain", _PD,
                  "The siege of Namur, 1695, painted by Jan van Huchtenburgh", "Gwarchae Namur, 1695, a baentiwyd gan Jan van Huchtenburgh"),
    "blenheim1704": ("John Wootton (c.1682-1764) - The Battle of Blenheim, 13 August 1704 - NAM. 1975-11-82 - National Army Museum.jpg",
                     "John Wootton; National Army Museum", "Public domain", _PD,
                     "The Battle of Blenheim, 13 August 1704, painted by John Wootton about 1743 (National Army Museum)",
                     "Brwydr Blenheim, 13 Awst 1704, a baentiwyd gan John Wootton tua 1743 (Amgueddfa Genedlaethol y Fyddin)"),
    "dettingen1743": ("Attributed to David Morier (1705^-70) - The Battle of Dettingen, 1743 - RCIN 404786 - Royal Collection.jpg",
                      "Attributed to David Morier; Royal Collection", "Public domain", _PD,
                      "The Battle of Dettingen, 1743, attributed to David Morier (Royal Collection)",
                      "Brwydr Dettingen, 1743, a briodolir i David Morier (y Casgliad Brenhinol)"),
    "minden1759": ("Caton-Woodville Battle of Minden 1759.jpeg", "Richard Caton Woodville", "Public domain", _PD,
                   "British infantry against the French cavalry at Minden, 1759, drawn by Richard Caton Woodville in 1901",
                   "Gwŷr traed Prydain yn erbyn marchoglu Ffrainc ym Minden, 1759, wedi’i dynnu gan Richard Caton Woodville yn 1901"),
    "bunkerhill1775": ("Battle of Bunker Hill, John Trumbull.png", "John Trumbull", "Public domain", _PD,
                       "The Battle of Bunker Hill, 17 June 1775, painted by John Trumbull",
                       "Brwydr Bunker Hill, 17 Mehefin 1775, a baentiwyd gan John Trumbull"),
    "corunna1809": ("36 214430~death-of-sir-john-moore-(1761-1809)-january-17th-1809,-from-'the-martial-achievements-of-great-britain-and-her-allies-from-1799-.jpg",
                    "William Heath; engraved by Thomas Sutherland", "Public domain", _PD,
                    "The death of Sir John Moore at Corunna, from an aquatint after William Heath published in 1815",
                    "Marwolaeth Syr John Moore yn Corunna, o acwatint ar ôl William Heath a gyhoeddwyd yn 1815"),
    "albuera1811": ("MarshmanAlbuera.jpg", "J. Marshman", "Public domain", _PD,
                    "The 57th Foot fighting in a rainstorm at Albuera, 16 May 1811, painted by J. Marshman about 1889",
                    "Y 57ain Gatrawd Droed yn ymladd mewn storm o law yn Albuera, 16 Mai 1811, a baentiwyd gan J. Marshman tua 1889"),
    "waterloo1815": _RWF,
    "pekin1900": _RWF,
    "alma1854": ("The battle of the Alma in 1854 (1856), by Horace Vernet.png", "Horace Vernet", "Public domain", _PD,
                 "The battle of the Alma, 20 September 1854, painted by Horace Vernet in 1856",
                 "Brwydr yr Alma, 20 Medi 1854, a baentiwyd gan Horace Vernet yn 1856"),
    "inkerman1854": ("Painting by Alfred Tippinge (7).jpg", "Alfred Tippinge", "Public domain", _PD,
                     "Captain Alfred Tippinge being carried wounded from the field of Inkerman, painted by Tippinge himself",
                     "Capten Alfred Tippinge yn cael ei gario’n glwyfedig o faes Inkerman, wedi’i baentio gan Tippinge ei hun"),
    "redan1855": ("Salient of the Redan. Midnight, Sevastopol, Crimea, 1855, 'The Officers' Portfolio of the Striking Reminiscences of the War, from Drawings, Photographs, and Notes, Taken on the Spot.' (1856). NAM 1004994.jpg",
                  "Dickinson Brothers, London; National Army Museum", "Public domain", _PD,
                  "The salient of the Great Redan at midnight, Sevastopol, 1855: a lithograph published in 1856",
                  "Pigyn y Redan Fawr ganol nos, Sevastopol, 1855: lithograff a gyhoeddwyd yn 1856"),
    "lucknow1857": ("The Relief of Lucknow, 1857 by Thomas Jones Barker.jpg", "Thomas Jones Barker", "Public domain", _PD,
                    "The Relief of Lucknow, 1857, painted by Thomas Jones Barker in 1859",
                    "Rhyddhau Lucknow, 1857, a baentiwyd gan Thomas Jones Barker yn 1859"),
    "ladysmith1900": ("The Relief of Ladysmith by John Henry Frederick Bacon.jpg", "John Henry Frederick Bacon", "Public domain", _PD,
                      "The defenders of Ladysmith meet the relief column, 28 February 1900, painted by John Henry Frederick Bacon",
                      "Amddiffynwyr Ladysmith yn cyfarfod â’r golofn ryddhau, 28 Chwefror 1900, a baentiwyd gan John Henry Frederick Bacon"),
    "llanidloes": ("Old Market Hall, Llanidloes, Powys.jpg", "Rosser1954", "CC BY-SA 4.0", "https://creativecommons.org/licenses/by-sa/4.0",
                   "The Old Market Hall in Llanidloes, the town the Chartists held for several days in 1839",
                   "Yr Hen Neuadd Farchnad yn Llanidloes, y dref a ddaliodd y Siartwyr am rai dyddiau yn 1839"),
    "montgomery1644": ("Ruins of Montgomery Castle, from the Severn.jpeg", "Frederick Calvert", "Public domain", _PD,
                       "The ruins of Montgomery Castle from the Severn, drawn by Frederick Calvert in 1823",
                       "Adfeilion Castell Trefaldwyn o Hafren, wedi’u tynnu gan Frederick Calvert yn 1823"),
    "highnam1643": ("Highnam Court MMB 07.jpg", "mattbuck", "CC BY-SA 3.0", "https://creativecommons.org/licenses/by-sa/3.0",
                    "Highnam Court, near Gloucester. Lord Herbert’s Welsh army camped at Highnam in 1643",
                    "Highnam Court, ger Caerloyw. Gwersyllodd byddin Gymreig yr Arglwydd Herbert yn Highnam yn 1643"),
    "denbighgreen": ("Denbigh Castle 02222.jpg", "Thomas Pennant; National Library of Wales", "Public domain", _PD,
                     "Denbigh Castle, from Thomas Pennant’s Tour in Wales of the 1770s",
                     "Castell Dinbych, o Daith yng Nghymru Thomas Pennant yn y 1770au"),
    "tsingtao1914": ("Wn21-19.jpg", "A British illustrated paper, 30 December 1914", "Public domain", _PD,
                     "A Japanese siege gun gets the order to open fire on Tsingtao, from a British illustrated paper of 30 December 1914",
                     "Gwn gwarchae Japaneaidd yn cael y gorchymyn i danio ar Tsingtao, o bapur darluniadol Prydeinig, 30 Rhagfyr 1914"),
    "gheluvelt1914": ("German Machine guns and minenwerfers captured at Gheluvelt in front of a German , Bestanddeelnr 158-1090.jpg",
                      "Nationaal Archief", "CC0", _CC0,
                      "German machine guns and trench mortars captured at Gheluvelt, in front of a German pill-box",
                      "Gynnau peiriant a morterau Almaenig a gipiwyd yn Gheluvelt, o flaen byncer concrit yr Almaenwyr"),
    "loos1915": ("British infantry advancing at Loos 25 September 1915.jpg", "A soldier of the London Rifle Brigade", "Public domain", _PD,
                 "British infantry advancing into the gas cloud at Loos, 25 September 1915",
                 "Gwŷr traed Prydain yn symud ymlaen i’r cwmwl nwy yn Loos, 25 Medi 1915"),
    "gallipoli1915": ("Troops landing on 'C' beach, Suvla Bay, 7th August 1915.jpg", "Norman Wilkinson", "Public domain", _PD,
                      "Troops landing on C Beach, Suvla Bay, painted at Suvla by Norman Wilkinson in August 1915",
                      "Milwyr yn glanio ar Draeth C, Bae Suvla, a baentiwyd yn Suvla gan Norman Wilkinson ym mis Awst 1915"),
    "cassino1944": ("Monte Cassino bombing.jpg", "Imperial War Museum", "Public domain", _PD,
                    "The town of Cassino under smoke during the Allied bombardment of 15 March 1944",
                    "Tref Cassino dan fwg yn ystod bomio’r Cynghreiriaid ar 15 Mawrth 1944"),
    "brussels1944": ("The British Army in North-west Europe 1944-45 BU531.jpg", "Sgt Hewitt, No 5 Army Film and Photographic Unit", "Public domain", _PD,
                     "A Cromwell tank of the 2nd Welsh Guards on the drive into Brussels, 3 September 1944",
                     "Tanc Cromwell o 2il Fataliwn y Gwarchodlu Cymreig ar y daith i Frwsel, 3 Medi 1944"),
    "reichswald1945": ("Loading British rockets Reichswald 08-02-1945 IWM BU 1756.jpg", "Sgt Wilkes, No 5 Army Film and Photographic Unit", "Public domain", _PD,
                       "British troops load rockets for the attack into the Reichswald, 8 February 1945",
                       "Milwyr Prydeinig yn llwytho rocedi ar gyfer yr ymosodiad i’r Reichswald, 8 Chwefror 1945"),
}

# Otherwise the picture is a stand-in that suits the battle's time, never the age's own picture (Ifan, 17 Nov 2026: a canal boat
# stood behind Rorke's Drift): the chronicle that records it, the seal of the prince who fought it, or the memorial to those who fell.
STAND_IN = [  # (fought before this year, picture code)
    (410, "g:place-caerleon"),  # Rome's wars: Caerleon, the legion's own fortress
    (955, "c:Catgualart fili' catguolaum obiit.png"),  # the Welsh Annals
    (1100, "c:Chronical of the Princes (f.260).jpg"),  # Brut y Tywysogion, Peniarth 20
    (1283, "c:Jesus-College-MS-111 00115 58r (cropped) Brut y Tywysogion.jpg"),  # the Brut in the Red Book of Hergest
    (1400, "c:Longbowmen.jpg"),
    (1416, "c:Seal impression - Owain Glyndŵr Great Seal (Horseback).jpg"),
    (1485, "c:Longbowmen.jpg"),
    (1652, "silver"),  # Tudors, Stuarts and the civil wars: a shilling of the King's mint at Aberystwyth
    (1914, "c:" + _RWF[0]),  # wars abroad: the colour of the Royal Welch Fusiliers (most have their own picture in PICS)
    (2100, "c:Welsh National War Memorial, May 2023.jpg"),
]
STAND_IN_CREDITS = {
    "Seal impression - Owain Glyndŵr Great Seal (Horseback).jpg": (
        "Hogyncymru", "CC BY-SA 4.0", "https://creativecommons.org/licenses/by-sa/4.0",
        "The great seal of Owain Glyndŵr, Prince of Wales, showing him armed and on horseback",
        "Sêl fawr Owain Glyndŵr, Tywysog Cymru, yn ei ddangos yn arfog ar gefn ei farch"),
    "Welsh National War Memorial, May 2023.jpg": (
        "Dominic Nelson", "CC BY-SA 4.0", "https://creativecommons.org/licenses/by-sa/4.0",
        "The Welsh National War Memorial in Cathays Park, Cardiff, unveiled in 1928",
        "Cofeb Ryfel Genedlaethol Cymru ym Mharc Cathays, Caerdydd, a ddadorchuddiwyd yn 1928"),
}


PICS["driefontein1900"] = ("Welsh National War Memorial, May 2023.jpg",) + STAND_IN_CREDITS["Welsh National War Memorial, May 2023.jpg"]


def stand_in(b):
    """The picture for a battle that has none of its own (see PICS and STAND_IN above)."""
    PX = g["PX"]
    f = PICS.get(b["id"])
    if f:
        PX.EXTRA.setdefault(f[0], f[1:6])
        return "c:" + f[0]
    for top, ref in STAND_IN:
        if b["year"] < top:
            if ref == "silver":
                import silver
                PX.EXTRA.setdefault(silver.TOP, silver.TOP_CREDIT)
                return "c:" + silver.TOP
            if ref == "c:" + _RWF[0]:
                PX.EXTRA.setdefault(_RWF[0], _RWF[1:6])
            if ref and ref[2:] in STAND_IN_CREDITS:
                PX.EXTRA.setdefault(ref[2:], STAND_IN_CREDITS[ref[2:]])
            return ref
    return None


def register_pictures():
    """Called by build.py before the pages are made: each battle page's picture, and each written-up battle's reading list."""
    for b in PAGED:
        h = href(b["id"])
        r = picture_ref(b)
        if os.environ.get("BATTLE_PICS"):
            print("BATTLE_PIC", b["id"], b["year"], r)
        if r:
            g["PX"].PAGE.setdefault(h, r)
        long = BL.LONG.get(b["id"])
        if long and long.get("refs"):
            g["REF2"].PAGES[h[:-5]] = dict(dwb=list(long.get("dwb", [])), items=list(long["refs"]))


def mini_map(b):
    """Wales with one cross where the battle was fought."""
    if not b["geo"]:
        return ""
    RP = g["RP"]
    x, y = RP.wales_xy(*b["geo"])
    return (f'<figure class="bp-map"><svg class="tw-map bt-map" viewBox="-20 -20 640 711" role="img" aria-label="{e(b["en"])}: where it was fought‖{e(b["cy"])}: lle’r ymladdwyd hi">'
            f'<path class="land" d="{g["geo"]["outline"]}"/><g class="bt-dot bt-{b["win"]}" transform="translate({x:.1f} {y:.1f})">'
            f'<circle class="ring" r="26"/><path class="d" d="M-9 -9L9 9M9 -9L-9 9"/></g></svg>'
            f'<figcaption>{bi("Where it was fought", "Lle’r ymladdwyd hi")} · <a href="battles.html#b-{b["id"]}">{bi("All the battles on the map", "Yr holl frwydrau ar y map")} →</a></figcaption></figure>')


CATEGORY = {"roses", "civil", "risings", "abroad"}  # AGAINST groups that name a kind of war, not an enemy


def _glance(b, place, ev):
    """The facts at the top, as long-read fact rows ("|| left | right")."""
    WIN = g["RP"].WIN
    vs = ", ".join(BT.AGAINST[v][0] for v in b["vs"])
    vs_cy = ", ".join(BT.AGAINST[v][1] for v in b["vs"])
    en = [f"|| When | {b['dEn']}"]
    cy = [f"|| Pryd | {b['dCy']}"]
    if b["id"] in WHERE:
        en.append(f"|| Where | {WHERE[b['id']][0]}")
        cy.append(f"|| Ble | {WHERE[b['id']][1]}")
    elif place:
        en.append(f"|| Where | {place['en']}")
        cy.append(f"|| Ble | {place['cy']}")
    elif b["id"] in BATTLE_SITE:
        en.append(f"|| Where | {BATTLE_SITE[b['id']]['where'][0]}")
        cy.append(f"|| Ble | {BATTLE_SITE[b['id']]['where'][1]}")
    # audit 21 Dec 2026 (D12): a category ("Risings and protests") is not an opponent, and "Battle or rising" is not a result
    ag_en, ag_cy = ("Category", "Categori") if set(b["vs"]) & CATEGORY else ("Against", "Yn erbyn")
    end_en, end_cy = ("Type of event", "Math o ddigwyddiad") if b["win"] == "o" else ("How it ended", "Sut y daeth i ben")
    en += [f"|| Who fought | {b['sEn']}", f"|| {ag_en} | {vs}", f"|| {end_en} | {WIN[b['win']][0]}"]
    cy += [f"|| Pwy a ymladdodd | {b['sCy']}", f"|| {ag_cy} | {vs_cy}", f"|| {end_cy} | {WIN[b['win']][1]}"]
    return en, cy


def _visit(b, place):
    """The Visiting box: the place's own (src/visit.py), else the battlefield's own from the write-up."""
    if place and g["VS"].VISIT.get(place["id"]):
        return g["visit_box"](place)
    long = BL.LONG.get(b["id"]) or {}
    v = long.get("visit")
    if not v:
        return ""
    lat, lon = b["geo"] if b["geo"] else (None, None)
    rows = f'<div><dt>{bi("What you can see", "Beth sydd i’w weld")}</dt><dd>{bi(*v["see"])}</dd></div>'
    if v.get("access"):
        rows += f'<div><dt>{bi("Getting in", "Mynediad")}</dt><dd>{bi(*v["access"])}</dd></div>'
    where = (f'{bi("Postcode", "Cod post")} <b>{e(v["pc"])}</b> · ' if v.get("pc") else "")
    if lat is not None:
        where += f'<a href="https://www.google.com/maps/dir/?api=1&amp;destination={lat},{lon}" target="_blank" rel="noopener">{bi("Directions", "Cyfarwyddiadau")} ↗</a>'
    if where:
        rows += f'<div><dt>{bi("Getting there", "Cyrraedd")}</dt><dd>{where}</dd></div>'
    return (f'<aside class="visit-box" aria-label="Visiting‖Ymweld"><h2>{bi("Visiting the battlefield", "Ymweld â maes y frwydr")}</h2><dl>{rows}</dl>'
            f'<p class="visit-small">{bi("Much of the land is farmland: keep to roads and public footpaths.", "Tir fferm yw llawer o’r tir: cadwch at y ffyrdd a’r llwybrau cyhoeddus.")}</p></aside>')


def _link_list(items):
    see_pic = g["see_pic"]
    return ('<ul class="ev-rel">' + "".join(
        f'<li><a href="{h}">{see_pic([pic or h])}<b>{bi(en, cy)}</b>{f"<small>{bi(sen, scy)}</small>" if sen else ""}</a></li>'
        for h, en, cy, sen, scy, pic in items) + "</ul>")


def _steps(prev_b, next_b):
    def one(x, cls, en, cy):
        if not x:
            return f'<a class="ev-step {cls}" href="battles.html"><small>{bi(en, cy)}</small><b>{bi("All the battles", "Yr holl frwydrau")}</b></a>'
        return (f'<a class="ev-step {cls}" href="{href(x["id"])}"><small>{bi(en, cy)} · {bi(x["dEn"], x["dCy"])}</small>'
                f'<b>{bi(x["en"], x["cy"])}</b></a>')
    return ('<nav class="ev-steps no-print" aria-label="Earlier and later battles‖Brwydrau cynt a diweddarach">'
            + one(prev_b, "is-prev", "← Earlier battle", "← Brwydr gynt") + one(next_b, "is-next", "Later battle →", "Brwydr wedyn →") + "</nav>")


_CON = {"of", "the", "y", "yr", "de", "la", "ap", "ab", "an", "am", "ar", "yn", "and", "le", "du", "i", "o"}


def _plain(n):
    """A bare place name ("Mortimer’s Cross"), not an event ("The siege of Coity", "Gwynedd takes Meirionnydd")."""
    return not n.startswith("The ") and all(w[0].isupper() or w.lower() in _CON or w[0] == "(" for w in re.findall(r"[\w’(]+", n))


def battle_page(b, have):
    bi_, section, hero, page = g["bi"], g["section"], g["hero"], g["page"]
    ERA, SITE, EVID, WIN = g["ERA"], g["SITE"], g["EVID"], g["RP"].WIN
    age = age_of(b)
    era = ERA[age]
    i = POS[b["id"]]
    prev_b, next_b = (PAGED[i - 1] if i > 0 else None), (PAGED[i + 1] if i + 1 < len(PAGED) else None)
    place, ev, people = place_of(b), _event(b), people_of(b)
    long = BL.LONG.get(b["id"])
    h = href(b["id"])

    meta = [f'<span>{bi(b["dEn"], b["dCy"])}</span>', f'<a href="era-{age}.html">{bi(era["en"], era["cy"])}</a>']
    if b["id"] in LOCAL_TRADITION:   # Ifan, 3 Dec 2026: known from local tradition, so the badge says so in place of "recorded"
        meta.append(f'<span class="bt-k bt-{b["win"]}">{bi(*LOCAL_TRADITION[b["id"]])}</span>')
    else:
        meta += [f'<span class="bt-k bt-{b["win"]}">{bi(*WIN[b["win"]])}</span>', EVID.tag(evidence_kind(b), bi)]
    if place:
        meta.append(f'<a href="place-{place["id"]}.html">{bi(place["en"], place["cy"])}</a>')
    if ev:
        meta.append(f'<a href="{g["EP"].href(ev)}">{bi("On the timeline", "Ar y llinell amser")}</a>')
    meta.append(f'<a href="battles.html#b-{b["id"]}">{bi("On the battles map", "Ar fap y brwydrau")}</a>')
    top = _steps(prev_b, next_b) + '<div class="person-meta">' + "".join(meta) + "</div>"

    gEn, gCy = _glance(b, place, ev)
    if long:
        pEn, pCy = gEn + list(long["en"]), gCy + list(long["cy"])
        topk = long.get("top") or next(iter(long.get("figs") or {}), None)
        pEn = [a for a in pEn if a != f"!! {topk}"]
        pCy = [a for a in pCy if a != f"!! {topk}"]
        x = dict(id=h[:-5], pEn=pEn, pCy=pCy, figs=long.get("figs") or {}, mins=BL.minutes(long))
        ids = g["head_ids"](x)
        body = (f'<p class="byline ev-mins"><span>{x["mins"]} {bi("minute read", "munud o ddarllen")}</span></p>'
                + g["story_toc"](x, ids, ("On this page", "Ar y dudalen hon")) + g["story_body"](x, ids))
    else:
        x = dict(id=h[:-5], pEn=gEn + [b["tEn"]], pCy=gCy + [b["tCy"]], figs={}, mins=1)
        body = g["story_body"](x, [])
        if ev:
            body += (f'<p class="bp-more"><a class="btn solid" href="{g["EP"].href(ev)}">{bi("Read the full story", "Darllen yr hanes llawn")}: '
                     f'{bi(ev[5], ev[6])} →</a></p>')
    share = f'<p class="share no-print"><button type="button" class="btn" data-copy="{h}">{bi_("Copy link to share", "Copïo dolen i’w rhannu")}</button></p>'
    side = mini_map(b) + _visit(b, place)
    crumbs = f'<a href="index.html">{SITE}</a> / <a href="battles.html">{bi_("Battles of Wales", "Brwydrau Cymru")}</a> / <a href="era-{age}.html">{bi_(era["en"], era["cy"])}</a>'
    main = (hero(age, crumbs, "sword", b["dEn"], b["dCy"], b["en"], b["cy"], b["sEn"], b["sCy"], art=g["ERA_ART"][age])
            + f'<section class="article ev-long bp"><div class="wrap narrow">{top}{body}{side}{share}</div></section>')

    if ev and long:
        main += section(_link_list([(g["EP"].href(ev), ev[5], ev[6], ev[7], ev[8], None)]), "The wider story on the timeline", "Yr hanes ehangach ar y llinell amser")
    if place:
        main += section(f'<div class="era-places">{g["place_tile"](place)}</div>', "Where it happened", "Lle digwyddodd")
    elif b["id"] in BATTLE_SITE:
        st = BATTLE_SITE[b["id"]]
        main += section(f'<div class="venue"><p><b>{bi(st["en"], st["cy"])}</b> · <a href="{st["town"]}">{bi(st["tEn"], st["tCy"])}</a></p></div>',
                        "Where it happened", "Lle digwyddodd")
    rel = related_of(b)
    if rel:
        main += section(f'<div class="era-places">{"".join(g["place_tile"](p) for p in rel)}</div>',
                        "Related place" if len(rel) == 1 else "Related places", "Lle cysylltiedig" if len(rel) == 1 else "Lleoedd cysylltiedig")
    if people:
        main += section(f'<div class="people">{"".join(g["plaque"](p) for p in people)}</div>', "The people", "Y bobl")
    RP = g["RP"]
    RP._titles()
    more = [s for s in b["see"] if not s.startswith(("person-", "place-")) and s != f"battles.html#b-{b['id']}"]
    chips = RP.link_chips(more, have)
    if chips:
        chips = _LINK.sub(lambda m: href(m.group(1)) if m.group(1) in SLUG else m.group(0), chips)
        main += section(chips, "Read more on this site", "Darllen mwy ar y wefan hon")
    near = PAGED[max(0, i - 2):i] + PAGED[i + 1:i + 3]
    main += section(_link_list([(href(x["id"]), x["en"], x["cy"], x["dEn"], x["dCy"], None) for x in near]), "Battles before and after", "Brwydrau cyn ac wedyn")
    pager = ((f'<a class="btn" href="{href(prev_b["id"])}">← <span class="m-dates">{bi(prev_b["dEn"], prev_b["dCy"])}</span> {bi(prev_b["en"], prev_b["cy"])}</a>' if prev_b else f'<a class="btn" href="battles.html">← {bi_("All the battles", "Yr holl frwydrau")}</a>')
             + (f'<a class="btn solid" href="{href(next_b["id"])}"><span class="m-dates">{bi(next_b["dEn"], next_b["dCy"])}</span> {bi(next_b["en"], next_b["cy"])} →</a>' if next_b else f'<a class="btn solid" href="battles.html">{bi_("All the battles", "Yr holl frwydrau")} →</a>'))
    main += section(f'<div class="pager">{pager}</div>')

    name = b["en"] if b["dEn"].split(" ·")[0] in b["en"] else f'{b["en"]} ({b["dEn"].split(" ·")[0]})'
    # search titles (titles sweep, 23 Nov 2026): the year alone in brackets, and "battle" only after a bare place name
    yr = str(b.get("year") or "") or re.sub(r"\s*\(.*?\)", "", b["dEn"].split(" ·")[0])
    tua = b["dCy"].startswith("tua ") or b["dEn"].startswith("c. ")
    yEn, yCy = (("c. " if tua and not yr.startswith("c.") else "") + yr), (("tua " if tua else "") + yr.replace("c. ", "").replace(" BC", " CC"))
    plain = _plain(b["en"])
    d0 = re.sub(r"\s*\(.*?\)", "", b["dEn"].split(" ·")[0])
    if re.fullmatch(r"(?:c\. )?\d{3,4}–\d{2,4}", d0):   # a war or siege over years: 1951–1952
        yEn, yCy = d0, d0.replace("c. ", "tua ")
    tEn = (b["en"] if yr in b["en"] else f'{b["en"]} ({yEn})') + ("" if re.search(r"(?i)\b(?:battle|siege|war)\b", b["en"]) else ": battle")
    tCy = (b["cy"] if yr in b["cy"] else f'{b["cy"]} ({yCy})') + (": brwydr" if plain and not b["cy"].startswith(("Gwaith", "Brwydr", "Gwarchae", "Cipio")) else "")
    if d0 == "Before Badon":   # Arthur's northern battles: the year in the data only keeps them in order
        tCy = f'{b["cy"]} (cyn Baddon)'
    title = f"{tEn} · History of Wales"
    desc = f'{b["sEn"]}. {b["tEn"]}'
    descCy = f'{b["sCy"]}. {b["tCy"]}'
    if long:
        desc = next(a for a in long["en"] if not a.startswith(("## ", "!! ", "> ", "|| ")))
        descCy = next((a for a in long["cy"] if not a.startswith(("## ", "!! ", "> ", "|| "))), descCy)
    ld = {"@context": "https://schema.org", "@type": "Article", "headline": name, "alternativeHeadline": b["cy"], "description": b["tEn"],
          "inLanguage": ["en", "cy"], "about": {"@type": "Thing", "name": b["en"]}}
    if b["id"] in SEO:  # a hand-made search title and description (Ifan's checklists), and the subjects for Google
        s = SEO[b["id"]]
        title, desc = s["title"] + " · History of Wales", s["desc"]
        ld["about"] = [{"@type": "Thing", "name": x} for x in s["about"]]
    if b["geo"]:
        ld["contentLocation"] = {"@type": "Place", "geo": {"@type": "GeoCoordinates", "latitude": b["geo"][0], "longitude": b["geo"][1]}}
    return page(h, title, desc, main, era=age, ld=ld, active="reference.html", track=f"battle:{b['id']}", cy=(f"{tCy} · Hanes Cymru", descCy))


def pages(have):
    have = set(have) | {href(b["id"]) for b in PAGED}
    return {href(b["id"]): battle_page(b, have) for b in PAGED}


_LINK = re.compile(r'battles\.html#b-([a-z0-9-]+)(?=["\'])')


def relink(name, html):
    """Links elsewhere to a battle's card on the list now open its own page (not on the list itself, nor on a battle page,
    where "battles.html#b-<id>" means the battle's place on the list's map)."""
    if name == "battles.html" or name.startswith("battle-"):
        return html
    return _LINK.sub(lambda m: href(m.group(1)) if m.group(1) in SLUG else m.group(0), html)


def for_person(slug):
    """The battles a person fought in or led (they are named in the battle's links or its write-up)."""
    return [b for b in ROWS if f"person-{slug}.html" in b["see"] or slug in (BL.LONG.get(b["id"]) or {}).get("people", [])]


# A battle linked from a place where it was not fought (audit, 29 Nov 2026): listed under "Events connected with this place"
# with its own label, not under "Battles fought here". Newport Rising: the shooting was at the Westgate Hotel; ten of the
# Chartists who died were buried in St Woolos churchyard.
# Search titles and descriptions written by hand for a few pages (Ifan's checklist for the Newport Rising, 30 Nov 2026).
# The title gets " · History of Wales"; the description stays under 155 characters; "about" goes into the page's JSON-LD.
SEO = {
    "newport": dict(title="The Newport Rising (1839): Chartism and the Westgate Hotel",
                    desc="The Chartist Newport Rising of 1839: the People’s Charter, the night march to the Westgate Hotel, John Frost and the men who marched for the vote.",
                    about=["Newport Rising", "Chartism", "John Frost", "People’s Charter", "Westgate Hotel"]),
    "rebecca": dict(title="The Rebecca Riots (1839–1844): Merched Beca and the Welsh Tollgates",
                    desc="Merched Beca, the Rebecca Riots of 1839 to 1844: Efail-wen, the Mermaid gate at St Clears, Mynydd Sylen, Pontarddulais and the law they won.",
                    about=["Rebecca Riots", "Merched Beca", "Turnpike trusts", "Twm Carnabwth", "Hugh Williams"]),
}
import battles_arthur_a as _AA  # noqa: E402
SEO.update(_AA.SEO)  # search titles without the sorting year "500"
import battles_arthur_b as _AB  # noqa: E402
SEO.update(_AB.SEO)
import battle_long_denbigh1294 as _D94  # noqa: E402
SEO.update(_D94.SEO)

# A battle fought at a spot with no place page of its own (audit, 16 Dec 2026: the Mold riot was at the railway station,
# not at Bryn yr Ellyllon, where the gold cape was found): the spot is named unlinked, with a link to its town page.
BATTLE_SITE = {"mold1869": dict(en="Mold railway station, 2 June 1869", cy="Gorsaf reilffordd yr Wyddgrug, 2 Mehefin 1869", where=("Mold railway station", "Gorsaf reilffordd yr Wyddgrug"),
                         town="town-mold.html", tEn="Mold", tCy="Yr Wyddgrug")}

CONNECTED = {("newport-cathedral", "newport"): ("Burial of ten Chartists after the Newport Rising", "Claddu deg o’r Siartwyr wedi Gwrthryfel Casnewydd")}


def connected_for(pl):
    """The "Events connected with this place" list for a place page (CONNECTED), or ""."""
    rows = [(href(b["id"]), *CONNECTED[(pl["id"], b["id"])], b["dEn"], b["dCy"], None) for b in ROWS if (pl["id"], b["id"]) in CONNECTED]
    return g["section"](_link_list(rows), "Events connected with this place", "Digwyddiadau sy’n gysylltiedig â’r lle hwn") if rows else ""


def for_place(pl):
    """The battles fought at or near a place (named in the battle's links, or within about 2 miles)."""
    out = []
    for b in ROWS:
        if (pl["id"], b["id"]) in CONNECTED:
            continue
        if b["id"] not in NOT_SITE and f'place-{pl["id"]}.html' in b["see"]:
            if b["geo"] and _dist(b, pl) < NEAR:
                out.append(b)
        elif b["geo"] and b["id"] not in BATTLE_SITE and b["id"] not in BT.SHORT:
            lat, lon = b["geo"]
            if ((pl["lat"] - lat) ** 2 + ((pl["lon"] - lon) * 0.61) ** 2) ** .5 < 0.027:
                out.append(b)
    return out


def section_for(battles, h_en="Battles", h_cy="Brwydrau"):
    """A short list of battle pages, for person and place pages."""
    if not battles:
        return ""
    return g["section"](_link_list([(href(b["id"]), b["en"], b["cy"], b["dEn"], b["dCy"], None) for b in battles]), h_en, h_cy)


def search_items():
    return [dict(k="battle", t=b["en"], c=b["cy"], u=href(b["id"]), y=[b["dEn"], b["dCy"]], b=[b["sEn"] + ". " + b["tEn"], b["sCy"] + ". " + b["tCy"]], e=b["era"])
            for b in BT.BATTLES]


CSS = """
.bp .bp-map{margin:1.6rem 0 0;max-width:20rem}
.bp .bp-map svg{width:100%;height:auto;display:block}
.bp .bp-map .ring{fill:none;stroke:var(--gold,#e8c65a);stroke-width:2;opacity:.55}
.bp .bp-map .bt-l .ring{stroke:#e9d9c6}.bp .bp-map .bt-o .ring{stroke:#93a0e0}
.bp .bp-map figcaption{font-size:.85rem;color:var(--muted);margin-top:.4rem}
.bp .bp-more{margin:1.4rem 0 0}
.bp .person-meta .bt-k.bt-w{color:var(--gold,#e8c65a)}.bp .person-meta .bt-k.bt-l{color:#e9d9c6}.bp .person-meta .bt-k.bt-o{color:#93a0e0}
.bt-card h3 a{color:inherit;text-decoration:none}.bt-card h3 a:hover,.bt-card h3 a:focus-visible{text-decoration:underline;text-decoration-color:var(--gold,#e8c65a)}
"""
