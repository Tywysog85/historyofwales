"""Make src/library_texts/cyfraith-hywel.json: the laws of Hywel Dda in the three forms Aneurin Owen printed, the
Venedotian, Dimetian and Gwentian codes, the Welsh beside his English, from Ancient Laws and Institutes of Wales
(Record Commission, 1841), volume one (octavo).

Usage: python3 tools/library/make_laws.py <ancientlawsinsti0001vari_hocr.html>
(fetched by the research Action from archive.org; a Tesseract hOCR with each word's box).

Owen prints the Welsh on the left-hand (even) page and the English on the right; in this scan an even leaf is a Welsh
page and the next leaf its English (leaf = page + 48). Under the text of a Welsh page come the passages of other
manuscripts (set in from the margin) and the variant readings, thick with manuscript letters ("2dyly D. not in B.");
under the English, the same passages in English and Owen's notes in small type. body() keeps only the text: it cuts the
page at the first line low on the page that is full of manuscript letters, then drops from the foot upwards every line
that is set in, small, or a speck. The small raised note figures in the Welsh are read into the words ("?[nyt amgen]",
"e?deleant"): clean_welsh() takes them out. Each code's books are the chapters (BOOKS), and a long book is cut into
parts at a chapter heading near equal lengths, at the same heading in both languages (the first one on the same pair of
pages)."""
import html, json, os, re, statistics, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))

# (id, English title, Welsh title, first Welsh leaf, last Welsh leaf, the book heading it opens at (or None), parts)
BOOKS = [
    ("v1", "The Venedotian Code, Book I: the preface and the laws of the court", "Dull Gwynedd, Llyfr I: y rhaglith a chyfraith y llys", 50, 128, None, 1),
    ("v2", "The Venedotian Code, Book II: the laws of the country", "Dull Gwynedd, Llyfr II: cyfraith y wlad", 128, 262, "SECOND", 3),
    ("v3", "The Venedotian Code, Book III: the book of proof for the judges", "Dull Gwynedd, Llyfr III: llyfr prawf y brawdwyr", 262, 384, "THIRD", 2),
    ("d1", "The Dimetian Code, Book I: the preface and the laws of the court", "Dull Dyfed, Llyfr I: y rhaglith a chyfraith y llys", 386, 452, None, 1),
    ("d2", "The Dimetian Code, Book II: the laws of the country", "Dull Dyfed, Llyfr II: cyfraith y wlad", 452, 636, "SECOND", 3),
    ("d3", "The Dimetian Code, Book III: the practices of the law", "Dull Dyfed, Llyfr III: arferion y gyfraith", 636, 666, "THIRD", 1),
    ("g1", "The Gwentian Code, Book I: the preface and the laws of the court", "Dull Gwent, Llyfr I: y rhaglith a chyfraith y llys", 668, 734, None, 1),
    ("g2", "The Gwentian Code, Book II: the laws of the country", "Dull Gwent, Llyfr II: cyfraith y wlad", 734, 846, "SECOND", 2),
]
# the pages of the site a chapter tells of: (about, its button, also); a part not named here links to Hywel Dda
LINKS = {"v1": ("person-hywel-dda.html", ("About Hywel Dda", "Am Hywel Dda"), ["text-llyfr-iorwerth.html"]),
         "v2-1": ("text-cyfraith-y-gwragedd.html", ("About the law of women", "Am gyfraith y gwragedd"), []),
         "d1": ("town-whitland.html", ("About Whitland", "Am Hendy-gwyn ar Daf"), ["text-llyfr-blegywryd.html"]),
         "g1": ("text-llyfr-cyfnerth.html", ("About the Book of Cyfnerth", "Am Lyfr Cyfnerth"), [])}


def hocr_pages(path):
    t = open(path, encoding="utf-8", errors="replace").read()
    out = {}
    for pm in re.finditer(r'<div class="ocr_page" id="page_(\d+)" title="[^"]*?bbox 0 0 (\d+) (\d+)[^"]*">(.*?)(?=<div class="ocr_page"|\Z)', t, re.S):
        leaf, W, H, body = int(pm.group(1)), int(pm.group(2)), int(pm.group(3)), pm.group(4)
        lines = []
        for lm in re.finditer(r'<span class="ocr_(?:line|caption|textfloat|header)" id="[^"]*" title="bbox (\d+) (\d+) (\d+) (\d+)[^"]*?x_size ([\d.]+)[^"]*">(.*?)</span>\s*(?=<span class="ocr_(?:line|caption|textfloat|header)"|</p>)', body, re.S):
            x0, y0, x1, y1, xs = (float(v) for v in lm.groups()[:5])
            words = [html.unescape(re.sub(r"<[^>]+>", "", w)).strip() for w in re.findall(r'<span class="ocrx_word"[^>]*>(.*?)</span>', lm.group(6), re.S)]
            words = [w for w in words if w]
            if words:
                lines.append(dict(x0=x0, y0=y0, x1=x1, y1=y1, size=xs, words=words, text=" ".join(words)))
        out[leaf] = dict(leaf=leaf, W=W, H=H, lines=lines)
    return out


