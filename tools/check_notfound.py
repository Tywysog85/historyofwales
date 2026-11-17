"""Check that nothing the site hands to search engines leads to "page not found".

    python3 tools/check_notfound.py                 # the live site
    python3 tools/check_notfound.py https://historyofwales.pages.dev/

It reads the live sitemap (every page and every picture listed in it) and the live seo-lastmod.json (the list
tools/indexnow.py sends to Bing and Yandex), asks for every address, a few at a time, and lists any that do not
answer 200. It also lists IndexNow addresses that are not in the sitemap. Exits 1 if anything is wrong.
See SKILLS.md, "Checking page-not-found errors".
"""
import concurrent.futures as cf
import json
import os
import re
import sys
import urllib.error
import urllib.request

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src"))
import routes  # noqa: E402  (page addresses: src/routes.py)

UA = "Mozilla/5.0 (compatible; HistoryOfWalesNotFoundCheck/1.0)"


def get(url, head=False):
    req = urllib.request.Request(url, method="HEAD" if head else "GET", headers={"User-Agent": UA})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return r.status, (b"" if head else r.read())
    except urllib.error.HTTPError as ex:
        return ex.code, b""
    except Exception as ex:   # a timeout or dropped connection: say so, don't stop
        return f"no answer ({ex})", b""


def main():
    base = (sys.argv[1] if len(sys.argv) > 1 else "https://historyofwales.cymru/").rstrip("/") + "/"
    _, index = get(base + "sitemap.xml")
    maps = re.findall(r"<loc>([^<]+)</loc>", index.decode("utf-8")) or [base + "sitemap.xml"]
    pages, pics = set(), set()
    for m in maps:
        _, text = get(m)
        text = text.decode("utf-8")
        pages |= set(re.findall(r"<url><loc>([^<]+)</loc>", text))
        pics |= set(re.findall(r"<image:loc>([^<]+)</image:loc>", text))
    # the sitemaps name the live address; check the same paths on the site being tested
    live = re.match(r"https?://[^/]+/", next(iter(pages), base)).group(0)
    pages = {p.replace(live, base, 1) for p in pages}
    pics = {p.replace(live, base, 1) for p in pics}
    print(f"Sitemap: {len(pages)} pages, {len(pics)} pictures")

    _, marks = get(base + "seo-lastmod.json")
    indexnow = {base.rstrip("/") + routes.url_for(p) for p in json.loads(marks or b"{}")}
    stray = sorted(indexnow - pages)
    print(f"IndexNow list: {len(indexnow)} addresses, {len(stray)} not in the sitemap")
    for u in stray[:50]:
        print("  not in sitemap:", u)

    bad = []
    with cf.ThreadPoolExecutor(8) as pool:
        for url, (status, _) in zip(sorted(pages | pics), pool.map(lambda u: get(u, head=True), sorted(pages | pics))):
            if status != 200:
                bad.append((status, url))
    for u in [u for s, u in bad if not isinstance(s, int)]:   # one more try for addresses that timed out
        status, _ = get(u, head=True)
        bad = [(s, x) for s, x in bad if x != u] + ([(status, u)] if status != 200 else [])
    for status, url in sorted(bad, key=str):
        print(f"  {status}  {url}")
    print("All answered 200." if not bad else f"{len(bad)} addresses did not answer 200.")
    sys.exit(1 if bad or stray else 0)


if __name__ == "__main__":
    main()
