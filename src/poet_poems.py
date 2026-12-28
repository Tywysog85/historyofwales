"""'Read his poems': a box near the top of every poet's person page, listing each of his poems on the site.

Ifan (19 November 2026): "I can['t] find his poems" on Taliesin's page. The poems were on the site (their own pages,
the lists on texts.html and the books in the library) but nothing on the poet's own page pointed to them. build.py
calls box(slug) for every person page; a poet listed in POETS gets the box, everyone else gets "".

Each poet takes his poems from the lists in src/welshtexts_poems.py (WT.POEMS, "every poem of the old books") or
src/welshtexts.py (WT.GROUPS), matched by a word in the English title when a list holds several poets, and from the
books in the library (src/library.py). A poem whose only home is the poet's own page links to the library instead.
"""
import welshtexts as WT
import library as LIB

_POEMS = {g["id"]: g for g in WT.POEMS}
_GROUPS = {g["id"]: g for g in WT.GROUPS}

# slug: dict(lists=[(source, list id, word in the English title or None, (heading en, heading cy) or None)],
#            lib=[(library book id, [chapter ids] or None for the whole book)], self=library page for poems with no page)
_FAB = "four-ancient-books"
POETS = {
    "taliesin": dict(lists=[("poems", "taliesin", None, ("The poems of the Book of Taliesin", "Cerddi Llyfr Taliesin")),
                            ("poems", "taliesin-more", None, ("Taliesin in other books", "Taliesin mewn llyfrau eraill"))],
                     lib=[(_FAB, ["4", "5", "6"])], self=f"library-{_FAB}.html"),
    "aneirin": dict(lists=[("poems", "aneirin", None, None)], lib=[(_FAB, ["3"])], self=f"library-{_FAB}.html"),
    "myrddin": dict(lists=[("poems", "myrddin", None, None)], lib=[(_FAB, ["1", "7"])], self=f"library-{_FAB}.html"),
    "llywarch-hen": dict(lists=[("poems", "llywarch", None, None)], lib=[(_FAB, ["8"])], self=f"library-{_FAB}.html"),
    "meilyr-brydydd": dict(lists=[("poems", "meilyr-gwalchmai", "Meilyr:", None)]),
    "gwalchmai-ap-meilyr": dict(lists=[("poems", "meilyr-gwalchmai", "Gwalchmai:", None)]),
    "dafydd-benfras": dict(lists=[("poems", "dafydd-benfras", None, None)]),
    "sion-cent": dict(lists=[("groups", "cywyddwyr", "Siôn Cent", None)]),
    "cynddelw": dict(lists=[("poems", "cynddelw", None, None)]),
    "prydydd-y-moch": dict(lists=[("poems", "prydydd-moch", None, None)]),
    "owain-cyfeiliog": dict(lists=[("poems", "princes-twelfth", ("Owain Cyfeiliog:", "Hirlas"), None)]),
    "hywel-ab-owain": dict(lists=[("poems", "princes-twelfth", "Hywel ab Owain", None)]),
    "gruffudd-ab-yr-ynad-coch": dict(lists=[("poems", "hywel-foel-gruffudd", "Gruffudd ab yr Ynad Coch", None)]),
    "dafydd-ap-gwilym": dict(lists=[("groups", "cywyddwyr", "Dafydd ap Gwilym and", None)],
                             lib=[("barddoniaeth-dafydd-ab-gwilym", None)]),
    "iolo-goch": dict(lists=[("groups", "cywyddwyr", "Iolo Goch", None)]),
    "lewys-glyn-cothi": dict(lists=[("groups", "cywyddwyr", "Lewys Glyn Cothi", None)]),
    "dafydd-ab-edmwnd": dict(lists=[("groups", "cywyddwyr", "Dafydd ab Edmwnd", None)]),
    "dafydd-nanmor": dict(lists=[("groups", "cywyddwyr", "Dafydd Nanmor", None)]),
    "guto-r-glyn": dict(lists=[("groups", "cywyddwyr", "Guto’r Glyn", None)]),
    "goronwy-owen": dict(lists=[("groups", "later-poets", "Goronwy Owen", None)]),
    "pantycelyn": dict(lists=[("groups", "later-poets", "Pantycelyn", None)]),
    "ann-griffiths": dict(lists=[("groups", "later-poets", "Ann Griffiths", None)]),
    "edmwnd-prys": dict(lists=[("groups", "cywyddwyr", "Edmwnd Prys", None)]),
    "huw-morys": dict(lists=[("groups", "later-poets", "Huw Morys", None)]),
    "twm-or-nant": dict(lists=[("groups", "later-poets", "Twm o’r Nant", None)]),
    "ceiriog": dict(lists=[("groups", "later-poets", "Ceiriog", None)]),
    "islwyn": dict(lists=[("groups", "later-poets", "Islwyn", None)]),
    "henry-vaughan": dict(lists=[("groups", "later-poets", "Henry Vaughan", None)]),
    "george-herbert": dict(lists=[("groups", "later-poets", "George Herbert", None)]),
    "edward-thomas": dict(lists=[("groups", "later-poets", "Edward Thomas", None)]),
    "w-h-davies": dict(lists=[("groups", "later-poets", "W. H. Davies", None)]),
    "hedd-wyn": dict(lists=[("groups", "later-poets", "Hedd Wyn", None)]),
    "t-gwynn-jones": dict(lists=[("groups", "later-poets", "T. Gwynn Jones", None)]),
    "john-morris-jones": dict(lists=[("groups", "later-poets", "John Morris-Jones", None)]),
    "tudur-aled": dict(lists=[("groups", "cywyddwyr", "Tudur Aled", None)]),
    "iolo-morganwg": dict(lists=[("groups", "iolo", "Poems", None)], lib=[("iolo-poems-1794", None)]),
}

