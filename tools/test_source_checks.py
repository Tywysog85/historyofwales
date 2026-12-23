"""Tests for the checks made for Ifan's list of 22 December 2026 (items 29-36, 45, 46). Quick, builds nothing:
    python3 tools/test_source_checks.py
"""
import json
import os
import sys
import tempfile
import types
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "src"))
import booklinks as BL
import eventpages as EP
import faqs as FQ
import five as FIVE
import inbrief as IB
import llms as LLMS
import source_checks as SC
import titlecheck as TC
import whatsnew as WN


def put(path, text):
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)


class SourceNames(unittest.TestCase):          # 29
    def test_two_files_one_name(self):
        a, b, c = types.ModuleType("a"), types.ModuleType("b"), types.ModuleType("c")
        a.CITES, b.CITES, c.CITES = {"x": {"en": "A"}}, {"x": {"en": "B"}}, {"x": {"en": "A"}}
        self.assertEqual(SC.clashes([a, b]), [("x", "a", "b")])
        self.assertEqual(SC.clashes([a, c]), [])

    def test_twice_in_one_file(self):
        self.assertTrue(SC.twice('CITES = {"x": c("A"), "x": c("B")}', "f"))
        self.assertFalse(SC.twice('CITES = {"x": c("A"), "x": c("A"), "y": c("B")}', "f"))

    def test_the_site_has_no_clash(self):
        import cites  # noqa: F401  (loads every source file)
        SC.check_names()

    def test_the_mended_names(self):
        import cites
        for k in ("gerald-desc-2", "gerald-desc-division", "pr-cadw", "robeson-cadw"):
            self.assertIn(k, cites.S)
        self.assertNotEqual(cites.S["pr-cadw"], cites.S["robeson-cadw"])
        self.assertNotEqual(cites.S["gerald-desc-2"], cites.S["gerald-desc-division"])


class Markers(unittest.TestCase):              # 32
    names = {"one", "two-2"}

    def test_good(self):
        for t in ("a[[cite:one]]", "a[[cite:one,two-2]]", "a[[cite:one, two-2]] b[[cite:one]]", "He cited: one", "excited: yes", "[[1]]"):
            self.assertEqual(SC.broken(t, self.names), [], t)

    def test_bad(self):
        for t in ("[[cite:nobody]]", "[[cite:one,nobody]]", "[[cite:one,]]", "[[cite:,one]]", "[[cite:]]", "[[cite:one]", "[cite:one]]",
                  "[[cite one]]", "[[Cite:one]]", "[[ cite:one]]", "[[cite:one", "[[cte:one]]", "[[cite:one;two-2]]"):
            self.assertTrue(SC.broken(t, self.names), t)

    def test_page_and_language_are_named(self):
        with self.assertRaises(SystemExit) as e:
            SC.bad_marks({"cy/person-x.html": "<p>a[[cite:nobody]]</p>"}, self.names)
        self.assertIn("cy/person-x.html (Cymraeg)", str(e.exception))
        SC.bad_marks({"person-x.html": "<p>a[[cite:one,two-2]]</p><script>'[[cite:'</script>"}, self.names)

    def test_nothing_left_on_the_site(self):
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, "a.html")
            put(p, "<p>excited: yes</p>")
            SC.leftover(d)
            put(p, "<p>text[[cite:one]]</p>")
            self.assertRaises(SystemExit, SC.leftover, d)


def ev(year, title):
    return ("", year, "", "", "", title)


