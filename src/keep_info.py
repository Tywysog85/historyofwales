"""No page loses its information (Ifan, 18 December 2026: "add a check that makes sure no page loses information").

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

A deliberate change (a page moved or merged, a wrong reference taken out by the fact-check) is allowed by putting the
page in src/page_keep_ok.txt, one line each:  en/people/some-page  why it is allowed
The build then takes that page's new counts into the snapshot and removes the line by itself (commit both files).

When a build passes, the snapshot takes the new counts of pages that changed or are new (commit src/page_keep.tsv
with the work, like src/added.json). So a page may grow freely; it can only lose information through the allow list.
Git conflict in src/page_keep.tsv: take main's copy (git checkout --theirs or main's file) and build again.
KEEP_INFO=rebase rebuilds the whole snapshot from this build (only when Ifan asks; it forgets the old counts).
Run on a built site without building: python3 src/keep_info.py _site
"""
import html
import os
import re
import sys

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


def _read_snap():
    snap = {}
    if os.path.exists(SNAP):
        with open(SNAP, encoding="utf-8") as fh:
            for ln in fh:
                if ln.startswith("#") or not ln.strip():
                    continue
                p = ln.rstrip("\n").split("\t")
                row = tuple(int(x) for x in p[1:1 + len(FIELDS)])
                # merge=union keeps both branches' rows for a page; the page on main holds both branches' work,
                # so take the lower count of each field rather than whichever row happens to come last
                # (two rows 328/320 citations stopped the 5 PM publish on 22 Dec 2026)
                snap[p[0]] = tuple(map(min, snap[p[0]], row)) if p[0] in snap else row
    return snap


def _doubled():
    if not os.path.exists(SNAP):
        return False
    seen, twice = set(), False
    with open(SNAP, encoding="utf-8") as fh:
        for ln in fh:
            if ln.startswith("#") or not ln.strip():
                continue
            k = ln.split("\t", 1)[0]
            twice = twice or k in seen
            seen.add(k)
    return twice


def _write_snap(snap):
    with open(SNAP, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("# Saved counts of every content page, checked by src/keep_info.py (no page loses its information).\n")
        fh.write("# page\t" + "\t".join(FIELDS) + "\n")
        for k in sorted(snap):
            fh.write(k + "\t" + "\t".join(str(x) for x in snap[k]) + "\n")


def _read_ok():
    if not os.path.exists(OK):
        return [], {}
    with open(OK, encoding="utf-8") as fh:
        lines = fh.readlines()
    ok = {}
    for ln in lines:
        if ln.strip() and not ln.startswith("#"):
            ok[ln.split()[0].strip("/").removesuffix(".html")] = ln.strip()
    return lines, ok


def losses(old, new):
    """What one page lost, in plain words ([] if nothing that matters)."""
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


def check(site, write=True):
    now = pages(site)
    if os.environ.get("KEEP_INFO") == "rebase" or not os.path.exists(SNAP):
        if write:
            _write_snap(now)
        print(f"Keep information: snapshot of {len(now)} pages saved to src/page_keep.tsv (commit it).")
        return
    snap = _read_snap()
    lines, ok = _read_ok()
    bad, used = [], set()
    for k, old in snap.items():
        new = now.get(k)
        lost = ["page gone"] if new is None else losses(old, new)
        if lost:
            if k in ok:
                used.add(k)
            else:
                bad.append(f"{k} ({', '.join(lost)})")
    if bad:
        raise SystemExit(
            f"Keep information: {len(bad)} page(s) lost information compared with the saved snapshot "
            "(src/page_keep.tsv). Put the lost text, quotes, references, pictures or credits back. Only if the change "
            "is deliberate, add the page to src/page_keep_ok.txt with the reason (src/keep_info.py): "
            + "; ".join(bad[:30]) + (" …" if len(bad) > 30 else ""))
    changed = {k: v for k, v in now.items() if _moved(snap.get(k), v) or k in used}
    gone = [k for k in snap if k not in now]
    if write and (changed or gone or _doubled()):
        for k in gone:
            snap.pop(k)
        snap.update(changed)
        _write_snap(snap)
    if write and ok:
        # an allowed page comes off the list once its change is in the snapshot
        keep = [ln for ln in lines if ln.startswith("#") or not ln.strip()
                or ln.split()[0].strip("/").removesuffix(".html") not in (used | set(changed) | set(gone))]
        if len(keep) < len(lines):
            with open(OK, "w", encoding="utf-8", newline="\n") as fh:
                fh.writelines(keep)
    print(f"Keep information: {len(now)} pages checked, none lost information"
          + (f"; {len(changed)} changed or new, {len(gone)} allowed to go"
             + (", saved in src/page_keep.tsv (commit it)" if write else "") if changed or gone else "") + (f"; {len(used)} allowed change(s) from src/page_keep_ok.txt" if used else "") + ".")


if __name__ == "__main__":
    check(sys.argv[1] if len(sys.argv) > 1 else "_site", write="--save" in sys.argv)
