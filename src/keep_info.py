"""No page loses its information (Ifan, 18 December 2026: "add a check that makes sure no page loses information";
made stricter to Ifan's specification of 22 December 2026).

check(site) runs at the end of build.py, on Ifan's PC before every hourly publish and in every thread before a merge.
It compares every built content page (English and Cymraeg) with the saved snapshot in src/page_keep.tsv, one line a
page:  page  words  headings  quotes  verses  references  citations  pictures  credits  claims  sources
("citations" counts every cite mark element, about ten a claim; "claims" counts the cited claims, one per [[cite:]]
marker; "sources" counts the sources named for them. Ifan's item 1, 23 Dec 2026: joining two claims into one with
three sources now stops on claims. Rows saved before then have only the first eight counts: they are checked on
those and saved again with all ten after a passing build.)
SAME SOURCES AND PICTURES (Ifan's section 12, 23 Dec 2026): src/page_keep_ids.tsv keeps, for every page, short hashes
of the sources its claims cite (cite keys) and of its own pictures (in-text figures and the main picture; small
cards of other pages are left out; a resized "-s" copy is the same picture). The build stops if any of them has left
the page, even when the counts stay the same. Allow one deliberately with  page | source KEY | date | why  or
page | picture file-name.webp | date | why  (may be mixed with count changes on one line).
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

When a build passes, the snapshot (and src/page_keep_ids.tsv, as built) takes the new counts of pages that changed or are new (commit src/page_keep.tsv and
src/page_keep_ids.tsv with the work, like src/added.json). So a page may grow freely; it can only lose information through an approval.
A failed check changes neither file. Git conflict in src/page_keep.tsv: keep both sides' rows (delete only the
git conflict marker lines) and build again; the build stops on leftover conflict lines.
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
import hashlib

HERE = os.path.dirname(os.path.abspath(__file__))
SNAP = os.path.join(HERE, "page_keep.tsv")
OK = os.path.join(HERE, "page_keep_ok.txt")
FIELDS = ("words", "headings", "quotes", "verses", "references", "citations", "pictures", "credits", "claims", "sources")
LEGACY = 8   # rows saved before 23 Dec 2026 have only the first eight counts: checked on those, then saved with all ten
IDS = os.path.join(HERE, "page_keep_ids.tsv")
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
_CLAIM = re.compile(r'<span class="cite-w"')            # one per cited claim (one [[cite:...]] marker)
_SOURCE = re.compile(r'<span class="cite-i" data-k="([^"]+)"')   # one per source named for a claim
_FIG = re.compile(r'(?s)<figure\b.*?</figure>|<img\b[^>]*\bclass="[^"]*\bhero-art\b[^"]*"[^>]*>')
_SRC = re.compile(r'<img\b[^>]*?\bsrc="([^"]+)"')


def _pic_name(src):
    """A picture's file name without folder, query or the small "-s" copy, so a resized copy is the same picture."""
    n = src.split("?", 1)[0].rsplit("/", 1)[-1]
    stem, dot, ext = n.rpartition(".")
    return (stem[:-2] if stem.endswith("-s") else stem) if dot else n


def _h(kind, name):
    return kind + hashlib.blake2s(name.encode("utf-8"), digest_size=4).hexdigest()


def ids_of(page, names=None):
    """The page's own sources (cite keys) and own pictures (in-text figures and the main picture), as short hashes
    ("s..." and "p..."); names, if given, learns hash -> readable name for the stop message."""
    m = _MAIN.search(page)
    if not m:
        return None
    h = _DROP.sub(" ", m.group(0))
    out = set()
    for k in _SOURCE.findall(h):
        out.add(_h("s", k))
        if names is not None:
            names[_h("s", k)] = "source " + k
    for block in _FIG.findall(h):
        for src in _SRC.findall(block):
            n = _pic_name(src)
            out.add(_h("p", n))
            if names is not None:
                names[_h("p", n)] = "picture " + n
    return out


def counts(page):
    """(words, headings, quotes, verses, references, citations, pictures, credits, claims, sources) of one built
    page's main part."""
    m = _MAIN.search(page)
    if not m:
        return None
    h = _DROP.sub(" ", m.group(0))
    refs = sum(len(_LI.findall(s)) for s in _REFS.findall(h))
    words = len(html.unescape(_TAG.sub(" ", h)).split())
    verses = sum(b.count("<span") for b in _PF.findall(h)) + sum(b.count("<br") + 1 for b in _VERSE.findall(h))
    return (words, len(_HEAD.findall(h)), len(_QUOTE.findall(h)), verses, refs, len(_CITE.findall(h)),
            len(_IMG.findall(h)), len(_CREDIT.findall(h)), len(_CLAIM.findall(h)), len(_SOURCE.findall(h)))


