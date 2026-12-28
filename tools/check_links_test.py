#!/usr/bin/env python3
"""Tests for tools/check_links.py, with no network: every website answer here is made up (audit 21 Dec 2026).
Run: python3 tools/check_links_test.py"""
import contextlib, io, os, shutil, socket, sys, tempfile
import urllib.error, urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check_links as c  # noqa: E402

fails = []
c.PAUSE = 0
slept = []
real_sleep, real_open = c.time.sleep, urllib.request.urlopen
c.time.sleep = lambda s: s and slept.append(s)   # no real waiting: the waits asked for (not PAUSE 0) are written down

# ---- reading addresses from pages: entities, quotes, #parts, own site ----
tmp = tempfile.mkdtemp()
c.SITE = tmp
os.makedirs(os.path.join(tmp, "en"))
PAGE = """<p><a href="https://web.archive.org/web/2016/https://coflein.gov.uk/en/site/43/details/ST+DWYNWEN&#x27;S+CHURCH/#top">a</a>
<a href='https://example.org/it&#39;s?a=1&amp;b=2&amp;c=3#part'>b</a>
<a href="https://example.org/q?x=1&amp;y=2">c</a>
<a href="https://web.archive.org/web/2015/http://example.com/page?id=4#frag">d</a>
<a href="https://example.org/q?x=1&amp;y=2">same page twice</a>
<a href="https://example.org/Llyfrau%27r_Ford_Gron">already %27</a>
<a href="https://example.org/Saint's_Day#Life">plain apostrophe, real #part</a>
<a href="#local">e</a> <a href="mailto:a@b.c">f</a> <a href="/en/places/">g</a>
<a href="https://historyofwales.cymru/en/">own site</a> <a href="https://www.historyofwales.cymru/cy/">own site, www</a>
<a href="https://nothistoryofwales.cymru/">someone else's</a></p>"""
for name in ("a.html", "b.html"):
    open(os.path.join(tmp, "en", name), "w", encoding="utf-8").write(PAGE)
where = c.collect()
want = {
    "https://web.archive.org/web/2016/https://coflein.gov.uk/en/site/43/details/ST+DWYNWEN'S+CHURCH/",   # &#x27; kept as '
    "https://example.org/it's?a=1&b=2&c=3",                                                                # &#39;, &amp;, single quotes
    "https://example.org/q?x=1&y=2",                                                                       # several query parts
    "https://web.archive.org/web/2015/http://example.com/page?id=4",                                       # a URL inside a URL; real #part off
    "https://example.org/Llyfrau%27r_Ford_Gron",                                                           # %27 left alone
    "https://example.org/Saint's_Day",                                                                     # plain ' kept, #Life off
    "https://nothistoryofwales.cymru/",                                                                    # not the site's own
}
if set(where) != want:
    fails.append(f"addresses read:\n    got  {sorted(where)}\n    want {sorted(want)}")
if sorted(where.get("https://example.org/q?x=1&y=2", [])) != ["en/a.html", "en/b.html"]:
    fails.append(f"each page once: {where.get('https://example.org/q?x=1&y=2')}")
for host, mine in (("historyofwales.cymru", True), ("www.historyofwales.cymru", True), ("nothistoryofwales.cymru", False),
                   ("historyofwales.cymru.evil.com", False), ("tywysog85.github.io", True), ("eviltywysog85.github.io", False)):
    if c.own(host) != mine:
        fails.append(f"own({host}) should be {mine}")

# ---- non-ASCII addresses: sent UTF-8 %-encoded, %XX never doubled ----
for page, sent in (
        ("https://cy.wikisource.org/wiki/Y_Cywyddwyr_Llyfrau%27r_Ford_Gron/Siôn_y_Glyn",
         "https://cy.wikisource.org/wiki/Y_Cywyddwyr_Llyfrau%27r_Ford_Gron/Si%C3%B4n_y_Glyn"),
        ("https://example.org/Gŵyl_Dewi?q=Llŷn&x=Tâl", "https://example.org/G%C5%B5yl_Dewi?q=Ll%C5%B7n&x=T%C3%A2l"),
        ("https://example.org/ê/î/û/ï/ë", "https://example.org/%C3%AA/%C3%AE/%C3%BB/%C3%AF/%C3%AB"),
        ("https://example.org/it's?a=1&b=2#top", "https://example.org/it's?a=1&b=2#top"),
        ("https://web.archive.org/web/2015/http://example.com/a%20b", "https://web.archive.org/web/2015/http://example.com/a%20b")):
    if c.request_url(page) != sent:
        fails.append(f"request_url({page}) = {c.request_url(page)}, want {sent}")


