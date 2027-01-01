"""A history page for every town and village: town-<slug>.html (Ifan, 14 November 2026).

The towns themselves (names, meaning, a one-line history, links, map position) are in src/ref_towns.py and
src/towns_more.py; the fuller story of each is in src/town_long.py. A town gets its own page once it has a story there;
until then it is only a card on towns.html.

Each page gathers what the site already knows about the place, by distance from the town: historic places with pages of
their own, castles from the castles map, battles, timeline events that name the town, people born or living there, and
the nearest other towns. The name box (What the name means) comes from src/namemeaning.py: hand-checked word by word,
or decoded only where the decoder explains every letter.

build.py calls setup(globals()) once, then pages() for the HTML and search_items() for search.json.
"""
import math
import re

import data as D
import town_long as TL
import town_wiki as TWW
import namemeaning as NM
from treiglo import yn_lle

g = {}  # build.py's helpers (bi, e, page, hero, section ...), filled by setup()
ROWS = []   # every town on towns.html (refpages.town_rows)
BY_ID = {}  # "town-aberystwyth" -> row


def setup(build_globals):
    g.update(build_globals)
    ROWS[:] = g["RP"].town_rows()
    BY_ID.clear()
    BY_ID.update({r["id"]: r for r in ROWS})
    unknown = set(TL.LONG) - set(BY_ID)
    assert not unknown, f"src/town_long.py: no such town in towns.html: {sorted(unknown)}"
    # each town page's picture (src/pictures.py): its own photo, else the photo of a historic place in or by the town
    PX = g["PX"]
    for r in pages_rows():
        path = r["id"] + ".html"
        if path in PX.PAGE:
            continue
        own = TL.PICS.get(r["id"])
        if own:
            PX.PAGE[path] = own
            continue
        for d, p in near_places(r, 6):
            if ("place-" + p["id"]) in g["GP"].GALLERY:
                PX.PAGE[path] = "g:place-" + p["id"]
                break


def has_page(tid):
    return tid in TL.LONG


def pages_rows():
    return [r for r in ROWS if has_page(r["id"])]


def href(r):
    return r["id"] + ".html"


def km(lat1, lon1, lat2, lon2):
    return math.hypot((lat1 - lat2) * 111.2, (lon1 - lon2) * 111.2 * math.cos(math.radians((lat1 + lat2) / 2)))


def near_places(r, within):
    out = [(km(r["lat"], r["lon"], p["lat"], p["lon"]), p) for p in D.PLACES if p.get("lat") is not None]
    return sorted([x for x in out if x[0] <= within], key=lambda x: x[0])


def _when(c):
    """" · c. 1110": the castle's own date from the castles map, as its record there says it (src/castles.py), else the date in
    the data file (Wiston read 1050 here and c. 1110 on the map; outside audit, 22 Dec 2026, T003)."""
    import castles as CS
    own = CS.C.get(c["q"])
    d = own[3] if own else c.get("y")
    return " · " + g["bi"](d, g["castle_date_cy"](d)) if d else ""


def near_castles(r, within, places):
    """Castles from the castles map (src/castles_data.json) near the town, leaving out any that have a place page shown already."""
    out = []
    for c in g["CASTLES"]:
        d = km(r["lat"], r["lon"], c["lat"], c["lon"])
        if d > within:
            continue
        if any(km(c["lat"], c["lon"], p["lat"], p["lon"]) < 0.6 for _, p in places):
            continue
        out.append((d, c))
    return sorted(out, key=lambda x: x[0])


def near_battles(r, within):
    out = []
    for b in g["RP"].BT.BATTLES:
        if not b.get("geo"):
            continue
        d = km(r["lat"], r["lon"], b["geo"][0], b["geo"][1])
        if d <= within:
            out.append((d, b))
    return sorted(out, key=lambda x: x[0])


def _names(r):
    """The names the town is known by, for finding it in other text: English, Welsh and any extra forms in src/town_long.py."""
    # a name with its county in brackets ("Newport (Pembrokeshire)") is shared with another town: the bare English name
    # would pull in the other town's people and events (W. H. Davies of Newport, Gwent, on Trefdraeth, 28 Nov 2026)
    ns = ({r["en"]} if "(" not in r["en"] else set()) | {r["cy"]} | set(TL.ALSO.get(r["id"], ()))
    return [n for n in ns if len(n) > 3]


