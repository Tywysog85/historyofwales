"""A page of its own for every event on the timeline: event-<slug>.html.

build.py calls setup(globals()) once, then pages() for the HTML and search_items() for search.json.
SLUG[i] is the page name of D.EVENTS[i]; the timeline (app.js, via DATA["EVS"]), the era pages and the person and place pages
link to it through event_li().

Each page gathers what the site already knows about the event: the date, the age, the place, the people named in it,
battles and documents of the same year, long reads that tell it, the events just before and after, and where to read further.
The big moments (key events) also get a longer telling from src/events_more.py.
"""
import os
import re
import unicodedata

import data as D
import events_more as EM
import event_long as EL
import evidence as EVID

g = {}  # build.py's helpers (bi, e, page, hero, section ...), filled by setup()

MONTHS = [("January", "Ionawr"), ("February", "Chwefror"), ("March", "Mawrth"), ("April", "Ebrill"), ("May", "Mai"), ("June", "Mehefin"),
          ("July", "Gorffennaf"), ("August", "Awst"), ("September", "Medi"), ("October", "Hydref"), ("November", "Tachwedd"), ("December", "Rhagfyr")]


def _slugify(s):
    s = unicodedata.normalize("NFKD", s.replace("’", "").replace("'", "")).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")[:70].strip("-")


# An event whose title was changed keeps its old page name, so links from outside still work.
KEEP_SLUG = {"The great copper lode at Parys": "copper-at-parys-mountain-1768"}

# A ground or building that has no place page of its own: shown under "Where it happened", with the towns, castles and
# map around it (Ifan, 21 November 2026: the 1953 win was at Cardiff Arms Park, not the Principality Stadium).
ARMS_PARK = ("Cardiff Arms Park", "Parc yr Arfau, Caerdydd", 51.4794, -3.1846,
             "The old ground on the bank of the Taff in the heart of Cardiff, home of Welsh rugby from the 1880s until the national stadium was built beside it in 1999.",
             "Yr hen faes ar lan afon Taf yng nghanol Caerdydd, cartref rygbi Cymru o’r 1880au nes codi’r stadiwm cenedlaethol wrth ei ochr yn 1999.")
VENUE = {"Wales beat the All Blacks": ARMS_PARK, "Wales beat the All Blacks, 1953": ARMS_PARK}

# Events that belong together: each page links to the others (Ifan, 21 November 2026: Wales's wins over the All Blacks).
SET_OF = [("Wales’s wins over the All Blacks", "Buddugoliaethau Cymru dros y Crysau Duon",
           ["Wales beat the All Blacks", "Wales beat the All Blacks, 1953", "Wales beat the All Blacks, 2026"])]


# A dated moment that is told in full on a bigger event page has no short page of its own: its link opens that page
# (Ifan, 21 November 2026: every new page at least ten minutes). Title -> the slug of the page that tells it.
from overseas import FOLD as _OV_FOLD, FOLD_AT as _OV_AT  # the dates of Y Wladfa (src/overseas.py) -> the Y Wladfa story
FOLD = dict(_OV_FOLD)


# The permanent register of event addresses (Ifan's list, 22 Dec 2026, item 30): src/event_addresses.tsv, one line an event:
#   address <tab> year <tab> English title
# An address in the register belongs to its event for ever: a new event never takes it, even with the same title (before
# this, adding an earlier "Battle of X" gave it the older page's address). The same address is used in English and Cymraeg.
#   - A new event gets a free address and the build adds its line (commit the file with the work).
#   - A title or a year put right: change the title or year on the event's line here too, and the address stays.
#   - A page taken off or folded into another: change its line to  address <tab> - <tab> retired: why  (and forward the old
#     address in src/static/_redirects); the address is never given to another event.
ADDRESSES = os.path.join(os.path.dirname(os.path.abspath(__file__)), "event_addresses.tsv")


def read_addresses(path=None):
    """[(address, year, title)] from the register; a retired address has year "-"."""
    with open(path or ADDRESSES, encoding="utf-8") as fh:
        rows = [ln.rstrip("\r\n").split("\t") for ln in fh if ln.strip() and not ln.startswith("#")]
    bad = [r for r in rows if len(r) != 3]
    if bad:
        raise SystemExit(f"src/event_addresses.tsv: each line is address, year, title with tabs between: {bad[:3]}")
    return list(dict.fromkeys(tuple(r) for r in rows))   # two branches can both have added the same line