# ---- made-up answers ----
class Resp(io.BytesIO):
    def __init__(self, url, body="", ctype="text/html; charset=utf-8", status=200):
        super().__init__(body.encode("utf-8"))
        self.url, self.status, self.headers = url, status, {"Content-Type": ctype}

    def geturl(self):
        return self.url


asked = []


def fake(answers):
    """answers: method -> list of answers in turn (an int is an HTTP error, a (code, retry-after) pair an error that
    says Retry-After, a Resp a page). The last answer repeats."""
    queue = {m: list(a) if isinstance(a, list) else [a] for m, a in answers.items()}

    def opener(req, timeout=None):
        asked.append((req.get_method(), req.full_url))
        q = queue[req.get_method()]
        a = q.pop(0) if len(q) > 1 else q[0]
        if isinstance(a, Resp):
            return a
        if isinstance(a, BaseException):
            raise a
        code, wait = a if isinstance(a, tuple) else (a, None)
        raise urllib.error.HTTPError(req.full_url, code, "x", {"Retry-After": wait} if wait is not None else {}, None)
    return opener


def run(url, answers):
    urllib.request.urlopen = fake(answers)
    return c.ask(url)[1]


# 404/410 count as broken only when GET said so (Ifan, 21 Dec 2026); a HEAD-only 410 goes to "check by hand".
for answers, kind in (({"GET": Resp("https://example.org/fine", "<title>Merthyr Rising 1831</title>")}, "ok"),
                      ({"GET": 410}, "http"), ({"GET": 404}, "http"), ({"GET": 405, "HEAD": 410}, "hand"),
                      ({"GET": 403}, "refused"), ({"GET": 401}, "refused"), ({"GET": 429}, "limited"),
                      ({"GET": urllib.error.URLError(c.ssl.SSLCertVerificationError("certificate verify failed"))}, "ssl"),
                      ({"GET": urllib.error.URLError("timed out")}, "timeout")):
    c._hosts.clear()
    got = run("https://example.org/fine", answers)[0]
    if got != kind:
        fails.append(f"answers {answers}: kind {got}, want {kind}")
if c.section("http", 410) != "broken" or c.section("hand", 410) == "broken" or c.section("refused", 403) == "broken":
    fails.append("only a GET 404/410 is broken")
c._hosts.clear()
asked.clear()
run("https://cy.wikisource.org/wiki/Siôn_y_Glyn", {"GET": Resp("https://cy.wikisource.org/wiki/Si%C3%B4n_y_Glyn", "<title>Siôn y Glyn</title>")})
if asked != [("GET", "https://cy.wikisource.org/wiki/Si%C3%B4n_y_Glyn")]:
    fails.append(f"non-ASCII address sent as {asked}")