def _named(text, names):
    # not inside a longer place name: "Clydach" in "Clydach Vale" is another place (outside review, 28 Nov 2026)
    return any(re.search(r"(?<![\w’'-])" + re.escape(n) + r"(?![\w-])(?!\s+[A-Z])", text) for n in names)


def town_events(r):
    """Timeline events that name the town, or whose place is in the town (1 mile)."""
    names = _names(r)
    place_ids = {p["id"] for d, p in near_places(r, 2)}
    out = []
    for ev in D.EVENTS:
        if ev[10] in place_ids or _named(ev[5] + ". " + ev[7], names):
            out.append(ev)
    return out


BORN_RE = r"\b(?:born|grew up|brought up|raised)\b[^.;]{0,40}?\b(?:in|at)\s+"


def town_people(r):
    """People of the town: those listed in src/town_long.py, then anyone whose short life says they were born there."""
    slugs = list(TL.PEOPLE.get(r["id"], [])) + [h[7:-5] for h in r["see"] if h.startswith("person-") and h.endswith(".html")]
    out = []
    for s in slugs:
        if s in g["PERSON"] and g["PERSON"][s] not in out:
            out.append(g["PERSON"][s])
    names = _names(r)
    pat = re.compile(BORN_RE + "(?:" + "|".join(re.escape(n) for n in sorted(names, key=len, reverse=True)) + r")(?![\w-])(?!\s+[A-Z])")   # "born in Clydach Vale" is not Clydach
    for p in D.PEOPLE:
        if p in out:
            continue
        long_en = (g["L"].PEOPLE_LONG.get(p[0]) or D.PEOPLE_EXTRA_LONG.get(p[0]) or ([], []))[0]
        if pat.search(p[7]) or any(pat.search(x) for x in long_en[:2]):
            out.append(p)
    return out[:12]


def _dist(d):
    return _km(d) if d >= 1.5 else bi("in the town", "yn y dref")


def bi(en, cy, *a, **k):
    return g["bi"](en, cy, *a, **k)


def e(s):
    return g["e"](s)


