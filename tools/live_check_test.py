#!/usr/bin/env python3
"""Simulated failures for tools/live_check.py, with no network (audit 21 Dec 2026). Run: python3 tools/live_check_test.py
Checks that a daily page (home pages, daily, weekly quiz, On This Day) is only let off for an ordinary difference in
words, never when it is missing or has lost its scripts, footer or app.js; that a connection failure stays its own kind;
and that the Today pages must carry both daily pictures as real 1080 x 1080 JPEGs with matching download links."""
import importlib.util, os, sys, tempfile, urllib.error

HERE = os.path.dirname(os.path.abspath(__file__))
tmp = tempfile.mkdtemp()
sys.argv = ["live_check.py", tmp, "https://live.test"]
spec = importlib.util.spec_from_file_location("live_check", os.path.join(HERE, "live_check.py"))
lc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(lc)

GOOD = '<main>Hello {w}</main><script src="site.js?v=1"></script><footer></footer>'
FILES = {"index.html": "/", "cy/index.html": "/cy/", "en/daily.html": "/en/daily", "en/weekly-quiz.html": "/en/weekly-quiz",
         "cy/weekly-quiz.html": "/cy/weekly-quiz", "en/onthisday.html": "/en/onthisday", "cy/onthisday.html": "/cy/onthisday",
         "cy/daily.html": "/cy/daily", "en/people/index.html": "/en/people/"}
for rel in FILES:
    os.makedirs(os.path.dirname(os.path.join(tmp, rel)) or tmp, exist_ok=True)
    open(os.path.join(tmp, rel), "w").write(GOOD.format(w="built"))

LIVE = {}   # address -> page text, an exception, or (content type, bytes)
FINAL = {}   # address -> where it ends after redirects (default: itself)
def fake(url, final=False):
    v = LIVE[url]
    if isinstance(v, Exception): raise v
    r = v if isinstance(v, tuple) else ("text/html", v.encode())
    return r + ((FINAL.get(url, url),) if final else ())
lc.time.sleep = lambda s: None
lc.fetch = fake

def http(code): return urllib.error.HTTPError("u", code, "x", {}, None)
L = "https://live.test"
LIVE.update({
    L + "/": http(404),                                                    # home page gone
    L + "/cy/": "<main>Hello built</main><footer></footer>",               # Welsh home lost its scripts
    L + "/en/daily": '<main>Hello built</main><script src="site.js?v=1"></script>',   # daily page lost its footer
    L + "/cy/daily": GOOD.format(w="today"),                               # ordinary daily difference: let off
    L + "/en/weekly-quiz": GOOD.format(w="leaderboard"),                   # ordinary difference: let off
    L + "/cy/weekly-quiz": http(404),                                      # quiz gone
    L + "/en/onthisday": OSError("connection reset"),                      # network hiccup: "error", not an alert
    L + "/cy/onthisday": GOOD.format(w="built"),                           # same
    L + "/en/people/": GOOD.format(w="built"),                             # needs app.js and has none
})
res = {a: (k, n) for a, k, n in map(lc.check, FILES)}
same, bad, daily = lc.sort_results(list((a, k, n) for a, (k, n) in res.items()))
kinds = {a: k for a, k, _ in bad}
fails = []
def expect(cond, msg):
    if not cond: fails.append(msg)
expect(kinds.get("/") == "missing", f"home 404 must be missing, got {kinds.get('/')}")
expect(kinds.get("/cy/") == "missing scripts or footer", f"Welsh home without scripts, got {kinds.get('/cy/')}")
expect(kinds.get("/en/daily") == "missing scripts or footer", f"daily page without footer, got {kinds.get('/en/daily')}")
expect(kinds.get("/cy/weekly-quiz") == "missing", "weekly quiz 404 must be missing")
expect(kinds.get("/en/onthisday") == "error", "connection failure must stay 'error'")
expect(kinds.get("/en/people/") == "missing its app.js", "People page without app.js")
expect({a for a, *_ in daily} == {"/cy/daily", "/en/weekly-quiz"}, f"only ordinary differences let off, got {daily}")
expect("/cy/onthisday" in {a for a, *_ in same}, "unchanged On This Day page is the same")