# ---- wrong destinations: listed by hand, never broken on words alone ----
CASES = (
    ("https://theedgesusu.co.uk/film/2015/review/", "https://theedgesusu.co.uk/film/2015/review/",
     "<title>The Edge</title><h1>Best UK casino sites</h1>", "wrong"),
    ("https://theedgesusu.co.uk/features/2014/", "https://theedgesusu.co.uk/features/2014/",
     "<title>The Edge</title><p>Our guide to online casinos, free spins and the best slots this year.</p>", "wrong"),
    ("https://www.llancaiachfawr.co.uk/history/", "https://www.llancaiachfawr.co.uk/history/",
     "<title>Llancaiach Fawr</title><p>Top non-GamStop casinos for UK players.</p>", "wrong"),
    ("https://example.org/a", "https://example.org/a", "<title>Hari ini</title><p>situs slot gacor terpercaya</p>", "wrong"),
    ("https://oldsite.org.uk/page", "https://oldsite.org.uk/page", "<title>oldsite.org.uk</title><p>This domain is for sale!</p>", "wrong"),
    ("https://oldsite.org.uk/page", "https://oldsite.org.uk/page", "<p>Looks like this domain isn't connected to a website yet!</p>", "wrong"),
    ("https://example.org/a", "https://example.org/a", "<title>Error</title><p>An error occurred.</p>", "wrong"),
    ("https://example.org/a", "https://example.org/a", "<title>Page not found | Example</title>", "soft404"),
    ("https://example.org/a", "https://example.org/login?next=/a", "<title>Example</title>", "login"),
    ("https://example.org/a", "https://example.org/a", "<title>Sign in</title><form><input type=\"password\"></form>", "login"),
    ("https://www.museum.wales/cy/collections/", "https://www.museum.wales/collections/", "<title>Collections</title>", "lang"),
    ("https://cy.example.org/hanes", "https://www.example.org/history", "<title>History</title>", "lang"),
    ("https://example.org/deep/page", "https://example.org/", "<title>Home</title>", "wrong"),
    ("https://example.org/a", "https://another.org/a", "<title>A</title>", "wrong"),
    ("https://www.museum.wales/cy/collections/", "https://museum.wales/cy/collections/", "<title>Casgliadau</title>", "ok"),
    ("https://example.org/swansea", "https://example.org/swansea", "<title>Swansea Grand Theatre</title><p>Near the casino.</p>", "ok"),
)
for url, final, body, kind in CASES:
    c._hosts.clear()
    got = run(url, {"GET": Resp(final, body)})
    if got[0] != kind:
        fails.append(f"{url} -> {final} {body[:40]!r}: kind {got[0]}, want {kind}")
    if kind in ("wrong", "lang", "login") and c.section(got[0], got[1]) == "broken":
        fails.append(f"{url}: words alone made it broken")
if not c.SUSPECT.search("Slot Gacor Hari Ini") or c.SUSPECT.search("Merthyr Rising 1831"):
    fails.append("gambling/parked title words wrong")
for words, soft in (("Page not found | Cynon Culture", True), ("The resource cannot be found.", True),
                    ("404 - File or directory not found.", True), ("Colin Jackson: 110m hurdles", False)):
    if bool(c.SOFT404.search(words)) != soft:
        fails.append(f"soft 404 test wrong for {words!r}")

# ---- Retry-After and per-website backoff ----
c._hosts.clear(); slept.clear()
got = run("https://busy.example/a", {"GET": [(429, "2"), Resp("https://busy.example/a", "<title>A</title>")]})
if got[0] != "ok" or slept != [2]:
    fails.append(f"Retry-After 2 then 200: {got}, waited {slept}")
c._hosts.clear(); slept.clear()
got = run("https://busy.example/b", {"GET": (503, "3600")})
if c._hosts["busy.example"]["deferred"] == "" or slept:
    fails.append(f"Retry-After 3600 should defer the website without waiting: {got}, waited {slept}")
c._hosts.clear(); asked.clear()
for n in range(c.HOST_FAILS + 3):
    got = run(f"https://www.amazon.co.uk/dp/{n}", {"GET": 503})
if got[0] != "deferred" or len(asked) != c.HOST_FAILS:
    fails.append(f"after {c.HOST_FAILS} identical 503s the website should be left: last {got}, asked {len(asked)}")
if c.section("deferred", 0) == "broken":
    fails.append("deferred is never broken")
c._hosts.clear(); asked.clear()
for n in range(c.HOST_FAILS + 1):     # mixed failures are not identical: keep asking
    run(f"https://mixed.example/{n}", {"GET": 503 if n % 2 else urllib.error.URLError("timed out")})
if len(asked) != c.HOST_FAILS + 1:
    fails.append(f"mixed failures deferred too early: asked {len(asked)}")
