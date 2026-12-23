"""Small tests for the publish checks of Ifan's list of 22 December 2026. Run: python3 tools/test_publish_checks.py
(seconds; no build needed). Each one is a fault that used to pass."""
import datetime, json, os, shutil, sys, tempfile, unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [os.path.join(ROOT, "src"), os.path.join(ROOT, "tools")]
import audit_checks as A, dailyfix as D, indexnow as I, release_checks as RC, routes as R, seo, shared_names as N, site_checks as S, split_photos as P  # noqa: E401,E402


class Case(unittest.TestCase):
    def setUp(self):
        self.t = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, self.t, True)

    def put(self, path, text):
        p = os.path.join(self.t, path)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, "w", encoding="utf-8") as f:
            f.write(text)
        return p


class Photos(Case):   # 4
    def site(self, body):
        self.put("s/en/a.html", f'<head><base href="/"></head>{body}')
        self.put("s/site.js", "")
        self.put("p/photos/a.webp", "")
        return P.validate(os.path.join(self.t, "s"), os.path.join(self.t, "p"))[0]

    def test_good(self):
        self.assertEqual(self.site(f'<img src="{P.PHOTOS_URL}/photos/a.webp"><script src="site.js?v=1"></script>'), [])

    def test_missing_photo(self):
        self.assertIn("b.webp", self.site(f'<img src="{P.PHOTOS_URL}/photos/b.webp">')[0])

    def test_missing_script_and_old_address(self):
        self.assertEqual(len(self.site('<script src="no.js"></script><img src="photos/a.webp">')), 2)


class Pairs(Case):   # 5
    def page(self, lang, extra="", own=None):
        r = A.SITE_ROOT
        return self.put(f"{lang}/x.html", f'<html lang="{own or lang}"><head><link rel="canonical" href="{r}/{lang}/x">{extra}'
                        + "".join(f'<link rel="alternate" hreflang="{k}" href="{r}/{v}/x">' for k, v in (("en", "en"), ("cy", "cy"), ("x-default", "en"))) + "</head><main></main>")

    def test_pairs(self):
        cy = self.page("cy")
        self.assertEqual(A.pair_problems(self.t, [self.page("en"), cy]), [])
        self.assertIn("2 canonical", A.pair_problems(self.t, [self.page("en", '<link rel="canonical" href="https://x/">'), cy])[0])
        self.assertIn("<html lang>", A.pair_problems(self.t, [self.page("en", own="cy"), cy])[0])
        self.assertIn("noindex", A.pair_problems(self.t, [self.page("en"), self.page("cy", '<meta name="robots" content="noindex">')])[0])


class Sections(Case):   # 6
    def test_every_form_of_address(self):
        self.put("en/b.html", '<h2 id="good">x</h2>')
        for href, ok in (("/en/b#good", 1), ("https://historyofwales.cymru/en/b#good", 1), ("en/b#good", 1), ("https://example.org/b#x", 1),
                         ("/en/b#no", 0), ("https://historyofwales.cymru/en/b#no", 0), ("en/b#no", 0), ("sprite.svg?v=1#i-good", 0)):
            self.put("en/a.html", f'<a href="{href}">x</a>')
            self.assertEqual(not RC.pages(self.t), bool(ok), href)


class Daily(Case):   # 7
    EV = [[1400 + i, 0, f"Event {i}", f"Digwyddiad {i}", "kings", "e", "c", i] for i in range(12)]

    def setUp(self):
        super().setUp()
        for n in ("PATH", "DONE", "MOVED"):
            old = getattr(D, n)
            setattr(D, n, os.path.join(self.t, os.path.basename(old)))
            self.addCleanup(setattr, D, n, old)
        self.day = datetime.date(2026, 12, 23)
        self.first, _ = D.published(self.EV, self.day)

    def change(self, at, col, new):
        key = self.first[at]
        return [[*e[:col], new, *e[col + 1:]] if e[2] == key[1] else e for e in self.EV]

    def test_corrections(self):
        for col, new in ((0, 1999), (2, "New name")):
            rec, _ = D.published(self.change("2026-12-23", col, new), self.day)
            for d in ("2026-12-01", "2026-12-23"):   # played: as it was
                self.assertEqual(rec[d], self.first[d])
            D.published(self.EV, self.day)
        rec, _ = D.published(self.change("2026-12-30", 0, 1999), self.day)
        self.assertEqual(rec["2026-12-30"][0], 1999)   # still to come: corrected

    def test_gone_event_stops(self):
        gone = self.first["2026-12-30"][1]
        with self.assertRaises(SystemExit):
            D.published([e for e in self.EV if e[2] != gone], self.day)
        other = next(e for e in self.EV if e[2] != gone)
        with open(D.PATH, encoding="utf-8") as f:
            key = json.load(f)["2026-12-30"]
        with open(D.MOVED, "w", encoding="utf-8") as f:
            json.dump({key: f"{other[0]}|{other[2]}"}, f)
        self.assertEqual(D.published([e for e in self.EV if e[2] != gone], self.day)[0]["2026-12-30"][1], other[2])


