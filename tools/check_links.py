"""Check every link from the site to other websites, and list the ones that are broken.

Run by .github/workflows/check-links.yml once a week (the cloud computer Claude works on cannot reach most websites).
It reads the built pages in _site/, finds each outside address once, and asks each website for it, gently: a few
requests at a time to any one website, with a pause between them, and a browser-like "who is asking" line.

Only clear answers count as broken: "not found" (404) or "gone" (410) to a GET, a website that no longer exists
(no such name), or a page that answers 200 but says "page not found". Everything else is listed apart, by kind
(wrong destination, wrong language, login, 401/403, 429, certificate, timeout, deferred), because a person opening
them in a browser usually gets the page, and words on a page alone never make a link "broken".

Shop searches the site makes for books (Amazon and AbeBooks, src/booklinks.py) are checked on this computer, and only
a few of them are asked of the shops each week, a different few each week (Amazon answered 1,459 of them with 503).
After a few identical failures (timeouts, 429, 503) a website is not asked again that run: the rest are "deferred".

Writes link-report.md (for the GitHub issue the workflow keeps up to date) and prints a summary.
Optional: --previous PATH, an older link-report.md, marks each broken link "new" or "still broken".
"""
import argparse
import collections
import concurrent.futures as cf
import datetime
import email.utils
import html
import itertools
import os
import re
import socket
import ssl
import sys
import threading
import time
import urllib.error
import urllib.parse
import urllib.request

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
SITE = os.path.join(ROOT, "_site")
OWN = ("historyofwales.cymru", "tywysog85.github.io", "localhost")
SKIP_HOSTS = ("fonts.googleapis.com", "fonts.gstatic.com", "gc.zgo.at", "historyofwales.goatcounter.com")
# The whole quoted href first, single or double quotes; entities decoded next (&#x27; is an apostrophe, not a #part);
# the real #part taken off last with urldefrag (audit 21 Dec 2026: the Coflein St Dwynwen copy was cut at "&#x27;").
HREF = re.compile(r"""\shref=(?:"([^"]*)"|'([^']*)')""")
# characters left as they are when an address is made safe to send: everything an address may hold, and % so that
# an %27 already there is not made %2527. Letters like ô ŵ ŷ become %C3%B4 and so on (UTF-8).
SAFE = ":/?#[]@!$&'()*+,;=%-._~"
READ = 65536          # bytes of a web page read to look for a "page not found" message; documents are never read whole
# words in a page's <title> or first heading that mean "not found" even though the server said 200 (a "soft 404")
SOFT404 = re.compile(r"page not found|404 not found|error 404|\b404\b.{0,20}not found|not found.{0,20}\b404\b|"
                     r"page (?:you requested |you are looking for )?(?:cannot|could not|can't|does not|doesn't) (?:be found|exist)|"
                     r"the resource cannot be found|file or directory not found|no longer available|tudalen heb ei chanfod", re.I)
# words in the title or first heading that mean an old website's name now leads somewhere else (gambling, spam, parked)
SUSPECT = re.compile(r"casino|slot gacor|online slots?|judi|togel|sports betting|sportsbook|poker online|bandar|domain (?:is )?for sale|buy this domain|parked (?:free|domain)|domain parking", re.I)
# the same in the page's text: one of the strong ones, or the weak ones again and again (see GAMBLING_WEAK_MIN)
GAMBLING = re.compile(r"non[- ]?gam ?stop|slot gacor|situs slot|togel|judi (?:online|slot|bola)|online casinos?|casino (?:bonus|online|sites?|reviews?)|free spins|sportsbook|no deposit bonus", re.I)
GAMBLING_WEAK = re.compile(r"\b(?:casinos?|slots?|betting|bookmakers?|poker|jackpot)\b", re.I)
GAMBLING_WEAK_MIN = 6
PARKED = re.compile(r"domain (?:name )?(?:is |may be )?for sale|buy this domain|this domain (?:name )?(?:is |has been )?parked|"
                    r"parked (?:free|domain|by)|domain parking|is available for purchase|hugedomains|sedoparking|afternic|dan\.com/buy", re.I)
WIX = re.compile(r"isn.t connected to a website|is not connected to a website|domain (?:has been |was )?disconnected", re.I)
# a title or first heading that is only an error message, on a page that answered 200
ERROR200 = re.compile(r"^(?:error|server error|an error (?:has )?occurred|something went wrong|internal server error|service unavailable|"
                      r"access denied|forbidden|bad request|website (?:is )?(?:unavailable|suspended)|account suspended)\b", re.I)
