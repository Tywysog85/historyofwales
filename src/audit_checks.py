"""Checks from the outside audit of 5 December 2026 (Ifan approved them the same evening), run by build.py on the built
site so that the same mistakes cannot come back. They cost nothing to run: they read files the build has just written.

stop (the build stops):
  1. English A–Z: every entry sits under the letter of the name it shows (Swansea under S, never under A for Abertawe).
  2. What's New: dates newest first (src/whatsnew.py NEWS).
  3. Gallery: the Previous and Next buttons are never hidden at phone width.
  4. 3D viewers opened from Welsh pages: every paragraph of the notes has its Welsh (tools/recon_cy/<id>.json).
  5. Weekly quiz: up to four anniversary questions each week and the quiz opens with one, as "How the weekly quiz works" says.
  6. A person's death year: "Name, who died in 1233" or "Name (died 1233)" on any page or in search must match the
     person's own dates in src/data.py PEOPLE.
  7. Long reads: every long read is a 10-minute read or more (230 words a minute, src/read_time.py). The ones already
     short when the check began are in src/long_reads_short_known.txt and only warn until they are grown.
  8. Every English page has its Cymraeg pair (the page's hreflang="cy" link points to a page that was built).
Added after the audit of 6 December 2026:
  9. Check 6 also reads the notes inside every 3D viewer (src/static/recon/<id>/index.html), English and Welsh.
 10. Welsh words about a 3D viewer (src/recon3d.py and tools/recon_cy/<id>.json) name its buttons by their Welsh
     labels ("Torlun y siambr", never "Chamber cutaway").
Added after the review of 7 December 2026 (afternoon):
 11. Name links that once went to the wrong person or place never come back (WRONG_LINKS): the 1297 squire Llywelyn ap
     Gruffudd is not the prince, Robert Williams the editor of Y Seint Greal is not Robert ap Gwilym Ddu, the Taff Bargoed
     valley is not the town of Bargoed. Add a line when a new wrong link turns up.
 12. What's New: every line from WN.CHECK_FROM whose title starts with a count ("Eight More ...") lists its pages.
 13. (warns) English pages: no place name twice in a row ("Llantwit Major, Llantwit Major", made when a Welsh name is turned
     into its English form beside the English one).
Internal links to missing pages were already checked by the build before this (the link check in build.py).
"""
import html, json, os, re, unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
RATE, TEN = 230, 10


def _read(p):
    try:
        return open(p, encoding="utf-8").read()
    except OSError:
        return ""


def _first(t):
    t = re.sub(r"^(The|A|An) ", "", t.strip())
    c = unicodedata.normalize("NFD", t[:1])[:1].upper()
    return "A" if t[:1] in "ÆæÂÁ" else c


def az(site):
    s = _read(os.path.join(site, "en", "browse.html"))
    parts = re.split(r'id="bz-en-([^"]+)"', s)
    bad = []
    for i in range(1, len(parts), 2):
        g = parts[i]
        for t in re.findall(r'<a href="/en/[^"]+">([^<]+)</a>', parts[i + 1]):
            c = _first(html.unescape(t))
            if g != "0" and c.isalpha() and c != g:
                bad.append(f"A–Z: '{html.unescape(t)}' is under {g}")
    return bad


def whatsnew():
    import whatsnew as WN
    d = [n[0] for n in WN.NEWS]
    return [f"What's New: {d[i]} comes before {d[i + 1]}" for i in range(len(d) - 1) if d[i] < d[i + 1]][:3]


def gallery(site):
    css = _read(os.path.join(site, "site.css"))
    if re.search(r"\.g-(?:prev|next)(?:\s*,\s*\.g-(?:prev|next))*\s*\{[^}]*display\s*:\s*none", css):
        return ["gallery: the Previous/Next buttons are hidden somewhere in the CSS (they must show on phones too)"]
    return []