def assign_addresses(events, rows, fold=()):
    """(address of each event, new register lines). Stops when a registered event is missing or an address has two events."""
    by_slug, by_event = {}, {}
    for slug, year, title in rows:
        if slug in by_slug and by_slug[slug] != (year, title):
            raise SystemExit(f"src/event_addresses.tsv: the address {slug} has two events: {by_slug[slug]} and {(year, title)}")
        by_slug[slug] = (year, title)
        if year != "-":
            if by_event.get((year, title), slug) != slug:
                raise SystemExit(f"src/event_addresses.tsv: {title} ({year}) has two addresses: {by_event[(year, title)]} and {slug}")
            by_event[(year, title)] = slug
    used, out, new = set(by_slug), [], []
    for ev in events:
        if ev[5] in fold:
            out.append(fold[ev[5]])
            continue
        slug = by_event.pop((str(ev[1]), ev[5]), None)
        if not slug:
            base = s = KEEP_SLUG.get(ev[5]) or _slugify(ev[5]) or "event"
            if s in used:
                s = f"{base}-{abs(ev[1])}{'bc' if ev[1] < 0 else ''}"
            n = 2
            while s in used:
                s = f"{base}-{n}"
                n += 1
            slug = s
            new.append((slug, str(ev[1]), ev[5]))
        used.add(slug)
        out.append(slug)
    if by_event:
        raise SystemExit("EVENT ADDRESSES (src/event_addresses.tsv): these pages have an address but no event with that title and "
                         "year. If a title or year was put right, change it on the line in the register too; if the page was taken "
                         "off, mark the line retired (see src/eventpages.py):\n"
                         + "\n".join(f"  {s}: {t} ({y})" for (y, t), s in by_event.items())
                         + ("\nNew events without an address: " + "; ".join(f"{t} ({y})" for _, y, t in new) if new else ""))
    return out, new


def save_addresses():
    """Adds the new events' lines to the register (called at the end of a passing build)."""
    if NEW_ADDRESSES:
        with open(ADDRESSES, "a", encoding="utf-8", newline="\n") as fh:
            fh.writelines("\t".join(r) + "\n" for r in NEW_ADDRESSES)
        print(f"Event addresses: {len(NEW_ADDRESSES)} new line(s) in src/event_addresses.tsv, commit it: " + ", ".join(r[0] for r in NEW_ADDRESSES))


SLUG, NEW_ADDRESSES = assign_addresses(D.EVENTS, read_addresses(), FOLD)
INDEX = {ev: i for i, ev in enumerate(D.EVENTS)}
# A folded moment opens at its own part of the bigger page: index -> the id of that part's heading
ANCHOR = {i: _slugify(_OV_AT[ev[5]]) for i, ev in enumerate(D.EVENTS) if ev[5] in FOLD and ev[5] in _OV_AT}


def href(ev):
    i = INDEX[ev]
    return f"event-{SLUG[i]}.html" + (f"#{ANCHOR[i]}" if i in ANCHOR else "")


def setup(build_globals):
    g.update(build_globals)


def bi(en, cy, *a, **k):
    return g["bi"](en, cy, *a, **k)


def e(s):
    return g["e"](s)


def date_label(ev, cy=False):
    """'20 September 1486' when the day is known, else the year label used on the timeline."""
    yl = g["year_label"](ev, cy)
    if ev[4] and ev[1] > 0 and not ev[2]:
        m, d = int(ev[4][:2]), int(ev[4][3:])
        return f"{d} {MONTHS[m - 1][1 if cy else 0]} {yl}"
    return yl


def _people(ev):
    text = ev[5] + " " + ev[7]
    out = [p for p in D.PEOPLE if re.search(r"(?<!\w)" + re.escape(p[3]) + r"(?!\w)", text)]  # whole names only: Henry V is not Henry VII
    if "Dewi" in text:
        out += [p for p in D.PEOPLE if p[0] == "dewi-sant" and p not in out]
    return out[:6]


def _battles(ev):
    BT = g["RP"].BT
    t = ev[5].lower()
    # a battle that shares a name only counts if it is of the same time (outside review, 29 Nov 2026: the 1883
    # Cardiff and Bangor colleges page offered the Cardiff battle of 1404)
    def near(b):
        return isinstance(b.get("year"), int) and isinstance(ev[1], int) and abs(b["year"] - ev[1]) <= 25
    return [b for b in BT.BATTLES if b["year"] == ev[1] or (len(b["en"]) > 6 and near(b) and re.search(r"\b" + re.escape(b["en"].lower().replace("battle of ", "")) + r"\b", t))][:4]