def town_page(r, i, rows):
    section, hero, page = g["section"], g["hero"], g["page"]
    SITE = g["SITE"]
    tid, la, la_cy = r["id"], r["la"], r["laCy"]
    rec = TL.LONG[tid]
    era = rec.get("era", "medieval")
    two = r["en"] != r["cy"]
    en_name = r["en"].replace(" (Pembrokeshire)", "")
    crumbs = (f'<a href="index.html">{SITE}</a> / <a href="towns.html">{bi("Towns and villages", "Trefi a phentrefi")}</a> / '
              f'<a href="towns.html#tw-{g["RP"].slug(la)}">{bi(la, la_cy)}</a>')
    h_en = f"{en_name} · {r['cy']}" if two else en_name
    h_cy = f"{r['cy']} · {en_name}" if two else r["cy"]
    # the Welsh name keeps its Welsh form in the English heading (the place-name rule would swap "Cei Connah" back to English)
    top = hero(era, crumbs, "castle", la, la_cy, f"{en_name} · @@CYNAME@@" if two else en_name, h_cy, r["hEn"], r["hCy"])
    top = top.replace("@@CYNAME@@", f'<span class="keep-place" lang="cy">{e(r["cy"])}</span>', 1)

    osm = f'https://www.openstreetmap.org/?mlat={r["lat"]:.4f}&mlon={r["lon"]:.4f}#map=13/{r["lat"]:.4f}/{r["lon"]:.4f}'
    meta = (f'<div class="person-meta"><a href="towns.html#tw-{g["RP"].slug(la)}">{bi(la, la_cy)}</a>'
            + (f'<span>{bi("In Welsh", "Yn Gymraeg")}: <b lang="cy">{e(r["cy"])}</b></span>' if two else "")
            + f'<span>{r["lat"]:.3f}° N, {abs(r["lon"]):.3f}° W</span><a href="{osm}" target="_blank" rel="noopener">{bi("Open in a map", "Agor mewn map")} ↗</a></div>')

    # the name: the meaning in words, then its words one by one, hand-checked or fully decoded (src/namemeaning.py)
    # a name written out by hand for this town ("Newport (Pembrokeshire)", which is not the Newport of the decoder) wins
    names = [r["cy"]] + ([r["en"] if r["en"] in NM.PARTS else en_name] if two and not _english_only(r) else [])
    name_box = NM.box(r["cy"], r["mEn"], r["mCy"], bi, names)

    # a fuller story (rich=True) uses the long-read format: "## heading", "|| label | value", "> quote | who" and [[cite:key]]
    # ready-made picture boxes a town page may borrow with "!! key" (the Epynt pony photos, src/epynt.py)
    import epynt as _EP
    _figs = {k: v for k, v in _EP.FIGS.items() if isinstance(v, str)}
    _figs.update(TL.FIGS)   # a town's own picture boxes (src/town_brynamman.py)
    body = g["prose_bi"](rec["en"], rec["cy"], cls="story", figs=_figs) if rec.get("rich") or any(a.startswith("!! ") for a in rec["en"]) else g["paras"](rec["en"], rec["cy"])
    chips = g["RP"].link_chips(r["see"], g["HAVE"]) if r["see"] else ""
    main = top + section(meta + name_box + body + chips + _map(r), top=True)
    # Ifan's own 3D reconstructions near the town (src/recon3d.py), e.g. Caerphilly Castle on the Caerphilly page
    in3d = g["R3D"].near_cards(r["lat"], r["lon"], g["PLACE"], bi, g["e"])
    if in3d:
        main += section(in3d, "Nearby, in 3D", "Gerllaw, mewn 3D")
    then_now = g["TN"].place_block(None, page=href(r))  # an old picture beside today's (src/thennow.py)
    if then_now:
        main += section(then_now, "Then and now", "Ddoe a heddiw")

    places = near_places(r, 16)[:8]
    if places:
        tiles = "".join(_place_tile(d, p) for d, p in places)
        main += section(f'<div class="era-places">{tiles}</div>', "Historic places nearby", "Lleoedd hanesyddol gerllaw")
    castles = near_castles(r, 10, places)[:8]
    if castles:
        main += section('<ul class="tn-list">' + "".join(
            f'<li><a href="castles.html#castle-{c["q"]}"><b>{bi(c["en"], c["cy"] or c["en"])}</b><small>{_dist(d)}{_when(c)}</small></a></li>'
            for d, c in castles) + "</ul>", "Castles nearby", "Cestyll gerllaw")

    ppl = town_people(r)
    if ppl:
        main += section(f'<div class="people">{"".join(g["plaque"](p) for p in ppl)}</div>', f"People of {en_name}", f"Pobl {r['cy']}")

    evs = town_events(r)
    if evs:
        main += section(f'<ol class="era-events">{"".join(g["event_li"](ev) for ev in evs[:12])}</ol>', "On the timeline", "Ar y llinell amser")

    bts = near_battles(r, 12)[:6]
    if bts:
        main += section('<ul class="tn-list">' + "".join(
            f'<li><a href="battles.html#b-{b["id"]}"><b>{bi(b["en"], b["cy"])}</b><small>{e(str(b["year"]) if b["year"] > 0 else str(-b["year"]) + " BC")} · {_dist(d)}</small></a></li>'
            for d, b in bts) + "</ul>", "Battles fought nearby", "Brwydrau gerllaw")

    nxt = sorted([x for x in rows if x is not r], key=lambda x: km(r["lat"], r["lon"], x["lat"], x["lon"]))[:6]
    if nxt:
        main += section('<ul class="tn-list">' + "".join(
            f'<li><a href="{href(x)}"><b>{bi(x["en"].replace(" (Pembrokeshire)", ""), x["cy"])}</b><small>{_km(km(r["lat"], r["lon"], x["lat"], x["lon"]))}</small></a></li>'
            for x in nxt) + "</ul>", "Towns nearby", "Trefi gerllaw")

    share = f'<p class="share no-print"><button type="button" class="btn" data-copy="{href(r)}">{bi("Copy link to share", "Copïo dolen i’w rhannu")}</button></p>'
    # an old book printed in full that belongs to this town: its button sits under the title (library.top_btn, page())
    main += section(share + g["further"](f"town:{tid}", TWW.wiki(r["en"]))
                    + f'<div class="pager"><a class="btn" href="towns.html">← {bi("All towns and villages", "Pob tref a phentref")}</a>'
                    + f'<a class="btn solid" href="towns.html#tw-{g["RP"].slug(la)}">{bi(f"More in {la}", f"Mwy {yn_lle(la_cy)}")} →</a></div>')

    title = f"{en_name} ({r['cy']}): history and name" if two else f"{en_name}: history and name"
    # the town's own story first, so the search result says something only this town can (titles sweep, 23 Nov 2026)
    desc = r["hEn"].rstrip() + f" The history of {en_name}" + (f" ({r['cy']})" if two else "") + f", {la}: what the name means and the places nearby."
    tCy = (f"{r['cy']} ({en_name}): hanes a’r enw" if two else f"{r['cy']}: hanes a’r enw") + " · Hanes Cymru"
    ld = {"@context": "https://schema.org", "@type": "Place", "name": en_name, "alternateName": r["cy"], "description": r["hEn"],
          "geo": {"@type": "GeoCoordinates", "latitude": r["lat"], "longitude": r["lon"]},
          "containedInPlace": {"@type": "AdministrativeArea", "name": la}, "sameAs": g["WIKI"] + TWW.wiki(r["en"])}
    return page(href(r), f"{title} · History of Wales", desc, main, era=era, ld=ld, og_type="place", active="reference.html",
                track=f"town:{tid[5:]}", extra=g["TN_JS"] if then_now else "", cy=(tCy, None))


