"""Guard for the old-text and poem pages (Ifan, 18 December 2026: "make sure nothing is at risk of being lost").

The poems-to-ten night runs (from 21 Dec 2026) rewrite the companion story of each /en/texts/ page with
WOVEN["text:<id>"] (src/five.py, applied in src/welshtexts.py). On a page with a "## The whole / manuscript /
full / text / original" heading the old text after it is kept by the code; on the 54 pages without one, a woven
entry replaces the WHOLE write-up, so a verse box ("!! <key>"), a fact row or a quotation could be dropped.

check(...) runs at the end of src/welshtexts.py on every build and STOPS the build if any page has lost, against
the saved copy src/texts_guard_snapshot.json (taken 18 Dec 2026 from main, before any night run):
  tail    the old text after the heading (exact, English and Cymraeg)
  bangs   every "!! " line: verse boxes, manuscript pages, pictures (each one still there, EN and CY)
  figs    the verse boxes / figures those lines show (exact HTML: Welsh, translation, credit)
  rows    every "|| " fact row (exact)
  quotes  every quotation of four words or more in ‘ ’ or “ ” (word for word, somewhere on the page)
  cites   every source key used (a Wikipedia source may go), with its title, author and address unchanged
  refs    every reading-list entry, and the page's title, date and "kept in" line
New material can be added freely; only loss or change is stopped.

If a second fact-checker has confirmed that a quotation, row, source or reading-list entry was wrong:
  python3 tools/texts_guard.py accept <id> "<reason>"
re-saves that page (logged in src/texts_guard_log.txt; put the line in the PR). It refuses when the old text,
a "!! " line or a verse box would be lost: those are never accepted.
"""
import hashlib
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
SNAP = os.path.join(HERE, "texts_guard_snapshot.json")
LOG = os.path.join(HERE, "texts_guard_log.txt")
MARK = ("## The whole", "## The manuscript", "## The full", "## The text", "## The original")
_Q = re.compile(r"‘(.+?)’(?![^\W\d_])|“(.+?)”")
_CITE = re.compile(r"\[\[cite:([^\]]*)\]\]")
NEVER = ("tail", "bangs", "figs")   # never accepted as a loss


def _h(x):
    return hashlib.sha1(json.dumps(x, ensure_ascii=False, sort_keys=True, default=str).encode()).hexdigest()[:16]


def _mark(en):
    return next((j for j, x in enumerate(en) if x.startswith(MARK)), len(en))


def _quotes(lines):
    out = set()
    for a in lines:
        for m in _Q.finditer(_CITE.sub("", a)):
            q = (m.group(1) or m.group(2)).strip()
            if len(q.split()) >= 4:
                out.add(q)
    return sorted(out)


def _wiki(c):
    return "wikipedia" in json.dumps(c, ensure_ascii=False, default=str).lower()


def page_print(pid, page, figs, refs, cites, text):
    en, cy = list(page.get("pEn", [])), list(page.get("pCy", []))
    a, b = _mark(en), _mark(cy)
    bang = [x.strip() for x in en + cy if x.startswith("!! ")]
    keys = sorted({k.strip() for x in en + cy for m in _CITE.findall(x) for k in m.split(",") if k.strip()})
    return dict(
        tail=_h([en[a:], cy[b:]]) if a < len(en) else None,
        bangs=sorted(bang),
        figs={k[3:].strip(): _h(figs[k[3:].strip()]) for k in bang if k[3:].strip() in figs},
        rows=sorted(x for x in en + cy if x.startswith("|| ")),
        quotes=dict(en=_quotes(en), cy=_quotes(cy)),
        cites={k: _h(cites[k]) for k in keys if k in cites and not _wiki(cites[k])},
        refs=sorted(_h(i) for i in (refs or {}).get("items", [])),
        text=_h({k: text.get(k) for k in ("en", "cy", "date", "dateCy", "kept")}) if text else None,
    )


def prints(PAGES, FIGS, REFS, CITES, BY_ID):
    return {pid: page_print(pid, p, FIGS, REFS.get(f"text-{pid}"), CITES, BY_ID.get(pid)) for pid, p in PAGES.items()}


def losses(old, new, page):
    """What a page has lost against its saved print: list of (part, detail)."""
    bad = []
    if old["tail"] and old["tail"] != new["tail"]:
        bad.append(("tail", "the old text after the heading changed or went"))
    for x in set(old["bangs"]):
        if new["bangs"].count(x) < old["bangs"].count(x):
            bad.append(("bangs", x))
    for k, h in old["figs"].items():
        if new["figs"].get(k) != h:
            bad.append(("figs", f"verse box / figure {k} changed or went"))
    for x in old["rows"]:
        if x not in new["rows"]:
            bad.append(("rows", x[:90]))
    for lang, key in (("en", "pEn"), ("cy", "pCy")):
        body = " ".join(_CITE.sub("", a) for a in page.get(key, []))
        for q in old["quotes"][lang]:
            if q not in body:
                bad.append(("quotes", f"{lang}: ‘{q[:80]}’"))
    for k, h in old["cites"].items():
        if new["cites"].get(k) != h:
            bad.append(("cites", f"source {k} dropped or changed"))
    for r in old["refs"]:
        if r not in new["refs"]:
            bad.append(("refs", "a reading-list entry dropped or changed"))
    if old["text"] and old["text"] != new["text"]:
        bad.append(("refs", "title, date or 'kept in' line changed"))
    return bad


def check(PAGES, FIGS, REFS, CITES, BY_ID):
    if not os.path.exists(SNAP):
        raise SystemExit("src/texts_guard_snapshot.json is missing: the old-text pages can't be guarded (tools/texts_guard.py)")
    snap = json.load(open(SNAP, encoding="utf-8"))
    now = prints(PAGES, FIGS, REFS, CITES, BY_ID)
    gone = [pid for pid in snap if pid not in PAGES]
    out = [f"  {pid}: page went" for pid in gone]
    for pid, old in snap.items():
        if pid in now:
            out += [f"  {pid} [{part}]: {d}" for part, d in losses(old, now[pid], PAGES[pid])]
    if out:
        raise SystemExit("OLD-TEXT GUARD (src/texts_guard.py): poem / old-text pages lost or changed protected material:\n"
                         + "\n".join(out[:60]) + ("\n  ..." if len(out) > 60 else "")
                         + "\nPut it back in the woven entry. Only a fact the second checker proved wrong may be accepted: "
                         "python3 tools/texts_guard.py accept <id> \"<reason>\"")
