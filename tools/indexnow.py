"""Tell Bing (and Yandex, Seznam, Naver, which share IndexNow) about pages that changed today.

Run by the deploy workflow just after the site goes live:
    python3 tools/indexnow.py https://historyofwales.cymru/

It reads seo-lastmod.json from the live site (written by build.py, see src/seo.py),
picks the pages whose "last changed" date is today, and sends their addresses to IndexNow.
The key file proving the site is ours is at <site>/<key>.txt. This never fails the run.

    python3 tools/indexnow.py https://historyofwales.cymru/ --all
sends every page instead (in lists of up to 10,000), for when every address has changed.

    python3 tools/indexnow.py https://historyofwales.cymru/ --state path/to/indexnow-sent.json
is what the Mini-PC publish (_work\\publish\\publish.ps1) runs after each upload: it sends only the pages
whose content changed since the last successful send (it keeps the fingerprints it sent in that file),
so the same pages are not sent again every hour. With no state file yet it sends every page once.
With --commit <hash> it waits until the live version.txt shows that commit, so it never reports a version that is not up.
An address that has gone from the page list is sent too, but only once the live site forwards it to a new address
(Ifan's list, 23 Dec 2026); one that does not forward is kept in the state file, printed, and looked at again next time.
Nothing here ever removes a page.
Works on Windows and Linux; prints plain UTF-8. Tests: python3 tools/test_publish_checks.py
"""
import datetime, json, os, sys, time, urllib.error, urllib.request
from urllib.parse import urlparse

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")   # a hidden Windows task prints cp1252 otherwise
except Exception:
    pass
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "src"))
from seo import INDEXNOW_KEY, LASTMOD_FILE  # noqa: E402
import routes  # noqa: E402  (page addresses: src/routes.py)


def option(name):
    """Value after --name (or --name=value), or None."""
    for i, a in enumerate(sys.argv):
        if a == name and i + 1 < len(sys.argv):
            return sys.argv[i + 1]
        if a.startswith(name + "="):
            return a.split("=", 1)[1]
    return None


def send(base, urls):
    """Send one list (at most 10,000) to IndexNow. True when accepted."""
    body = json.dumps({"host": urlparse(base).hostname, "key": INDEXNOW_KEY, "keyLocation": f"{base}{INDEXNOW_KEY}.txt",
                       "urlList": urls}).encode("utf-8")
    # Some firewalls turn away Python's default "Python-urllib" name, so give a plain one. Try Bing directly if the shared address refuses.
    for endpoint in ("https://api.indexnow.org/indexnow", "https://www.bing.com/indexnow"):
        try:
            req = urllib.request.Request(endpoint, data=body, method="POST",
                                         headers={"Content-Type": "application/json; charset=utf-8", "User-Agent": "historyofwales-indexnow/1.0"})
            with urllib.request.urlopen(req, timeout=60) as r:
                print(f"Sent {len(urls)} pages to {endpoint}: HTTP {r.status}")
                return True
        except urllib.error.HTTPError as ex:
            print(f"{endpoint} did not accept the list (no harm done): HTTP {ex.code} {ex.read()[:300]!r}")
        except Exception as ex:
            print(f"{endpoint} could not be reached (no harm done): {ex}")
    return False


class _NoFollow(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a, **k):
        return None


def forwards(url):
    """True when the live site answers the address with a permanent forward."""
    try:
        req = urllib.request.Request(url, method="HEAD", headers={"User-Agent": "historyofwales-indexnow/1.0"})
        urllib.request.build_opener(_NoFollow).open(req, timeout=30).close()
        return False
    except urllib.error.HTTPError as ex:
        return ex.code in (301, 308)
    except Exception:
        return False


def is_live(base, commit, tries=12, wait=20):
    """True once the live version.txt names this commit."""
    for attempt in range(tries):
        try:
            req = urllib.request.Request(f"{base}version.txt?t={int(time.time())}", headers={"User-Agent": "historyofwales-indexnow"})
            with urllib.request.urlopen(req, timeout=30) as r:
                if r.read().decode("utf-8", "replace").split("\n")[0].strip() == commit:
                    return True
        except Exception as ex:
            print("Could not read the live version yet:", ex)
        if attempt < tries - 1:
            time.sleep(wait)
    return False


def changed(marks, sent, since):
    """Pages to send: a new fingerprint, and a "last changed" date not older than the last send (when only the way the
    fingerprint is worked out changes, the dates stay where they were and nothing is sent again)."""
    return [p for p, v in marks.items() if p not in sent or (sent[p] != v[0] and v[1] >= since)]


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    state_path = option("--state")
    commit = option("--commit")
    for x in (state_path, commit):
        if x in args:
            args.remove(x)
    send_all = "--all" in sys.argv
    base = (args[0] if args else "https://historyofwales.cymru/").rstrip("/") + "/"
    today = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d")

    if commit and not is_live(base, commit):
        print("The new version is not showing on the live site yet; nothing sent, the pages wait for the next publish.")
        return

    sent, since = None, ""   # page -> fingerprint already sent (state mode only), and the day of the last send
    if state_path and os.path.exists(state_path):
        try:
            with open(state_path, encoding="utf-8") as f:
                sent = json.load(f)
            since = sent.pop("_day", "") or datetime.datetime.fromtimestamp(os.path.getmtime(state_path), datetime.timezone.utc).strftime("%Y-%m-%d")
        except Exception as ex:
            print("Could not read the state file, sending every page:", ex)
    if state_path and sent is None:
        send_all = True

    marks = {}
    for attempt in range(6):   # the new site can take a minute to appear everywhere
        try:
            req = urllib.request.Request(f"{base}{LASTMOD_FILE}?t={int(time.time())}", headers={"User-Agent": "historyofwales-indexnow"})
            with urllib.request.urlopen(req, timeout=30) as r:
                marks = json.loads(r.read().decode("utf-8"))
            if send_all or state_path or any(v[1] == today for v in marks.values()):
                break
        except Exception as ex:
            print("Could not read the page dates yet:", ex)
        time.sleep(20)
    if not marks:
        print("Could not read the page list from the live site; nothing sent.")
        return

    if send_all:
        pages = list(marks)
    elif state_path:
        pages = changed(marks, sent, since)
    else:
        pages = [p for p, v in marks.items() if v[1] == today]
    urls = sorted(base.rstrip("/") + routes.url_for(p) for p in pages)
    # addresses sent before that are no longer pages: told to the search engines once they forward to their new address
    waiting = {}
    for p in sorted(set(sent or {}) - set(marks)):
        u = base.rstrip("/") + routes.url_for(p)
        if len(waiting) < 50 and forwards(u):
            urls.append(u)
        else:
            waiting[p] = sent[p]
    if waiting:
        print(f"Gone from the page list but not forwarding (left alone): {', '.join(list(waiting)[:10])}")
    if not urls:
        print("No pages changed since the last send; nothing to send.")
        return

    ok = True
    for i in range(0, len(urls), 10000):
        ok = send(base, urls[i:i + 10000]) and ok
    print(f"{'Every page' if send_all else 'Changed pages'}: {len(urls)} sent{'' if ok else ' (some lists were refused)'}.")
    if state_path and ok:
        new = {**waiting, **{p: v[0] for p, v in marks.items()}, "_day": today}
        tmp = state_path + ".tmp"
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump(new, f, separators=(",", ":"), sort_keys=True)
        os.replace(tmp, state_path)


if __name__ == "__main__":
    main()
