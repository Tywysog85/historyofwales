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
import re
import unicodedata

import ref_battles as BT
import battle_long as BL

g = {}  # build.py's helpers, filled by setup()

# A battle's page name comes from its English name. A battle renamed later keeps its old page name here.
KEEP_SLUG = {"cefndigoll": "cefn-digoll", "maesgarmon": "maes-garmon"}  # shorter addresses than the full names give


def _slugify(s):
    s = unicodedata.normalize("NFKD", s.replace("’", "").replace("'", "")).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")[:60].strip("-")


def _make_slugs():
    out, seen = {}, set()
    for b in sorted(BT.BATTLES, key=lambda b: (b["year"], b["id"])):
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
POS = {b["id"]: i for i, b in enumerate(ROWS)}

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
    "merthyr": "The Merthyr Rising", "newport": "Newport and Rebecca", "tonypandy": "Tonypandy riots",
    "llanelli1911": "The Llanelli riots", "mametz": "Mametz Wood",
}


def href(bid):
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


def place_of(b):
    """The place page of a battle: one it names, else the nearest place within about 3 km of where it was fought."""
    P = g["PLACE"]
    if b["id"] in NOT_SITE:
        return None
    for pid in _see(b, "place-"):
        if pid in P:
            return P[pid]
    if b["geo"]:
        lat, lon = b["geo"]
        best = min(P.values(), key=lambda p: (p["lat"] - lat) ** 2 + ((p["lon"] - lon) * 0.61) ** 2)
        if ((best["lat"] - lat) ** 2 + ((best["lon"] - lon) * 0.61) ** 2) ** .5 < 0.027:
            return best
    return None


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
    return None


def register_pictures():
    """Called by build.py before the pages are made: each battle page's picture, and each written-up battle's reading list."""
    for b in BT.BATTLES:
        h = href(b["id"])
        r = picture_ref(b)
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
    return (f'<figure class="bp-map"><svg class="tw-map bt-map" viewBox="-20 -20 640 711" role="img" aria-label="{e(b["en"])}: where it was fought">'
            f'<path class="land" d="{g["geo"]["outline"]}"/><g class="bt-dot bt-{b["win"]}" transform="translate({x:.1f} {y:.1f})">'
            f'<circle class="ring" r="26"/><path class="d" d="M-9 -9L9 9M9 -9L-9 9"/></g></svg>'
            f'<figcaption>{bi("Where it was fought", "Lle’r ymladdwyd hi")} · <a href="battles.html#b-{b["id"]}">{bi("All the battles on the map", "Yr holl frwydrau ar y map")} →</a></figcaption></figure>')


def _glance(b, place, ev):
    """The facts at the top, as long-read fact rows ("|| left | right")."""
    WIN = g["RP"].WIN
    vs = ", ".join(BT.AGAINST[v][0] for v in b["vs"])
    vs_cy = ", ".join(BT.AGAINST[v][1] for v in b["vs"])
    en = [f"|| When | {b['dEn']}"]
    cy = [f"|| Pryd | {b['dCy']}"]
    if place:
        en.append(f"|| Where | {place['en']}")
        cy.append(f"|| Ble | {place['cy']}")
    en += [f"|| Who fought | {b['sEn']}", f"|| Against | {vs}", f"|| How it ended | {WIN[b['win']][0]}"]
    cy += [f"|| Pwy a ymladdodd | {b['sCy']}", f"|| Yn erbyn | {vs_cy}", f"|| Sut y daeth i ben | {WIN[b['win']][1]}"]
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


def battle_page(b, have):
    bi_, section, hero, page = g["bi"], g["section"], g["hero"], g["page"]
    ERA, SITE, EVID, WIN = g["ERA"], g["SITE"], g["EVID"], g["RP"].WIN
    age = age_of(b)
    era = ERA[age]
    i = POS[b["id"]]
    prev_b, next_b = (ROWS[i - 1] if i > 0 else None), (ROWS[i + 1] if i + 1 < len(ROWS) else None)
    place, ev, people = place_of(b), _event(b), people_of(b)
    long = BL.LONG.get(b["id"])
    h = href(b["id"])

    meta = [f'<span>{bi(b["dEn"], b["dCy"])}</span>', f'<a href="era-{age}.html">{bi(era["en"], era["cy"])}</a>',
            f'<span class="bt-k bt-{b["win"]}">{bi(*WIN[b["win"]])}</span>', EVID.tag(evidence_kind(b), bi)]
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
    if people:
        main += section(f'<div class="people">{"".join(g["plaque"](p) for p in people)}</div>', "The people", "Y bobl")
    RP = g["RP"]
    RP._titles()
    more = [s for s in b["see"] if not s.startswith(("person-", "place-" if place else "person-")) and s != f"battles.html#b-{b['id']}"]
    chips = RP.link_chips(more, have)
    if chips:
        chips = _LINK.sub(lambda m: href(m.group(1)) if m.group(1) in SLUG else m.group(0), chips)
        main += section(chips, "Read more on this site", "Darllen mwy ar y wefan hon")
    near = ROWS[max(0, i - 2):i] + ROWS[i + 1:i + 3]
    main += section(_link_list([(href(x["id"]), x["en"], x["cy"], x["dEn"], x["dCy"], None) for x in near]), "Battles before and after", "Brwydrau cyn ac wedyn")
    pager = ((f'<a class="btn" href="{href(prev_b["id"])}">← <span class="m-dates">{bi(prev_b["dEn"], prev_b["dCy"])}</span> {bi(prev_b["en"], prev_b["cy"])}</a>' if prev_b else f'<a class="btn" href="battles.html">← {bi_("All the battles", "Yr holl frwydrau")}</a>')
             + (f'<a class="btn solid" href="{href(next_b["id"])}"><span class="m-dates">{bi(next_b["dEn"], next_b["dCy"])}</span> {bi(next_b["en"], next_b["cy"])} →</a>' if next_b else f'<a class="btn solid" href="battles.html">{bi_("All the battles", "Yr holl frwydrau")} →</a>'))
    main += section(f'<div class="pager">{pager}</div>')

    name = b["en"] if b["dEn"].split(" ·")[0] in b["en"] else f'{b["en"]} ({b["dEn"].split(" ·")[0]})'
    title = f"{name}: battle · History of Wales"
    desc = f'{b["sEn"]}. {b["tEn"]}'
    if long:
        desc = next(a for a in long["en"] if not a.startswith(("## ", "!! ", "> ", "|| ")))
    ld = {"@context": "https://schema.org", "@type": "Article", "headline": name, "alternativeHeadline": b["cy"], "description": b["tEn"],
          "inLanguage": ["en", "cy"], "about": {"@type": "Event", "name": b["en"]}}
    if b["geo"]:
        ld["about"]["location"] = {"@type": "Place", "geo": {"@type": "GeoCoordinates", "latitude": b["geo"][0], "longitude": b["geo"][1]}}
    return page(h, title, desc, main, era=age, ld=ld, active="reference.html", track=f"battle:{b['id']}")


def pages(have):
    have = set(have) | {href(b["id"]) for b in BT.BATTLES}
    return {href(b["id"]): battle_page(b, have) for b in BT.BATTLES}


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


def for_place(pl):
    """The battles fought at or near a place (named in the battle's links, or within about 3 km)."""
    out = []
    for b in ROWS:
        if b["id"] not in NOT_SITE and f'place-{pl["id"]}.html' in b["see"]:
            out.append(b)
        elif b["geo"]:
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
