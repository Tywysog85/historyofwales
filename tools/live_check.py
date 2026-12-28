#!/usr/bin/env python3
"""Compare every page of a fresh build (_site/) with the live site, page by page.

Run by .github/workflows/live-check.yml every day at 09:30 (or by hand: Actions tab -> Live site check -> Run workflow).
For each .html page it fetches the live address and compares the words inside <main> (scripts, styles and tags left
out), so it shows whether everything published has really reached historyofwales.cymru. Since 28 Dec 2026 (Ifan's list,
number 3) it also compares each page's photos, links, source links, title and description, share picture and structured
data (parts() and part_problems()), and opens a sample of the photos and share pictures.
The build must be of the published commit, the first line of /version.txt; LIVE_COMMIT names it, and when the site is
published again while the check runs, a difference is only noted.
    python3 tools/live_check.py [_site] [https://historyofwales.cymru]
"""
import concurrent.futures as cf, datetime, hashlib, html, json, os, re, sys, time, urllib.error, urllib.parse, urllib.request

SITE = sys.argv[1] if len(sys.argv) > 1 else "_site"
LIVE = (sys.argv[2] if len(sys.argv) > 2 else "https://historyofwales.cymru").rstrip("/")
# Pages that change with the date or are made at the moment of the build: a difference there is expected.
DAILY = {"/", "/cy/", "/en/daily", "/cy/daily", "/en/onthisday", "/cy/onthisday", "/en/today", "/cy/today"}
# The weekly quiz says more when the live build has the leaderboard address (LEADERBOARD_URL), which this check has not.
DAILY |= {"/en/weekly-quiz", "/cy/weekly-quiz"}

KEY = {"timeline", "quiz", "people", "pobl", "places", "lleoedd"}   # pages that need app.js to work


def words(page):
    m = re.search(r"<main\b.*?</main>", page, re.S)
    s = m.group(0) if m else page
    # news headline lists (Wales Today, the YesCymru box) change by the hour: each list counts as one marker, so its
    # headings, notes, buttons and the number of lists are still compared, and a missing list still shows (audit 21 Dec 2026)
    s = re.sub(r'(<ul class="yn-list[^"]*"[^>]*>).*?</ul>', " [news headlines] ", s, flags=re.S)
    s = re.sub(r"<(script|style|svg)\b.*?</\1>", " ", s, flags=re.S)
    s = re.sub(r"<[^>]+>", " ", s)
    return " ".join(html.unescape(s).split())

def address(rel):
    a = "/" + rel.replace(os.sep, "/")
    if a.endswith("/index.html"): return a[: -len("index.html")]
    return a[:-5] if a.endswith(".html") else a

def head(page):
    """What a page's head must keep: language, canonical, hreflang pairs, title, description, share picture, noindex."""
    g = lambda rx: (re.search(rx, page, re.S | re.I) or [None, ""])[1].strip()
    return dict(lang=g(r'<html[^>]*\blang="([^"]*)"'), canonical=g(r'<link rel="canonical" href="([^"]*)"'),
                hreflang=tuple(sorted(re.findall(r'<link rel="alternate" hreflang="([^"]+)" href="([^"]+)"', page))),
                title=html.unescape(g(r"<title>(.*?)</title>")), desc=g(r'<meta name="description" content="([^"]*)"'),
                image=g(r'<meta property="og:image" content="([^"]*)"'), noindex="noindex" in g(r'<meta name="robots" content="([^"]*)"'))


def head_problems(built, live):
    """Only what the live page has lost or got wrong against the build: a page still on its way can say different words."""
    b, l = head(built), head(live)
    probs = []
    if l["noindex"] and not b["noindex"]: probs.append("says noindex")
    if b["lang"] != l["lang"]: probs.append(f'html lang "{l["lang"]}", built "{b["lang"]}"')
    if b["canonical"] and l["canonical"] != b["canonical"]: probs.append(f'canonical {l["canonical"] or "missing"}')
    if b["hreflang"] and dict(l["hreflang"]) != dict(b["hreflang"]): probs.append("hreflang links missing or different")
    if b["title"] and not l["title"]: probs.append("no title")
    if b["desc"] and not l["desc"]: probs.append("no description")
    if b["image"] and not l["image"]: probs.append("no share picture")
    return probs


