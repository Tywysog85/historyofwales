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
    "index.html#chapters": ["era-", "ages", "age-", "kings-chart"],
    "timeline.html": ["timeline", "event-", "onthisday", "wales-in-10", "today.html", "whatsnew"],
    "library.html": ["library", "text-", "texts", "manuscripts", "documents", "myvyrian", "lib-", "further-reading", "online-sources"],
    "literature.html": ["literature", "poem-", "poems", "poets", "poet-", "books", "book-", "author", "writers", "bard", "triads"],
    "stories.html": ["stories", "story-", "topic-", "topics", "long-read"],
    "people.html": ["people", "person-", "kings", "saints", "family-", "princes", "figure-"],
    "map.html": ["map.html", "maps", "place-", "places", "town-", "towns", "court-", "courts", "3d", "castle", "battle", "visit",
                 "trail", "llys-", "then-and-now", "welsh-overseas", "ride-", "kingdom", "region-"],
    "sites.html": ["sites", "site-", "monument"],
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
    """Turn on the Menu items for this page."""
    if not isinstance(text, str) or not name.endswith(".html") or 'id="menu"' not in text:
        return text
    on = {name}
    big = big_for(name)
    if big:
        on.add(big)
    lp = _list_page(name)
    if lp:
        on.add(lp)
    m = _MENU.search(text)
    if not m:
        return text

    def one(a):
        h, has = a.group(1), a.group(2)
        if has or h not in on:
            return a.group(0)
        return f'<a href="{h}" class=on aria-current=page'
    block = _A.sub(one, m.group(1))
    # the phone bar's Ages and Timeline too
    block = re.sub(r'<a class="tb" href="([^"]+)">', lambda a: f'<a class="tb" href="{a.group(1)}" aria-current=page>' if a.group(1) in on else a.group(0), block)
    return text[:m.start()] + block + text[m.end():]