def upper_ratio(t):
    letters = re.sub(r"[^A-Za-zÀ-ÿ]", "", t)
    return sum(c.isupper() for c in letters) / max(1, len(letters)), len(letters)


def rows(p):
    """The page's lines top to bottom, a line the scan broke in two (at a raised figure) joined again."""
    out = []
    for l in sorted(p["lines"], key=lambda l: l["y0"]):
        if out and abs(l["y0"] - out[-1]["y0"]) < 28 and (l["x0"] > out[-1]["x1"] - 5 or l["x1"] < out[-1]["x0"] + 5):
            a, b = sorted([out[-1], l], key=lambda q: q["x0"])
            big = a if a["size"] >= b["size"] else b
            out[-1] = dict(x0=a["x0"], x1=max(a["x1"], b["x1"]), y0=min(a["y0"], b["y0"]), y1=max(a["y1"], b["y1"]),
                           size=big["size"], words=a["words"] + b["words"], text=a["text"] + " " + b["text"])
        else:
            out.append(dict(l))
    return out


NOTE = re.compile(r"(\b[A-ZÆ][.,]\s*){2,}|not\s?i[nm»]\b|\b[A-Z]\.[A-Z]\.|^\W*\d+\s*(not|[A-Z]\.)|\b\d+\s?[A-Z]\.")


def sigla(t):
    return NOTE.search(t) or len(re.findall(r"\b[A-ZÆ][.,](?=\s|$|[A-Z\-])", t)) >= 2