def pages(site, ids=None, names=None):
    """{"en/people/x": counts} for every content page in _site/en/<section>/ and _site/cy/<section>/; with ids (a
    dict) it also fills {page: set of source and picture hashes}."""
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
                        text = fh.read()
                    c = counts(text)
                    if c:
                        out[f"{lang}/{sec}/{f[:-5]}"] = c
                        if ids is not None:
                            ids[f"{lang}/{sec}/{f[:-5]}"] = ids_of(text, names)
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
            if len(p) not in (1 + len(FIELDS), 1 + LEGACY):
                errs.append(f"line {n} ({key}): {len(p) - 1} counts, need {len(FIELDS)} (or {LEGACY} in an older row)")
                continue
            try:
                row = tuple(int(x) for x in p[1:])
            except ValueError:
                errs.append(f"line {n} ({key}): a count is not a whole number")
                continue
            if any(x < 0 for x in row) or any(not x.strip().isdigit() for x in p[1:]):
                errs.append(f"line {n} ({key}): negative or badly written count")
                continue
            snap.setdefault(key, set()).add(row + (None,) * (len(FIELDS) - len(row)))
    if errs:
        raise SystemExit("Keep information: src/page_keep.tsv is damaged, nothing was checked or saved: "
                         + "; ".join(errs[:30]) + (" …" if len(errs) > 30 else ""))
    return {k: sorted(v, key=lambda r: tuple(-1 if x is None else x for x in r)) for k, v in snap.items()}


def _write_atomic(path, text):
    """Write the whole file to a temporary file beside it, then swap it in (an interrupted write leaves the old file)."""
    d = os.path.dirname(os.path.abspath(path))
    fd, tmp = tempfile.mkstemp(prefix=".keep-", suffix=".tmp", dir=d)
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(text)
        os.chmod(tmp, 0o644)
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


_IDTOK = re.compile(r"^(source|picture)\s+(\S+)$")


def _read_ids(path):
    """{page: [set of hashes, ...]} from src/page_keep_ids.tsv (one line per saved set; a merge may leave two)."""
    out, errs = {}, []
    if not os.path.exists(path):
        return None
    with open(path, encoding="utf-8") as fh:
        for n, ln in enumerate(fh, 1):
            ln = ln.rstrip("\r\n")
            if _CONFLICT.match(ln):
                errs.append(f"line {n}: leftover git conflict line")
                continue
            if not ln.strip() or ln.startswith("#"):
                continue
            key, _, rest = ln.partition("\t")
            hs = rest.split()
            if not _KEY.match(key) or any(not re.fullmatch(r"[sp][0-9a-f]{8}", x) for x in hs):
                errs.append(f"line {n}: badly written")
                continue
            if set(hs) not in out.setdefault(key, []):
                out[key].append(set(hs))
    if errs:
        raise SystemExit("Keep information: src/page_keep_ids.tsv is damaged, nothing was checked or saved: "
                         + "; ".join(errs[:10]) + ". Mend the lines (or take main's copy) and build again.")
    return out


def _write_ids(ids, path):
    _write_atomic(path, "# page, then short hashes of its sources (s...) and its own pictures (p...); written by "
                  "src/keep_info.py after a passing build, never edit by hand\n"
                  + "".join(f"{k}\t{' '.join(sorted(v))}\n" for k, v in sorted(ids.items()) if v))


def id_losses(saved, built, approvals, names):
    """Problems for sources or pictures that have left a page; approvals: that page's approvals."""
    bad, used = [], []
    for k in sorted(saved):
        if k not in built:
            continue
        allow = set()
        for a in approvals.get(k, []):
            allow |= a["ids"]
        for i, old in enumerate(saved[k], 1):
            lost = old - built[k]
            for a in approvals.get(k, []):
                if a["ids"] & lost and a not in used:
                    used.append(a)
            lost -= allow
            if lost:
                what = sorted(names.get(x, ("source " if x[0] == "s" else "picture ") + "#" + x[1:]) for x in lost)
                bad.append(f"{k} ({', '.join(what[:8])}{' …' if len(what) > 8 else ''} gone"
                           + (f", against saved list {i} of {len(saved[k])}" if len(saved[k]) > 1 else "") + ")")
    return bad, used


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
            ok.append({"page": page, "gone": True, "changes": {}, "ids": set(), "day": day, "reason": reason, "line": n - 1})
            continue
        changes, gone_ids = {}, set()
        for c in what.split(","):
            idm = _IDTOK.match(c.strip())
            if idm:   # "source KEY" or "picture NAME": that one source or picture may leave the page
                gone_ids.add(_h(idm.group(1)[0], idm.group(2) if idm.group(1) == "source" else _pic_name(idm.group(2))))
                continue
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
            ok.append({"page": page, "gone": False, "changes": changes, "ids": gone_ids, "day": day, "reason": reason,
                       "line": n - 1})
    if errs:
        raise SystemExit("Keep information: src/page_keep_ok.txt has badly written approvals, nothing was checked or "
                         "saved: " + "; ".join(errs[:30]))
    return lines, ok, legacy


