"""No page loses its information (Ifan, 18 December 2026: "add a check that makes sure no page loses information";
made stricter to Ifan's specification of 22 December 2026).

check(site) runs at the end of build.py, on Ifan's PC before every hourly publish and in every thread before a merge.
It compares every built content page (English and Cymraeg) with the saved snapshot in src/page_keep.tsv, one line a
page:  page  words  headings  quotes  verses  references  citations  pictures  credits
The build STOPS if a page that is in the snapshot:
  - is gone from the site,
  - has lost more than a tenth of its words (and at least 100 words), counting everything in the page's main part:
    the write-up, poems and old texts, translations, captions, In Brief and FAQ,
  - has fewer quotes (blockquote, pre), lines of poetry (the Cymraeg original and the English translation of every
    poem and old text, and verse quoted in the Library books), reference-list entries, citation marks beside the
    text, pictures, or picture and text credits than before,
  - has lost more than a third of its headings (at least 2).

MORE THAN ONE ROW FOR A PAGE (src/page_keep.tsv merges with merge=union, so two branches that changed one page can
leave both rows): the page is checked against EVERY distinct saved row, never the lowest or the last one, so no
row can hide a loss. After a passing build the file is rewritten with one complete row per page.

A DELIBERATE CUT (a repeat or a wrong reference taken out by the fact-check, a page moved or merged) is allowed only by
an exact approval in src/page_keep_ok.txt, one line per page and language:
  en/people/some-page | citations 328->320 | 2026-12-22 | fact-check d3: third telling cut (PR 1787)
  en/people/some-page | citations 328->320, pictures 73->72 | 2026-12-22 | why
  en/places/old-page | gone | 2026-12-22 | merged into en/places/new-page
It lets only the named fields of that one page fall, only to the given number, and only against a saved row that
holds the given old number; everything else on the page stays protected. "gone" is the only way a page may leave.
An approval stays in the file (inactive once no saved row holds its old number, so a merge that brings the old row
back still passes) and the build removes it 3 days after its date once it is inactive. Old lines that name only the
page give no permission any more (the build lists them).

When a build passes, the snapshot takes the new counts of pages that changed or are new (commit src/page_keep.tsv
with the work, like src/added.json). So a page may grow freely; it can only lose information through an approval.
A failed check changes neither file. Git conflict in src/page_keep.tsv: keep both sides' rows (delete only the
<<<<<<< ======= >>>>>>> lines) and build again; the build stops on leftover conflict lines.
KEEP_INFO=rebase rebuilds the whole snapshot from this build (only when Ifan asks; it forgets the old counts).
Run on a built site without building: python3 src/keep_info.py _site   (add --save to write the files)
Tests: python3 tools/test_keep_info.py
"""
import html
import os
import re
import sys
import datetime
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
SNAP = os.path.join(HERE, "page_keep.tsv")
OK = os.path.join(HERE, "page_keep_ok.txt")
FIELDS = ("words", "headings", "quotes", "verses", "references", "citations", "pictures", "credits")
# section folders whose pages change by themselves from day to day (lists, tools, search, daily puzzles)
SKIP_DIRS = set()
SKIP_FILES = {"index.html", "404.html"}

_MAIN = re.compile(r"(?s)<main\b.*?</main>")
_DROP = re.compile(r"(?s)<(script|style|template|dialog|button|svg|noscript)\b.*?</\1>")
_TAG = re.compile(r"<[^>]+>")
_HEAD = re.compile(r"<h[23]\b")
_QUOTE = re.compile(r"<blockquote\b|<pre\b")
_PF = re.compile(r'(?s)<p\b[^>]*class="pf-[ot]"[^>]*>(.*?)</p>')
_VERSE = re.compile(r'(?s)<p\b[^>]*class="verse"[^>]*>(.*?)</p>')
_REFS = re.compile(r'(?s)<section[^>]*class="[^"]*\bpage-refs\b[^"]*".*?</section>')
_LI = re.compile(r"<li\b")
_CITE = re.compile(r'<(?:span|sup|a)\b[^>]*class="[^"]*\bcite\b[^"]*"')
_IMG = re.compile(r"<img\b")
_CREDIT = re.compile(r'class="[^"]*credits?\b[^"]*"')