SHE = {"ann-griffiths"}  # women poets: "Read her poems", "Darllen ei cherddi"


def _head(slug, bi):
    return bi("Read her poems", "Darllen ei cherddi") if slug in SHE else bi("Read his poems", "Darllen ei gerddi")


SHOW = 12  # longer lists show this many, the rest behind "Show all"


def _href(page):
    p, _, frag = page.partition("#")
    return f"{p}.html" + (f"#{frag}" if frag else "")


def lists_for(slug):
    """[(heading en, heading cy, 'every poem' anchor or None, [(href, en, cy)])] for a poet."""
    spec, me, out = POETS.get(slug), f"person-{slug}", []
    if not spec:
        return out
    for src, gid, word, head in spec["lists"]:
        g = (_POEMS if src == "poems" else _GROUPS)[gid]
        seen, items = set(), []
        for en, cy, page in g["items"]:
            if not page or (word and not any(w in en for w in ((word,) if isinstance(word, str) else word))):
                continue
            href = spec.get("self") if page.split("#")[0] == me else _href(page)
            if not href or (href, en) in seen:
                continue
            seen.add((href, en))
            items.append((href, en, cy))
        if items:
            h = head or ((g["en"], g["cy"]) if not word else (("Her poems", "Ei cherddi") if slug in SHE else ("His poems", "Ei gerddi")))
            out.append((h[0], h[1], f"texts.html#poems-{gid}" if src == "poems" else None, items))
    return out


def lib_buttons(slug, bi):
    out = []
    for bid, chs in POETS.get(slug, {}).get("lib", []):
        b = LIB.BY_ID[bid]
        if not chs:
            out.append(f'<a class="btn solid" href="library-{bid}.html">{bi("Read them in full in the library: " + b["en"], "Darllen y cyfan yn y llyfrgell: " + b["cy"])} →</a>')
            continue
        for c in b["chapters"]:
            if c["id"] in chs:
                out.append(f'<a class="btn" href="{LIB.ch_href(b, c)}">{bi("In full: " + c["en"], "Yn llawn: " + c["cy"])} →</a>')
    return out


def box(slug, bi, e):
    ls = lists_for(slug)
    if not ls:
        return ""
    n = sum(len(x[3]) for x in ls)
    parts = []
    for hen, hcy, every, items in ls:
        lis = [f'<li><a href="{h}">{bi(en, cy)}</a></li>' for h, en, cy in items]
        lst = f'<ol class="pp-list">{"".join(lis[:SHOW])}</ol>'
        if len(lis) > SHOW:
            lst += (f'<details class="pp-more"><summary>{bi(f"Show all {len(lis)}", f"Dangos y {len(lis)} i gyd")}</summary>'
                    f'<ol class="pp-list" start="{SHOW + 1}">{"".join(lis[SHOW:])}</ol></details>')
        more = f' <a class="pp-every" href="{every}">{bi("on one list", "ar un rhestr")} →</a>' if every else ""
        parts.append(f'<h3>{bi(hen, hcy)}{more}</h3>{lst}')
    libs = lib_buttons(slug, bi)
    word_en = "poem" if n == 1 else "poems"
    return (f'<div class="poet-poems" id="his-poems"><h2>{_head(slug, bi)}</h2>'
            f'<p class="pp-intro">{bi(f"{n} {word_en} on this site. Each one opens the page that gives it.", f"{n} o gerddi ar y wefan hon. Mae pob un yn agor y dudalen sy’n ei rhoi.")}</p>'
            + (f'<p class="l-links">{" ".join(libs)}</p>' if libs else "")
            + "".join(parts) + "</div>")


def jump(slug, bi):
    """A button in the top strip of the page that goes straight down to the box."""
    return f'<a class="btn solid" href="#his-poems">{_head(slug, bi)} ↓</a>' if lists_for(slug) else ""