# Final addresses, "not found" pages with 200, lost main content and head tags, persistent HTTP errors
HEADB = '<html lang="en"><head><title>P</title><link rel="canonical" href="https://x/en/a"><meta name="description" content="d"></head>'
for rel in ("en/a.html", "en/b.html", "en/c.html", "en/d.html", "en/e.html", "en/f.html", "en/g.html"):
    open(os.path.join(tmp, rel), "w").write(HEADB + GOOD.format(w="built"))
LIVE.update({L + a: HEADB + GOOD.format(w="built") for a in ("/en/a", "/en/b", "/en/c")})
FINAL.update({L + "/en/a": L + "/cy/a", L + "/en/b": L + "/", L + "/en/c": L + "/en/c"})
LIVE[L + "/en/d"] = HEADB.replace("<title>", '<link rel="canonical" href="https://historyofwales.cymru/404"><title>') + GOOD.format(w="Page Not Found")
LIVE[L + "/en/e"] = HEADB + '<script src="site.js?v=1"></script><footer></footer>'
LIVE[L + "/en/f"] = HEADB.replace("<head>", '<head><meta name="robots" content="noindex">') + GOOD.format(w="built")
LIVE[L + "/en/g"] = http(500)
r2 = {a: (k, n) for a, k, n in map(lc.check, ("en/a.html", "en/b.html", "en/c.html", "en/d.html", "en/e.html", "en/f.html", "en/g.html"))}
expect(r2["/en/a"][0] == "wrong address" and "other language" in r2["/en/a"][1], f"redirect to Welsh: {r2['/en/a']}")
expect(r2["/en/b"][0] == "wrong address" and "home page" in r2["/en/b"][1], f"redirect to home: {r2['/en/b']}")
expect(r2["/en/c"][0] == "same", f"unchanged page: {r2['/en/c']}")
expect(r2["/en/d"][0] == "not found page", f"soft 404: {r2['/en/d']}")
expect(r2["/en/e"][0] == "missing main content", f"no main: {r2['/en/e']}")
expect(r2["/en/f"][0] == "broken head" and "noindex" in r2["/en/f"][1], f"noindex: {r2['/en/f']}")
expect(r2["/en/g"][0] == "HTTP 500", f"persistent 500: {r2['/en/g']}")

# Today pages: both pictures, real JPEGs of 1080 x 1080, download links to the same file
def jpeg(w, h): return b"\xff\xd8\xff\xc0\x00\x11\x08" + h.to_bytes(2, "big") + w.to_bytes(2, "big") + b"\x03" + b"\x00" * 12
FIG = '<figure class="today-fig"><img src="share/today-{l}.jpg?d=20261221" width="1080"><a href="/share/today-{l}.jpg?d=20261221" download="x">'
LIVE.clear()
LIVE.update({L + "/en/today": '<base href="/">' + FIG.format(l="en") + FIG.format(l="cy"),
             L + "/cy/today": '<base href="/">',                                    # no figures at all
             L + "/share/today-en.jpg?d=20261221": ("image/jpeg", jpeg(1080, 1080)),
             L + "/share/today-cy.jpg?d=20261221": ("text/html", b"<html>")})       # an HTML page, not a picture
tp = lc.today_pictures()
en = [n for p, k, n in tp if p == "/en/today"]
cy = [n for p, k, n in tp if p == "/cy/today"]
expect(len(en) == 1 and "today-cy.jpg" in en[0], f"/en/today: only the Welsh picture (HTML) is bad, got {en}")
expect(len(cy) == 2 and all("no picture" in n for n in cy), f"/cy/today with no figures must report both, got {cy}")
expect(all(k == "missing daily picture" for _, k, _ in tp), "kind is 'missing daily picture'")
LIVE[L + "/share/today-cy.jpg?d=20261221"] = ("image/jpeg", jpeg(1200, 630))
expect(any("size (1200, 630)" in n for _, _, n in lc.today_pictures()), "wrong size must be reported")
LIVE[L + "/share/today-cy.jpg?d=20261221"] = ("image/jpeg", jpeg(1080, 1080))
LIVE[L + "/cy/today"] = LIVE[L + "/en/today"]
expect(lc.today_pictures() == [], f"good pages pass, got {lc.today_pictures()}")
LIVE[L + "/en/today"] = LIVE[L + "/en/today"].replace('href="/share/today-en', 'href="/share/other-en')
expect(any("does not match" in n for _, _, n in lc.today_pictures()), "download link to another file must be reported")

