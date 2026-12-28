#!/usr/bin/env python3
"""Which pages rest on which source (Ifan's list of 22 December 2026, number 13).

When a source turns out to be wrong, moves or gets a new edition, this names every page that uses it, so all of them can
be put right together. It is read from the finished pages (_site), so it can never fall behind them: the sources beside the
claims (the buttons made by src/cites.py) and the reading list at the foot of each page. Pages that share a source under
different names come out as one row, because rows are told apart by the source's address, or its title when it has none.

    python3 tools/source_register.py update [_site]          write /mnt/project-files/corrections/sources.tsv (after a build)
    python3 tools/source_register.py find s14-ELLI-JAN-1873  pages using the sources with all these words in them
"""
import csv
import html
import os
import re
import sys

OUT = "/mnt/project-files/corrections/sources.tsv"
FIELDS = ("source", "title", "by", "pages", "claims", "beside_claims_on", "only_in_reading_list_on", "names")
_ITEM = re.compile(r'<span class="cite-i" data-k="([^"]+)"[^>]*><span class="cite-t">(?:<a href="([^"]*)"[^>]*>)?(.*?)</span><span class="cite-by">(.*?)</span>', re.S)
_POP = re.compile(r'<span class="cite-pop" id="([^"]+)".*?<button type="button" class="cite-x"', re.S)
_BUTTON = re.compile(r'<button type="button" class="cite[^>]*aria-controls="([^"]+)"')
_REFS = re.compile(r'<aside class="refs" id="references".*?</aside>', re.S)
_REF_LI = re.compile(r"<li\b.*?</li>", re.S)
_LINK = re.compile(r'<a\b[^>]*?\shref="(https?://[^"]+)"')


def text(s):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", s))).replace("↗", "").strip()


def source(url, title):
    """What tells one source from another: its address without the part that only opens a page in it."""
    if not url:
        return title
    u = re.sub(r"^https?://(?:www\.)?", "", html.unescape(url)).split("#")[0].rstrip("/")
    m = re.match(r"archive\.org/(?:details|stream|download)/([^/?]+)", u)   # a scanned book: every page of it is one source
    return "archive.org/details/" + m.group(1) if m else u


def page_sources(doc):
    """[(source, title, by, name, claims)] for one page; claims is 0 for a source only in the reading list."""
    out, seen = [], set()
    uses = {}
    for b in _BUTTON.findall(doc):
        uses[b] = uses.get(b, 0) + 1
    for m in _POP.finditer(doc):
        for key, url, title, by in _ITEM.findall(m.group(0)):
            s = source(url, text(title))
            seen.add(s)
            out.append((s, text(title), text(by), key, uses.get(m.group(1), 0)))
    refs = _REFS.search(doc)
    for li in _REF_LI.findall(refs.group(0) if refs else ""):
        link = _LINK.search(li)
        s = source(link.group(1) if link else "", text(li)[:200])
        if s not in seen:
            seen.add(s)
            out.append((s, text(li)[:200], "", "", 0))
    return out


def register(site):
    """{source: row} over the English pages; every Cymraeg page has the same sources as its pair (src/keep_info.py checks)."""
    reg = {}
    top = os.path.join(site, "en")
    for folder, _dirs, files in os.walk(top):
        for f in sorted(files):
            if not f.endswith(".html"):
                continue
            path = os.path.join(folder, f)
            page = "/" + os.path.relpath(path, site).replace(os.sep, "/")[:-5]
            with open(path, encoding="utf-8") as fh:
                doc = fh.read()
            for s, title, by, key, claims in page_sources(doc):
                r = reg.setdefault(s, dict(title=title, by=by, claims=0, beside=set(), listed=set(), names=set()))
                r["by"] = r["by"] or by
                r["claims"] += claims
                r["beside" if claims else "listed"].add(page)
                if key:
                    r["names"].add(key)
    return reg


def update(site="_site"):
    if not os.path.isdir(os.path.join(site, "en")):
        raise SystemExit(f"No finished pages in {site}: run build.py first.")
    reg = register(site)
    rows = []
    for s, r in reg.items():
        listed = r["listed"] - r["beside"]
        rows.append((s, r["title"], r["by"], len(r["beside"] | listed), r["claims"], " ".join(sorted(r["beside"])), " ".join(sorted(listed)), " ".join(sorted(r["names"]))))
    rows.sort(key=lambda r: (-r[3], r[0]))
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, delimiter="\t", lineterminator="\n")
        w.writerow(FIELDS)
        w.writerows(rows)
    print(f"{len(rows)} sources, {sum(r[4] for r in rows)} claims -> {OUT}")


def find(words):
    csv.field_size_limit(10 ** 8)
    with open(OUT, encoding="utf-8", newline="") as f:
        rows = list(csv.reader(f, delimiter="\t"))[1:]
    hits = [r for r in rows if all(w.lower() in " ".join((r[0], r[1], r[2], r[7])).lower() for w in words)]
    for r in hits[:30]:
        print(f"{r[1]} ({r[2]})\n  {r[0]}\n  beside {r[4]} claims on: {r[5] or 'none'}" + (f"\n  reading list only on: {r[6]}" if r[6] else ""))
    print(f"{len(hits)} sources found")


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["update"]:
        update(*a[1:2])
    elif a[:1] == ["find"] and a[1:]:
        find(a[1:])
    else:
        raise SystemExit(__doc__)