def viewers():
    bad = []
    d = os.path.join(ROOT, "tools", "recon_cy")
    for f in sorted(os.listdir(d)) if os.path.isdir(d) else []:
        if not f.endswith(".json"):
            continue
        rid = f[:-5]
        keys = json.load(open(os.path.join(d, f), encoding="utf-8")).get("text", {})
        page = _read(os.path.join(HERE, "static", "recon", rid, "index.html"))
        page = re.sub(r"(?s)<(script|style)\b.*?</\1>", " ", page)
        norm = {re.sub(r"\s+", " ", k).strip() for k in keys}
        for p in re.findall(r"(?s)<p\b[^>]*>(.*?)</p>", page):
            for t in re.split(r"<[^>]+>", p):   # the viewer swaps each piece of text on its own
                t = re.sub(r"\s+", " ", html.unescape(t)).strip()
                if len(t) < 40 or t in norm or "History of Wales" in t or t.startswith("←"):   # the back link has its own Welsh
                    continue
                bad.append(f"3D {rid}: no Welsh for '{t[:60]}…' (add it to tools/recon_cy/{f}, run tools/add_recon.py --cy {rid})")
    return bad


def quiz():
    import weeklyquiz as WQ
    try:
        weeks = WQ.load()
    except (OSError, ValueError) as er:
        return [f"src/quiz_weeks.json cannot be read ({er})"]
    bad = WQ.problems(weeks)   # dates, ten questions, four options, one right answer, both languages (item 37, 23 Dec 2026)
    for wk, w in weeks.items() if not bad else ():
        tw = [bool(q.get("tw")) for q in w["qs"]]
        n = sum(tw)
        if not 1 <= n <= 4 or not tw[0]:
            bad.append(f"weekly quiz {wk}: {n} anniversary questions (the instructions say up to four, and the quiz opens with one)")
    return bad


_DATE = re.compile(r"(\d{3,4})\D*$")


def _deaths():
    import data as D
    names, out = {}, {}
    for p in D.PEOPLE:
        d = p[2]
        if re.search(r"c\.|\?|\bor\b|fl\.|BC|living|born", d) or ("–" not in d and "died" not in d):
            continue
        m = _DATE.search(d)
        if not m:
            continue
        for nm in {p[3], p[4]}:
            if len(nm.split()) >= 2:
                names.setdefault(nm, set()).add(m.group(1))
    for nm, ys in names.items():
        if len(ys) == 1:
            out[nm] = ys.pop()
    return out


# a name is checked only when one person on the site has it: several men called John Jones or Maredudd ab Owain
SAME_NAME = {"Maredudd ab Owain", "John Jones", "David Jones", "William Jones", "David Thomas"}
_DIED = re.compile(r"(?:, (?:who|a) (?:died|fu farw) (?:in|yn|ym) | \((?:died|d\.|bu farw) )(\d{3,4})\b")
_QUOTED = re.compile(r'(?s)<span class="cite-t">.*?</span>')   # a source's own title is quoted as it stands


def deaths(site):
    dd = {k: v for k, v in _deaths().items() if k not in SAME_NAME}
    if not dd:
        return []
    bad = []
    files = [os.path.join(dp, f) for lang in ("en", "cy") for dp, _, fs in os.walk(os.path.join(site, lang)) for f in fs if f.endswith(".html")]
    files += [os.path.join(site, f) for f in ("search.json", os.path.join("cy", "search.json"))]
    rd = os.path.join(HERE, "static", "recon")   # the 3D viewers' own notes (audit, 6 Dec 2026)
    files += [os.path.join(rd, r, "index.html") for r in (sorted(os.listdir(rd)) if os.path.isdir(rd) else [])]
    for path in files:
        s = _read(path)
        if "died" not in s and "farw" not in s and "d. " not in s:
            continue
        if path.endswith(".html"):
            s = html.unescape(re.sub(r"<[^>]+>", "", _QUOTED.sub(" ", s)))
        for m in _DIED.finditer(s):
            before = s[max(0, m.start() - 60):m.start()]
            for nm in (before[i:] for i in range(len(before)) if i == 0 or not before[i - 1].isalnum()):
                if nm in dd:
                    if m.group(1) != dd[nm] and not re.search(r"\b(?:ab|ap|ferch|verch|fab|son of)\s*$", before[:-len(nm)]):
                        bad.append(f"{os.path.relpath(path, site)}: '{nm}{m.group(0)}' but {nm}'s dates say {dd[nm]}")
                    break
    return bad


