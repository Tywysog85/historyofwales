"""Shared names: a link whose person or place name belongs to more than one page or place (Ifan, 7 Dec 2026).

Outside reviews found links to the wrong one of two people or places with the same name (David Jones the drover and
David Jones the painter; Talgarth the town and Tafarn Talgarth at Cynghordy; Llandeilo and Llandeilo'r Fan).
build.py runs check() on the built site. A link is "shared" when, on an English page:
  1. it goes to a person, place or town page whose name (without brackets, dates, "St", "The") is also the name of
     another such page (two pages called "David Jones"), or
  2. the words just around the link make a longer name that is another page or a name in LONGER below
     ("Tafarn <a>Talgarth</a>", "<a>Llandeilo</a>'r Fan").

Every shared link must be confirmed by the writer: add a line "<page> <link address>" to src/shared_names_ok.txt once
you have checked that the link goes to the right one (or take the link out). Links that were already on the site when
the check began are in src/shared_names_known.txt: they only warn, and the nightly recheck confirms them (moves them to
shared_names_ok.txt) or fixes them. Any NEW shared link stops the build until it is confirmed.

Since 23 Dec 2026 (Ifan's list):
  - Cymraeg pages are checked too. A Cymraeg link passes by itself when the page's English twin has the same link
    confirmed at least as many times; only a link the English page does not have needs its own line.
  - A line counts uses: "<page> <address> x2" confirms two links to that address on that page, a line with no number
    confirms one. A third link to it later stops the build, because it may mean somebody else.
  - A place and a town of one name count as the same place only when they are within SAME_MILES of each other.
"""
import collections, html, math, os, re, unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
OK = os.path.join(HERE, "shared_names_ok.txt")
KNOWN = os.path.join(HERE, "shared_names_known.txt")
KINDS = {"en": ("people", "places", "towns"), "cy": ("pobl", "lleoedd", "trefi")}
SAME_MILES = 6

# Longer names that hold a shorter page name but are somewhere else, and have no page of their own. Add one whenever
# a link turns up that went to the short name's page by mistake.
LONGER = [
    "John David Jones", "Coetan Arthur", "Goetan Arthur", "Choetan Arthur", "Port Arthur", "Tafarn Talgarth", "Llandeilo'r Fan", "Llandeilo Graban", "Llandeilo Abercywyn", "Llandeilo Ferwallt",
    "Llandeilo Tal-y-bont", "Llanfihangel Abergwesyn", "Llanfihangel Nant Bran", "Llanfihangel Talyllyn",
    "Llanddewi Abergwesyn", "Llanfair-ym-Muallt", "Merthyr Cynog", "Llanafan Fawr", "Llanafan Fechan",
]


def _norm(t):
    t = html.unescape(re.sub(r"<[^>]+>", "", t or ""))
    t = re.sub(r"\([^)]*\)", " ", t)
    t = re.split(r"[:–—]| - ", t)[0]
    t = unicodedata.normalize("NFD", t.replace("’", "'"))
    t = "".join(c for c in t if not unicodedata.combining(c)).lower()
    t = re.sub(r"\b(c\.\s*)?\d{3,4}\b.*$", " ", t)
    t = re.sub(r"^(the|st|saint|sant|santes)\.?\s+", "", t.strip())
    return re.sub(r"\s+", " ", t).strip(" .'")


def _read(p):
    try:
        return open(p, encoding="utf-8").read()
    except OSError:
        return ""


def _lines(p):
    return {l.strip() for l in _read(p).splitlines() if l.strip() and not l.startswith("#")}


def pages(site, lang="en"):
    """address -> name for every person, place and town page in one language."""
    out = {}
    for k in KINDS[lang]:
        d = os.path.join(site, lang, k)
        if not os.path.isdir(d):
            continue
        for f in os.listdir(d):
            if not f.endswith(".html") or f == "index.html":
                continue
            m = re.search(r"<h1[^>]*>(.*?)</h1>", _read(os.path.join(d, f)), re.S)
            if m:
                out[f"/{lang}/{k}/{f[:-5]}"] = _norm(m.group(1))
    return out


def _spots():
    """slug -> (lat, lon) of the places, and name -> (lat, lon) of the towns; empty when the data cannot be read."""
    try:
        import data as D
        import towns as T
        return ({p["id"]: (p["lat"], p["lon"]) for p in D.PLACES if p.get("lat")},
                {_norm(n): (t[2], t[3]) for t in T.TOWNS for n in t[:2]})
    except Exception:   # noqa: BLE001
        return {}, {}


def _miles(a, b):
    x = math.radians(b[1] - a[1]) * math.cos(math.radians((a[0] + b[0]) / 2))
    return 3959 * math.hypot(x, math.radians(b[0] - a[0]))


