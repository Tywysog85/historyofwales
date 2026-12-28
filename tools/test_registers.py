"""Tests for the two private registers (tools/corrections.py, tools/source_register.py). Run: python3 tools/test_registers.py"""
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import corrections as C  # noqa: E402
import source_register as S  # noqa: E402

REPORT = """# Fact-check r5-00 (28 Dec 2026)
Pages: /en/people/ andrew-vicari
## Fixes (page — said — now says — source)
- the-llanelli-riots — "among the first" — now "the first national strike" — BBC News, 16 Aug 2011 — woven_g3b.py
- same — "later" — "earlier" — DWB
- a note with no parts
- /en/long-reads/mac: said "in 2019", now "in 2013" (EN+CY)
## Read-through fixes
- asa — told twice — cut
## Could not check
- asa — one — two — three
"""


class Corrections(unittest.TestCase):
    def test_report(self):
        got = C.corrections(REPORT)
        self.assertEqual([(k, p) for k, p, *_ in got], [("fact", "the-llanelli-riots"), ("fact", "the-llanelli-riots"),
                                                      ("fact", "/en/long-reads/mac"), ("wording", "asa")])
        self.assertEqual(got[0][3], '"the first national strike"')
        self.assertEqual(got[0][4], "BBC News, 16 Aug 2011 — woven_g3b.py")
        self.assertEqual(C.day_of(REPORT), "2026-12-28")

    def test_address_never_guessed(self):
        known = {"sycharth": [("/en/places/sycharth", "/cy/lleoedd/sycharth"), ("/en/3d/sycharth", "/cy/3d/sycharth")]}
        self.assertEqual(C.address("sycharth", known, ""), ("sycharth", ""))
        self.assertEqual(C.address("/en/places/sycharth", known, "")[1], "/cy/lleoedd/sycharth")

    def test_pull_requests(self):
        log = "- 22 Dec daytime batches d6-d8: 108 pages, PR 1809.\n- 28 Dec nightly recheck r5: 36 pages, PR 2055.\n"
        self.assertEqual(C.prs(log), {"d6": "1809", "d7": "1809", "d8": "1809", "r5": "2055"})


class Sources(unittest.TestCase):
    def test_one_source_one_row(self):
        self.assertEqual(S.source("https://www.archive.org/details/lloyd01/page/n5#x", ""), S.source("http://archive.org/stream/lloyd01", ""))
        self.assertEqual(S.source("", "A book"), "A book")

    def test_page(self):
        doc = ('<button type="button" class="cite" aria-controls="c-1" data-cite>L</button><button type="button" class="cite" aria-controls="c-1" data-cite>L</button>'
               '<span class="cite-pop" id="c-1"><span class="cite-i" data-k="a"><span class="cite-t"><a href="https://x.wales/1">T &amp; U ↗</a></span><span class="cite-by">B</span></span>'
               '<button type="button" class="cite-x"></button></span>'
               '<aside class="refs" id="references"><ul><li><a href="https://x.wales/1">T</a></li><li>Lloyd, History</li></ul></aside>')
        self.assertEqual(S.page_sources(doc), [("x.wales/1", "T & U", "B", "a", 2), ("Lloyd, History", "Lloyd, History", "", "", 0)])


if __name__ == "__main__":
    unittest.main()