PHOTO_SITE = "https://historyofwales-photos.pages.dev/photos/"   # tools/split_photos.py moves the photos here at the publish
CARD_SITE = "https://historyofwales-cards.pages.dev/"             # share pictures, not drawn by the build for this check (CARDS=0)
HOME = "https://historyofwales.cymru"
_PHOTO = re.compile(r"(?<![\w/.:%-])(?:" + re.escape(PHOTO_SITE) + "|(?:" + re.escape(HOME) + r")?/?photos/)([\w.%-]+\.(?:webp|jpe?g|png|gif|svg|avif))\b")
_LD = re.compile(r'<script type="application/ld\+json">(.*?)</script>', re.S)
_NEWS = re.compile(r'<ul class="yn-list[^"]*"[^>]*>.*?</ul>', re.S)   # news headlines change by the hour


def _facts(v, key=""):
    """The structured data as a set of (path, value), without its pictures' addresses and change dates."""
    if isinstance(v, dict):
        return {f for k, x in v.items() if k not in ("dateModified", "image", "thumbnailUrl", "primaryImageOfPage") for f in _facts(x, f"{key}.{k}")}
    if isinstance(v, list):
        return {f for x in v for f in _facts(x, key)}
    return {(key, str(v))}


def parts(page):
    """What a page shows and points to, besides its words: {part: set}. Photos are compared by file name, because the
    publish moves them to their own site."""
    page = _NEWS.sub("", page)
    body = re.sub(r"(?s)<script\b.*?</script>", "", page)
    links = {html.unescape(h) for h in re.findall(r'<a\b[^>]*?\shref="([^"]+)"', body)}
    links = {h for h in links if "/cdn-cgi/" not in h and not h.startswith(("mailto:", "tel:", "javascript:"))}
    links = {h[len(HOME):] or "/" if h == HOME or h.startswith(HOME + "/") else h for h in links}
    links = {re.sub(r"^http://", "https://", h) for h in links if not _PHOTO.match(h)}   # Cloudflare turns http links into https
    # the weekly email box is built only where its form's address is known (EMAIL_FORM); without it the feed is offered instead
    links -= {"feed.xml", "feed-cy.xml", "/en/about#privacy", "/cy/about#privacy"}
    outside = {h for h in links if re.match(r"(?:https?:)?//", h)}
    facts, broken = set(), set()
    for block in _LD.findall(page):
        try:
            facts |= _facts(json.loads(block))
        except ValueError:
            broken.add("does not parse")
    h = head(page)
    return {"photos": set(_PHOTO.findall(body)), "links": links - outside, "source links": outside,
            "title and description": {html.unescape(h["title"]), html.unescape(h["desc"])},
            "structured data": facts | broken}


def share_problem(address, built, live):
    """The share picture is this page's own: the build without share pictures names the general one, so the live address
    is checked by its site and language, and main() sees that no two pages share one."""
    b, l = head(built)["image"], head(live)["image"]
    if not b or l.split("?")[0] == b.split("?")[0]:
        return ""
    if not l.startswith(CARD_SITE + "cards/"):
        return f"share picture {l or 'missing'}"
    if (address.startswith("/cy/") or address == "/cy") != l.startswith(CARD_SITE + "cards/cy/"):
        return f"share picture of the other language: {l}"
    return ""


def part_problems(address, built, live):
    """[(kind, note)] for every part of the live page that is not as published."""
    b, l, probs = parts(built), parts(live), []
    for part in b:
        lost, extra = sorted(map(str, b[part] - l[part])), sorted(map(str, l[part] - b[part]))
        if lost or extra:
            probs.append(("different " + part, "; ".join(f"{w} {len(x)}: {', '.join(x[:3])[:220]}" for w, x in (("lost", lost), ("not in the build", extra)) if x)))
    sp = share_problem(address, built, live)
    if sp:
        probs.append(("wrong share picture", sp))
    return probs


SHARE = {}    # live share picture (without ?v=) -> pages that name it
PHOTOS = set()   # every photo the live pages name
EXTRA = []    # (address, kind, note) for parts that differ