c._hosts.clear(); asked.clear()
old_budget, c.HOST_BUDGET = c.HOST_BUDGET, -1
run("https://slow.example/1", {"GET": Resp("https://slow.example/1", "<title>A</title>")})
got = run("https://slow.example/2", {"GET": Resp("https://slow.example/2", "<title>A</title>")})
c.HOST_BUDGET = old_budget
if got[0] != "deferred" or len(asked) != 1:
    fails.append(f"time budget: {got}, asked {len(asked)}")

# ---- name look-ups that fail: broken only when both say "no such name"; anything unsure is never broken ----
NONAME = socket.gaierror(socket.EAI_NONAME, "Name or service not known")
AGAIN = socket.gaierror(socket.EAI_AGAIN, "Temporary failure in name resolution")
FOUND = [(socket.AF_INET, socket.SOCK_STREAM, 6, "", ("192.0.2.1", 443))]
real_lookup = socket.getaddrinfo
for first, second, kind, broken in ((NONAME, NONAME, "dns", True), (AGAIN, AGAIN, "dnswait", False),
                                    (NONAME, AGAIN, "dnswait", False), (AGAIN, NONAME, "dnswait", False),
                                    (NONAME, FOUND, "dnswait", False), (AGAIN, FOUND, "dnswait", False),
                                    (NONAME, OSError("network is unreachable"), "dnswait", False)):
    looked = []

    def lookup(host, port, *rest, **named):
        looked.append((host, port))
        if isinstance(second, BaseException):
            raise second
        return second

    c._hosts.clear(); slept.clear()
    socket.getaddrinfo = lookup
    try:
        got = run("https://names.example/a", {"GET": urllib.error.URLError(first)})
    finally:
        socket.getaddrinfo = real_lookup
    if got[0] != kind or (c.section(got[0], got[1]) == "broken") != broken:
        fails.append(f"look-ups {first!r} then {second!r}: {got}, want {kind}, broken {broken}")
    if second is FOUND and got[2] != "name look-up failed once, then worked":
        fails.append(f"a second look-up that works should stay a hiccup: {got}")
    if looked != [("names.example", 443)] or slept != [5]:
        fails.append(f"one more look-up after 5 seconds: looked {looked}, waited {slept}")

# ---- generated shop searches: checked here, a few asked, a different few each week ----
amazon = [f"https://www.amazon.co.uk/s?k=Book+{n:02d}+Jones&i=stripbooks" for n in range(12)]
abe = [f"https://www.abebooks.co.uk/servlet/SearchResults?kn=Llyfr+{n:02d}&sts=t" for n in range(8)]
bad = ["https://www.amazon.co.uk/s?k=&i=stripbooks", "https://www.amazon.co.uk/s?k=Llŷn Peninsula&i=stripbooks",
       "http://www.abebooks.co.uk/servlet/SearchResults?kn=Gwyn&sts=t"]
other = ["https://www.abebooks.co.uk/9781907322686/Early-Welsh-Gnomic-Nature-Poetry-190732268X/plp", "https://www.amazon.com/s?k=x"]
for u in amazon + abe:
    if c.search_problem(u):
        fails.append(f"good search refused: {u}: {c.search_problem(u)}")
for u in bad:
    if not c.search_problem(u):
        fails.append(f"bad search passed: {u}")
for u in other:
    if c.shop_search(u):
        fails.append(f"not a generated search: {u}")
s1, u1, b1 = c.sample_searches(amazon + abe + bad + other, week=1)
s2, _, _ = c.sample_searches(amazon + abe + bad + other, week=2)
if len(s1) != 2 * c.SAMPLE or len(u1) != len(amazon) + len(abe) - 2 * c.SAMPLE or sorted(b1) != sorted(bad):
    fails.append(f"sample sizes: sampled {len(s1)}, untested {len(u1)}, bad {b1}")
if set(s1) == set(s2) or set(s1) & set(u1) or any(u in s1 + u1 for u in other):
    fails.append("samples should rotate by week and never overlap the untested ones")
seen = set()
for week in range(1, 6):
    seen |= set(c.sample_searches(amazon, week=week)[0])
