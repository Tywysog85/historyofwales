"""Test for src/keep_info.py (no page loses its information): run  python3 tools/keep_info_test.py
Makes a small poem page, then takes out a verse, the translation, the references, a quote, a picture and a credit,
and the whole write-up, and checks every one is caught; a page that only grows must pass."""
import os
import sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src"))
import keep_info as K  # noqa: E402

WRITE = "<p>" + " ".join(["gair"] * 1200) + "</p>"
PAGE = ('<main><h2>Intro</h2><h3>One</h3><h3>Two</h3>' + WRITE + '<blockquote>a quote</blockquote>'
        '<p class="pf-o" lang="cy"><span>Llinell un</span><span>Llinell dau</span></p>'
        '<p class="pf-t" lang="en"><span>Line one</span><span>Line two</span></p>'
        '<p>Fact <span class="cite">[1]</span></p><img src="a.jpg"><p class="hero-credit">Photo: X</p>'
        '<section class="tight page-refs"><ol><li>Ref A</li><li>Ref B</li></ol></section></main>')
old = K.counts(PAGE)
cases = {
    "a verse line": PAGE.replace("<span>Llinell dau</span>", ""),
    "the translation": PAGE.replace('<p class="pf-t" lang="en"><span>Line one</span><span>Line two</span></p>', ""),
    "a reference": PAGE.replace("<li>Ref B</li>", ""),
    "a citation": PAGE.replace('<span class="cite">[1]</span>', ""),
    "a quote": PAGE.replace("<blockquote>a quote</blockquote>", ""),
    "a picture": PAGE.replace('<img src="a.jpg">', ""),
    "a credit": PAGE.replace('<p class="hero-credit">Photo: X</p>', ""),
    "the write-up": PAGE.replace(WRITE, "<p>A short new intro.</p>"),
}
fails = [name for name, page in cases.items() if not K.losses(old, K.counts(page))]
grown = K.losses(old, K.counts(PAGE.replace("</main>", "<h2>More</h2><p>" + "new " * 500 + "</p></main>")))
if fails or grown:
    sys.exit(f"keep_info test FAILED: not caught: {fails}; growth wrongly stopped: {grown}")
print(f"keep_info test passed: all {len(cases)} kinds of loss caught, growth allowed.")