def _known():
    t = _read(os.path.join(HERE, "long_reads_short_known.txt"))
    return {ln.strip() for ln in t.splitlines() if ln.strip() and not ln.startswith("#")}


def long_reads(site):
    import read_time as RT
    d = os.path.join(site, "en", "long-reads")
    short = []
    for f in sorted(os.listdir(d)) if os.path.isdir(d) else []:
        if f.endswith(".html") and f != "index.html":
            n = RT.words(_read(os.path.join(d, f)))
            if n < RATE * TEN - RATE // 2:   # what the page's own label rounds to under 10 minutes
                short.append((f[:-5], n))
    known = _known()
    bad = [f"long read {k}: {n} words, under a 10-minute read" for k, n in short if k not in known]
    still = [k for k, _ in short if k in known]
    return bad, still


_ALT = re.compile(r'<link\b[^>]*\brel="alternate"[^>]*>')
_CANON = re.compile(r'<link\b[^>]*\brel="canonical"[^>]*\bhref="([^"]*)"')
_CANONS = re.compile(r'<link\b[^>]*\brel="canonical"')
_NOINDEX = re.compile(r'<meta\b(?=[^>]*\bname="robots")(?=[^>]*\bcontent="[^"]*noindex)', re.I)
_LANG = re.compile(r'<html\b[^>]*\slang="([^"]+)"', re.I)
_HEAD_END = re.compile(r"</head>", re.I)
SITE_ROOT = "https://historyofwales.cymru"


def _addr(site, path):
    """The address a built file is served at: en/places/x.html -> /en/places/x, cy/index.html -> /cy/, index.html -> /."""
    rel = os.path.relpath(path, site).replace(os.sep, "/")
    if rel.endswith("index.html"):
        return "/" + rel[:-len("index.html")]
    return "/" + rel[:-5]


def _built(site, addr):
    """True when an address has a page: /x -> x.html or x/index.html; /x/ -> x/index.html (an empty folder is not a page)."""
    a = addr.lstrip("/")
    if not a:
        return os.path.isfile(os.path.join(site, "index.html"))
    if a.endswith("/"):
        return os.path.isfile(os.path.join(site, a, "index.html"))
    return os.path.isfile(os.path.join(site, a + ".html")) or os.path.isfile(os.path.join(site, a, "index.html"))


def head_links(doc):
    """(canonical, {hreflang: address}, problems) from the page head only: a language-switch link in the page body is
    not an hreflang (audit 21 Dec 2026: the old check took any <a hreflang="cy"> as the pair)."""
    m = _HEAD_END.search(doc)
    head = doc[:m.start()] if m else doc
    alts, probs = {}, []
    for tag in _ALT.findall(head):
        hl = re.search(r'\bhreflang="([^"]+)"', tag)
        hr = re.search(r'\bhref="([^"]+)"', tag)
        if not (hl and hr):
            continue
        k, v = hl.group(1), hr.group(1)
        if k in alts and alts[k] != v:
            probs.append(f"two hreflang=\"{k}\" links")
        alts[k] = v
    c = _CANON.search(head)
    return (c.group(1) if c else ""), alts, probs