def counts(page):
    """(words, headings, quotes, verses, references, citations, pictures, credits) of one built page's main part."""
    m = _MAIN.search(page)
    if not m:
        return None
    h = _DROP.sub(" ", m.group(0))
    refs = sum(len(_LI.findall(s)) for s in _REFS.findall(h))
    words = len(html.unescape(_TAG.sub(" ", h)).split())
    verses = sum(b.count("<span") for b in _PF.findall(h)) + sum(b.count("<br") + 1 for b in _VERSE.findall(h))
    return (words, len(_HEAD.findall(h)), len(_QUOTE.findall(h)), verses, refs, len(_CITE.findall(h)),
            len(_IMG.findall(h)), len(_CREDIT.findall(h)))


def pages(site):
    """{"en/people/x": counts} for every content page in _site/en/<section>/ and _site/cy/<section>/."""
    out = {}
    for lang in ("en", "cy"):
        root = os.path.join(site, lang)
        if not os.path.isdir(root):
            continue
        for sec in sorted(os.listdir(root)):
            d = os.path.join(root, sec)
            if not os.path.isdir(d) or sec in SKIP_DIRS:
                continue
            for f in sorted(os.listdir(d)):
                if f.endswith(".html") and f not in SKIP_FILES:
                    with open(os.path.join(d, f), encoding="utf-8") as fh:
                        c = counts(fh.read())
                    if c:
                        out[f"{lang}/{sec}/{f[:-5]}"] = c
    return out


_KEY = re.compile(r"^(en|cy)/[^/\s|]+/[^/\s|]+$")
_CONFLICT = re.compile(r"^(<{7}|={7}|>{7})( |$)")
RETIRE_DAYS = 3


def _read_snap(path=None):
    """{page: [distinct complete rows, sorted]}; stops on a damaged row or a leftover git conflict line."""
    path = path or SNAP
    snap, errs = {}, []
    if not os.path.exists(path):
        return snap
    with open(path, encoding="utf-8") as fh:
        for n, ln in enumerate(fh, 1):
            ln = ln.rstrip("\r\n")
            if _CONFLICT.match(ln):
                errs.append(f"line {n}: leftover git conflict line")
                continue
            if ln.startswith("#") or not ln.strip():
                continue
            p = ln.split("\t")
            key = p[0].strip()
            if not key or not _KEY.match(key):
                errs.append(f"line {n}: bad page key {key!r}")
                continue
            if len(p) != 1 + len(FIELDS):
                errs.append(f"line {n} ({key}): {len(p) - 1} counts, need {len(FIELDS)}")
                continue
            try:
                row = tuple(int(x) for x in p[1:])
            except ValueError:
                errs.append(f"line {n} ({key}): a count is not a whole number")
                continue
            if any(x < 0 for x in row) or any(not x.strip().isdigit() for x in p[1:]):
                errs.append(f"line {n} ({key}): negative or badly written count")
                continue
            snap.setdefault(key, set()).add(row)
    if errs:
        raise SystemExit("Keep information: src/page_keep.tsv is damaged, nothing was checked or saved: "
                         + "; ".join(errs[:30]) + (" …" if len(errs) > 30 else ""))
    return {k: sorted(v) for k, v in snap.items()}


def _write_atomic(path, text):
    """Write the whole file to a temporary file beside it, then swap it in (an interrupted write leaves the old file)."""
    d = os.path.dirname(os.path.abspath(path))
    fd, tmp = tempfile.mkstemp(prefix=".keep-", suffix=".tmp", dir=d)
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(text)
        os.replace(tmp, path)
    except BaseException:
        if os.path.exists(tmp):
            os.remove(tmp)
        raise


def _write_snap(snap, path=None):
    out = ["# Saved counts of every content page, checked by src/keep_info.py (no page loses its information).\n",
           "# page\t" + "\t".join(FIELDS) + "\n"]
    out += [k + "\t" + "\t".join(str(x) for x in snap[k]) + "\n" for k in sorted(snap)]
    _write_atomic(path or SNAP, "".join(out))


_CHANGE = re.compile(r"^(" + "|".join(FIELDS) + r")\s+(\d+)\s*->\s*(\d+)$")


