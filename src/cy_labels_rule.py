"""English labels left on Cymraeg pages, put into Cymraeg (whole-site audit, 16 Dec 2026, M04, M21, M22).

- The fact table's heading "At a Glance" -> "Cipolwg" (M04).
- The picture licence label "Public domain" -> "Parth cyhoeddus" (M22); the link, credit and licence stay.
- The modern edition notes beside reading-list entries (<span class="ref-d">: "fourth edition 2014; first edition 1961",
  "first published 1987 as …") (M21). Only the site's own note words change: the publisher, the book's own title and
  everything outside the ref-d span keep their words.

Runs on every cy/ page at the end of the build, after src/cy_dates_rule.py.
"""
import re

COUNT = {"glance": 0, "pd": 0, "ed": 0, "alt": 0}

ORD = {"first": "cyntaf", "second": "ail", "third": "trydydd", "fourth": "pedwerydd", "fifth": "pumed", "sixth": "chweched",
       "seventh": "seithfed", "eighth": "wythfed", "ninth": "nawfed", "tenth": "degfed"}
_ORD = "|".join(ORD)

# (pattern, replacement) in order; whole words, lower case as the notes are written
ED = [
    (re.compile(r"\bfirst published (?:in )?(\d{4}) as\b"), r"cyhoeddwyd gyntaf yn \1 dan y teitl"),
    (re.compile(r"\bfirst published (?:in )?(\d{4})\b"), r"cyhoeddwyd gyntaf yn \1"),
    (re.compile(r"\bfirst published\b"), "cyhoeddwyd gyntaf"),
    (re.compile(r"\bfirst edition\b"), "argraffiad cyntaf"),
    (re.compile(r"\b(" + _ORD + r") edition\b"), lambda m: ORD[m.group(1)] + " argraffiad"),
    (re.compile(r"\brevised edition\b"), "argraffiad diwygiedig"),
    (re.compile(r"\bnew edition\b"), "argraffiad newydd"),
    (re.compile(r"\bfacsimile edition\b"), "argraffiad ffacsimili"),
    (re.compile(r"\b(?:electronic|digital|online) edition\b"), "argraffiad digidol"),
    (re.compile(r"\bpaperback edition\b"), "argraffiad clawr meddal"),
    (re.compile(r"\b([A-Z][\w’'-]+) edition\b"), r"argraffiad \1"),   # "Everyman edition" -> "argraffiad Everyman"
    (re.compile(r"\breprinted (?:in )?(\d{4})\b"), r"ailargraffwyd \1"),
    (re.compile(r"\breprinted\b"), "ailargraffwyd"),
    (re.compile(r"\brevised (?:in )?(\d{4})\b"), r"diwygiwyd \1"),
    (re.compile(r"\btranslated by\b"), "cyfieithwyd gan"),
    (re.compile(r"\bedited by\b"), "golygwyd gan"),
    (re.compile(r"\billustrated\b"), "gyda lluniau"),
]
# the cy ordinals take the noun after them: "ail argraffiad", "trydydd argraffiad"; "cyntaf" comes after it
_FIRST = re.compile(r"\bcyntaf argraffiad\b")

REFD = re.compile(r'(<span class="ref-d">)(.*?)(</span>)', re.S)
GLANCE = re.compile(r"(<h3\b[^>]*>)At a Glance(</h3>)")
PD = re.compile(r"(>|, )Public [Dd]omain(?=<|[,.;)])")


def _ed(m):
    t = m.group(2)
    if "<" in t:   # a span with a link or markup inside: only the plain text parts
        parts = re.split(r"(<[^>]+>)", t)
        t = "".join(p if p.startswith("<") else _ed_text(p) for p in parts)
    else:
        t = _ed_text(t)
    return m.group(1) + t + m.group(3)


def _ed_text(t):
    old = t
    for rx, rep in ED:
        t = rx.sub(rep, t)
    t = _FIRST.sub("argraffiad cyntaf", t)
    if t != old:
        COUNT["ed"] += 1
    return t


ALT = re.compile(r'alt="([^"]*)" data-alt-cy="([^"]*)"')


def fix_page(name, html):
    if not name.endswith(".html") or not isinstance(html, str):
        return html
    if "data-alt-cy" in html:   # picture descriptions in Cymraeg on the Cymraeg page (M05); the English page drops the spare
        cy = name.startswith("cy/")
        html, n = ALT.subn((lambda m: f'alt="{m.group(2)}"') if cy else (lambda m: f'alt="{m.group(1)}"'), html)
        if cy:
            COUNT["alt"] += n
    if not name.startswith("cy/"):
        return html
    if "At a Glance" in html:
        html, n = GLANCE.subn(r"\1Cipolwg\2", html)
        COUNT["glance"] += n
    if "ublic" in html:
        html, n = PD.subn(r"\1Parth cyhoeddus", html)
        COUNT["pd"] += n
    if 'class="ref-d"' in html:
        html = REFD.sub(_ed, html)
    return html


def report():
    return (f"Cymraeg labels (src/cy_labels_rule.py): {COUNT['glance']} 'At a Glance' headings, {COUNT['pd']} 'Public domain' labels, "
            f"{COUNT['ed']} edition notes and {COUNT['alt']} picture descriptions put into Cymraeg on cy pages")