def pair_problems(site, files, root=SITE_ROOT):
    """Every indexable English and Welsh page (home pages too) must carry, in its head: a canonical to itself; hreflang
    en, cy and x-default; the en and cy links naming built pages; x-default the English page; and its pair must name it
    back (audit 21 Dec 2026). Exactly one canonical, the right <html lang>, and a pair that is not noindex (Ifan's list, 23 Dec 2026). Pages with noindex, no <main> (tools, 3D viewers) and the 404 page are left out."""
    bad, info, closed = [], {}, set()
    for path in files:
        s = _read(path)
        me = _addr(site, path)
        if "<main" not in s or os.path.basename(path) == "404.html":
            continue
        if _NOINDEX.search(s):
            closed.add(me)
            continue
        n_can = len(_CANONS.findall(s))
        if n_can > 1:
            bad.append(f"{_addr(site, path)}: {n_can} canonical links (exactly one allowed)")
        want = "cy" if me.startswith("/cy/") else "en"
        lm = _LANG.search(s)
        if not lm or not re.match(want + r"\b", lm.group(1)):
            bad.append(f"{me}: <html lang> is {lm.group(1) if lm else 'missing'}, not {want}")
        canon, alts, probs = head_links(s)
        rel = os.path.relpath(path, site).replace(os.sep, "/")
        bad += [f"{rel}: {p}" for p in probs]
        if canon != root + me:
            bad.append(f"{rel}: canonical is {canon or 'missing'}, not {root + me}")
        lang = "cy" if me.startswith("/cy/") else "en"
        for k in ("en", "cy", "x-default"):
            if k not in alts:
                bad.append(f"{rel}: no hreflang=\"{k}\" link in the head")
        for k in ("en", "cy"):
            v = alts.get(k, "")
            if v and not v.startswith(root + "/"):
                bad.append(f"{rel}: hreflang=\"{k}\" is not an address on this site: {v}")
            elif v and not _built(site, v[len(root):]):
                bad.append(f"{rel}: its hreflang=\"{k}\" page {v[len(root):]} was not built")
        if alts.get(lang) and alts[lang] != root + me:
            bad.append(f"{rel}: hreflang=\"{lang}\" names {alts[lang]}, not this page")
        if alts.get("x-default") and alts.get("en") and alts["x-default"] != alts["en"]:
            bad.append(f"{rel}: x-default {alts['x-default']} is not the English page {alts['en']}")
        info[me] = (rel, alts)
    # each pair names the other back
    for me, (rel, alts) in info.items():
        lang = "cy" if me.startswith("/cy/") else "en"
        other = "en" if lang == "cy" else "cy"
        v = alts.get(other, "")
        if v.startswith(root) and v[len(root):] in closed:
            bad.append(f"{rel}: its pair {v[len(root):]} is marked noindex, so Google would drop it")
        there = info.get(v[len(root):]) if v.startswith(root) else None
        if there and there[1].get(lang) != root + me:
            bad.append(f"{rel}: its pair {v[len(root):]} names {there[1].get(lang) or 'no page'} back, not {me}")
    return bad


def pairs(site):
    files = [os.path.join(dp, f) for top in ("en", "cy") for dp, _, fs in os.walk(os.path.join(site, top)) for f in fs if f.endswith(".html")]
    files += [os.path.join(site, "index.html")]
    # the site's own address, as this build wrote it (the publish builds for historyofwales.cymru; a test build may not)
    root = (head_links(_read(os.path.join(site, "index.html")))[0] or SITE_ROOT + "/").rstrip("/")
    return pair_problems(site, [f for f in files if os.path.exists(f)], root)


def cy_buttons():
    """10: a Welsh sentence about a 3D viewer names each button by the Welsh label the reader sees on it."""
    import recon3d
    bad = []
    for r in recon3d.RECONS:
        rid = r["id"]
        cyx = os.path.join(ROOT, "tools", "recon_cy", rid + ".json")
        if not os.path.exists(cyx):
            continue
        x = json.load(open(cyx, encoding="utf-8")).get("text", {})
        d = os.path.join(HERE, "static", "recon", rid)
        labels = set(re.findall(r"<button\b[^>]*>([^<]{4,40})</button>", _read(os.path.join(d, "index.html"))))
        labels |= set(re.findall(r'\bname:"([^"]{4,40})"', _read(os.path.join(d, "app.js"))))
        labels = {l.strip() for l in labels if x.get(l.strip()) and x[l.strip()] != l.strip()}
        welsh = [a[1] for a in r.get("about", []) if isinstance(a, (list, tuple)) and len(a) > 1]
        welsh += [v for k, v in x.items() if isinstance(v, str) and len(k) > 40]
        for w in welsh:
            for l in labels:
                if re.search(r"(?<![\w’])" + re.escape(l) + r"(?![\w’])", w):
                    bad.append(f"3D {rid}: Welsh text names the button '{l}'; the Welsh viewer calls it '{x[l]}'")
    return bad