def _read_ok(path=None):
    """(all lines, [approvals], [old page-only lines]). Stops on a badly written approval."""
    path = path or OK
    if not os.path.exists(path):
        return [], [], []
    with open(path, encoding="utf-8") as fh:
        lines = fh.readlines()
    ok, legacy, errs = [], [], []
    for n, ln in enumerate(lines, 1):
        s = ln.strip()
        if not s or s.startswith("#"):
            continue
        if "|" not in s:
            legacy.append(s.split()[0])
            continue
        parts = [x.strip() for x in s.split("|")]
        if len(parts) < 4 or not parts[3]:
            errs.append(f"line {n}: need  page | changes | YYYY-MM-DD | reason")
            continue
        page, what, day, reason = parts[0].strip("/").removesuffix(".html"), parts[1], parts[2], " | ".join(parts[3:])
        if not _KEY.match(page):
            errs.append(f"line {n}: bad page {page!r}")
            continue
        try:
            day = datetime.date.fromisoformat(day)
        except ValueError:
            errs.append(f"line {n} ({page}): date must be YYYY-MM-DD")
            continue
        if what == "gone":
            ok.append({"page": page, "gone": True, "changes": {}, "day": day, "reason": reason, "line": n - 1})
            continue
        changes = {}
        for c in what.split(","):
            m = _CHANGE.match(c.strip())
            if not m:
                errs.append(f"line {n} ({page}): {c.strip()!r} is not  field old->new  (fields: {', '.join(FIELDS)})")
                break
            f, a, b = m.group(1), int(m.group(2)), int(m.group(3))
            if b >= a or f in changes:
                errs.append(f"line {n} ({page}): {c.strip()!r} must name each field once and go down")
                break
            changes[f] = (a, b)
        else:
            ok.append({"page": page, "gone": False, "changes": changes, "day": day, "reason": reason, "line": n - 1})
    if errs:
        raise SystemExit("Keep information: src/page_keep_ok.txt has badly written approvals, nothing was checked or "
                         "saved: " + "; ".join(errs[:30]))
    return lines, ok, legacy


def losses(old, new):
    """What one page lost, in plain words ([] if nothing that matters)."""
    if len(old) != len(FIELDS) or len(new) != len(FIELDS):
        raise ValueError("keep_info.losses needs all eight counts")
    w0, h0, *rest0 = old
    w1, h1, *rest1 = new
    bad = []
    if w0 - w1 >= 100 and w1 < w0 * 0.9:
        bad.append(f"words {w0}->{w1}")
    if h0 - h1 >= 2 and h1 < h0 * 2 / 3:
        bad.append(f"headings {h0}->{h1}")
    for name, a, b in zip(FIELDS[2:], rest0, rest1):
        if b < a:
            bad.append(f"{name} {a}->{b}")
    return bad


def _moved(old, new):
    """Worth saving: a new page, any count but words changed, or words changed by 50 and 3% or more. Small word
    changes are not saved, so the snapshot file changes little (fewer git conflicts) and many small cuts still add up."""
    if old is None:
        return True
    if old[1:] != new[1:]:
        return True
    return abs(new[0] - old[0]) >= max(50, old[0] * 0.03)


def _approve(row, approvals):
    """The saved row as the approvals allow it to fall (an approval applies only if every old number it names is the
    row's own); returns (row, approvals used)."""
    row, used = list(row), []
    for a in approvals:
        if a["changes"] and all(row[FIELDS.index(f)] == old for f, (old, _new) in a["changes"].items()):
            for f, (_old, new) in a["changes"].items():
                row[FIELDS.index(f)] = new
            used.append(a)
    return tuple(row), used


def validate(snap, now, approvals):
    """(problems, approvals used): every saved row of every page against the built page."""
    by_page = {}
    for a in approvals:
        by_page.setdefault(a["page"], []).append(a)
    bad, used = [], []
    for k in sorted(snap):
        rows, mine = snap[k], by_page.get(k, [])
        new = now.get(k)
        if new is None:
            gone = [a for a in mine if a["gone"]]
            if gone:
                used += gone
            else:
                bad.append(f"{k} (page gone; allow only with  {k} | gone | date | reason)")
            continue
        found = []
        for i, row in enumerate(rows, 1):
            allowed, u = _approve(row, mine)
            lost = losses(allowed, new)
            used += u
            for x in lost:
                note = x + (f" against saved row {i} of {len(rows)}" if len(rows) > 1 else "")
                if note not in found:
                    found.append(note)
        if found:
            bad.append(f"{k} ({', '.join(found)})")
    uniq = []
    for a in used:
        if a not in uniq:
            uniq.append(a)
    return bad, uniq


