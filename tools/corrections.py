#!/usr/bin/env python3
"""The private register of corrections made to the site (Ifan's list of 22 December 2026, number 12).

The register is never in this repository, which anyone can read, nor on the site: it is a file in the project's shared
folder, /mnt/project-files/corrections/register.tsv. It is made from the fact-checkers' reports, which already say, one
line a correction,
    - page — what it said — what it says now — source (edition, page) — file
so nobody keeps it by hand. A correction from anywhere else (an outside audit, Ifan, a reader) is added with "add".

    python3 tools/corrections.py update                 read the reports again and write the register
    python3 tools/corrections.py find tryweryn 1965     corrections with all these words, newest first
    python3 tools/corrections.py add PAGE SAID NOW SOURCE [PR]
"""
import csv
import datetime
import glob
import os
import re
import sys
import urllib.request

SHARED = "/mnt/project-files"
REPORTS = os.path.join(SHARED, "fact-check", "reports")
LOG = os.path.join(SHARED, "fact-check", "nightly.md")
OUT = os.path.join(SHARED, "corrections", "register.tsv")
ADDED = os.path.join(SHARED, "corrections", "added.tsv")
LIVE = "https://historyofwales.cymru"
FIELDS = ("checked", "kind", "page_en", "page_cy", "said", "says_now", "source", "pr", "report", "line")
MONTHS = {m: i for i, m in enumerate("Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split(), 1)}
FIXES = re.compile(r"\b(?:fix(?:es|ed)?|corrections?|grammar|read-through)\b", re.I)
NOT_FIXES = re.compile(r"\b(?:open|could ?n[o']t|not (?:fixed|changed|checked)|no change|left|for ifan|report only|totals?|counts?|backed)\b", re.I)


def day_of(text):
    m = re.search(r"\b(\d{1,2}) (Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]* (20\d\d)", text)
    return f"{m.group(3)}-{MONTHS[m.group(2)]:02d}-{int(m.group(1)):02d}" if m else ""


def prs(log):
    """{batch: PR} from the nightly log: "daytime batches d6-d8: ..., PR 1809", "recheck r5: ..., PR 2055", "(n16-00..03) ... PR 1636"."""
    out = {}
    for line in log.splitlines():
        m = re.search(r"\bPR (\d+)", line)
        if not m or not line.startswith("- "):
            continue
        for a, b in re.findall(r"\bbatch(?:es)? d(\d+)(?:-d(\d+))?", line):
            out.update({f"d{n}": m.group(1) for n in range(int(a), int(b or a) + 1)})
        for x in re.findall(r"\brecheck (r\d+)\b|\((n\d+)-", line):
            out[x[0] or x[1]] = m.group(1)
    return out


def corrections(text):
    """[(kind, page, said, now, source, whole line)] of one report. A line that does not split cleanly keeps its whole
    text in the last column, so nothing is lost or guessed."""
    out, on, kind = [], False, "fact"
    for line in text.splitlines():
        if line.startswith("#"):
            if not line.startswith("# "):
                on = bool(FIXES.search(line)) and not NOT_FIXES.search(line)
                kind = "wording" if re.search(r"read-through|grammar", line, re.I) else "fact"
            continue
        if not on or not line.startswith("- "):
            continue
        whole = line[2:].strip()
        bits = [b.strip() for b in whole.split(" — ")]
        if len(bits) < 3:   # the older form: "- page: said …, now …. Source"
            m = re.match(r"(\S+)(?: \([^)]*\))?: said (.+?), (?:it )?now (?:says )?(.+)", whole)
            if not m:
                continue
            bits = [m.group(1), m.group(2), m.group(3), "in the line"]
        page, said, now, source = bits[0], bits[1], bits[2], " — ".join(bits[3:])
        if re.match(r"same\b(?! fact)", page) and out:
            page = out[-1][1]
        k = "wording" if re.search(r"read-through|grammar", page + " " + said[:40], re.I) else kind
        out.append((k, page, said, re.sub(r"^now:? ", "", now), source, whole))
    return out


def pairs():
    """{page name: [(English address, Cymraeg address)]} from the live site's own page lists."""
    def get(u):
        with urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "history-of-wales-tools"}), timeout=30) as r:
            return r.read().decode("utf-8")
    out = {}
    for sm in re.findall(r"<loc>([^<]+)</loc>", get(LIVE + "/sitemap.xml")):
        for block in re.findall(r"(?s)<url>.*?</url>", get(sm)):
            alt = dict(re.findall(r'hreflang="(en|cy)" href="' + re.escape(LIVE) + r'([^"]+)"', block))
            if len(alt) == 2 and (alt["en"], alt["cy"]) not in out.setdefault(alt["en"].rstrip("/").split("/")[-1], []):
                out[alt["en"].rstrip("/").split("/")[-1]].append((alt["en"], alt["cy"]))
    return out