# (page, the link it must not have, words that must sit within 200 characters before that link; "" = anywhere)
WRONG_LINKS = [
    ("en/long-reads/welsh-in-flanders-1297.html", "/en/people/llywelyn-ap-gruffudd", ""),
    ("cy/erthyglau/y-cymry-yn-fflandrys-1297.html", "/cy/pobl/llywelyn-ap-gruffudd", ""),
    ("en/long-reads/dynasty-of-the-holy-grail.html", "/en/people/robert-ap-gwilym-ddu", ""),
    ("cy/erthyglau/llinach-y-greal-sanctaidd.html", "/cy/pobl/robert-ap-gwilym-ddu", ""),
    ("en/long-reads/b-l-coombes.html", "/en/towns/bargoed", ""),
]


def wrong_links(site):
    bad = []
    for page, href, near in WRONG_LINKS:
        s = _read(os.path.join(site, page))
        if not s:
            bad.append(f"{page}: page not built (check 11 in src/audit_checks.py)")
            continue
        for m in re.finditer(r'<a class="mention" href="' + re.escape(href) + r'"', s):
            if not near or re.search(near, s[max(0, m.start() - 200):m.start()]):
                bad.append(f"{page}: wrong link to {href}")
                break
    return bad


def news_lists():
    import whatsnew as WN
    bad = []
    for d, te, _tc, _se, _sc, link in WN.NEWS:
        if d >= WN.CHECK_FROM and re.match(WN.COUNT_TITLE, te):
            k = f"{d}|{link}"
            if len(WN.GROUPS.get(f"{k}|{te}") or WN.GROUPS.get(k) or WN.batch_pages(k) or WN.GROUPS.get(link, [])) < 2:
                bad.append(f"What's New {d} '{te[:40]}': no list of its pages (GROUPS or WOVEN_BATCHES in src/whatsnew.py)")
    return bad


def twice(site):
    """Check 13: an English place name the place-name rule gives, twice in a row in the text of a page."""
    import placename_rule as PR
    eng = sorted({e for _w, e in PR.NAMES}, key=len, reverse=True)
    rx = re.compile(r"\b(" + "|".join(re.escape(e) for e in eng) + r"),? (?:\(?)\1\b")
    bad = []
    for dp, _, fs in os.walk(os.path.join(site, "en")):
        for f in fs:
            if f.endswith(".html"):
                for p in re.findall(r"(?s)<p\b[^>]*>(.*?)</p>", _read(os.path.join(dp, f))):
                    m = rx.search(re.sub(r"<[^>]+>", "", p))
                    if m:
                        bad.append(f"{os.path.relpath(os.path.join(dp, f), site)}: '{m.group(0)}'")
                        break
    return bad


def check(site):
    bad = az(site) + whatsnew() + wrong_links(site) + news_lists() + gallery(site) + viewers() + quiz() + deaths(site) + pairs(site) + cy_buttons()
    tw = twice(site)
    if tw:   # some are right ("Neath, Neath were not recorded"): a warning to read, not a stop
        print(f"Place name twice in a row (check 13, read and reword if wrong): {len(tw)}: {'; '.join(tw[:8])}")
    lr, still = long_reads(site)
    bad += lr
    if still:
        print(f"Long reads still under 10 minutes (src/long_reads_short_known.txt, grow them): {len(still)}: {', '.join(still[:8])}{' …' if len(still) > 8 else ''}")
    if bad:
        raise SystemExit(f"Audit checks failed on {len(bad)} point(s) (src/audit_checks.py): " + "; ".join(bad[:12]))
    print("Audit checks (5 Dec 2026): A–Z, What's New order, gallery buttons, Welsh 3D notes, quiz, death years (pages, search, 3D notes), long reads, Cymraeg pairs, Welsh 3D button names: all fine")