def _new_row(rows, new, approved):
    """The one row saved for a page after a passing check (rows: its saved rows)."""
    if approved:
        return new
    keep = [r for r in rows if not _moved(r, new)]
    return keep[0] if keep else new


def _twice(path):
    """Page keys written on more than one line (identical rows too), so the rewrite leaves one each."""
    seen, twice = set(), set()
    with open(path, encoding="utf-8") as fh:
        for ln in fh:
            if ln.strip() and not ln.startswith("#"):
                k = ln.split("\t", 1)[0].strip()
                (twice if k in seen else seen).add(k)
    return twice


def k_has(snap, a):
    """True while the page's saved row still holds every old number the approval names (not used yet)."""
    row = snap.get(a["page"])
    return row is not None and bool(_approve(row, [a])[1])


def check(site, write=True, snap_path=None, ok_path=None, today=None, now=None, defer=False):
    """Check every page; with defer=True nothing is written yet and a function is returned that saves the files
    (build.py calls it only after every later check has passed, so a failed build leaves both files as they were)."""
    saves = []
    snap_path, ok_path = snap_path or SNAP, ok_path or OK
    now = pages(site) if now is None else now
    if os.environ.get("KEEP_INFO") == "rebase" or not os.path.exists(snap_path):
        if write:
            saves.append(lambda: _write_snap(now, snap_path))
        print(f"Keep information: snapshot of {len(now)} pages saved to src/page_keep.tsv (commit it).")
        return _finish(saves, defer)
    snap = _read_snap(snap_path)
    lines, approvals, legacy = _read_ok(ok_path)
    bad, used = validate(snap, now, approvals)
    if bad:
        raise SystemExit(
            f"Keep information: {len(bad)} page(s) lost information compared with the saved snapshot "
            "(src/page_keep.tsv); nothing was saved. Put the lost text, quotes, references, pictures or credits back. "
            "Only if the change is deliberate, add one exact approval line per page to src/page_keep_ok.txt, e.g. "
            "'en/people/x | citations 328->320 | 2026-12-22 | why' (src/keep_info.py): "
            + "; ".join(bad[:30]) + (" …" if len(bad) > 30 else "")
            + (f". Old approval lines that name only the page no longer allow anything: {', '.join(legacy[:10])}"
               if legacy else ""))
    approved = {a["page"] for a in used}
    twice = _twice(snap_path)
    new_snap, changed = {}, 0
    for k, v in now.items():
        rows = snap.get(k)
        if rows is None:
            new_snap[k], changed = v, changed + 1
            continue
        row = _new_row(rows, v, k in approved)
        new_snap[k] = row
        if len(rows) > 1 or row != rows[0] or k in twice:
            changed += 1
    gone = [k for k in snap if k not in now]
    # approvals stay while a saved row still holds their old number (a merge may bring that row back), then 3 days
    today = today or datetime.date.today()
    live = {id(a) for a in approvals
            if (today - a["day"]).days <= RETIRE_DAYS
            or (not a["gone"] and k_has(new_snap, a))}
    drop = {a["line"] for a in approvals if id(a) not in live}
    if write and (changed or gone):
        saves.append(lambda: _write_snap(new_snap, snap_path))
    if write and drop:
        saves.append(lambda: _write_atomic(ok_path, "".join(ln for i, ln in enumerate(lines) if i not in drop)))
    print(f"Keep information: {len(now)} pages checked against every saved row, none lost information"
          + (f"; {changed} changed or new, {len(gone)} allowed to go" + (", saved in src/page_keep.tsv (commit it)"
             if write else "") if changed or gone else "")
          + (f"; {len(used)} exact approval(s) used" if used else "")
          + (f"; {len(drop)} old approval(s) retired" if drop and write else "")
          + (f". Note: {len(legacy)} old approval line(s) in src/page_keep_ok.txt name only the page and allow "
             f"nothing ({', '.join(legacy[:6])}{' …' if len(legacy) > 6 else ''}); rewrite or delete them" if legacy else "")
          + ".")
    return _finish(saves, defer)


def _finish(saves, defer):
    def save():
        for f in saves:
            f()
    if defer:
        return save
    save()


if __name__ == "__main__":
    check(sys.argv[1] if len(sys.argv) > 1 else "_site", write="--save" in sys.argv)
