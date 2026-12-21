"""Check every link from the site to other websites, and list the ones that are broken.

Run by .github/workflows/check-links.yml once a week (the cloud computer Claude works on cannot reach most websites).
It reads the built pages in _site/, finds each outside address once, and asks each website for it, gently: a few
requests at a time to any one website, with a pause between them, and a browser-like "who is asking" line.

Only clear answers count as broken: "not found" (404), "gone" (410), or a website that no longer exists (no such name).
Many websites turn away automatic checkers (401, 403, 429, 5xx, timeouts); those are listed apart as "could not check",
because a person opening them in a browser usually gets the page.

Writes link-report.md (for the GitHub issue the workflow keeps up to date) and prints a summary.
"""
import collections
import concurrent.futures as cf
import html
import itertools
import os
import re
import socket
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
READ = 65536          # bytes of a web page read to look for a "page not found" message; documents are never read whole
# words in a page's <title> or first heading that mean "not found" even though the server said 200 (a "soft 404")
SOFT404 = re.compile(r"page not found|404 not found|error 404|\b404\b.{0,20}not found|not found.{0,20}\b404\b|"
                     r"page (?:you requested |you are looking for )?(?:cannot|could not|can't|does not|doesn't) (?:be found|exist)|"
                     r"the resource cannot be found|file or directory not found|no longer available|tudalen heb ei chanfod", re.I)
# words that mean an old website's name now leads somewhere else entirely (expired domains bought for gambling or spam)
SUSPECT = re.compile(r"casino|slot gacor|online slots?|judi|togel|sports betting|sportsbook|poker online|bandar|domain (?:is )?for sale|buy this domain|parked (?:free|domain)|domain parking", re.I)
UA = "Mozilla/5.0 (compatible; HistoryOfWalesLinkCheck/1.0; +https://historyofwales.cymru/en/about)"
PER_HOST = 3          # requests at once to any one website
PAUSE = 0.4           # seconds each worker waits after a request to the same website
TIMEOUT = 25


def pages():
    for base, _, files in os.walk(SITE):
        for f in files:
            if f.endswith(".html"):
                yield os.path.join(base, f)


def collect():
    where = collections.defaultdict(list)
    for p in pages():
        rel = os.path.relpath(p, SITE).replace(os.sep, "/")
        with open(p, encoding="utf-8") as fh:
            for m in HREF.finditer(fh.read()):
                url = urllib.parse.urldefrag(html.unescape(m.group(1) if m.group(1) is not None else m.group(2)).strip())[0]
                if not re.match(r"https?://[^/\s]", url) or any(c.isspace() for c in url):
                    continue
                host = url.split("/")[2].split(":")[0].lower()
                if host.endswith(OWN) or host in SKIP_HOSTS:
                    continue
                if rel not in where[url] and len(where[url]) < 3:   # one page cited three times fills one place, not three
                    where[url].append(rel)
    return where


_locks = collections.defaultdict(lambda: threading.Semaphore(PER_HOST))


def _bare(host):
    return host.lower().split(":")[0].removeprefix("www.")


def _look(url, r):
    """A 200 answer looked at more closely: 'soft404' when the page itself says not found, 'suspect' when it now
    looks like a gambling or parked page, or it went to another website or to a home page instead of a deep page."""
    final = r.geturl()
    ctype = r.headers.get("Content-Type", "")
    if "html" in ctype:
        head = r.read(READ).decode("utf-8", "replace")
        t = re.search(r"<title[^>]*>(.*?)</title>", head, re.S | re.I)
        h1 = re.search(r"<h1[^>]*>(.*?)</h1>", head, re.S | re.I)
        words = " ".join(html.unescape(re.sub(r"<[^>]+>", " ", (t.group(1) if t else "") + " " + (h1.group(1) if h1 else ""))).split())
        if SOFT404.search(words):
            return ("soft404", 200, f"page says: {words[:80]}")
        if SUSPECT.search(words):
            return ("suspect", 200, f"now looks like: {words[:80]} ({final})")
    a, b = urllib.parse.urlsplit(url), urllib.parse.urlsplit(final)
    if _bare(a.netloc) != _bare(b.netloc):
        return ("suspect", 200, f"now goes to another website: {final}")
    if a.path.strip("/") and not b.path.strip("/") and not b.query:
        return ("suspect", 200, f"now goes to the home page: {final}")
    return ("ok", 200, final)