class Addresses(unittest.TestCase):            # 30
    def test_a_new_event_never_takes_an_address(self):
        rows = [("old-day", "1200", "Old Day")]
        for evs in ([ev(1200, "Old Day"), ev(1100, "Old Day")], [ev(1100, "Old Day"), ev(1200, "Old Day")]):
            out, new = EP.assign_addresses(evs, rows)
            got = dict(zip((e[1] for e in evs), out))
            self.assertEqual(got, {1200: "old-day", 1100: "old-day-1100"})
            self.assertEqual(new, [("old-day-1100", "1100", "Old Day")])

    def test_a_corrected_title_keeps_its_address(self):
        self.assertEqual(EP.assign_addresses([ev(1201, "Better Title")], [("old-day", "1201", "Better Title")]), (["old-day"], []))

    def test_a_lost_or_doubled_address_stops(self):
        self.assertRaises(SystemExit, EP.assign_addresses, [ev(1200, "Renamed")], [("old-day", "1200", "Old Day")])
        self.assertRaises(SystemExit, EP.assign_addresses, [], [("a", "1", "X"), ("a", "2", "Y")])

    def test_a_retired_address_is_never_used_again(self):
        out, _ = EP.assign_addresses([ev(1300, "Old Day")], [("old-day", "-", "retired: merged")])
        self.assertEqual(out, ["old-day-1300"])


class Woven(unittest.TestCase):                # 33
    def test_new_top_up_is_found(self):
        reg = {"person:x": {"five_a": 300}}
        self.assertEqual(FIVE.topups_left_out({"person:x": 1}, {"person:x": {"five_a": 300}}, reg), ([], []))
        lost, _ = FIVE.topups_left_out({"person:x": 1}, {"person:x": {"five_a": 300, "five_b": 200}}, reg)
        self.assertEqual(lost, [("person:x", "five_b", 200, None)])
        lost, _ = FIVE.topups_left_out({"person:x": 1}, {"person:x": {"five_a": 500}}, reg)
        self.assertEqual(lost, [("person:x", "five_a", 500, 300)])

    def test_newly_woven_page_is_recorded(self):
        self.assertEqual(FIVE.topups_left_out({"person:y": 1}, {"person:y": {"five_a": 9}}, {}), ([], [("person:y", "five_a", "9", "woven")]))


class Labels(unittest.TestCase):               # 34
    def test_dates(self):
        for a, b in (("578", "0578"), ("1404–1406", "1404/1406"), ("1282-12-11", "1282-12-11"), ("Age of Arthur", None), ("c. 619", None), ("1282-13", None)):
            self.assertEqual(IB._date(a), b, a)

    def test_homes(self):
        for p, c in IB.COUNTRY.items():
            got = IB._home(p).get("address", {}).get("addressCountry")
            self.assertEqual(got, None if c == "-" else c, p)
        for p, c in (("London", "GB-ENG"), ("Bristol", "GB-ENG"), ("Cardiff", "GB-WLS")):
            self.assertEqual(IB.COUNTRY[p], c)

    def test_one_name_is_one_name(self):
        self.assertEqual(IB._names("Gwynedd"), ["Gwynedd"])


class Questions(unittest.TestCase):            # 35
    def test_labels_are_the_visible_words(self):
        name = "person-zz.html"
        FQ.FAQ[name] = [("Q old?", "A old.", "C?", "Ateb.")]
        head = '<head><script type="application/ld+json">{"@context":"x","@graph":[]}</script></head>'
        box = '<div class="faq-box" id="questions"><h2>Questions</h2><h3>When was <em>it</em>?</h3><p>In the final words.</p></div>'
        try:
            FQ.MISSING.clear()
            out = FQ.ld(name, head + box)
            FQ.missing()
            label = json.loads(out.split('ld+json">')[1].split("</script>")[0])["@graph"][0]
            q = label["mainEntity"][0]
            self.assertEqual((label["@type"], q["name"], q["acceptedAnswer"]["text"]), ("FAQPage", "When was it?", "In the final words."))
            self.assertEqual(FQ.ld("person-none.html", head), head)
            FQ.ld("cy/" + name, head)   # the box is not on the Welsh page
            self.assertRaises(SystemExit, FQ.missing)
        finally:
            FQ.MISSING.clear()
            del FQ.FAQ[name]