def _english_only(r):
    """True when the English name is simply the Welsh one spelt the English way (Conway), so it adds nothing to decode."""
    return False


def _place_tile(d, p):
    return (f'<a href="place-{p["id"]}.html" data-era="{p["era"]}">{g["tile_pic"](g["card_pic"](f"place-{p['id']}.html"), p["ill"])}'
            f'<span><b>{bi(p["en"], p["cy"])}</b><span>{_dist(d)} · {bi(p["year"], g["date_cy"](p["year"]))}</span></span></a>')


def _map(r):
    """A small map of Wales with the town marked, linking to the towns map."""
    x, y = g["RP"].wales_xy(r["lat"], r["lon"])
    return (f'<a class="tn-map" href="towns.html#{r["id"]}" aria-label="{e(r["en"])}: on the map of towns‖{e(r["cy"])}: ar fap y trefi">'
            f'<svg viewBox="-20 -20 640 711" aria-hidden="true"><path class="land" d="{g["geo"]["outline"]}"/>'
            f'<circle class="h" cx="{x:.1f}" cy="{y:.1f}" r="26"/><circle class="d" cx="{x:.1f}" cy="{y:.1f}" r="9"/></svg>'
            f'<span>{bi("On the map of towns", "Ar fap y trefi")} →</span></a>')


# ---------- around here: joining places, events and towns up (Ifan, 17 Nov 2026: navigation idea 3) ----------
def near_towns(lat, lon, within=12, n=4):
    """The town pages nearest a spot, nearest first."""
    out = sorted(((km(lat, lon, r["lat"], r["lon"]), r) for r in pages_rows()), key=lambda x: x[0])
    return [x for x in out if x[0] <= within][:n]


def named_towns(text, n=4):
    """Town pages whose name (English, Welsh or another form) appears in a piece of text."""
    return [r for r in pages_rows() if _named(text, _names(r))][:n]


def _km(d):
    """A distance given in km, shown in miles (the site always uses miles)."""
    m = d * 0.621371
    if m < 1:
        return bi("under a mile", "llai na milltir")
    v = f"{m:.0f}"
    return bi(f"{v} mile" if v == "1" else f"{v} miles", f"{v} filltir" if v in ("1", "2") else f"{v} milltir")


def town_items(rows):
    """Town cards: (distance or None, town row)."""
    return '<ul class="tn-list">' + "".join(
        f'<li><a href="{href(r)}"><b>{bi(r["en"].replace(" (Pembrokeshire)", ""), r["cy"])}</b>'
        f'<small>{bi(r["la"], r["laCy"])}{"" if d is None else " · " + (_km(d) if d >= 1.5 else bi("right here", "yma"))}</small></a></li>'
        for d, r in rows) + "</ul>"


def mini_map(lat, lon, link, en, cy):
    """A small map of Wales with one spot marked."""
    x, y = g["RP"].wales_xy(lat, lon)
    return (f'<a class="tn-map" href="{link}">'
            f'<svg viewBox="-20 -20 640 711" aria-hidden="true"><path class="land" d="{g["geo"]["outline"]}"/>'
            f'<circle class="h" cx="{x:.1f}" cy="{y:.1f}" r="26"/><circle class="d" cx="{x:.1f}" cy="{y:.1f}" r="9"/></svg>'
            f'<span>{bi(en, cy)} →</span></a>')


