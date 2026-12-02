"""PC reading pages: text and fact tables widen with the browser (Ifan, 1 Dec 2026, standing rule).

On 30 Nov a reading tidy capped the text at 40rem and Ifan lost the wide text he had asked for on 23 Nov. He said:
"dont let any audit change it". This check stops the build if src/wide_text.css loses its rules or is not the last
stylesheet build.py adds, so nothing loaded later can narrow the text or the facts table again.
"""
import os
import re
import sys

MUST = [
    ":root :is(.prose, .story) { max-width: none !important }",
    ":root :is(.prose, .story) > :is(p, ul, ol, blockquote, figure, h2, h3) { max-width: none !important }",
    ":root .prose table.kv { width: 100% !important; max-width: none !important }",
    "main :is(h1, h2, h3, h4, p, ul, ol, dl, blockquote, figure, figcaption, table, .lede, .txt, .head, .tn-name, .tl-find, .cset-lead, .hero-credit):not(.hero *) { max-width: none !important }",
    "@media (min-width: 761px) { :is(.site-foot, .menu-foot) :is(.follow, .follow-foot, .foot-sup, .foot-tag, p) { max-width: none !important } }",
]


def check(root):
    css = open(os.path.join(root, "src", "wide_text.css"), encoding="utf-8").read()
    missing = [m for m in MUST if m not in css]
    build = open(os.path.join(root, "build.py"), encoding="utf-8").read()
    adds = [m.group(1) for m in re.finditer(r'^style \+= read\("([^"]+)"\)', build, re.M)]
    last_ok = bool(adds) and adds[-1] == "wide_text.css"
    if missing or not last_ok:
        print("STOP: PC reading pages must keep their wide text and full-width facts table (Ifan, 1 Dec 2026).")
        for m in missing:
            print("   missing from src/wide_text.css:", m)
        if not last_ok:
            print('   build.py must add read("wide_text.css") as the LAST style += read(...) line')
        print("   Do not narrow or cap the reading text on computers; see CLAUDE.md, Standing rules.")
        sys.exit(1)