def find(site, lang="en"):
    """[(page, address, why)], one for every shared link in the running text."""
    names = pages(site, lang)
    by = {}
    for a, n in names.items():
        if n:
            by.setdefault(n, set()).add(a)
    spots, tspots = _spots()
    _people, plk, twk = KINDS[lang]

    # A place page and a town page of the same name are the same place: either link is right (unless the maps put them
    # far apart). Two people, or two places of the same kind (Castell Coch near Cardiff and Castell Coch at
    # Ystradfellte), are not.
    def _clash(n, s):
        kinds = sorted((a.split("/")[2], a) for a in s)
        if len(s) == 2 and sorted(k for k, _a in kinds) == sorted((plk, twk)):
            p = spots.get(next(a for k, a in kinds if k == plk).rsplit("/", 1)[1])
            t = tspots.get(n)
            return bool(p and t and _miles(p, t) > SAME_MILES)
        return len(s) > 1
    same = {a for n, s in by.items() if _clash(n, s) for a in s}
    longer = {_norm(x) for x in LONGER} | set(by)
    link = re.compile(r'<a\b[^>]*href="(/%s/(?:%s)/[^"#?]+)"[^>]*>(.*?)</a>' % (lang, "|".join(KINDS[lang])), re.S)
    hits = []
    for dirpath, _d, files in os.walk(os.path.join(site, lang)):
        for f in files:
            if not f.endswith(".html"):
                continue
            p = os.path.join(dirpath, f)
            rel = os.path.relpath(p, site).replace(os.sep, "/")
            s = _read(p)
            body = s.split("<main", 1)[-1].split("</main>", 1)[0]
            # only links in running text (paragraphs): lists, cards and the A–Z name the page in full
            body = " ".join(re.findall(r"<p\b.*?</p>", body, re.S))
            for m in link.finditer(body):
                href, txt = m.group(1), m.group(2)
                if "/" + rel[:-5] == href:
                    continue
                why = ""
                if href in same:
                    why = f"{len(by[names[href]])} pages are called '{names[href]}'"
                else:
                    t = _norm(txt)
                    if not t or len(t) < 4:
                        continue
                    before = _norm(re.sub(r"<[^>]+>", " ", body[max(0, m.start() - 40):m.start()]).split(".")[-1])
                    after = html.unescape(re.sub(r"<[^>]+>", " ", body[m.end():m.end() + 30])).replace("’", "'")
                    bw = before.split()
                    cands = [" ".join(bw[-i:] + [t]) for i in (1, 2) if len(bw) >= i]
                    aw = re.match(r"('r\b|-[\w-]+|\s+[A-Z][\w'-]+(?:\s+[A-Z][\w'-]+)?)", after)
                    if aw:
                        cands.append(_norm(txt + aw.group(1)))
                        cands.append(_norm(txt + aw.group(1).split()[0] if aw.group(1).strip() else txt))
                    for c in cands:
                        c = _norm(c)
                        if c != t and c in longer and c != names.get(href):
                            why = f"'{c}' is a different place or person"
                            break
                if why:
                    hits.append((rel, href, why))
    return hits


_LINE = re.compile(r"(\S+)\s+(/\S+?)(?:\s+x(\d+))?\s*$")


def _counts(path):
    """(page, address) -> how many links the file confirms."""
    out = collections.Counter()
    for l in _lines(path):
        m = _LINE.match(l.split("  #")[0])
        if m:
            k = (m.group(1), m.group(2))
            out[k] = max(out[k], int(m.group(3) or 1))
    return out


def _row(k, n):
    return f"{k[0]} {k[1]}" + (f" x{n}" if n > 1 else "")


def _twins(site, rels):
    """Cymraeg page file -> its English twin's file, from the hreflang link in the page head."""
    out = {}
    for rel in rels:
        m = re.search(r'<link rel="alternate" hreflang="en" href="[^"]*?/(en/[^"]*)"', _read(os.path.join(site, rel)).split("</head>", 1)[0])
        if m:
            out[rel] = m.group(1) + ("index.html" if m.group(1).endswith("/") else ".html")
    return out


def check(site):
    hits = {lang: find(site, lang) for lang in KINDS}
    n_of = collections.Counter((r, h) for hs in hits.values() for r, h, _w in hs)
    why = {(r, h): w for hs in hits.values() for r, h, w in hs}
    ok, known = _counts(OK), _counts(KNOWN)
    # a Cymraeg link that only repeats its English twin's confirmed one
    twin = _twins(site, {r for r, _h, _w in hits["cy"]})
    addr = _twins(site, {h.lstrip("/") + ".html" for _r, h, _w in hits["cy"]})
    eng = collections.Counter()
    for lang_file in (ok, known):
        for (r, h), n in lang_file.items():
            eng[(r, h)] = max(eng[(r, h)], n)
    for (r, h), n in n_of.items():
        if r.startswith("cy/"):
            k = (twin.get(r, ""), "/" + addr.get(h.lstrip("/") + ".html", "")[:-5])
            if n <= eng.get(k, 0):
                ok[(r, h)] = max(ok[(r, h)], n)
    if os.environ.get("SHARED_NAMES_BASELINE"):
        with open(KNOWN, "w", encoding="utf-8", newline="\n") as fh:
            fh.write("# Shared-name links already on the site when the check began: English 7 Dec 2026, Cymraeg 23 Dec 2026\n"
                     "# (src/shared_names.py). The nightly recheck confirms each one (moves it to shared_names_ok.txt) or fixes the link.\n")
            fh.write("".join(_row(k, n) + "\n" for k, n in sorted(n_of.items()) if n > ok.get(k, 0)))
        known = _counts(KNOWN)
    new = [(k, n) for k, n in sorted(n_of.items()) if n > max(ok.get(k, 0), known.get(k, 0))]
    old = [k for k, n in n_of.items() if n > ok.get(k, 0) and n <= known.get(k, 0)]
    if old:
        print(f"Shared names: {len(old)} older links still to confirm (src/shared_names_known.txt, nightly recheck)")
    if new:
        print("\nSHARED NAMES (Ifan, 7 Dec 2026): these links go to a name that belongs to more than one person or place.")
        for k, n in new[:40]:
            had = max(ok.get(k, 0), known.get(k, 0))
            print(f"  {_row(k, n)}   ({why[k]}{f'; {had} confirmed before, now {n}' if had else ''})")
        if len(new) > 40:
            print(f"  … and {len(new) - 40} more")
        print("Check each goes to the right one, then add its line (exactly as above, x2 included) to src/shared_names_ok.txt,"
              " or change the link.")
        raise SystemExit(1)
    print(f"Shared names: no unconfirmed new links, English and Cymraeg ({sum(n_of.values())} shared links on {len({r for r, _h in n_of})} pages)")