def _docs(ev):
    DC = g["RP"].DC
    return [d for d in DC.DOCS if d["year"] == ev[1]][:3]


def _link_list(items):
    return '<ul class="ev-rel">' + "".join(f'<li><a href="{h}">{g["see_pic"]([h])}<b>{bi(en, cy)}</b>{f"<small>{bi(sen, scy)}</small>" if sen else ""}</a></li>' for h, en, cy, sen, scy in items) + "</ul>"


def _md(ev):
    """'MM-DD' when the event's day is known (as date_label shows it), else None."""
    return ev[4] if ev[4] and ev[1] and not ev[2] else None


def _step_order():
    """D.EVENTS in the order the Earlier and Later links step through them: the timeline's order, except that within one
    year the events whose day is known are put in date order, in the places those dated events hold (undated ones stay put).
    Evening audit, 14 Dec 2026: 24 links on 22 pages pointed the wrong way (Cardiff's first dock, 1839; Mametz Wood and Lloyd
    George, 1916; Epynt, 1940; Gwynfor Evans and Aberfan, 1966; Abergele and Caernarfon, 1969)."""
    order, n = list(range(len(D.EVENTS))), len(D.EVENTS)
    a = 0
    while a < n:
        b = a
        while b < n and D.EVENTS[b][1] == D.EVENTS[a][1]:
            b += 1
        dated = [j for j in range(a, b) if _md(D.EVENTS[j])]
        for slot, j in zip(dated, sorted(dated, key=lambda j: (_md(D.EVENTS[j]), j))):
            order[slot] = j
        a = b
    return order


STEP_ORDER = _step_order()
STEP_POS = {j: k for k, j in enumerate(STEP_ORDER)}


def check_steps():
    """Build check (evening audit, 14 Dec 2026, I2): an Earlier link never points forward in time and a Later link never
    back, counting the day when both events have one. Returns the problems found."""
    out = []
    for k in range(1, len(STEP_ORDER)):
        p, c = D.EVENTS[STEP_ORDER[k - 1]], D.EVENTS[STEP_ORDER[k]]
        if not (isinstance(p[1], int) and isinstance(c[1], int)):
            continue
        if p[1] > c[1] or (p[1] == c[1] and _md(p) and _md(c) and _md(p) > _md(c)):
            out.append(f"{p[5]} ({p[1]} {_md(p) or ''}) comes before {c[5]} ({c[1]} {_md(c) or ''})")
    return out


def _steps(prev_e, next_e):
    """The bar at the top of an event page: the event before and the event after, with their dates."""
    def one(ev, cls, en, cy):
        if not ev:
            return f'<a class="ev-step {cls}" href="timeline.html"><small>{bi(en, cy)}</small><b>{bi("The timeline", "Y llinell amser")}</b></a>'
        return (f'<a class="ev-step {cls}" href="{href(ev)}"><small>{bi(en, cy)} · {bi(date_label(ev), date_label(ev, True))}</small>'
                f'<b>{bi(ev[5], ev[6])}</b></a>')
    return ('<nav class="ev-steps no-print" aria-label="Earlier and later events‖Digwyddiadau cynt a diweddarach">'
            + one(prev_e, "is-prev", "← Earlier", "← Cynt") + one(next_e, "is-next", "Later →", "Wedyn →") + "</nav>")


