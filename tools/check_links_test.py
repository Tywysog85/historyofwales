#!/usr/bin/env python3
"""Tests for the address reading in tools/check_links.py, with no network (audit 21 Dec 2026).
Run: python3 tools/check_links_test.py"""
import os, shutil, sys, tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check_links as c  # noqa: E402

tmp = tempfile.mkdtemp()
c.SITE = tmp
os.makedirs(os.path.join(tmp, "en"))
PAGE = """<p><a href="https://web.archive.org/web/2016/https://coflein.gov.uk/en/site/43/details/ST+DWYNWEN&#x27;S+CHURCH/#top">a</a>
<a href='https://example.org/it&#39;s?a=1&amp;b=2&amp;c=3#part'>b</a>
<a href="https://example.org/q?x=1&amp;y=2">c</a>
<a href="https://web.archive.org/web/2015/http://example.com/page?id=4#frag">d</a>
<a href="https://example.org/q?x=1&amp;y=2">same page twice</a>
<a href="#local">e</a> <a href="mailto:a@b.c">f</a> <a href="/en/places/">g</a>
<a href="https://historyofwales.cymru/en/">own site</a></p>"""
for name in ("a.html", "b.html"):
    open(os.path.join(tmp, "en", name), "w", encoding="utf-8").write(PAGE)
where = c.collect()
fails = []
want = {
    "https://web.archive.org/web/2016/https://coflein.gov.uk/en/site/43/details/ST+DWYNWEN'S+CHURCH/",   # &#x27; kept as '
    "https://example.org/it's?a=1&b=2&c=3",                                                                # &#39;, &amp;, single quotes
    "https://example.org/q?x=1&y=2",                                                                       # several query parts
    "https://web.archive.org/web/2015/http://example.com/page?id=4",                                       # a URL inside a URL; real #part off
}
if set(where) != want:
    fails.append(f"addresses read:\n    got  {sorted(where)}\n    want {sorted(want)}")
if sorted(where.get("https://example.org/q?x=1&y=2", [])) != ["en/a.html", "en/b.html"]:
    fails.append(f"each page once: {where.get('https://example.org/q?x=1&y=2')}")
for words, soft in (("Page not found | Cynon Culture", True), ("The resource cannot be found.", True),
                    ("404 - File or directory not found.", True), ("Colin Jackson: 110m hurdles", False)):
    if bool(c.SOFT404.search(words)) != soft:
        fails.append(f"soft 404 test wrong for {words!r}")
if not c.SUSPECT.search("Slot Gacor Hari Ini") or c.SUSPECT.search("Merthyr Rising 1831"):
    fails.append("gambling/parked page words wrong")
shutil.rmtree(tmp)
print("check_links tests: " + ("all passed" if not fails else "FAILED\n  " + "\n  ".join(fails)))
sys.exit(1 if fails else 0)
