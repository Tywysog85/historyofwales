#!/usr/bin/env python3
"""Compare every page of a fresh build (_site/) with the live site, page by page.

Run by .github/workflows/live-check.yml every day at 09:30 (or by hand: Actions tab -> Live site check -> Run workflow).
For each .html page it fetches the live address and compares the words inside <main> (scripts, styles and tags left
out), so it shows whether everything merged into main has really reached historyofwales.cymru.
    python3 tools/live_check.py [_site] [https://historyofwales.cymru]
"""
import concurrent.futures as cf, html, os, re, sys, time, urllib.error, urllib.parse, urllib.request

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


def main():
    pages = sorted(os.path.relpath(os.path.join(d, f), SITE) for d, _, fs in os.walk(SITE) for f in fs
                   if f.endswith(".html") and f != "404.html" and not f.startswith("google"))
    with cf.ThreadPoolExecutor(16) as ex:
        res = list(ex.map(check, pages))
    same, bad, daily = sort_results(res)
    bad += today_pictures()   # checks the pictures can be decoded, not just that the address answers
    print(f"{len(pages)} pages built; {len(same)} the same on {LIVE}; {len(bad)} not the same; "
          f"{len(daily)} pages that change by themselves (daily pages, the quiz leaderboard)"
          f"; {sum(r[1] == 'error' for r in bad)} could not be reached (connection failures, not an alert)")
    for a, kind, note in bad[:200]:
        print(f"  {kind}: {a}" + (f"\n      {note}" if note else ""))
    summary = os.environ.get("GITHUB_STEP_SUMMARY")
    if summary:
        with open(summary, "a") as f:
            f.write(f"## Live site check\n\n{len(pages)} pages built, **{len(same)} the same on the live site**, "
                    f"{len(bad)} not the same.\n\n" + "".join(f"- {k}: `{a}`\n" for a, k, _ in bad[:200]))
    # Every defect counts as a failure (the workflow then leaves an alert for the chat on pc-alerts): missing pages and
    # pictures, lost scripts, footers, main content or head tags, wrong redirects, "not found" pages with 200, and
    # pages that answered an HTTP error on every try. A page that only differs in words is a note (usually a deploy
    # still on its way), and so is a page that could not be reached, unless so many could not that the check itself
    # did not really happen (audit 21 Dec 2026).
    alerts = [r for r in bad if r[1] not in ("different", "error")]
    errors = [r for r in bad if r[1] == "error"]
    if len(errors) > max(20, len(pages) // 20):
        alerts.append(("(whole site)", "could not check", f"{len(errors)} of {len(pages)} pages could not be reached"))
    with open("live-alerts.txt", "w", encoding="utf-8") as f:
        f.write("".join(f"{k}: {a}" + (f" ({n.splitlines()[0][:150]})" if n else "") + "\n" for a, k, n in alerts[:60]))
    if summary and errors:
        with open(summary, "a") as f:
            f.write(f"\n{len(errors)} page(s) could not be reached (connection problems, not counted as defects).\n")
    sys.exit(1 if alerts else 0)


if __name__ == "__main__":
    main()