def together(rows, limit=5):
    """One fault on many pages is one line, not thousands: the first page, and how many others say exactly the same."""
    groups = {}
    for r in rows:
        groups.setdefault((r[1], r[2]), []).append(r)
    out = []
    for (kind, note), rs in groups.items():
        out += rs if len(rs) <= limit else [(min(r[0] for r in rs), kind, f"on {len(rs)} pages: {note}")]
    return out


def shared_pictures():
    """A share picture named by two pages is the wrong one on at least one of them."""
    return [(sorted(a)[0], "wrong share picture", f"{u} is also on {', '.join(sorted(a)[1:4])}")
            for u, a in sorted(SHARE.items()) if len(a) > 1 and u.startswith(CARD_SITE)]


def sample_pictures(day, n=150):
    """Open n photos and n share pictures, others each day, so all are opened over the weeks without many downloads."""
    turn = lambda u: hashlib.sha1(f"{day}{u}".encode()).hexdigest()
    urls = sorted({PHOTO_SITE + p for p in PHOTOS}, key=turn)[:n] + sorted((u for u in SHARE if u.startswith(CARD_SITE)), key=turn)[:n]

    def one(u):
        for attempt in range(3):
            try:
                ct, body = fetch(u)
                return None if ct.startswith("image/") and body else (u, "picture does not open", ct or "empty")
            except urllib.error.HTTPError as e:
                if e.code == 404: return u, "picture does not open", "404"
                err = f"HTTP {e.code}"
            except Exception as e:
                err = str(e)[:80]
            time.sleep(2 * (attempt + 1))
        return u, "error", err
    with cf.ThreadPoolExecutor(8) as ex:
        return [r for r in ex.map(one, urls) if r]


def published():
    """(commit, day) the live site was published from: /version.txt."""
    try:
        lines = fetch(LIVE + "/version.txt")[1].decode("utf-8", "replace").split()
        return lines[0], lines[1][:10]
    except Exception:
        return "", ""


def check(rel):
    """(address, kind, note). Kinds: same, different, error (could not be reached after three tries), and these
    defects: missing (404), missing scripts or footer, missing its app.js, missing main content, not found page
    (a "page not found" answered with 200), wrong address (a redirect to another page, the other language or the
    home page), redirect loop, HTTP <code> (an error on all three tries), broken head (audit 21 Dec 2026)."""
    a = address(rel)
    built = open(os.path.join(SITE, rel), encoding="utf-8", errors="replace").read()
    want = words(built)
    for attempt in range(3):
        try:
            _, body, final = fetch(LIVE + a, True)
            raw = body.decode("utf-8", "replace")
            fp = urllib.parse.urlsplit(final).path or "/"
            if fp.rstrip("/") != a.rstrip("/") and fp.rstrip("/") + ".html" != a:
                lang = lambda p: "cy" if p.startswith("/cy/") or p == "/cy" else "en"
                kind = ("the other language" if lang(fp) != lang(a) else "the home page" if fp in ("/", "/cy/") else "another page")
                return a, "wrong address", f"ends at {fp} ({kind})"
            if "<main" in built and 'href="https://historyofwales.cymru/404"' in raw and "/404" not in a:
                return a, "not found page", "the live address shows the Page Not Found page with HTTP 200"
            if "<main" in built and "<main" not in raw:
                return a, "missing main content", ""
            # a live page with no scripts or no footer is broken even when its words match (27 Nov 2026: the timeline,
            # quiz, People and map pages went live like that, with dead search boxes and buttons)
            if "<main" in raw and ("site.js?v=" not in raw or "</footer>" not in raw):
                return a, "missing scripts or footer", ""
            if a.rstrip("/").split("/")[-1] in KEY and "app.js?v=" not in raw:
                return a, "missing its app.js", ""
            hp = head_problems(built, raw) if "<main" in built else []
            if hp:
                return a, "broken head", "; ".join(hp)
            got = words(raw)
            if "<main" in built and a not in DAILY:
                EXTRA.extend((a, k, n) for k, n in part_problems(a, built, raw))
            if "<main" in raw:
                PHOTOS.update(_PHOTO.findall(raw))
                SHARE.setdefault(head(raw)["image"].split("?")[0], set()).add(a)
            break
        except urllib.error.HTTPError as e:
            if e.code == 404: return a, "missing", ""
            if e.code in (301, 302, 303, 307, 308): return a, "redirect loop", str(e)[:80]
            err = f"HTTP {e.code}"
            if e.code < 500 and e.code not in (408, 429): return a, err, "on every try" if attempt else ""
        except Exception as e:  # network hiccup: try again
            err = str(e)[:80]
        time.sleep(2 * (attempt + 1))
    else:
        return a, ("error" if not err.startswith("HTTP ") else err), err
    if got == want: return a, "same", ""
    i = next((k for k in range(min(len(got), len(want))) if got[k] != want[k]), min(len(got), len(want)))
    return a, "different", f"built: …{want[max(0, i-40):i+80]}…\n      live:  …{got[max(0, i-40):i+80]}…"