def address(page, known, report):
    """(English, Cymraeg) address of the page a line names, or its words as written when more than one page has the name."""
    m = re.search(r"(?:/en)?/?([a-z0-9-]+/)?([a-z0-9][a-z0-9-]+)", page)
    if not m:
        return page, ""
    section, slug = m.groups()
    hits = [p for p in known.get(slug, ()) if not section or p[0].split("/")[2] + "/" == section]
    if len(hits) > 1:   # the report's own list of pages may say which section the page is in
        named = [p for p in hits if p[0] in report]
        hits = named if len(named) == 1 else hits
    return hits[0] if len(hits) == 1 else (page, "")


def clean(row):
    return [re.sub(r"\s+", " ", str(x)).strip() for x in row]


def update():
    known = pairs()
    with open(LOG, encoding="utf-8") as f:
        pr = prs(f.read())
    rows = []
    for path in sorted(glob.glob(os.path.join(REPORTS, "*.md"))):
        with open(path, encoding="utf-8", errors="replace") as f:
            text = f.read()
        name = os.path.basename(path)[:-3]
        day = day_of(text[:600]) or datetime.date.fromtimestamp(os.path.getmtime(path)).isoformat()
        for kind, page, said, now, source, whole in corrections(text):
            en, cy = address(page, known, text)
            rows.append(clean((day, kind, en, cy, said, now, source, pr.get(name.split("-")[0], ""), name, whole)))
    if os.path.exists(ADDED):
        with open(ADDED, encoding="utf-8", newline="") as f:
            rows += [r for r in csv.reader(f, delimiter="\t") if len(r) == len(FIELDS)]
    rows.sort(key=lambda r: (r[0], r[8]), reverse=True)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, delimiter="\t", lineterminator="\n")
        w.writerow(FIELDS)
        w.writerows(rows)
    facts = sum(r[1] == "fact" for r in rows)
    print(f"{len(rows)} corrections ({facts} facts, {len(rows) - facts} wording) from {len({r[8] for r in rows})} reports; "
          f"{sum(bool(r[3]) for r in rows)} with both addresses, {sum(bool(r[7]) for r in rows)} with a pull request -> {OUT}")


def find(words):
    with open(OUT, encoding="utf-8", newline="") as f:
        rows = [r for r in csv.reader(f, delimiter="\t")][1:]
    hits = [r for r in rows if all(w.lower() in " ".join(r).lower() for w in words)]
    for r in hits[:40]:
        print(f"{r[0]} {r[2]}" + (f" (PR {r[7]})" if r[7] else "") + f"\n   said: {r[4]}\n   now:  {r[5]}\n   source: {r[6]}")
    print(f"{len(hits)} found")


def add(page, said, now, source, pr=""):
    if not (page and said and now and source):
        raise SystemExit("A correction needs its page, what it said, what it says now and the source.")
    en, cy = address(page, pairs(), "")
    row = clean((datetime.date.today().isoformat(), "fact", en, cy, said, now, source, pr, "added", ""))
    os.makedirs(os.path.dirname(ADDED), exist_ok=True)
    with open(ADDED, "a", encoding="utf-8", newline="") as f:
        csv.writer(f, delimiter="\t", lineterminator="\n").writerow(row)
    update()


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["update"]:
        update()
    elif a[:1] == ["find"] and a[1:]:
        find(a[1:])
    elif a[:1] == ["add"] and 5 <= len(a) <= 6:
        add(*a[1:])
    else:
        raise SystemExit(__doc__)