LOGIN_PATH = re.compile(r"/(?:log-?in|sign-?in|signin|sso|auth|idp|wp-login\.php|account/login|users?/login|cas/login)(?:[/?.]|$)", re.I)
LOGIN_WORDS = re.compile(r"^(?:log ?in|sign ?in|mewngofnodi|please (?:log|sign) in)\b", re.I)
UA = "Mozilla/5.0 (compatible; HistoryOfWalesLinkCheck/1.0; +https://historyofwales.cymru/en/about)"
PER_HOST = 3          # requests at once to any one website
PAUSE = 0.4           # seconds each worker waits after a request to the same website
TIMEOUT = 25
MAX_WAIT = 60         # longest Retry-After waited for; a website asking for longer is deferred for the rest of the run
HOST_FAILS = 5        # identical failures (timeout, 429, 503) from one website before the rest of it is deferred
HOST_BUDGET = 3600    # seconds of asking (all its workers added up, about 20 minutes at 3 at once) for one website a run
# Shop searches made by src/booklinks.py: (provider, host, path, the query part that holds the search words)
SHOPS = (("Amazon", "www.amazon.co.uk", "/s", "k"), ("AbeBooks", "www.abebooks.co.uk", "/servlet/SearchResults", "kn"))
SAMPLE = 5            # searches asked of each shop a run, a different few each ISO week


def pages():
    for base, _, files in os.walk(SITE):
        for f in files:
            if f.endswith(".html"):
                yield os.path.join(base, f)


def own(host):
    """True for the site's own names and any part of them (www.historyofwales.cymru), never for a name that only
    ends with the same letters (nothistoryofwales.cymru is someone else's)."""
    return any(host == d or host.endswith("." + d) for d in OWN)


def collect():
    where = collections.defaultdict(list)
    for p in pages():
        rel = os.path.relpath(p, SITE).replace(os.sep, "/")
        with open(p, encoding="utf-8") as fh:
            for m in HREF.finditer(fh.read()):
                url = urllib.parse.urldefrag(html.unescape(m.group(1) if m.group(1) is not None else m.group(2)).strip())[0]
                if not re.match(r"https?://[^/\s]", url) or any(c.isspace() for c in url):
                    continue
                host = _host(url)
                if own(host) or host in SKIP_HOSTS:
                    continue
                if rel not in where[url] and len(where[url]) < 3:   # one page cited three times fills one place, not three
                    where[url].append(rel)
    return where


def _host(url):
    return url.split("/")[2].split("@")[-1].split(":")[0].lower()


def request_url(url):
    """The address as it is sent: non-ASCII letters UTF-8 %-encoded, an %XX already there kept as it is.
    The reports always show the address as it is on the page."""
    p = urllib.parse.urlsplit(url)
    netloc = p.netloc
    if not netloc.isascii():
        try:
            netloc = netloc.encode("idna").decode("ascii")   # a name like caerdydd.cymru with ŵ in it
        except UnicodeError:
            pass
    rest = url[len(p.scheme) + 3 + len(p.netloc):]
    return f"{p.scheme}://{netloc}" + urllib.parse.quote(rest, safe=SAFE)


# ---- shop searches -------------------------------------------------------------------------------------------------

def shop_search(url):
    """Which shop's search page this address is (Amazon, AbeBooks), or None."""
    p = urllib.parse.urlsplit(url)
    for name, host, path, _ in SHOPS:
        if p.netloc.lower() == host and p.path == path:
            return name
    return None


def search_problem(url):
    """'' when a generated shop search is well made: https, the shop's own name and path, the address %-encoded
    (no spaces or non-ASCII letters), and search words that are not empty. Otherwise what is wrong."""
    p = urllib.parse.urlsplit(url)
    shop = [s for s in SHOPS if s[1] == p.netloc.lower() and s[2] == p.path]
    if not shop:
        return "not a shop search address"
    if p.scheme != "https":
        return "not https"
    if not re.fullmatch(r"[A-Za-z0-9%+._~&=-]*", p.query) or re.search(r"%(?![0-9A-Fa-f]{2})", p.query):
        return "search words not URL-encoded"
    words = urllib.parse.parse_qs(p.query).get(shop[0][3], [""])[0].strip()
    if not words:
        return "no search words"
    return ""