def ask(url):
    """(url, (kind, code, note)). kind: ok; http (404/410 are broken, others listed apart); soft404; suspect; dns
    (no such website, asked twice); and the ones that are not counted as broken: limited (429), refused (401/403),
    timeout, server (5xx), dnswait (a name look-up that failed once then worked), error (anything else).
    One GET per address, reading at most READ bytes of a web page and nothing of a document (audit 21 Dec 2026)."""
    host = url.split("/")[2].lower()
    with _locks[host]:
        result = None
        for method in ("GET", "HEAD"):
            req = urllib.request.Request(url, method=method, headers={"User-Agent": UA, "Accept": "text/html,*/*;q=0.8", "Accept-Language": "en-GB,cy;q=0.8"})
            try:
                with urllib.request.urlopen(req, timeout=TIMEOUT) as r:
                    result = _look(url, r) if method == "GET" else ("ok", r.status, r.geturl())
                    break
            except urllib.error.HTTPError as e:
                if e.code in (404, 410):
                    result = ("http", e.code, "")
                    break
                result = (("limited" if e.code == 429 else "refused" if e.code in (401, 403) else "server" if e.code >= 500 else "http"), e.code, "")
                if e.code in (405, 501) and method == "GET":   # a server that will not GET: try HEAD once
                    continue
                break
            except urllib.error.URLError as e:
                reason = e.reason
                if isinstance(reason, socket.gaierror):
                    # Ask once more after a pause: on 20 Nov 2026 about 20 working websites (perseids.org, classicfm.com,
                    # josephparry.org...) were listed as "no such website" because the PC's name look-up hiccuped.
                    time.sleep(5)
                    try:
                        socket.getaddrinfo(host, 443)
                        result = ("dnswait", 0, "name look-up failed once, then worked")
                    except OSError:
                        result = ("dns", 0, str(reason))
                    break
                result = (("timeout" if "timed out" in str(reason) else "error"), 0, str(reason)[:120])
                break
            except (socket.timeout, TimeoutError) as e:
                result = ("timeout", 0, str(e)[:120])
                break
            except Exception as e:  # bad certificates, dropped connections
                result = ("error", 0, str(e)[:120])
                break
        time.sleep(PAUSE)
        return url, result


KINDS = {"limited": "too many requests (try later)", "refused": "turns checkers away", "timeout": "too slow",
         "server": "server error (try later)", "dnswait": "name look-up hiccup", "error": "connection problem", "http": "HTTP"}


def main():
    if not os.path.isdir(SITE):
        sys.exit("Build the site first (python3 build.py), so that _site/ exists.")
    where = collect()
    urls = sorted(where)
    print(f"{len(urls)} different outside addresses on {sum(1 for _ in pages())} pages")
    broken, suspect, unsure, done = [], [], [], 0
    # Ask the websites in turn (one address from each, round and round), not in sorted order: sorted, the 24 workers
    # all queued on one website's 3 slots (PER_HOST), and the 14 Dec GitHub run took over 2 hours.
    by_host = collections.defaultdict(list)
    for u in urls:
        by_host[u.split("/")[2].lower()].append(u)
    order = [u for group in itertools.zip_longest(*by_host.values()) for u in group if u]
    with cf.ThreadPoolExecutor(max_workers=24) as ex:
        for url, (kind, code, note) in ex.map(ask, order):
            done += 1
            if done % 500 == 0:
                print(f"  {done} checked", flush=True)
            if kind == "ok":
                continue
            if (kind == "http" and code in (404, 410)) or kind == "dns":
                broken.append((url, code or "no such website", where[url]))
            elif kind == "soft404":
                broken.append((url, f"200 but {note}", where[url]))
            elif kind == "suspect":
                suspect.append((url, note, where[url]))
            else:
                unsure.append((url, f"{KINDS.get(kind, kind)}: {code or note}", where[url]))
    broken.sort(key=lambda r: r[0]); suspect.sort(key=lambda r: r[0]); unsure.sort(key=lambda r: r[0])
    http_only = [u for u in urls if u.startswith("http://")]

    def rows(items):
        return "\n".join(f"- {u} ({c}): on {', '.join(p)}" for u, c, p in items)

    report = [f"Weekly check of every link from the site to other websites ({len(urls)} addresses). "
              "Made by tools/check_links.py; this issue is updated each week, and closes itself when nothing is broken.", ""]
    report += [f"## Broken ({len(broken)})", "", rows(broken) or "None.", ""]
    report += [f"## Check by hand ({len(suspect)})", "",
               "These answered, but went to another website or a home page, or now look like a gambling or parked page. "
               "Open each one before trusting it.", "", rows(suspect) or "None.", ""]
    report += [f"## Plain http:// links ({len(http_only)})", "", "\n".join(f"- {u}: on {', '.join(where[u])}" for u in http_only) or "None.", ""]
    report += [f"## Could not check ({len(unsure)})", "",
               "These websites turned the checker away or were slow. They usually open fine in a browser, so they are not counted as broken.", "",
               "<details><summary>Show them</summary>", "", rows(unsure) or "None.", "", "</details>", ""]
    with open(os.path.join(ROOT, "link-report.md"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(report))
    with open(os.path.join(ROOT, "link-count.txt"), "w") as fh:
        fh.write(str(len(broken)))
    print(f"Broken: {len(broken)}. Check by hand: {len(suspect)}. Plain http: {len(http_only)}. Could not check: {len(unsure)}.")
    for u, c, p in broken:
        print(f"BROKEN {c} {u} (on {', '.join(p)})")


if __name__ == "__main__":
    main()
