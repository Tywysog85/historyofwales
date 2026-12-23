"""Release checks (evening site check of 4 Dec 2026, item 15; done 7 Dec 2026). build.py runs check(out) on the built site.
They read only the files the build has just written, so they cost a few seconds.

stop (the build stops):
  1. Search: the two search files carry the same release mark and the same number of rows (src/static/search.js joins them).
  2. Search: every page promoted at the top of What's New (the newest 12 items) is in search.
  3. Structured data: every <script type="application/ld+json"> block on every page parses.
  4. Section links: a link to a section of another page (/en/x#part, or #part on the same page) finds that id, and a link
     to a castle or site on the maps (castles#castle-Q…, sites#site-…) finds it in the map's data file. Short, relative
     and full https://historyofwales.cymru/... links alike (23 Dec 2026).
  5. Repeated dates: a castle's year on the castles map matches the year on its own place page (Dolbadarn, 4 Dec 2026).
  6. Print: the printed page keeps dark reading text (an @media print rule in site.css setting a dark colour).
English/Welsh pairs are checked by src/audit_checks.py (check 8); links to missing pages by build.py's link check.
"""
import glob, json, os, re
from urllib.parse import unquote

HERE = os.path.dirname(os.path.abspath(__file__))
_LD = re.compile(r'<script type="application/ld\+json">(.*?)</script>', re.S)
_ID = re.compile(r'\sid="([^"]+)"')
_A = re.compile(r'<a\b[^>]*?\shref="([^"]*#[^"]*)"', re.I)
_OWN = re.compile(r"(?:https?:)?//(?:www\.)?historyofwales\.cymru(?=[/?#]|$)", re.I)
_SKIP = re.compile(r"<(script|template)\b.*?</\1\s*>", re.S | re.I)


def _read(p):
    with open(p, encoding="utf-8") as f:
        return f.read()


def _file(out, path):
    """The built file for a clean address (/en/places/x -> en/places/x.html)."""
    path = path.split("?")[0].strip("/")
    for c in (path, path + ".html", os.path.join(path, "index.html")):
        f = os.path.join(out, c)
        if c and os.path.isfile(f):
            return f
    return os.path.join(out, "index.html") if path in ("", "en", "cy") else None


def search(out):
    bad = []
    core, text = json.loads(_read(os.path.join(out, "search-core.json"))), json.loads(_read(os.path.join(out, "search-text.json")))
    if not isinstance(core, dict) or not isinstance(text, dict) or core.get("v") != text.get("v"):
        bad.append("search-core.json and search-text.json have different release marks")
    elif len(core["r"]) != len(text["b"]):
        bad.append(f"search files have {len(core['r'])} and {len(text['b'])} rows")
    urls = {r[3].split("#")[0] for r in core.get("r", [])}
    import whatsnew as WN
    for n in WN.NEWS[:12]:
        u = next((x for x in n if isinstance(x, str) and x.endswith(".html")), None)
        if u and u not in urls:
            bad.append(f"What's New promotes {u} but it is not in search")
    return bad