class Dates(Case):   # 14
    PAGE = ('<main><p>x</p><section class="tight"><h2>The Story</h2><p>1282 <a href="https://a.org/1">s</a></p></section>'
            '<section class="tight"><h2>Around Here</h2><p>near</p></section></main>')

    def test_what_moves_a_date(self):
        f, p = seo._fingerprint4, self.PAGE
        self.assertNotEqual(f(p), f(p.replace("1282", "1283")))
        self.assertNotEqual(f(p), f(p.replace("a.org/1", "a.org/2")))
        self.assertEqual(f(p), f(p.replace("near", "far")))
        self.assertEqual(f(p), f(p.replace("<p>", '<p class="new">')))


class Reach(Case):   # 15
    def test_only_through_the_other_language(self):
        got = R.findable({"index.html": '<a href="/en/a">', "cy/index.html": "", "en/a.html": '<a href="/cy/b">',
                          "cy/b.html": '<a href="/cy/c">', "cy/c.html": '<a href="/cy/b">'})
        self.assertTrue(any("cy/b.html" in g and "own language" in g for g in got))


class Names(Case):   # 16
    def test_cymraeg_and_counts(self):
        for n in ("OK", "KNOWN"):
            old = getattr(N, n)
            setattr(N, n, os.path.join(self.t, n))
            self.addCleanup(setattr, N, n, old)
        for lang, k in (("en", "people"), ("cy", "pobl")):
            for s in ("a", "b"):
                self.put(f"{lang}/{k}/{s}.html", f'<head><link rel="alternate" hreflang="en" href="https://x/en/people/{s}"></head><h1>Dai Jones</h1>')

        def pages(n_en, n_cy):
            for lang, k, n in (("en", "people", n_en), ("cy", "pobl", n_cy)):
                self.put(f"{lang}/t.html", '<head><link rel="alternate" hreflang="en" href="https://x/en/t"></head><main><p>'
                         + f'<a href="/{lang}/{k}/a">Dai Jones</a> ' * n + "</p></main>")
        self.put("OK", "en/t.html /en/people/a\n")
        pages(1, 1)
        N.check(self.t)
        for n in ((2, 1), (1, 2)):
            pages(*n)
            with self.assertRaises(SystemExit):
                N.check(self.t)


class Scripts(Case):   # 19
    def test_fingerprints(self):
        import hashlib
        self.put("made.js", "var a=1;")
        good = hashlib.md5(b"var a=1;").hexdigest()[:10]
        self.put("a.html", f'<script src="made.js?v={good}"></script>')
        S.cache_urls(self.t)
        for bad in ('<script src="made.js?v=0123456789"></script>', f'<script src="none.js?v={good}"></script>'):
            self.put("a.html", bad)
            with self.assertRaises(SystemExit):
                S.cache_urls(self.t)
        self.put("a.html", '<script src="made.js?v=0123456789"></script>')
        S.restamp(self.t)
        S.cache_urls(self.t)


class IndexNow(Case):   # 27
    def test_only_real_changes(self):
        marks = {"a": ["new", "2026-12-23"], "b": ["new", "2026-12-01"], "c": ["same", "2026-12-23"], "d": ["x", "2026-11-01"]}
        self.assertEqual(I.changed(marks, {"a": "old", "b": "old", "c": "same"}, "2026-12-22"), ["a", "d"])


if __name__ == "__main__":
    unittest.main(warnings="ignore")
