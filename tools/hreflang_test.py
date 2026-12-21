#!/usr/bin/env python3
"""Tests for the English/Welsh pair check in src/audit_checks.py (pair_problems), with a small made-up site
(audit 21 Dec 2026). Run: python3 tools/hreflang_test.py"""
import os, shutil, sys, tempfile

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src"))
import audit_checks as A  # noqa: E402

R = A.SITE_ROOT
def page(me, en, cy, xd=None, canon=None, body=""):
    links = "".join(f'<link rel="alternate" hreflang="{k}" href="{R}{v}">' for k, v in (("en", en), ("cy", cy), ("x-default", xd or en)) if v)
    return f'<html><head><link rel="canonical" href="{R}{canon or me}">{links}</head><body><main>{body}</main></body></html>'

tmp = tempfile.mkdtemp()
def put(rel, text):
    os.makedirs(os.path.dirname(os.path.join(tmp, rel)) or tmp, exist_ok=True)
    open(os.path.join(tmp, rel), "w", encoding="utf-8").write(text)

put("index.html", page("/", "/", "/cy/"))
put("cy/index.html", page("/cy/", "/", "/cy/"))
put("en/places/a.html", page("/en/places/a", "/en/places/a", "/cy/lleoedd/a"))                 # good pair
put("cy/lleoedd/a.html", page("/cy/lleoedd/a", "/en/places/a", "/cy/lleoedd/a"))
put("en/places/b.html", page("/en/places/b", "/en/places/b", None,                               # no Welsh link in the head,
                             body='<a hreflang="cy" href="/cy/lleoedd/b">Cymraeg</a>'))         # only a language switch
put("cy/lleoedd/b.html", page("/cy/lleoedd/b", "/en/places/b", "/cy/lleoedd/b"))
put("en/places/c.html", page("/en/places/c", "/en/places/c", "/cy/lleoedd/c"))
put("cy/lleoedd/c.html", page("/cy/lleoedd/c", "/en/places/a", "/cy/lleoedd/c"))                 # wrong way back
put("en/places/d.html", page("/en/places/d", "/en/places/d", "/cy/lleoedd/d/"))                  # names an empty folder
os.makedirs(os.path.join(tmp, "cy/lleoedd/d"))
put("en/places/e.html", page("/en/places/e", "/en/places/e", "/cy/lleoedd/a", xd="/cy/lleoedd/a", canon="/en/places/x"))
put("en/tool.html", "<html><head></head><body><div>a tool, no main</div></body></html>")         # left out

bad = A.pairs(tmp)
shutil.rmtree(tmp)
fails = []
def has(page, words):
    if not any(b.startswith(page + ":") and words in b for b in bad):
        fails.append(f"expected a problem on {page} with {words!r}")
has("en/places/b.html", 'no hreflang="cy" link in the head')
has("en/places/c.html", "/en/places/a back, not /en/places/c")
has("en/places/d.html", "was not built")
has("en/places/e.html", "canonical is")
has("en/places/e.html", "x-default")
for ok in ("index.html", "cy/index.html", "en/places/a.html", "cy/lleoedd/a.html", "en/tool.html"):
    if any(b.startswith(ok + ":") for b in bad):
        fails.append(f"{ok} should pass: {[b for b in bad if b.startswith(ok + ':')]}")
print("hreflang tests: " + ("all passed" if not fails else "FAILED\n  " + "\n  ".join(fails)))
sys.exit(1 if fails else 0)