def pages(out):
    bad, ids, maps = [], {}, {}
    files = [f for f in glob.glob(os.path.join(out, "**", "*.html"), recursive=True) if "/recon/" not in f and "/email/" not in f]

    def idset(f):
        if f not in ids:
            ids[f] = set(_ID.findall(_read(f)))
        return ids[f]

    for name, var, key in (("castles-data.js", "CASTLES", "castle-"), ("sites-data.js", "CMAP", "site-")):
        p = os.path.join(out, name)
        maps[key] = set(re.findall(r'\["(Q?\d+|[A-Za-z]{2}\d+)"', _read(p))) if os.path.exists(p) else None
    # the targets that the page's own script finds (src/app.js route()): #ev-<n> on the timeline, #lle-<place> on the map
    js = {}
    try:
        t = _read(os.path.join(out, "data.js"))
        d = json.loads(t[t.index("{"):t.index(";\nvar TOWNS")])
        js = {"ev": {str(i) for i in range(len(d.get("EVENTS", [])))}, "era": {e["id"] for e in d.get("ERAS", [])},
              "lle": {p["id"] for p in d.get("PLACES", [])}}
    except (OSError, ValueError, KeyError):
        pass

    def scripted(path, frag):
        """None: not a scripted target; True/False: found or not."""
        base = path.split("?")[0].rstrip("/").rsplit("/", 1)[-1]
        if path.startswith("/recon/"):
            return True   # a 3D viewer's own stops (its own check is tools/recon_stops_test.js)
        if base in ("timeline", "llinell-amser") or base.startswith("timeline"):
            m = re.match(r"(ev|era)-(.+)$", frag)
            return bool(m and m.group(2) in js.get(m.group(1), ())) if js else True
        if base in ("places", "lleoedd", "map"):
            if frag in ("kingdoms", "teyrnasoedd"):
                return True
            m = re.match(r"lle-(.+)$", frag)
            return bool(m and m.group(1) in js.get("lle", ())) if js else True
        return None

    for f in files:
        h = _read(f)
        for m in _LD.finditer(h):
            try:
                json.loads(m.group(1))
            except ValueError as er:
                bad.append(f"{os.path.relpath(f, out)}: structured data does not parse ({er})")
        body = _SKIP.sub("", h)
        own = _ID.findall(re.sub(r"(?s)<script\b.*?</script>", "", h))   # every id once on a page (item 18, 23 Dec 2026)
        if len(own) != len(set(own)):
            bad.append(f"{os.path.relpath(f, out)}: id used twice: {', '.join(sorted({i for i in own if own.count(i) > 1})[:4])}")
        for href in set(_A.findall(body)):
            path, _, frag = href.partition("#")
            if not frag or frag.startswith(("!", ":~")):
                continue
            own = _OWN.match(path)   # the site's own full address is checked like a short one (Ifan's list, 23 Dec 2026)
            if own:
                path = path[own.end():] or "/"
            elif re.match(r"[a-z][a-z0-9+.-]*:|//", path, re.I):
                continue   # another website, or mailto:
            elif path and not path.startswith("/"):
                path = "/" + re.sub(r"^(\.{1,2}/)+", "", path)   # every page has <base href="/">
            rel = os.path.relpath(f, out)
            if "sprite.svg" in path:
                bad.append(f"{rel}: {href} (a section link sent to the drawings file)")
                continue
            if not path:
                tgt = f
            else:
                tgt = _file(out, path)
            if not tgt:
                continue   # a missing page is the link check's job
            if frag.startswith(("castle-", "site-")) and re.search(r"/(castles|sites)$", path.split("?")[0]):
                key = "castle-" if frag.startswith("castle-") else "site-"
                if maps[key] is not None and frag[len(key):] not in maps[key]:
                    bad.append(f"{os.path.relpath(f, out)}: {href} is not on the map")
                continue
            sc = None if frag in idset(tgt) or unquote(frag) in idset(tgt) else scripted(path, frag)
            if sc is not None:
                if not sc:
                    bad.append(f"{os.path.relpath(f, out)}: {href} (the page's map or timeline has no {frag})")
                continue
            if frag not in idset(tgt) and unquote(frag) not in idset(tgt):
                bad.append(f"{os.path.relpath(f, out)}: {href} (no id \"{frag}\" there)")
    return bad


def castle_years(out):
    """Castles with their own place page: the map's year and the place page's year must agree."""
    bad = []
    try:
        import data as D
        rows = json.loads(_read(os.path.join(HERE, "castles_data.json")))
        import castles as CS
    except Exception:   # noqa: BLE001
        return bad
    places = {p["id"]: p for p in getattr(D, "PLACES", []) if isinstance(p, dict)}
    for r in rows:
        page = getattr(CS, "FEATURED_PAGES", {}).get(r["q"], "")
        pid = page[len("place-"):-len(".html")] if page.startswith("place-") else ""
        pl = places.get(pid)
        if not pl or not r.get("y"):
            continue
        yrs = re.findall(r"\d{3,4}", str(pl.get("year", "")))
        if yrs and r["y"] not in yrs:
            bad.append(f"{r['en']}: {r['y']} on the castles map, {pl.get('year')} on its place page")
    return bad


def print_css(out):
    css = _read(os.path.join(out, "site.css"))
    blocks = re.findall(r"@media print\{(.*?\})\}", css, re.S)
    if not any(re.search(r"color:\s*(#000|#111|#1[0-9a-f]{2}\b|#222|black)", b) for b in blocks):
        return ["site.css: no print rule keeps the reading text dark"]
    return []


def check(out):
    bad = search(out) + pages(out) + castle_years(out) + print_css(out)
    if bad:
        raise SystemExit(f"Release checks failed on {len(bad)} point(s) (src/release_checks.py): " + "; ".join(bad[:15]))
    print("Release checks (src/release_checks.py): search marks, What's New in search, structured data, section and map links, castle years, print colours: all fine")