class Volumes(unittest.TestCase):              # 31
    def test_every_volume_has_its_own_link(self):
        for a, t, vols in BL.VOLUMES:
            self.assertGreater(len(vols), 1, t)
            self.assertEqual(len({v[-1] for v in vols}), len(vols), t)
            self.assertTrue(all(v[-1].startswith("https://") for v in vols), t)

    def test_lloyd_volume_two_is_the_second_edition(self):
        u2, u1 = "https://archive.org/details/historyofwalesfr02lloy", "https://archive.org/details/historyofwalesfr01lloy"
        self.assertIn("second edition, 1912", BL.edition(u2, "Longmans, 1911, vol. II"))
        self.assertIn("ail argraffiad, 1912", BL.edition(u2, "Longmans, 1911, cyf. II", cy=True))
        self.assertEqual(BL.edition(u1, "Longmans, 1911, vol. I"), "Longmans, 1911, vol. I")
        self.assertEqual(BL.edition(u2, "Longmans, 1911, vols I and II"), "Longmans, 1911, vols I and II")


class Titles(unittest.TestCase):               # 46
    def check(self, **pages):
        with tempfile.TemporaryDirectory() as d:
            for n, s in pages.items():
                put(os.path.join(d, n + ".html"), s)
            return TC.check(d)

    def test_the_word_alone_does_not_hide_a_page(self):
        self.assertTrue(self.check(a='<head><title></title><script>"noindex"</script></head><p>noindex http-equiv="refresh"'))
        self.assertTrue(self.check(a="<head></head><svg><title>Dragon</title></svg>"))
        self.assertTrue(self.check(a="<head>" + "<style>" + "x" * 90000 + "</style></head>"))

    def test_real_robots_tag_does(self):
        for m in ('<meta name="robots" content="noindex,follow">', '<meta content="NOINDEX" name="robots">', '<meta http-equiv="refresh" content="0;url=/">'):
            self.assertEqual(self.check(a=f"<head>{m}</head>"), [], m)

    def test_same_title_twice(self):
        self.assertTrue(self.check(a="<head><title>X</title></head>", b="<head><title>X</title></head>"))
        self.assertEqual(self.check(a="<head><title>‘Hen Wlad’ (1856)</title></head>", b="<head><title>Y</title></head>"), [])


class News(unittest.TestCase):                 # 36
    def test_lines_wait_for_their_day(self):
        n = [("2026-12-24", "c"), ("2026-12-23", "b"), ("2026-12-22", "a")]
        self.assertEqual(WN.split(n, "2026-12-23"), (n[1:], n[:1]))
        self.assertEqual(WN.split(n, "2026-12-24"), (n, []))

    def test_none_is_lost(self):
        self.assertFalse(set(map(id, WN.NEWS)) & set(map(id, WN.WAITING)))


class Lists(unittest.TestCase):                # 45
    def test_both_languages(self):
        def p(title, extra=""):
            return f'<html><head><title>{title}</title><meta name="description" content="D {title}.">{extra}</head><main id="main"></main></html>'
        pages = {"story-a.html": p("Long read · History of Wales"), "cy/story-a.html": p("Erthygl · Hanes Cymru"),
                 "cy/person-b.html": p("Cudd", '<meta name="robots" content="noindex,follow">'), "404.html": p("404"), "cy/404.html": p("404")}
        out = LLMS.make(pages, "https://historyofwales.cymru/")
        self.assertEqual(sorted(out), ["cy/llms-full.txt", "cy/llms.txt", "llms-full.txt", "llms.txt"])
        cy, en = out["cy/llms.txt"], out["llms.txt"]
        self.assertIn("[Erthygl](https://historyofwales.cymru/cy/", cy)
        self.assertIn("[Long read](https://historyofwales.cymru/en/", en)
        self.assertNotIn("Long read]", cy)
        self.assertNotIn("Cudd", out["cy/llms-full.txt"])
        self.assertIn("https://historyofwales.cymru/llms.txt", cy)
        self.assertIn("https://historyofwales.cymru/cy/llms.txt", en)

    def test_every_heading_has_its_cymraeg(self):
        self.assertEqual({g for _, g in LLMS.GROUPS} | {LLMS.OTHER}, set(LLMS.GROUPS_CY))


if __name__ == "__main__":
    unittest.main()
