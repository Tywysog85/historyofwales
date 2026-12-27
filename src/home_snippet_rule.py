"""The home page's Google summary stays Ifan's own words (Ifan, 27 Dec 2026: "It needs to stop changing").

Google shows a page's meta description, unless it finds words on the page that it likes better. On 27 Dec it showed
scraps of the footer line, the search box and the Menu for the home page. Every part of the English and Cymraeg home
pages is now marked data-nosnippet (nav, Menu, hero, search box, marquee, sections, phone tab bar, footer), so the
only words Google may quote are the description. This check stops the build if any visible text on either home page
is left outside a data-nosnippet block, so a new section or a tidy can never open the door to scraps again.
"""
import os
import re
import sys
from html.parser import HTMLParser

VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr"}
SKIP = {"head", "script", "style", "template", "svg", "title"}


class _Loose(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack = []   # (tag, hidden) for every open element
        self.loose = []

    def _hidden(self):
        return any(h for _, h in self.stack)

    def handle_starttag(self, tag, attrs):
        if tag in VOID:
            return
        a = dict(attrs)
        hide = tag in SKIP or "data-nosnippet" in a
        self.stack.append((tag, hide))

    def handle_endtag(self, tag):
        for i in range(len(self.stack) - 1, -1, -1):
            if self.stack[i][0] == tag:
                del self.stack[i:]
                return

    def handle_data(self, data):
        t = data.strip()
        if t and not self._hidden():
            self.loose.append(t)


def loose_text(path):
    p = _Loose()
    p.feed(open(path, encoding="utf-8").read())
    return p.loose


def check(out):
    bad = {}
    for rel in ("index.html", os.path.join("cy", "index.html")):
        path = os.path.join(out, rel)
        if not os.path.exists(path):
            continue
        words = [w for w in loose_text(path) if re.search(r"\w{2,}", w)]
        if words:
            bad[rel] = words
    if bad:
        print("STOP: text on the home page that Google could quote instead of the summary (Ifan, 27 Dec 2026).")
        print("   Put it inside a block marked data-nosnippet (src/home_snippet_rule.py):")
        for rel, words in bad.items():
            print(f"   {rel}: " + " | ".join(words[:12]))
        sys.exit(1)


if __name__ == "__main__":
    check(sys.argv[1] if len(sys.argv) > 1 else "_site")