def around(lat, lon, place=None, map_link=None, skip=()):
    """For a historic place or an event: the town pages nearest, castles and battles nearby, and a small map.
    skip: ids of battles the page already lists under "Battles fought here"."""
    spot = {"lat": lat, "lon": lon}
    out = ""
    towns = near_towns(lat, lon)
    if towns:
        out += f'<h3 class="sub-h">{bi("Towns nearby", "Trefi gerllaw")}</h3>' + town_items(towns)
    castles = near_castles(spot, 10, [(0, place)] if place else [])[:6]
    if castles:
        out += (f'<h3 class="sub-h">{bi("Castles nearby", "Cestyll gerllaw")}</h3><ul class="tn-list">' + "".join(
            f'<li><a href="castles.html#castle-{c["q"]}"><b>{bi(c["en"], c["cy"] or c["en"])}</b><small>{_km(d)}{_when(c)}</small></a></li>'
            for d, c in castles) + "</ul>")
    bts = [x for x in near_battles(spot, 12) if x[1]["id"] not in skip][:4]
    if bts:
        out += (f'<h3 class="sub-h">{bi("Battles fought nearby", "Brwydrau gerllaw")}</h3><ul class="tn-list">' + "".join(
            f'<li><a href="battles.html#b-{b["id"]}"><b>{bi(b["en"], b["cy"])}</b><small>{e(str(b["year"]) if b["year"] > 0 else str(-b["year"]) + " BC")} · {_km(d)}</small></a></li>'
            for d, b in bts) + "</ul>")
    if map_link:
        out += mini_map(lat, lon, map_link, "On this site’s map", "Ar fap y wefan hon")
    return f'<div class="around">{out}</div>' if out else ""


def pages(have=()):
    g["RP"]._titles()  # the names of the pages a town links to (src/refpages.py)
    g["HAVE"] = set(have) | {href(r) for r in pages_rows()} | set(g["RP"].PAGE_NAMES)
    rows = pages_rows()
    return {href(r): town_page(r, i, rows) for i, r in enumerate(rows)}


def search_items():
    return [dict(k="town", t=r["cy"], c=r["cy"], u=href(r), y=[r["en"].replace(" (Pembrokeshire)", "") if r["en"] != r["cy"] else r["la"], r["laCy"]],
                 b=[r["mEn"][:1].upper() + r["mEn"][1:] + ". " + r["hEn"], r["mCy"][:1].upper() + r["mCy"][1:] + ". " + r["hCy"]], e="saints", a=r["en"]) for r in pages_rows()]


CSS = """
.tn-name{background:var(--slate);border:1px solid var(--line);border-radius:16px;padding:1.1rem 1.2rem;margin:0 0 1.4rem;max-width:50rem}
.tn-name .eyebrow{margin:0 0 .35rem}
.tn-mean{font-size:1.08rem;margin:0 0 .6rem}
.tn-mean b{font-family:var(--f-display);font-weight:600}
.tn-parts:empty{display:none}
.tn-n{font:600 .82rem var(--f-ui,inherit);letter-spacing:.06em;text-transform:uppercase;color:var(--muted);margin:.7rem 0 .3rem}
.tn-more{margin:.7rem 0 0;font-size:.92rem}
.tn-list{list-style:none;padding:0;margin:0;display:grid;gap:.5rem;grid-template-columns:repeat(auto-fill,minmax(min(100%,240px),1fr))}
.tn-list a{display:grid;gap:.15rem;padding:.75rem 1rem;border:1px solid var(--line);border-radius:14px;background:var(--card);color:inherit;text-decoration:none;height:100%;box-sizing:border-box;min-height:44px}
.tn-list a:hover,.tn-list a:focus-visible{border-color:color-mix(in srgb,var(--gold) 55%,var(--line))}
.tn-list small{color:var(--muted);font-size:.88rem}
.around .sub-h{margin:1.8rem 0 .7rem;font-size:1.15rem}.era-places+.around{margin-top:1.8rem}.around .sub-h:first-child{margin-top:0}
.tn-map{display:flex;align-items:center;gap:1rem;max-width:22rem;margin:1.4rem 0 0;color:inherit;text-decoration:none}
.tn-map svg{width:7.5rem;height:auto;flex:none}
.tn-map .land{fill:color-mix(in srgb,var(--gold) 14%,var(--slate));stroke:color-mix(in srgb,var(--gold) 45%,var(--line));stroke-width:2}
.tn-map .h{fill:color-mix(in srgb,var(--red,#c8102e) 30%,transparent)}
.tn-map .d{fill:var(--red,#c8102e);stroke:#fff;stroke-width:3}
.tn-map span{font-weight:600}
.tn-map:hover span,.tn-map:focus-visible span{text-decoration:underline}
"""