def jpeg_size(b):
    """Width and height from a JPEG's SOF marker, or None when the bytes are not a JPEG (no extra libraries needed)."""
    if b[:2] != b"\xff\xd8": return None
    i = 2
    while i + 9 < len(b):
        if b[i] != 0xFF: i += 1; continue
        m = b[i + 1]
        if m in (0xC0, 0xC1, 0xC2): return int.from_bytes(b[i + 7:i + 9], "big"), int.from_bytes(b[i + 5:i + 7], "big")
        i += 2 + int.from_bytes(b[i + 2:i + 4], "big")
    return None

TODAY_PICS = ("/share/today-en.jpg", "/share/today-cy.jpg")   # both pictures on each Today page (audit 21 Dec 2026)


def fetch(url, final=False):
    """(Content-Type, body) of an address after every redirect, and with final=True the address it ended at too.
    Tests swap this for a fake (tools/live_check_test.py)."""
    with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "history-of-wales-live-check"}), timeout=30) as r:
        return (r.headers.get("Content-Type", ""), r.read()) + ((r.geturl(),) if final else ())


def today_pictures():
    """The daily pictures on /en/today and /cy/today must be real 1080 x 1080 JPEGs after every redirect, and the download
    button must fetch the same file as the picture (audit 14 Dec 2026: a /cards/* redirect made both an HTML page with HTTP 200).
    Both pictures (TODAY_PICS) must be on each page: a page with no matching picture at all is reported too (audit 21 Dec 2026)."""
    bad = []
    for pg in ("/en/today", "/cy/today"):
        try:
            raw = fetch(LIVE + pg)[1].decode("utf-8", "replace")
        except Exception as e:
            bad.append((pg, "missing", f"page: {str(e)[:80]}")); continue
        # pages carry <base href="/">, so a relative address starts from the site root, not the page
        bm = re.search(r'<base href="([^"]*)"', raw)
        base = urllib.parse.urljoin(LIVE + pg, bm.group(1)) if bm else LIVE + pg
        # compare where the download links lead, not how they are written ("share/x.jpg" and "/share/x.jpg" are the same file)
        dls = {urllib.parse.urljoin(base, html.unescape(h)) for h in re.findall(r'href="([^"]+)" download=', raw)}
        imgs = [urllib.parse.urljoin(base, html.unescape(i)) for i in re.findall(r'<figure class="today-fig"><img src="([^"]+)"', raw)]
        for want in TODAY_PICS:
            # the ?d=<date> query on the address is allowed; the file itself must be the expected one
            url = next((u for u in imgs if urllib.parse.urlsplit(u).path == want), None)
            if url is None:
                bad.append((pg, "missing daily picture", f"{want}: no picture on the page")); continue
            dl = url in dls
            try:
                ct, body = fetch(url)
                size = jpeg_size(body)
            except Exception as e:
                ct, size = str(e)[:60], None
            if not ct.startswith("image/jpeg") or size != (1080, 1080) or not dl:
                bad.append((pg, "missing daily picture", f"{url}: {ct}, size {size}, download link {'ok' if dl else 'does not match'}"))
    return bad