def body(p):
    """[(kind, line)]: kind is head (a centred heading in capitals), ind (a new paragraph), item (a line of a list) or line."""
    L0 = rows(p)
    if L0 and L0[0]["y0"] < 320 and re.search(r"CODE|DULL|CHAP|Cuar|Cnar|Book|Boox|^\W*\d+\W*$|INDEX", L0[0]["text"]):
        L0 = L0[1:]
    L0 = [l for l in L0 if re.search(r"[A-Za-z]{2}", l["text"]) or l["size"] > 40]
    if not L0:
        return []
    wide = [l["x0"] for l in L0 if len(l["words"]) >= 4 and l["size"] >= 38]
    L = sorted(wide)[len(wide) // 5] if wide else min(l["x0"] for l in L0)

    def heading(l):
        u, n = upper_ratio(l["text"])
        return u > 0.6 and n >= 3

    def notey(l):
        if heading(l) and l["x0"] - L > 60 and not NOTE.search(l["text"]):
            return False
        return bool(sigla(l["text"]) or l["x0"] - L > 120 or l["size"] < 36
                    or (len(l["words"]) <= 2 and not re.search(r"[a-z]{3}", l["text"])))

    end = len(L0)
    for i, l in enumerate(L0):
        if l["y0"] > 0.35 * p["H"] and sigla(l["text"]) and l["x0"] - L < 60:
            end = i
            break
    while end > 0 and notey(L0[end - 1]):
        end -= 1
    out = []
    for l in L0[:end]:
        real = [w for w in l["words"] if re.search(r"[A-Za-zÀ-ÿ]{3}", w)]
        if len(real) < 0.3 * len(l["words"]):
            continue   # a row of specks
        if heading(l) and l["x0"] - L > 60:
            out.append(("head", l))
        elif l["x0"] - L >= 140:
            out.append(("item", l))
        else:
            out.append(("ind" if l["x0"] - L > 25 else "line", l))
    return out


def paragraphs(rows_):
    pars, cur = [], ""
    for kind, l in rows_:
        t = l["text"].strip()
        if kind == "ind" and cur and not re.search(r"[.:;?!\]]\W*$", cur):
            kind = "line"   # the line beside a large first letter, not a new paragraph
        if kind in ("head", "ind", "item") and cur:
            pars.append(cur)
            cur = ""
        if kind == "head":
            if pars and pars[-1].startswith("## ") and not re.match(r"^\W*[IVXLCivxlc1l]{1,7}[.,]", t):
                pars[-1] += " " + t     # a heading set on two lines
            else:
                pars.append("## " + t)
            continue
        cur = cur[:-1] + t if re.search(r"[A-Za-zÀ-ÿ]-$", cur) else (cur + " " + t).strip()
        if kind == "item":
            pars.append(cur)
            cur = ""
    return pars + ([cur] if cur else [])


RAISED = r"[?*%#^!¡\"“”'’‘`|/®°§¶†‡$ŽĉŠ«»]"


# the large first letter of a preface, which the scan leaves out
FIRST = [("EUEL da", "HEUEL da"), ("OWEL the good", "HOWEL the good"), (r"\W*\w{0,2}\s*YWEL da", "HYWEL da"),
         ("Hove the good", "HOWEL the good"), (r"\W*\w?\s*\w?\s*OWEL the good", "HOWEL the good")]
# headings the scan misread
HEAD_FIX = [("HYOEL", "HYWEL"), ("HYGEL", "HYWEL"), ("CYYREITHIAU", "CYVREITHIAU"), ("+GWENT", "GWENT"), ("[RHAGLITH.$", "[RHAGLITH.]")]


def clean_welsh(s):
    s = re.sub(r"(?<=[A-Za-zÀ-ÿ\]])" + RAISED + r"+\d*(?=[A-Za-zÀ-ÿ\[])", " ", s)   # a raised figure between two words
    s = re.sub(r"(?<![\w])\d{0,2}" + RAISED + r"+\d{0,2}(?=[\w\[])", "", s)          # a raised figure before a word
    s = re.sub(r"(?<=\s)\d{1,2}(?=[A-Za-zÀ-ÿ\[])", "", s)
    s = re.sub(r"(?<=[\w\].,;:])" + RAISED + r"+\d{0,2}(?=[\s.,;:]|$)", "", s)       # after a word
    s = re.sub(r"(?<=[A-Za-zÀ-ÿ])[6ó0](?=[A-Za-zÀ-ÿ]|\b)", "w", s)
    s = re.sub(r"ó|ò|ô", "w", s).replace("Ó", "W")
    s = re.sub(r"(?<=[GgDdSs])ú", "w", s).replace("Ú", "W").replace("ŵ", "w")
    s = re.sub(r"\s" + RAISED + r"+\d*(?=\s)", " ", " " + s + " ")
    s = re.sub(r"\s+([,;:.\]])", r"\1", s).replace("[ ", "[").replace(" ]", "]")
    s = re.sub(r"(?<!\S)\d{1,3}(?!\S)", "", s)   # a figure of the margin
    s = re.sub(r"^[.,]\s*", "", s.strip())
    for a, b in FIRST:
        s = re.sub("^" + a, b, s)
    return re.sub(r"\s{2,}", " ", s).strip()


def clean_english(s):
    s = re.sub(r"(?<![\w])\d{0,2}[*^†‡§¶®°]+\d{0,2}(?=\s*[\w‘“\[])", "", s)
    s = re.sub(r"(?<=\s)[*^†‡§¶®°]+(?=\s)", " ", s)
    s = re.sub(r"(?<=[a-z])\d{1,2}(?=[\s,.;:])", "", s)
    s = re.sub(r"(?<=\s)\d{1,2}(?=[*‘“]?[a-z])", "", s)
    s = re.sub(r'["“”„^]+', " ", s)                                 # raised note letters, read as quote marks
    s = re.sub(r"(?<=[\w.,;:])/(?=[\s.,;:]|$)|(?<=[.,;:])['’](?=\s|$)", "", s)
    s = re.sub(r"(?<=\s)[b-hy](?=\s)", " ", s)                       # a raised note letter on its own
    s = s.replace("gueen", "queen").replace(" Im three", " In three").replace("egual", "equal")
    s = re.sub(r"\s+([,;:.])", r"\1", s)
    s = re.sub(r"(?<!\S)\d{1,3}(?!\S)", "", s)
    s = re.sub(r"^[.,]\s*", "", s.strip())
    for a, b in FIRST:
        s = re.sub("^" + a, b, s)
    return re.sub(r"\s{2,}", " ", s).strip()


def tidy_head(h, welsh):
    h = h[3:].strip(" |")
    h = re.sub(r"^\W*[0-9]+(?=\W*\[)", "", h)
    h = h.replace("|", "]").replace(")", "]").replace("(", "[")
    h = re.sub(r"^(IL|Il|IH|HI|LI|II1)\b", lambda m: {"IL": "II", "Il": "II", "LI": "II", "IH": "III", "HI": "III", "II1": "III"}[m.group(1)], h)
    h = clean_welsh(h) if welsh else clean_english(h)
    for a, b in HEAD_FIX:
        h = h[:-len(a) + 1] + b if a.endswith("$") and h.endswith(a[:-1]) else h.replace(a, b) if not a.endswith("$") else h
    h = re.sub(r"\s{2,}", " ", h).strip()
    return "## " + h + ("]" if h.count("[") > h.count("]") and h.endswith(".") else "")


def good_head(h):
    t = h[3:]
    return bool(re.match(r"^\W*[IVXLCivxlc1l]{1,7}[.,]?\s*\[|BOOK|CYVREITH|THE LAWS|AR DDULL|ACCORDING", t) or len(re.findall(r"[A-Za-zÀ-ÿ]{3,}", t)) >= 3)


def text_of(pages, leaves, start, stop):
    """The rows of these leaves, from the book heading `start` to the heading `stop` (either may be None)."""
    rows_ = [(k, dict(l, leaf=leaf)) for leaf in leaves if leaf in pages for k, l in body(pages[leaf])]
    pat = lambda w: re.compile(r"BOOK\.?\s+THE\s+" + w)
    if start:
        i = next(i for i, (k, l) in enumerate(rows_) if pat(start).search(l["text"]))
        rows_ = rows_[i + 1:]
    if stop:
        i = next(i for i, (k, l) in enumerate(rows_) if pat(stop).search(l["text"]))
        rows_ = rows_[:i]
    return rows_


def main(path):
    pages = hocr_pages(path)
    chapters = []
    order = ["FIRST", "SECOND", "THIRD"]
    for n, (bid, en, cy, a, b, start, parts) in enumerate(BOOKS):
        nxt = BOOKS[n + 1] if n + 1 < len(BOOKS) and BOOKS[n + 1][3] == b else None
        stop = nxt[5] if nxt else None
        wl = list(range(a, b + 1, 2))
        W = text_of(pages, wl, start, stop)
        E = text_of(pages, [x + 1 for x in wl], start, stop)
        # cut a long book at a chapter heading near each 1/parts of its length, the same heading in both languages
        cuts_w, cuts_e = [0], [0]
        if parts > 1:
            chap = lambda l: re.match(r"^\W*[IVXLCivxlc1l]{1,7}[.,]", l["text"])
            total = sum(len(l["text"].split()) for k, l in E)
            run, k = 0, 1
            for i, (kind, l) in enumerate(E):
                run += len(l["text"].split())
                if k < parts and run >= k * total / parts and kind == "head" and chap(l):
                    # the same heading on the facing Welsh page: the first chapter heading of that page
                    leaf_w = l["leaf"] - 1
                    jw = [j for j, (kk, m) in enumerate(W) if kk == "head" and chap(m) and m["leaf"] == leaf_w]
                    je = [j for j, (kk, m) in enumerate(E) if kk == "head" and chap(m) and m["leaf"] == l["leaf"]]
                    if jw and je and je[0] == i and len(jw) == len(je):
                        cuts_w.append(jw[0])
                        cuts_e.append(i)
                        k += 1
            if k < parts:
                print(f"{bid}: only {k} parts", file=sys.stderr)
        cuts_w.append(len(W))
        cuts_e.append(len(E))
        nparts = len(cuts_w) - 1
        for k in range(nparts):
            w = [p for p in paragraphs(W[cuts_w[k]:cuts_w[k + 1]])]
            e = [p for p in paragraphs(E[cuts_e[k]:cuts_e[k + 1]])]
            for x in (w, e):   # the first line of a book heading, read as text
                if len(x) > 1 and not x[0].startswith("## ") and x[1].startswith("## ") and upper_ratio(x[0])[0] > 0.6:
                    x[:2] = ["## " + x[0] + " " + x[1][3:]]
            w = [tidy_head(p, True) if p.startswith("## ") else clean_welsh(p) for p in w]
            e = [p for p in e if not re.match(r"^\W*[a-h©]\s+\W*[A-Z‘“«'(]|^[*©]", p)]   # a note or another manuscript's words
            e = [tidy_head(p, False) if p.startswith("## ") else clean_english(p) for p in e]
            w = [p for p in w if not p.startswith("## ") or good_head(p)]
            e = [p for p in e if not p.startswith("## ") or good_head(p)]
            cid = bid if nparts == 1 else f"{bid}-{k + 1}"
            ten = en if nparts == 1 else f"{en}, part {k + 1}"
            tcy = cy if nparts == 1 else f"{cy}, rhan {k + 1}"
            about, lab, also = LINKS.get(cid, ("person-hywel-dda.html", ("About Hywel Dda", "Am Hywel Dda"), []))
            chapters.append(dict(id=cid, en=ten, cy=tcy, welsh=[p for p in w if p], english=[p for p in e if p],
                                 sumEn=f"{ten}: the whole of it, the Welsh beside Aneurin Owen’s English of 1841.",
                                 sumCy=f"{tcy}: y cyfan, y Gymraeg wrth ochr Saesneg Aneurin Owen o 1841.",
                                 about=about, aboutLab=list(lab), also=also))
    out = os.path.join(ROOT, "src", "library_texts", "cyfraith-hywel.json")
    json.dump({"chapters": chapters}, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    for c in chapters:
        print(c["id"], len(c["welsh"]), sum(len(p.split()) for p in c["welsh"]), len(c["english"]), sum(len(p.split()) for p in c["english"]))


if __name__ == "__main__":
    main(sys.argv[1])