if seen != set(amazon):
    fails.append("over a few weeks every search should be asked")

# ---- the previous report: new / still broken / no longer listed ----
prev = os.path.join(tmp, "old-report.md")
open(prev, "w", encoding="utf-8").write("# Broken links\n\n## Broken (2)\n\n- https://a.example/x (404): on en/a.html\n"
                                        "- https://b.example/y (410): on en/b.html\n\n## Check by hand (1)\n\n- https://c.example/z (x): on en/a.html\n")
if c.previous_broken(prev) != {"https://a.example/x", "https://b.example/y"}:
    fails.append(f"previous report read wrong: {c.previous_broken(prev)}")

# ---- a whole run on the little site, no network: every website gives 404 except the archive ----
c._hosts.clear()
c.ROOT = tmp
open(os.path.join(tmp, "en", "c.html"), "w", encoding="utf-8").write(
    "".join(f'<a href="{u.replace("&", "&amp;")}">x</a>' for u in amazon + abe) + '<a href="https://a.example/x">x</a>')


def site(req, timeout=None):
    asked.append((req.get_method(), req.full_url))
    if "web.archive.org" in req.full_url:
        return Resp(req.full_url, "<title>Archived</title>")
    raise urllib.error.HTTPError(req.full_url, 404, "x", {}, None)


asked.clear()
urllib.request.urlopen = site
with contextlib.redirect_stdout(io.StringIO()):   # keep the test output short
    c.main(["--previous", prev])
report = open(os.path.join(tmp, "link-report.md"), encoding="utf-8").read()
if sum("amazon" in u for _, u in asked) != c.SAMPLE or sum("abebooks" in u for _, u in asked) != c.SAMPLE:
    fails.append(f"whole run asked {sum('amazon' in u for _, u in asked)} Amazon searches, want {c.SAMPLE}")
for words in ("## Confirmed broken", "https://a.example/x (404; still broken)", "## No longer listed: check (1)", "- https://b.example/y",
              "## Wrong language", "## Login required", "## Access denied (401/403)", "## Rate limited (429)", "## Certificate problem",
              "## Timeout", "## Deferred", "## Locally validated generated search (20)", "Untested this run (well made, not asked; not counted as ok): 10",
              "## Verified ok (2)", "new)", f"addresses, {len(asked)} attempted, 0 deferred)"):
    if words not in report:
        fails.append(f"report lacks {words!r}")
if "repaired" in report.lower():
    fails.append("the report must never say repaired")

# ---- the first line of the report: 100 addresses queued, 15 of them on a website already left alone this run ----
little = os.path.join(tmp, "hundred")
os.makedirs(os.path.join(little, "en"))
hundred = [f"https://site{n}.example/a" for n in range(85)] + [f"https://stopped.example/{n}" for n in range(15)]
open(os.path.join(little, "en", "a.html"), "w", encoding="utf-8").write("".join(f'<a href="{u}">x</a>' for u in hundred))
c.SITE = c.ROOT = little
c._hosts.clear(); asked.clear()
c._hosts["stopped.example"]["deferred"] = "stopped for the test"


def fine(req, timeout=None):
    asked.append((req.get_method(), req.full_url))
    return Resp(req.full_url, "<title>A</title>")


urllib.request.urlopen = fine
with contextlib.redirect_stdout(io.StringIO()):
    c.main([])
report = open(os.path.join(little, "link-report.md"), encoding="utf-8").read()
if len(asked) != 85 or any("stopped.example" in u for _, u in asked):
    fails.append(f"100 queued, 15 deferred: {len(asked)} requests made, want 85")
for words in ("(100 addresses, 85 attempted, 15 deferred). Made by", "## Deferred (15)", "## Verified ok (85)", "## Confirmed broken (0)"):
    if words not in report:
        fails.append(f"100 queued, 15 deferred: report lacks {words!r}")

urllib.request.urlopen, c.time.sleep = real_open, real_sleep
shutil.rmtree(tmp)
print("check_links tests: " + ("all passed" if not fails else "FAILED\n  " + "\n  ".join(fails)))
sys.exit(1 if fails else 0)