def event_page(i, ev):
    bi_, section, hero, page = g["bi"], g["section"], g["hero"], g["page"]
    ERA, ERA_ART, SITE = g["ERA"], g["ERA_ART"], g["SITE"]
    eid = ev[0]
    era = ERA[eid]
    slug = SLUG[i]
    place = next((p for p in D.PLACES if p["id"] == ev[10]), None) if ev[10] else None
    people = _people(ev)

    # the date line: date, age, on this day, the place, the source
    meta = [f'<span>{bi(date_label(ev), date_label(ev, True))}</span>', f'<a href="era-{eid}.html">{bi(era["en"], era["cy"])}</a>']
    if ev[4]:
        m, d = int(ev[4][:2]), int(ev[4][3:])
        meta.append(f'<a href="onthisday-{MONTHS[m - 1][0].lower()}.html#d-{ev[4]}">{bi(f"On this day: {d} {MONTHS[m - 1][0]}", f"Ar y dydd hwn: {d} {MONTHS[m - 1][1]}")}</a>')
    if place:
        meta.append(f'<a href="place-{place["id"]}.html">{bi(place["en"], place["cy"])}</a>')
    meta.append(f'<a href="timeline.html#ev-{i}">{bi("On the timeline", "Ar y llinell amser")}</a>')
    if ev[0] in EVID.EARLY:  # how we know (src/evidence.py)
        meta.append(EVID.tag(EVID.event_kind(ev), bi, EVID.event_src(ev)))
    top = '<div class="person-meta">' + "".join(meta) + "</div>"
    # step through time: the event just before and just after, at the top of the page (Ifan, 17 Nov 2026: navigation idea 2)
    # in date order to the day within a year (evening audit, 14 Dec 2026: Cardiff's first dock pointed back to November 1839)
    k = STEP_POS[i]
    prev_e, next_e = (D.EVENTS[STEP_ORDER[k - 1]] if k > 0 else None), (D.EVENTS[STEP_ORDER[k + 1]] if k + 1 < len(STEP_ORDER) else None)
    top = _steps(prev_e, next_e) + top

    # a picture: the place's photo, else the first person's
    fig = ""
    if place and g["PH"].PLACE_PHOTOS.get(place["id"]):
        fig = g["photo_fig"](g["PH"].PLACE_PHOTOS.get(place["id"]), "", "place-" + place["id"])
    else:
        for p in people:
            if g["PH"].PERSON_PHOTOS.get(p[0]):
                fig = g["photo_fig"](g["PH"].PERSON_PHOTOS.get(p[0]), "portrait", "person-" + p[0])
                break

    more = EM.MORE.get(ev[5])
    body = g["paras"](more[0], more[1]) if more else ""
    long = EL.LONG.get(ev[5])
    if long:  # the full telling (src/event_long_*.py), laid out like a long read
        topk = long.get("top") or next(iter(long.get("figs") or {}), None)  # the picture at the top of the page is not shown twice
        x = dict(id=slug, pEn=[a for a in long["en"] if a != f"!! {topk}"], pCy=[a for a in long["cy"] if a != f"!! {topk}"],
                 figs=long.get("figs") or {}, mins=EL.minutes(long))
        ids = g["head_ids"](x)
        body = (f'<p class="byline ev-mins"><span>{x["mins"]} {bi("minute read", "munud o ddarllen")}</span></p>'
                + g["story_toc"](x, ids, ("On this page", "Ar y dudalen hon")) + g["story_body"](x, ids))
    share = f'<p class="share no-print"><button type="button" class="btn" data-copy="event-{slug}.html">{bi_("Copy link to share", "Copïo dolen i’w rhannu")}</button></p>'
    main = (hero(eid, f'<a href="index.html">{SITE}</a> / <a href="timeline.html">{bi_("Timeline", "Llinell amser")}</a> / <a href="era-{eid}.html">{bi_(era["en"], era["cy"])}</a>',
                 era["ill"], date_label(ev), date_label(ev, True), ev[5], ev[6], ev[7], ev[8], art=ERA_ART[eid])
            + (section(top + fig + body + g["further"](f"event:{slug}", ev[11], ev[10]) + share, top=True) if not long else
               f'<section class="article ev-long"><div class="wrap narrow">{top}{body}{g["further"](f"event:{slug}", ev[11], ev[10])}{share}</div></section>'))

    # long reads that tell this story
    sl = g["story_links"]("events", ev[5])
    if sl:
        main += section(_link_list([(f"story-{x['id']}.html", x["en"], x["cy"], x["sumEn"], x["sumCy"]) for x in sl]), "Read the long read", "Darllen yr erthygl")
    TOWNP = g["TOWNP"]
    if place:  # the place, then the towns, castles and battles around it (Ifan, 17 Nov 2026: join places up)
        main += section(f'<div class="era-places">{g["place_tile"](place)}</div>' + TOWNP.around(place["lat"], place["lon"], place, f"map.html#lle-{place['id']}"),
                        "Where it happened", "Lle digwyddodd")
    elif ev[5] in VENUE:
        v = VENUE[ev[5]]
        main += section(f'<div class="venue"><p><b>{bi(v[0], v[1])}</b> {bi(v[4], v[5])}</p></div>' + TOWNP.around(v[2], v[3], None, "map.html"),
                        "Where it happened", "Lle digwyddodd")
    else:
        towns = TOWNP.named_towns(ev[5] + " " + ev[7])
        if towns:
            main += section(TOWNP.town_items([(None, r) for r in towns]), "Towns in this story", "Trefi yn y stori hon")
    if people:
        main += section(f'<div class="people">{"".join(g["plaque"](p) for p in people)}</div>', "The people", "Y bobl")
    rel = [(f"battles.html#b-{b['id']}", b["en"], b["cy"], b["dEn"], b["dCy"]) for b in _battles(ev)]
    rel += [(f"documents.html#doc-{d['id']}", d["en"], d["cy"], d["dEn"], d["dCy"]) for d in _docs(ev)]
    if rel:
        main += section(_link_list(rel), "Battles and documents of the time", "Brwydrau a dogfennau’r cyfnod")

    for set_en, set_cy, titles in SET_OF:
        if ev[5] in titles:
            others = [(j, x) for j, x in enumerate(D.EVENTS) if x[5] in titles and x[5] != ev[5]]
            main += section(_link_list([(href(x), x[5], x[6], x[7], x[8]) for j, x in others]), set_en, set_cy)

    # just before and just after, on the timeline
    near = D.EVENTS[max(0, i - 2):i] + D.EVENTS[i + 1:i + 3]
    main += section(f'<ol class="era-events">{"".join(g["event_li"](x) for x in near)}</ol>', "Before and after", "Cyn ac wedyn")
    pager = ((f'<a class="btn" href="{href(prev_e)}">← <span class="m-dates">{bi(date_label(prev_e), date_label(prev_e, True))}</span> {bi(prev_e[5], prev_e[6])}</a>' if prev_e else f'<a class="btn" href="timeline.html">← {bi_("The timeline", "Y llinell amser")}</a>')
             + (f'<a class="btn solid" href="{href(next_e)}"><span class="m-dates">{bi(date_label(next_e), date_label(next_e, True))}</span> {bi(next_e[5], next_e[6])} →</a>' if next_e else f'<a class="btn solid" href="timeline.html">{bi_("The timeline", "Y llinell amser")} →</a>'))
    main += section(f'<div class="pager">{pager}</div>')

    yr = g["year_label"](ev)
    head = ev[5] if yr in ev[5] else f"{ev[5]} ({yr})"   # "Wales beat the All Blacks, 1953" already has its year
    title = f"{head} · History of Wales"
    desc = ev[7] if not more else ev[7] + " " + more[0][0]
    if long:
        desc = ev[7] + " " + next(a for a in long["en"] if not a.startswith(("## ", "!! ", "> ", "|| ")))
    ld = {"@context": "https://schema.org", "@type": "Article", "headline": head, "alternativeHeadline": ev[6], "description": ev[7],
          "inLanguage": ["en", "cy"], "about": {"@type": "Thing", "name": ev[5]}}
    if ev[11]:
        ld["about"]["sameAs"] = g["WIKI"] + ev[11]
    return page(f"event-{slug}.html", title, desc, main, era=eid, ld=ld, track=f"event:{slug}")


def pages():
    return {f"event-{SLUG[i]}.html": event_page(i, ev) for i, ev in enumerate(D.EVENTS) if ev[5] not in FOLD}


def search_items():
    yl = g["year_label"]
    return [dict(k="event", t=ev[5], c=ev[6], u=f"event-{SLUG[i]}.html", y=[yl(ev), yl(ev, True)], b=[ev[7], ev[8]], e=ev[0]) for i, ev in enumerate(D.EVENTS) if ev[5] not in FOLD]


CSS = """
.ev-rel { list-style: none; padding: 0; margin: 0; display: grid; gap: .6rem; grid-template-columns: repeat(auto-fill, minmax(min(100%, 280px), 1fr)) }
.ev-rel a { display: grid; gap: .25rem; padding: 1rem 1.1rem; border: 1px solid var(--line); border-radius: 16px; background: var(--card); color: inherit; text-decoration: none; height: 100% }
.ev-rel a:hover, .ev-rel a:focus-visible { border-color: color-mix(in srgb, var(--gold) 55%, var(--line)) }
.ev-rel small { color: var(--muted); font-size: .9rem; line-height: 1.45 }
.era-events .links .src.full { font-weight: 600 }
"""
