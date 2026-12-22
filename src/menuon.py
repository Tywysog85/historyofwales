"""The Menu shows the reader where they are (Ifan, 24 Nov 2026): on every page, English and Welsh, the Menu's
big-list item for the page's section turns red, and so does the page's own link (or its section's list page)
in the menu groups. Run once over every page before the English/Welsh split, on the build's old page names
(person-x.html, court-aber.html...), so it still holds when routes.py moves pages to new addresses (/en/3d/...).

To put a new kind of page under a section, add its name or prefix to BIG below.
"""
import re

import routes as ROUTES

# big-list item (the Menu's first column) -> page names or prefixes ("person-") that belong to it
BIG = {
    "index.html": ["index.html"],
    "wales-in-10.html": ["wales-in-10"],
    "topics.html": ["topics", "topic-"],
    "index.html#chapters": ["era-", "ages", "age-", "kings-chart"],
    "timeline.html": ["timeline", "event-", "onthisday", "today.html", "whatsnew"],
    "library.html": ["library", "text-", "texts", "manuscripts", "documents", "myvyrian", "lib-", "further-reading", "online-sources",
                     "literature", "poem-", "poems", "poets", "poet-", "books", "book-", "author", "writers", "bard", "triads"],
    "stories.html": ["stories", "story-", "long-read", "laws-of-wales"],
    "people.html": ["people", "person-", "kings", "saints", "sport", "family-", "princes", "figure-"],
    # Places in the big list is explore-places.html since the Menu changed; map.html and the sites pages sit under it (review list 3, no. 30)
    "explore-places.html": ["explore-places", "map.html", "maps", "place-", "places", "town-", "towns", "court-", "courts", "3d", "castle", "battle", "visit",
                            "trail", "llys-", "then-and-now", "welsh-overseas", "dams-and-reservoirs", "monuments", "royal-palaces", "museums", "ride-",
                            "kingdom", "region-", "sites", "site-", "monument"],
    "legends.html": ["legend", "mabinogi", "arthur"],
    "welsh.html": ["welsh.html", "welsh-", "names", "name-", "language", "placenames"],
    "play.html": ["play", "quiz", "daily", "map-game", "pairs", "game-", "journey", "hero.html", "weekly-quiz"],
}
# longest prefix wins, so "map-game" (Play) beats "map" and "welsh-overseas" (Places) beats "welsh-"
_PREFIXES = sorted(((p, big) for big, ps in BIG.items() for p in ps), key=lambda x: -len(x[0]))


def big_for(name):
    """The big-list item a page belongs to, or None (About, picture credits...)."""
    n = name[3:] if name.startswith("cy/") else name
    for p, big in _PREFIXES:
        if n == p or n.startswith(p):
            return big
    return None


def _list_page(name):
    """The section's own list page from routes.SECTIONS (person-x.html -> people.html)."""
    pre = name.split("-", 1)[0]
    sec = ROUTES.SECTIONS.get(pre)
    return f"{sec[2]}.html" if sec and sec[2] and "-" in name else None


_MENU = re.compile(r'(<div class="menu" id="menu"[\s\S]*?</nav>)')
_A = re.compile(r'<a href="([^"]+)"( class=on aria-current=page)?')


def mark(name, text):
    """Turn on the Menu items for this page: one item in the big list (its section) and one link in the groups
    (the page itself, or if it has no link of its own, its section's list page). Any older marks from nav(active=...)
    are cleared first, so a page never shows two red links (24 Nov 2026: Browse showed Look it up too)."""
    if not isinstance(text, str) or not name.endswith(".html") or 'id="menu"' not in text:
        return text
    m = _MENU.search(text)
    if not m:
        return text
    block = (m.group(1).replace(" class=on aria-current=page", "").replace(" class=on aria-current=true", "")
             .replace(" aria-current=page", "").replace(" aria-current=true", ""))
    n = name[3:] if name.startswith("cy/") else name
    big = big_for(name)
    cut = block.find('<div class="menu-side">')
    head, side = (block[:cut], block[cut:]) if cut >= 0 else (block, "")
    links = {h for h, _ in _A.findall(side)}
    own = n if n in links else _list_page(n) if _list_page(n) in links else None
    done = []

    def on_big(a):
        h = a.group(1)
        # aria-current=page only on the page's own link; its section is marked "true" (still red)
        return f'<a href="{h}" class=on aria-current=page' if h == n else f'<a href="{h}" class=on aria-current=true' if h == big else a.group(0)

    def on_side(a):
        h = a.group(1)
        if h != own or done:
            return a.group(0)
        done.append(h)
        return f'<a href="{h}" class=on aria-current={"page" if h == n else "true"}'
    head = _A.sub(on_big, head)
    side = _A.sub(on_side, side)
    # the phone bar's Ages and Timeline too
    side = re.sub(r'<a class="tb" href="([^"]+)">', lambda a: f'<a class="tb" href="{a.group(1)}" aria-current={"page" if a.group(1) == n else "true"}>' if a.group(1) in (n, big) else a.group(0), side)
    return text[:m.start()] + head + side + text[m.end():]