def sample_searches(urls, week=None):
    """Split shop searches into (sampled, untested, bad): each shop gives SAMPLE well-made searches to ask this run,
    starting further along its list each ISO week so that every search is asked in turn over the weeks."""
    week = datetime.date.today().isocalendar()[1] if week is None else week
    sampled, untested, bad = [], [], []
    for name, *_ in SHOPS:
        good = sorted(u for u in urls if shop_search(u) == name and not search_problem(u))
        bad += sorted(u for u in urls if shop_search(u) == name and search_problem(u))
        n = len(good)
        if not n:
            continue
        start = (week * SAMPLE) % n
        pick = {good[(start + i) % n] for i in range(min(SAMPLE, n))}
        sampled += [u for u in good if u in pick]
        untested += [u for u in good if u not in pick]
    return sampled, untested, bad


# ---- asking the websites -------------------------------------------------------------------------------------------

_locks = collections.defaultdict(lambda: threading.Semaphore(PER_HOST))
_hosts = collections.defaultdict(lambda: {"fails": collections.Counter(), "spent": 0.0, "deferred": ""})
_hosts_lock = threading.Lock()


def _bare(host):
    return host.lower().split(":")[0].removeprefix("www.")


def _is_cy(parts):
    """True for a Welsh-language address: cy.example.org, /cy/ in the path, or ?lang=cy."""
    if parts.netloc.lower().startswith("cy."):
        return True
    if "cy" in [s.lower() for s in parts.path.split("/")]:
        return True
    q = urllib.parse.parse_qs(parts.query)
    return any(v.lower() in ("cy", "cy-gb", "cy_gb") for k in ("lang", "locale", "language", "hl") for v in q.get(k, []))


def _text(head):
    """The words a reader sees in the first part of a page (no scripts, styles or tags)."""
    head = re.sub(r"<(script|style)\b.*?</\1>", " ", head, flags=re.S | re.I)
    return " ".join(html.unescape(re.sub(r"<[^>]+>", " ", head)).split())


def _look(url, final, ctype="", head=""):
    """An answer looked at more closely: (kind, code, note). 'wrong' for a gambling, parked, Wix 'not connected' or
    error page, or another website or the home page instead of a deep page; 'soft404' when the page says not found;
    'login' for a sign-in page; 'lang' when a Welsh address now gives the English page. Only GET reads the page."""
    moved = f" (now {final})" if final != url and final != request_url(url) else ""
    if "html" in ctype and head:
        t = re.search(r"<title[^>]*>(.*?)</title>", head, re.S | re.I)
        h1 = re.search(r"<h1[^>]*>(.*?)</h1>", head, re.S | re.I)
        words = _text((t.group(1) if t else "") + " " + (h1.group(1) if h1 else ""))
        body = _text(head)
        if SUSPECT.search(words):
            return ("wrong", 200, f"now looks like: {words[:80]}{moved}")
        if GAMBLING.search(body) or len(GAMBLING_WEAK.findall(body)) >= GAMBLING_WEAK_MIN:
            return ("wrong", 200, f"gambling words on the page{moved}")
        if PARKED.search(body) or PARKED.search(head):
            return ("wrong", 200, f"parked or for-sale domain{moved}")
        if WIX.search(body):
            return ("wrong", 200, f"web host says the domain is not connected{moved}")
        if SOFT404.search(words):
            return ("soft404", 200, f"page says: {words[:80]}{moved}")
        if ERROR200.search(words):
            return ("wrong", 200, f"error page answering 200: {words[:80]}{moved}")
        if LOGIN_WORDS.search(words) and re.search(r"<input[^>]+type=[\"']?password", head, re.I):
            return ("login", 200, f"sign-in page{moved}")
    a, b = urllib.parse.urlsplit(url), urllib.parse.urlsplit(final)
    if LOGIN_PATH.search(b.path) and not LOGIN_PATH.search(a.path):
        return ("login", 200, f"now goes to a sign-in page: {final}")
    if _is_cy(a) and not _is_cy(b):
        return ("lang", 200, f"Welsh address now gives: {final}")
    if _bare(a.netloc) != _bare(b.netloc):
        return ("wrong", 200, f"now goes to another website: {final}")
    if a.path.strip("/") and not b.path.strip("/") and not b.query:
        return ("wrong", 200, f"now goes to the home page: {final}")
    return ("ok", 200, final)


