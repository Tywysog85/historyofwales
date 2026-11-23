"""Engravings and illustrations cut from the old (pre-1900) books in the site's library, on the PC
(archive.org is blocked from Claude's cloud computer). Public domain; credit the book and its year.

Reads tools/book_pictures_in.json:
    {"branch": "claude/<your branch>", "out": "_research/<job>",
     "sheets": [{"ia": "<archive.org identifier>", "from": 0, "to": 59}],
     "cut":    [{"ia": "<identifier>", "page": 23, "box": [0.08, 0.12, 0.92, 0.70], "name": "harlech-engraving"}]}
"sheets": contact sheets of the book's page images (leaf numbers n<from>..n<to>, at most 120 a request), 20 small
pages to a sheet, each labelled with its leaf number, so you can spot the pictures. Saved as <out>/<ia>/sheet-<first>.jpg.
"cut": the leaf at full size (2400 px wide from archive.org), cropped to "box" (fractions of the width and height:
left, top, right, bottom; leave "box" out for the whole page), saved fitting 1600 x 1600 as <out>/cut/<name>.jpg.
<out>/found.json lists every cut with its credit: book title, author, year, archive.org link, leaf and printed page.
A book dated 1900 or later is flagged "check": it may not be public domain.
Run on the PC by _work\\jobs\\pc-fetch.ps1 (job "bookpics"); ask for it with tools/pc_jobs.json (SKILLS.md).
Needs Pillow.
"""
import io, json, os, re, sys, time, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UA = "HistoryOfWalesSiteBuilder/1.0 (https://historyofwales.cymru; old book pictures)"


def get(url, raw=True):
    last = None
    for t in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=90) as r:
                d = r.read()
                return d if raw else json.loads(d)
        except Exception as err:  # noqa: BLE001
            last = err
            time.sleep(3 + t * 5)
    raise last


_meta = {}


def meta(ia):
    if ia not in _meta:
        m = get(f"https://archive.org/metadata/{ia}", raw=False)
        md = m.get("metadata", {})
        pages = {}
        try:
            pn = get(f"https://archive.org/download/{ia}/{ia}_page_numbers.json", raw=False)
            pages = {p.get("leafNum"): p.get("pageNumber") for p in pn.get("pages", [])}
        except Exception:  # noqa: BLE001
            pass
        first = lambda v: (v[0] if isinstance(v, list) else v) or ""  # noqa: E731
        year = re.search(r"1[5-9]\d\d|20\d\d", str(first(md.get("date")) or first(md.get("year"))))
        _meta[ia] = {"title": first(md.get("title")), "author": first(md.get("creator")),
                     "year": int(year.group(0)) if year else None, "leaves": int(md.get("imagecount") or 0), "pages": pages}
    return _meta[ia]


def page(ia, leaf, width):
    return get(f"https://archive.org/download/{ia}/page/n{leaf}_w{width}.jpg")


def main():
    from PIL import Image, ImageDraw
    spec = json.load(open(os.path.join(ROOT, "tools", "book_pictures_in.json"), encoding="utf-8"))
    out = os.path.join(ROOT, spec.get("out") or "_research/book-pictures")
    os.makedirs(out, exist_ok=True)
    found, problems = [], []

    for s in spec.get("sheets", []):
        ia, a = s["ia"], int(s.get("from", 0))
        b = min(int(s.get("to", a + 39)), a + 119)
        try:
            m = meta(ia)
            if m["leaves"]:
                b = min(b, m["leaves"] - 1)
        except Exception as err:  # noqa: BLE001
            problems.append(f"{ia}: no metadata ({err})")
            continue
        os.makedirs(os.path.join(out, ia), exist_ok=True)
        for start in range(a, b + 1, 20):
            cells = []
            for leaf in range(start, min(start + 20, b + 1)):
                try:
                    cells.append((leaf, Image.open(io.BytesIO(page(ia, leaf, 300))).convert("RGB")))
                except Exception as err:  # noqa: BLE001
                    problems.append(f"{ia} n{leaf}: {err}")
            if not cells:
                continue
            cw, ch = 240, 340
            sheet = Image.new("RGB", (cw * 5, (ch + 22) * ((len(cells) + 4) // 5)), "white")
            d = ImageDraw.Draw(sheet)
            for i, (leaf, im) in enumerate(cells):
                im.thumbnail((cw - 8, ch - 8))
                x, y = (i % 5) * cw, (i // 5) * (ch + 22)
                sheet.paste(im, (x + 4, y + 4))
                d.text((x + 6, y + ch + 2), f"n{leaf}", fill="black")
            path = os.path.join(out, ia, f"sheet-{start:04d}.jpg")
            sheet.save(path, quality=80)
            print("sheet", os.path.relpath(path, ROOT))

    for c in spec.get("cut", []):
        ia, leaf = c["ia"], int(c["page"])
        name = re.sub(r"[^a-z0-9-]+", "-", (c.get("name") or f"{ia}-n{leaf}").lower()).strip("-")
        try:
            m = meta(ia)
            im = Image.open(io.BytesIO(page(ia, leaf, 2400))).convert("RGB")
        except Exception as err:  # noqa: BLE001
            problems.append(f"{ia} n{leaf}: {err}")
            continue
        box = c.get("box")
        if box:
            w, h = im.size
            im = im.crop((int(box[0] * w), int(box[1] * h), int(box[2] * w), int(box[3] * h)))
        im.thumbnail((1600, 1600))
        os.makedirs(os.path.join(out, "cut"), exist_ok=True)
        path = os.path.join(out, "cut", name + ".jpg")
        im.save(path, quality=88)
        rec = {"file": os.path.relpath(path, ROOT).replace(os.sep, "/"), "size": list(im.size), "book": m["title"],
               "author": m["author"], "year": m["year"], "url": f"https://archive.org/details/{ia}/page/n{leaf}",
               "leaf": leaf, "printed_page": m["pages"].get(leaf), "licence": "Public domain"}
        if not m["year"] or m["year"] >= 1900:
            rec["check"] = "Book is not clearly before 1900: check it is out of copyright before using."
        found.append(rec)
        print("cut", rec["file"], im.size)

    json.dump({"cuts": found, "problems": problems}, open(os.path.join(out, "found.json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    print(f"{len(found)} cuts, {len(problems)} problems")
    for p in problems[:20]:
        print("  ", p)


if __name__ == "__main__":
    main()