def losses(old, new):
    """What one page lost, in plain words ([] if nothing that matters)."""
    if len(old) != len(FIELDS) or len(new) != len(FIELDS) or None in new or None in old[:LEGACY]:
        raise ValueError(f"keep_info.losses needs all {len(FIELDS)} counts")
    w0, h0, *rest0 = old
    w1, h1, *rest1 = new
    bad = []
    if w0 - w1 >= 100 and w1 < w0 * 0.9:
        bad.append(f"words {w0}->{w1}")
    if h0 - h1 >= 2 and h1 < h0 * 2 / 3:
        bad.append(f"headings {h0}->{h1}")
    for name, a, b in zip(FIELDS[2:], rest0, rest1):
        if a is not None and b < a:   # None: an older row saved before this count existed
            bad.append(f"{name} {a}->{b}")
    return bad


def _moved(old, new):
    """Worth saving: a new page, any count but words changed, or words changed by 50 and 3% or more. Small word
    changes are not saved, so the snapshot file changes little (fewer git conflicts) and many small cuts still add up."""
    if old is None or None in old:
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


def check(site, write=True, snap_path=None, ok_path=None, today=None, now=None, defer=False, ids_now=None,
          ids_path=None, names=None):
    """Check every page; with defer=True nothing is written yet and a function is returned that saves the files
    (build.py calls it only after every later check has passed, so a failed build leaves both files as they were)."""
    saves = []
    snap_path, ok_path = snap_path or SNAP, ok_path or OK
    ids_path = ids_path or (IDS if snap_path == SNAP else snap_path + ".ids")
    names = {} if names is None else names
    if now is None:
        ids_now = {}
        now = pages(site, ids_now, names)
    if os.environ.get("KEEP_INFO") == "rebase" or not os.path.exists(snap_path):
        if write:
            saves.append(lambda: _write_snap(now, snap_path))
            if ids_now is not None:
                saves.append(lambda: _write_ids(ids_now, ids_path))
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
    saved_ids = _read_ids(ids_path) if ids_now is not None else None
    if saved_ids:
        by_page = {}
        for a in approvals:
            by_page.setdefault(a["page"], []).append(a)
        cites = sys.modules.get("cites")
        for key in (getattr(cites, "S", None) or {}):
            names.setdefault(_h("s", key), "source " + key)
        bad_ids, used_ids = id_losses(saved_ids, ids_now, by_page, names)
        if bad_ids and site and any("#" in x for x in bad_ids):   # name lost pictures from the site's picture files
            for _d, _s, fs in os.walk(site):
                for f in fs:
                    if f.rsplit(".", 1)[-1].lower() in ("webp", "jpg", "jpeg", "png", "gif", "avif", "svg"):
                        names.setdefault(_h("p", _pic_name(f)), "picture " + _pic_name(f))
            bad_ids, used_ids = id_losses(saved_ids, ids_now, by_page, names)
        if bad_ids:
            raise SystemExit(
                f"Keep information: {len(bad_ids)} page(s) lost a source or picture they had before "
                "(src/page_keep_ids.tsv); nothing was saved. Put them back, or only if the change is deliberate add "
                "an exact line to src/page_keep_ok.txt, e.g. 'en/people/x | source dwb-x, picture old-map | "
                "2026-12-23 | why' (src/keep_info.py): " + "; ".join(bad_ids[:30]) + (" …" if len(bad_ids) > 30 else ""))
        used += [a for a in used_ids if a not in used]
    if ids_now is not None and write and (saved_ids is None or any(
            len(v) > 1 or v[0] != ids_now.get(k) for k, v in saved_ids.items())
            or any(v and k not in saved_ids for k, v in ids_now.items())):
        saves.append(lambda: _write_ids(ids_now, ids_path))
    approved = {a["page"] for a in used if a["changes"] or a["gone"]}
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