def sort_results(res):
    """(same, bad, daily). Only an ordinary difference in words on a page that changes by itself (DAILY) is let off:
    a daily page that is missing, has lost its scripts or footer, or its app.js still counts as bad (audit 21 Dec 2026).
    A connection failure ("error") stays its own kind, listed but not an alert."""
    same = [r for r in res if r[1] == "same"]
    daily = [r for r in res if r[1] == "different" and r[0] in DAILY]
    bad = [r for r in res if r[1] != "same" and not (r[1] == "different" and r[0] in DAILY)]
    return same, bad, daily


def counts(pages, same, page_bad, daily, parts, pictures):
    """The totals in words, page results and picture results apart (audit 28 Dec 2026): the first line always adds up to
    the pages built. Connection failures are named inside each count."""
    err = lambda rs: sum(r[1] == "error" for r in rs)
    return [f"Pages: {pages} built; {len(same)} the same on {LIVE}; {len(page_bad)} not the same "
            f"({err(page_bad)} of them could not be reached, not an alert); "
            f"{len(daily)} that change by themselves (daily pages, the quiz leaderboard)",
            f"Differences in the parts of pages (photos named, links, sources, titles, structured data): {len(parts)}",
            f"Pictures: {len(pictures)} problem(s) ({err(pictures)} of them could not be reached, not an alert)"]


def main():
    pages = sorted(os.path.relpath(os.path.join(d, f), SITE) for d, _, fs in os.walk(SITE) for f in fs
                   if f.endswith(".html") and f != "404.html" and not f.startswith("google"))
    start = published()
    with cf.ThreadPoolExecutor(16) as ex:
        res = list(ex.map(check, pages))
    same, page_bad, daily = sort_results(res)
    today = datetime.datetime.now(datetime.timezone.utc).date().isoformat()
    # A new publish while the check ran, a build of another commit, or a site published on another day (some lines change
    # with the date): the parts that differ are then listed, not alerted.
    want = os.environ.get("LIVE_COMMIT", "")
    exact = bool(want) and start == published() and start[0] == want and start[1] == today
    parts = together(EXTRA)
    # today_pictures() checks the pictures can be decoded, not just that the address answers
    pictures = shared_pictures() + sample_pictures(today) + today_pictures()
    bad = page_bad + parts + pictures
    totals = counts(len(pages), same, page_bad, daily, parts, pictures)
    print(f"Live site published from {start[0][:8] or 'unknown'} on {start[1] or 'unknown'}; "
          + ("compared with that exact version" if exact else "not the same version or day as this build, so parts that differ are only listed"))
    print("\n".join(totals))
    for a, kind, note in bad[:200]:
        print(f"  {kind}: {a}" + (f"\n      {note}" if note else ""))
    summary = os.environ.get("GITHUB_STEP_SUMMARY")
    if summary:
        with open(summary, "a") as f:
            f.write("## Live site check\n\n" + "\n\n".join(totals) + "\n\n" + "".join(f"- {k}: `{a}`\n" for a, k, _ in bad[:200]))
    # Every defect counts as a failure (the workflow then leaves an alert for the chat on pc-alerts): missing pages and
    # pictures, lost scripts, footers, main content or head tags, wrong redirects, "not found" pages with 200, and
    # pages that answered an HTTP error on every try. A page that only differs in words is a note (usually a deploy
    # still on its way), and so is a page that could not be reached, unless so many could not that the check itself
    # did not really happen (audit 21 Dec 2026).
    alerts = [r for r in bad if r[1] not in ("different", "error") and (exact or not r[1].startswith("different "))]
    errors = [r for r in bad if r[1] == "error"]
    if len(errors) > max(20, len(pages) // 20):
        alerts.append(("(whole site)", "could not check", f"{len(errors)} addresses could not be reached ({sum(r[1] == 'error' for r in page_bad)} of {len(pages)} pages, the rest pictures)"))
    with open("live-alerts.txt", "w", encoding="utf-8") as f:
        f.write("".join(f"{k}: {a}" + (f" ({n.splitlines()[0][:150]})" if n else "") + "\n" for a, k, n in alerts[:60]))
    if summary and errors:
        with open(summary, "a") as f:
            f.write(f"\n{len(errors)} page(s) or picture(s) could not be reached (connection problems, not counted as defects).\n")
    sys.exit(1 if alerts else 0)


if __name__ == "__main__":
    main()