def _retry_after(headers):
    """Seconds a 429/503 answer asked us to wait (a number or a date), or None when it did not say."""
    v = headers.get("Retry-After") if headers else None
    if not v:
        return None
    v = str(v).strip()
    if v.isdigit():
        return int(v)
    try:
        when = email.utils.parsedate_to_datetime(v)
        return max(0, int((when - datetime.datetime.now(when.tzinfo)).total_seconds()))
    except (TypeError, ValueError):
        return None


def _defer(host, why):
    with _hosts_lock:
        if not _hosts[host]["deferred"]:
            _hosts[host]["deferred"] = why


def _note(host, result, spent):
    """Keep count of a website's identical failures and time; past HOST_FAILS or HOST_BUDGET it is deferred."""
    kind, code, _ = result
    with _hosts_lock:
        h = _hosts[host]
        h["spent"] += spent
        if kind in ("timeout", "limited") or (kind == "server" and code == 503):
            h["fails"][(kind, code)] += 1
            if h["fails"][(kind, code)] >= HOST_FAILS and not h["deferred"]:
                h["deferred"] = f"stopped after {HOST_FAILS} answers of {KINDS.get(kind, kind)}{' ' + str(code) if code else ''}"
        if h["spent"] > HOST_BUDGET and not h["deferred"]:
            h["deferred"] = f"time for this website used up ({HOST_BUDGET} s)"


def _fetch(url, host):
    """One address asked: GET first (HEAD only when GET is refused with 405/501), one wait when a 429/503 says
    Retry-After (at most MAX_WAIT seconds)."""
    target = request_url(url)
    methods, i, waited, result = ("GET", "HEAD"), 0, False, None
    while i < len(methods):
        method = methods[i]
        req = urllib.request.Request(target, method=method, headers={"User-Agent": UA, "Accept": "text/html,*/*;q=0.8", "Accept-Language": "en-GB,cy;q=0.8"})
        try:
            with urllib.request.urlopen(req, timeout=TIMEOUT) as r:
                ctype = r.headers.get("Content-Type", "") or ""
                head = r.read(READ).decode("utf-8", "replace") if method == "GET" and "html" in ctype else ""
                return _look(url, r.geturl(), ctype, head)
        except urllib.error.HTTPError as e:
            if e.code in (404, 410):
                # Only a GET answer counts as broken (Ifan, 21 Dec 2026: 410 confirmed with GET). A HEAD-only
                # "not found" after the server refused GET goes to "check by hand", never to the broken list.
                return ("http", e.code, "") if method == "GET" else ("hand", e.code, "HEAD said %d after GET was refused: check by hand" % e.code)
            if e.code in (429, 503) and not waited:
                wait = _retry_after(e.headers)
                if wait is not None and wait > MAX_WAIT:
                    _defer(host, f"asked us to wait {wait} s")
                elif wait is not None:
                    waited = True
                    time.sleep(wait)
                    continue                                   # the same request once more
            result = (("limited" if e.code == 429 else "refused" if e.code in (401, 403) else "server" if e.code >= 500 else "http"), e.code, "")
            if e.code in (405, 501) and method == "GET":   # a server that will not GET: try HEAD once
                i += 1
                continue
            return result
        except urllib.error.URLError as e:
            reason = e.reason
            if isinstance(reason, socket.gaierror):
                # Ask once more after a pause: on 20 Nov 2026 about 20 working websites (perseids.org, classicfm.com,
                # josephparry.org...) were listed as "no such website" because the PC's name look-up hiccuped.
                time.sleep(5)
                try:
                    socket.getaddrinfo(host, 443)
                    return ("dnswait", 0, "name look-up failed once, then worked")
                except socket.gaierror as retry_error:
                    if (reason.errno == socket.EAI_NONAME and
                            retry_error.errno == socket.EAI_NONAME):
                        return ("dns", 0, str(retry_error))
                    return ("dnswait", 0, str(retry_error))
                except OSError as retry_error:
                    return ("dnswait", 0, str(retry_error))
            if isinstance(reason, ssl.SSLError) or "CERTIFICATE" in str(reason).upper():
                return ("ssl", 0, str(reason)[:120])
            return (("timeout" if "timed out" in str(reason) else "error"), 0, str(reason)[:120])
        except (socket.timeout, TimeoutError) as e:
            return ("timeout", 0, str(e)[:120])
        except ssl.SSLError as e:
            return ("ssl", 0, str(e)[:120])
        except Exception as e:  # dropped connections and the like
            return ("error", 0, str(e)[:120])
    return result


