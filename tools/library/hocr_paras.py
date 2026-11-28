"""Clean paragraphs from an archive.org hOCR file of an old printed book: running heads (first line of a page) and
footnotes (lines in a smaller type than the body) are dropped, paragraphs split across pages and words broken at line
ends are joined. Usage: hocr_paras.py book_hocr.html first_page last_page out.json [page-head regex]   (pages counted
from 0; the regex keeps only pages whose head matches, e.g. the English pages of a book with Latin facing English).
Run with python3 -I on a downloaded file; then fix the OCR slips by hand (notes/skills-index.md, 'English from an hOCR scan')."""
import html, json, re, sys
from collections import Counter
f, a, b, out = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
ONLY = sys.argv[5] if len(sys.argv) > 5 else None
src = open(f, encoding="utf-8").read()
pages = re.split(r'<div class="ocr_page"', src)[1:]
def lines_of(par):
    res = []
    for m in re.finditer(r'<span class="ocr_line"[^>]*title="bbox (\d+) (\d+) (\d+) (\d+);[^"]*x_fsize (\d+)[^"]*"[^>]*>(.*?)</span>\s*(?=<span class="ocr_line"|</p>)', par, re.S):
        words = re.findall(r'<span class="ocrx_word"[^>]*>(.*?)</span>', m.group(6), re.S)
        t = html.unescape(" ".join(re.sub(r"<[^>]+>", "", w) for w in words)).strip()
        if t: res.append((int(m.group(5)), int(m.group(2)), t))
    return res
allsz = Counter()
P = []
for i, pg in enumerate(pages):
    if not (a <= i <= b): continue
    _hd = re.sub(r"<[^>]+>", " ", pg)[:400]
    if ONLY and not re.search(ONLY, _hd): continue
    pars = [lines_of(p) for p in re.findall(r'<p class="ocr_par".*?</p>', pg, re.S)]
    pars = [p for p in pars if p]
    for p in pars:
        for s, y, t in p: allsz[s] += len(t)
    P.append((i, pars))
body = allsz.most_common(1)[0][0]
paras = []
for i, pars in P:
    first = True
    for p in pars:
        if first:
            first = False
            t0 = p[0][2]
            if len(p) == 1 and (re.search(r"\d", t0) or t0.isupper()) and len(t0) < 90:
                continue  # running head
        after_chap = bool(paras) and re.match(r"^(CHAP|chap|BOOK)", paras[-1][0]) is not None
        keep = [t for s, y, t in p if s >= body - 1 or after_chap]
        if not keep: continue
        if not after_chap and len(keep) < len(p) and p[0][0] < body - 1: continue  # a footnote paragraph
        txt = ""
        for t in keep:
            if txt.endswith("-") and not txt.endswith("--"): txt = txt[:-1] + t
            else: txt = (txt + " " + t).strip()
        txt = re.sub(r"\s+", " ", txt).strip()
        if not txt: continue
        txt = re.sub(r"^[a-zA-Z]{1,2}\d\s+", "", txt)  # printer's signature mark (c2)
        txt = re.sub(r"\*", "", txt)
        txt = re.sub(r"(?<=[,.;:])(f|t|J|§|\|\||'f|\+|‡|†)(?=\s)", "", txt)
        txt = re.sub(r"\s(J|§|‡|†|\|\|)(?=\s)", "", txt)
        txt = re.sub(r"\s+([,;:.])", r"\1", txt)
        prev_chap = bool(paras) and re.match(r"^(CHAP|chap|BOOK)", paras[-1][0])
        if paras and paras[-1][1] != i and not prev_chap and not re.match(r"^(CHAP|chap|BOOK)", txt) and not re.search(r"[.?!:”\"’')\]]$", paras[-1][0]):
            paras[-1] = (paras[-1][0] + " " + txt, i)
        else:
            paras.append((txt, i))
json.dump([dict(t=t, page=i) for t, i in paras], open(out, "w"), ensure_ascii=False, indent=0)
print(len(paras), "body size", body)
