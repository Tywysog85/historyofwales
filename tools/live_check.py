#!/usr/bin/env python3
"""Compare every page of a fresh build (_site/) with the live site, page by page.

Run by .github/workflows/live-check.yml every day at 09:30 (or by hand: Actions tab -> Live site check -> Run workflow).
For each .html page it fetches the live address and compares the words inside <main> (scripts, styles and tags left
out), so it shows whether everything merged into main has really reached historyofwales.cymru.
    python3 tools/live_check.py [_site] [https://historyofwales.cymru]
"""
import concurrent.futures as cf, html, os, re, sys, urllib.parse, urllib.request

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
    s = re.sub(r"<(script|style|svg)\b.*?</\1>", " ", s, flags=re.S)
    s = re.sub(r"<[^>]+>", " ", s)
    return " ".join(html.unescape(s).split())

def address(rel):
    a = "/" + rel.replace(os.sep, "/")
    if a.endswith("/index.html"): return a[: -len("index.html")]
    return a[:-5] if a.endswith(".html") else a

def check(rel):
    a = address(rel)
    want = words(open(os.path.join(SITE, rel), encoding="utf-8", errors="replace").read())
    for attempt in range(3):
        try:
            req = urllib.request.Request(LIVE + a, headers={"User-Agent": "history-of-wales-live-check"})
            with urllib.request.urlopen(req, timeout=30) as r:
                raw = r.read().decode("utf-8", "replace")
            # a live page with no scripts or no footer is broken even when its words match (27 Nov 2026: the timeline,
            # quiz, People and map pages went live like that, with dead search boxes and buttons)
            if "<main" in raw and ("site.js?v=" not in raw or "</footer>" not in raw):
                return a, "missing scripts or footer", ""
            if a.rstrip("/").split("/")[-1] in KEY and "app.js?v=" not in raw:
                return a, "missing its app.js", ""
            got = words(raw)
            break
        except urllib.error.HTTPError as e:
            if e.code == 404: return a, "missing", ""
            err = f"HTTP {e.code}"
        except Exception as e:  # network hiccup: try again
            err = str(e)[:80]
    else:
        return a, "error", err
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

def today_pictures():
    """The daily pictures on /en/today and /cy/today must be real 1080 x 1080 JPEGs after every redirect, and the download
    button must fetch the same file as the picture (audit 14 Dec 2026: a /cards/* redirect made both an HTML page with HTTP 200)."""
    bad = []
    for pg in ("/en/today", "/cy/today"):
        try:
            raw = urllib.request.urlopen(urllib.request.Request(LIVE + pg, headers={"User-Agent": "history-of-wales-live-check"}), timeout=30).read().decode("utf-8", "replace")
        except Exception as e:
            bad.append((pg, "missing", f"page: {str(e)[:80]}")); continue
        # pages carry <base href="/">, so a relative address starts from the site root, not the page
        bm = re.search(r'<base href="([^"]*)"', raw)
        base = urllib.parse.urljoin(LIVE + pg, bm.group(1)) if bm else LIVE + pg
        # compare where the download links lead, not how they are written ("share/x.jpg" and "/share/x.jpg" are the same file)
        dls = {urllib.parse.urljoin(base, html.unescape(h)) for h in re.findall(r'href="([^"]+)" download=', raw)}
        for img in re.findall(r'<figure class="today-fig"><img src="([^"]+)"', raw):
            url = urllib.parse.urljoin(base, html.unescape(img))
            dl = url in dls
            try:
                with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "history-of-wales-live-check"}), timeout=30) as r:
                    ct, body = r.headers.get("Content-Type", ""), r.read()
                size = jpeg_size(body)
            except Exception as e:
                ct, size = str(e)[:60], None
            if not ct.startswith("image/jpeg") or size != (1080, 1080) or not dl:
                bad.append((pg, "missing daily picture", f"{url}: {ct}, size {size}, download link {'ok' if dl else 'does not match'}"))
    return bad

pages = sorted(os.path.relpath(os.path.join(d, f), SITE) for d, _, fs in os.walk(SITE) for f in fs
               if f.endswith(".html") and f != "404.html" and not f.startswith("google"))
with cf.ThreadPoolExecutor(16) as ex:
    res = list(ex.map(check, pages))
same = [r for r in res if r[1] == "same"]
bad = [r for r in res if r[1] != "same" and r[0] not in DAILY]
daily = [r for r in res if r[1] != "same" and r[0] in DAILY]
bad += today_pictures()   # checks the pictures can be decoded, not just that the address answers
print(f"{len(pages)} pages built; {len(same)} the same on {LIVE}; {len(bad)} not the same; "
      f"{len(daily)} pages that change by themselves (daily pages, the quiz leaderboard)")
for a, kind, note in bad[:200]:
    print(f"  {kind}: {a}" + (f"\n      {note}" if note else ""))
summary = os.environ.get("GITHUB_STEP_SUMMARY")
if summary:
    with open(summary, "a") as f:
        f.write(f"## Live site check\n\n{len(pages)} pages built, **{len(same)} the same on the live site**, "
                f"{len(bad)} not the same.\n\n" + "".join(f"- {k}: `{a}`\n" for a, k, _ in bad[:200]))
# Only a page that is missing from the live site counts as a failure (the workflow then leaves an alert for the chat on pc-alerts).
# A page that differs is listed in the summary as a note: it is usually a deploy still on its way.
missing = [r for r in bad if r[1].startswith("missing")]
sys.exit(1 if missing else 0)