def ask(url):
    """(url, (kind, code, note)). kind: ok; http (404/410 to a GET are broken, other codes listed apart); soft404;
    dns (no such website, asked twice); and the ones never counted as broken: wrong, lang, login, hand, refused
    (401/403), limited (429), ssl, timeout, server (5xx), dnswait, deferred, error.
    One GET per address, reading at most READ bytes of a web page and nothing of a document (audit 21 Dec 2026)."""
    host = _host(url)
    with _locks[host]:
        why = _hosts[host]["deferred"]
        if why:
            return url, ("deferred", 0, why)
        start = time.monotonic()
        result = _fetch(url, host)
        _note(host, result, time.monotonic() - start)
        time.sleep(PAUSE)
        return url, result


KINDS = {"limited": "too many requests", "refused": "turns checkers away", "timeout": "too slow",
         "server": "server error (try later)", "dnswait": "name look-up hiccup", "error": "connection problem",
         "http": "HTTP", "ssl": "certificate problem", "deferred": "deferred"}

# report sections, in order: (key, heading, what it means)
SECTIONS = (
    ("broken", "Confirmed broken", "Not found (404) or gone (410) to a GET, no such website, or a page that says \"page not found\"."),
    ("hand", "Check by hand / wrong destination", "These answered, but now look like a gambling, parked, error or "
     "\"not connected\" page, or went to another website or a home page. Words on a page alone never make a link broken: open each one."),
    ("lang", "Wrong language", "A Welsh (cy) address that now gives the English page."),
    ("login", "Login required", "These now ask the reader to sign in."),
    ("refused", "Access denied (401/403)", "The website turned the checker away; it usually opens in a browser."),
    ("limited", "Rate limited (429)", "Too many requests: not counted as broken."),
    ("ssl", "Certificate problem", "The website's security certificate failed (expired, wrong name, or not trusted)."),
    ("timeout", "Timeout", "Too slow to answer: not counted as broken."),
    ("deferred", "Deferred", "Not asked this run: the website kept failing or used up its time. Not counted as broken."),
    ("other", "Could not check (server errors and other problems)", "Not counted as broken."),
)
SECTION_OF = {"dns": "broken", "soft404": "broken", "wrong": "hand", "hand": "hand", "lang": "lang",
              "login": "login", "refused": "refused", "limited": "limited", "ssl": "ssl", "timeout": "timeout", "deferred": "deferred"}


def section(kind, code):
    if kind == "http" and code in (404, 410):
        return "broken"
    return SECTION_OF.get(kind, "other")


def previous_broken(path):
    """The addresses listed as broken in an older report (under "## Broken" or "## Confirmed broken")."""
    found, inside = set(), False
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            if line.startswith("## "):
                inside = bool(re.match(r"## (?:Confirmed )?broken\b", line, re.I))
            elif inside:
                m = re.match(r"- (\S+) \(", line)
                if m:
                    found.add(m.group(1))
    return found