# Photos, links, sources, titles, share pictures and structured data (Ifan's list, number 3, 28 Dec 2026)
def pg(photo="photos/a-1.webp", link="/en/b", src="https://biography.wales/x", title="P", img="https://historyofwales.cymru/og.png", ld='{"@type":"Person","name":"A","dateModified":"1"}'):
    return (f'<html lang="en"><head><title>{title}</title><meta property="og:image" content="{img}"><script type="application/ld+json">{ld}</script></head>'
            f'<main><img src="{photo}"><a class="x" href="{link}">b</a><a href="{src}">s</a><ul class="yn-list"><li><a href="https://news/{title}">n</a></li></ul></main>')
CARD = lc.CARD_SITE + "cards/person-a.jpg?v=12345678"
same_page = pg(photo=lc.PHOTO_SITE + "a-1.webp", link="https://historyofwales.cymru/en/b", img=CARD, ld='{"name":"A","@type":"Person","dateModified":"2"}')
expect(lc.part_problems("/en/a", pg(), same_page) == [], f"photos on their own site, a full address and a new change date are the same page, got {lc.part_problems('/en/a', pg(), same_page)}")
for part, change in (("photos", dict(photo="photos/b-2.webp")), ("links", dict(link="/en/c")), ("source links", dict(src="https://biography.wales/y")),
                     ("title and description", dict(title="Q")), ("structured data", dict(ld='{"@type":"Person","name":"B"}')), ("structured data", dict(ld='{"broken'))):
    got = [k for k, _ in lc.part_problems("/en/a", pg(), pg(**change))]
    expect(got == ["different " + part], f"a changed {part} must be reported, got {got}")
expect(lc.part_problems("/en/a", pg(src="http://biography.wales/x"), pg()) == [], "an http link that Cloudflare turned into https is the same link")
expect(lc.together([(f"/en/{i}", "different links", "lost 1") for i in range(9)]) == [("/en/0", "different links", "on 9 pages: lost 1")], "one fault on many pages is one line")
kinds3 = lambda a, img: [k for k, _ in lc.part_problems(a, pg(), pg(img=img))]
expect(kinds3("/cy/a", CARD) == ["wrong share picture"], "a Cymraeg page with the English share picture")
expect(kinds3("/en/a", "") == ["wrong share picture"], "a page with no share picture")
lc.SHARE.clear(); lc.SHARE.update({CARD.split("?")[0]: {"/en/a", "/en/b"}, lc.CARD_SITE + "cards/c.jpg": {"/en/c"}})
expect([a for a, *_ in lc.shared_pictures()] == ["/en/a"], "one share picture on two pages")
lc.PHOTOS.clear(); lc.PHOTOS.update({"gone.webp", "good.webp"}); lc.SHARE.clear()
LIVE[lc.PHOTO_SITE + "gone.webp"] = http(404); LIVE[lc.PHOTO_SITE + "good.webp"] = ("image/webp", b"x")
expect([(a.split("/")[-1], k) for a, k, _ in lc.sample_pictures("2026-12-28")] == [("gone.webp", "picture does not open")], "a photo that is not there")

# The totals: pages and pictures counted apart, and the pages add up (audit 28 Dec 2026)
t = lc.counts(10, [0] * 6, [("/a", "missing", ""), ("/b", "error", "")], [0] * 2, [("/c", "different links", "")],
              [("p1", "picture does not open", "404"), ("p2", "error", ""), ("p3", "error", "")])
expect("10 built; 6 the same" in t[0] and "; 2 not the same (1 of them" in t[0] and "; 2 that change" in t[0], f"page totals: {t[0]}")
expect(t[1].endswith(": 1") and "Pictures: 3 problem(s) (2 of them" in t[2], f"part and picture totals: {t[1:]}")

print("live_check tests: " + ("all passed" if not fails else "FAILED\n  " + "\n  ".join(fails)))
sys.exit(1 if fails else 0)
