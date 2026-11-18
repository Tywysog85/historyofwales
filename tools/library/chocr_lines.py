"""Read an archive.org _chocr.html.gz (ABBYY hOCR with a box for every letter) into lines: [page, block, x0, y0, x1, y1, fsize, xsize, text, nsup].
Superscript note marks (letters, figures, * ^ ® ° etc. whose foot stands well above the line's base) are left out."""
import gzip, re, sys, html, json, statistics
KEEPHIGH = set("'’‘\"“”-—–,.;:!?()[]")
def finish(cur, chars):
    if cur is None:
        return
    lows = [c[2] for c in chars if c[0] in "acemnorsuvwxz"]
    base = statistics.median(lows) if lows else None
    xs = cur[7]
    out, nsup, prevdrop = [], 0, False
    for ch, y1, y2 in chars:
        drop = False
        if base is not None and ch.strip() and y2 < base - 0.22 * xs:
            if ch not in KEEPHIGH or (ch in "\"“”" and prevdrop):
                drop = True
        out.append([ch, drop])
        prevdrop = drop
    nsup = sum(d for _, d in out)
    cur[8] = re.sub(r"(?<=\s)['’](?=\s)", "", "".join(ch for ch, d in out if not d))
    cur.append(nsup)
def lines(path):
    res = []
    page = block = -1
    cur, chars = None, []
    for raw in gzip.open(path, "rt", encoding="utf-8"):
        if 'class="ocr_page"' in raw:
            page += 1
        elif 'class="ocr_carea"' in raw:
            block += 1
        elif 'class="ocr_line"' in raw:
            finish(cur, chars)
            m = re.search(r'bbox (\d+) (\d+) (\d+) (\d+); x_size ([\d.]+); x_fsize (\d+)', raw)
            cur, chars = None, []
            if m:
                cur = [page, block] + [int(m.group(i)) for i in range(1, 5)] + [int(m.group(6)), float(m.group(5)), ""]
                res.append(cur)
        elif 'class="ocrx_cinfo"' in raw and cur is not None:
            m = re.search(r'x_bboxes (\d+) (\d+) (\d+) (\d+);.*?>(.*)</span>', raw)
            if m:
                chars.append((html.unescape(m.group(5)), int(m.group(2)), int(m.group(4))))
    finish(cur, chars)
    return res
if __name__ == "__main__":
    L = lines(sys.argv[1])
    json.dump(L, open(sys.argv[2], "w"), ensure_ascii=False)
    print(len(L))