def main(argv=None):
    ap = argparse.ArgumentParser(description="Check links from the site to other websites.")
    ap.add_argument("--previous", metavar="PATH", help="an older link-report.md, to mark broken links new or still broken")
    args = ap.parse_args(argv)
    if not os.path.isdir(SITE):
        sys.exit("Build the site first (python3 build.py), so that _site/ exists.")
    where = collect()
    urls = sorted(where)
    print(f"{len(urls)} different outside addresses on {sum(1 for _ in pages())} pages")
    sampled, untested, bad_search = sample_searches(urls)
    skip = set(untested) | set(bad_search)
    found = {key: [] for key, _, _ in SECTIONS}
    for u in bad_search:
        found["hand"].append((u, f"generated shop search failed the local check: {search_problem(u)}", where[u]))
    ok, redirected, done = [], [], 0
    # Ask the websites in turn (one address from each, round and round), not in sorted order: sorted, the 24 workers
    # all queued on one website's 3 slots (PER_HOST), and the 14 Dec GitHub run took over 2 hours.
    by_host = collections.defaultdict(list)
    for u in urls:
        if u not in skip:
            by_host[_host(u)].append(u)
    order = [u for group in itertools.zip_longest(*by_host.values()) for u in group if u]
    with cf.ThreadPoolExecutor(max_workers=24) as ex:
        for url, (kind, code, note) in ex.map(ask, order):
            done += 1
            if done % 500 == 0:
                print(f"  {done} checked", flush=True)
            if kind == "ok":
                ok.append(url)
                if note and note != url and note != request_url(url):
                    redirected.append((url, f"now {note}", where[url]))
                continue
            key = section(kind, code)
            if key == "broken":
                what = (f"200 but {note}" if kind == "soft404" else code or "no such website")
            else:
                what = f"{KINDS.get(kind, kind)}: {code or note}" if kind not in ("wrong", "hand", "lang", "login", "deferred") else note
                if kind in ("refused", "limited", "server", "http") and note:
                    what += f", {note}"
            found[key].append((url, what, where[url]))
    for items in found.values():
        items.sort(key=lambda r: r[0])
    http_only = [u for u in urls if u.startswith("http://")]

    # new / still broken, against an older report; ones that left the list are "no longer listed: check", never "repaired"
    gone_from_list = []
    if args.previous:
        before = previous_broken(args.previous)
        found["broken"] = [(u, f"{c}; {'still broken' if u in before else 'new'}", p) for u, c, p in found["broken"]]
        now = {u for u, _, _ in found["broken"]}
        gone_from_list = sorted(before - now)

    def rows(items):
        return "\n".join(f"- {u} ({c}): on {', '.join(p)}" for u, c, p in items)

    broken = found["broken"]
    deferred_count = len(found["deferred"])
    attempted_count = len(order) - deferred_count
    report = [f"Weekly check of every link from the site to other websites ({len(urls)} addresses, {attempted_count} attempted, {deferred_count} deferred). "
              "Made by tools/check_links.py; this issue is updated each week, and closes itself when nothing is broken.", ""]
    for key, heading, blurb in SECTIONS:
        items = found[key]
        if key == "broken" or key == "hand":
            report += [f"## {heading} ({len(items)})", "", blurb, "", rows(items) or "None.", ""]
        else:
            report += [f"## {heading} ({len(items)})", "", blurb, "", "<details><summary>Show them</summary>", "",
                       rows(items) or "None.", "", "</details>", ""]
    if args.previous:
        report += [f"## No longer listed: check ({len(gone_from_list)})", "",
                   "Broken in the previous report but not this time. Open each one: it may be mended, or the website may "
                   "only have turned the checker away this week.", "", "\n".join(f"- {u}" for u in gone_from_list) or "None.", ""]
    counts = collections.Counter(shop_search(u) for u in sampled + untested)
    report += [f"## Locally validated generated search ({len(sampled) + len(untested)})", "",
               "Shop searches the site makes for books (src/booklinks.py), checked on this computer: right shop, right "
               "path, URL-encoded, search words not empty. " + ", ".join(f"{n}: {counts[n]}" for n, *_ in SHOPS) + ".", "",
               f"- Sampled (asked of the shop this run, results in the sections above): {len(sampled)}",
               f"- Untested this run (well made, not asked; not counted as ok): {len(untested)}",
               f"- Failed the local check (listed under Check by hand): {len(bad_search)}", "",
               "<details><summary>Sampled this week</summary>", "", "\n".join(f"- {u}" for u in sampled) or "None.", "", "</details>", ""]
    report += [f"## Plain http:// links ({len(http_only)})", "", "\n".join(f"- {u}: on {', '.join(where[u])}" for u in http_only) or "None.", ""]
    report += [f"## Verified ok ({len(ok)})", "", f"Answered with the page. {len(redirected)} of them now answer from another "
               "address (listed so the link can be updated).", "", "<details><summary>Moved addresses</summary>", "",
               rows(sorted(redirected)) or "None.", "", "</details>", ""]
    with open(os.path.join(ROOT, "link-report.md"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(report))
    with open(os.path.join(ROOT, "link-count.txt"), "w") as fh:
        fh.write(str(len(broken)))
    print("; ".join(f"{h}: {len(found[k])}" for k, h, _ in SECTIONS) +
          f". Searches sampled {len(sampled)}, untested {len(untested)}. Verified ok: {len(ok)}.")
    for u, c, p in broken:
        print(f"BROKEN {c} {u} (on {', '.join(p)})")


if __name__ == "__main__":
    main()
