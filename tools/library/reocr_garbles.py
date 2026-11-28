"""Mend garbled scan words in a Library book by reading the same page again with a second OCR (28 November 2026).

    python3 tools/library/reocr_garbles.py <book id> <archive.org id> [--dry] [--log out.tsv]

Some books have only one scan, and its words with stray brackets ("])lace", "re(lceme(l") cannot be voted on. Here each
garbled word is found on its page of the archive.org scan (by the scan's own search text and page index), that page
image is read again with Tesseract (eng for the English column, cym for the Welsh; pages are kept in a cache folder),
and the new reading is lined up by the words before and after it. The word is changed only when:
  - at least two neighbouring words on each side match, so it is the same place on the page;
  - the new reading is letters (with its own stops) and looks like the garbled word (difflib ratio 0.5, or 0.3 in English, where the word list checks it);
  - English: every new word is a known English word (the Library's English, or /usr/share/dict/words);
    Welsh: the new word is already printed elsewhere in the Library's Welsh, so the old spelling is never invented.
Anything else is left as it was. Needs: apt-get install tesseract-ocr tesseract-ocr-cym. Tesseract runs one thread (OMP_THREAD_LIMIT=1):
without it two runs at once took 30 minutes a page instead of 5 seconds.
"""
import collections, difflib, glob, json, os, re, subprocess, sys, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CACHE = os.environ.get("REOCR_CACHE", "/tmp/reocr")
GARB = re.compile(r"[\(\)\[\]\\|^{}<>]")
TOK = re.compile(r"\S+")
LET = re.compile(r"[^\wŵŷâêîôûäëïöüáéíóúàèìòù]+")


# Checked by hand against their lines (28 Nov 2026): the second reading was lined up wrong or is not certain.
SKIP = {"eley)th", "])wicked", "ve'n\\", "au[deu"}
HAND = {"].giving": "living", "ai)-peared": "appeared", "])parents,": "parents,", "No>sciens,": "Nasciens,",   # certain from
        "])id'ccd": "pierced", "]icll,": "hell,"}                                                         # the line itself


def norm(w):
    return LET.sub("", w.lower())


def is_garbled(t):
    core = t.strip("()[].,;:!?'\"‘’“”")
    if not GARB.search(t):
        return False
    if core and core.isalpha() and t.count("(") == t.count(")") and t.count("[") == t.count("]"):
        return False            # a word in brackets "(thousand)", "[Ni"
    if re.fullmatch(r"[\(\[]?[A-Za-zŵŷ]+[\)\]]?[.,;:]*", t) and not re.search(r"\w[\(\)\[\]]\w", t):
        return False
    return bool(re.search(r"[A-Za-z]", t))


def fetch(url):
    with urllib.request.urlopen(url, timeout=120) as r:
        return r.read()


def scan_index(ia):
    os.makedirs(CACHE, exist_ok=True)
    st, pi = os.path.join(CACHE, ia + ".st.txt"), os.path.join(CACHE, ia + ".pi.json")
    import gzip
    if not os.path.exists(st):
        open(st, "wb").write(gzip.decompress(fetch(f"https://archive.org/download/{ia}/{ia}_hocr_searchtext.txt.gz")))
    if not os.path.exists(pi):
        open(pi, "wb").write(gzip.decompress(fetch(f"https://archive.org/download/{ia}/{ia}_hocr_pageindex.json.gz")))
    return open(st, encoding="utf-8").read(), json.load(open(pi))


def page_of(text, idx, off):
    for k, e in enumerate(idx):
        if e[0] <= off < e[1]:
            return k
    return None


def ocr(ia, n, lang):
    out = os.path.join(CACHE, f"{ia}.n{n}.{lang}")
    if not os.path.exists(out + ".txt"):
        img = os.path.join(CACHE, f"{ia}.n{n}.jpg")
        if not os.path.exists(img):
            open(img, "wb").write(fetch(f"https://archive.org/download/{ia}/page/n{n}.jpg"))
        subprocess.run(["tesseract", img, out, "-l", lang], check=True, capture_output=True,
                       env=dict(os.environ, OMP_THREAD_LIMIT="1"))   # several at once crawl without this
    t = open(out + ".txt", encoding="utf-8").read()
    t = re.sub(r"(\w)[-¬]\s*\n\s*(\w)", r"\1\2", t)          # words parted at a line's end
    return TOK.findall(t)


def find_pages(st, idx, toks, i):
    """Pages where the garbled token (with a neighbour) is printed in the scan's own text."""
    t = toks[i]
    pats = []
    if i > 0:
        pats.append(re.escape(toks[i - 1]) + r"\s+" + re.escape(t))
    if i + 1 < len(toks):
        pats.append(re.escape(t) + r"\s+" + re.escape(toks[i + 1]))
    pats.append(re.escape(t))
    e = lambda k: re.escape(toks[k])
    if 2 <= i and i + 1 < len(toks):          # the token reads differently in the scan's text: find it by its neighbours
        pats.append(e(i - 2) + r"\s+" + e(i - 1) + r"\s+\S+\s+" + e(i + 1))
    if 1 <= i and i + 2 < len(toks):
        pats.append(e(i - 1) + r"\s+\S+\s+" + e(i + 1) + r"\s+" + e(i + 2))
    for p in pats:
        hits = [m.start() for m in re.finditer(p, st)]
        if hits:
            return sorted({page_of(st, idx, h) for h in hits[:4]} - {None})
    return []


def same(x, y):
    return x == y or (len(x) >= 3 and len(y) >= 3 and difflib.SequenceMatcher(None, x, y).ratio() >= 0.8)


def align(words, before, after):
    """Best place in the page's words for before + [1-3 words] + after; returns (span, score)."""
    nw = [norm(w) for w in words]
    b, a = [norm(w) for w in before], [norm(w) for w in after]
    best = (None, 0)
    for j in range(len(words)):
        for span in (1, 2, 3):
            sb = sum(1 for k in range(1, len(b) + 1) if j - k >= 0 and same(nw[j - k], b[-k]))
            sa = sum(1 for k in range(len(a)) if j + span + k < len(nw) and same(nw[j + span + k], a[k]))
            if sb >= 2 and sa >= 2 and sb + sa > best[1]:
                best = (words[j:j + span], sb + sa)
    return best


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    book, ia = args[0], args[1]
    dry = "--dry" in sys.argv
    logf = sys.argv[sys.argv.index("--log") + 1] if "--log" in sys.argv else None
    path = os.path.join(ROOT, "src", "library_texts", book + ".json")
    data = json.load(open(path, encoding="utf-8"))
    envocab = collections.Counter()
    for f in glob.glob(os.path.join(ROOT, "src", "library_texts", "*.json")):
        for ch in json.load(open(f, encoding="utf-8")).get("chapters", []):
            for p in ch.get("english") or []:
                if isinstance(p, str):
                    envocab.update(w.lower() for w in re.findall(r"[A-Za-z]+", p))
    if os.path.exists("/usr/share/dict/words"):
        envocab.update(w.strip().lower() for w in open("/usr/share/dict/words"))
    cyvocab = collections.Counter(w.lower() for f in glob.glob(os.path.join(ROOT, "src", "library_texts", "*.json"))
                                  for ch in json.load(open(f, encoding="utf-8")).get("chapters", []) for p in ch.get("welsh") or []
                                  if isinstance(p, str) for w in re.findall(r"[^\W\d_]+", p))
    st, idx = scan_index(ia)
    log, n = [], 0
    for ch in data["chapters"]:
        for col, lang in (("english", "eng"), ("welsh", "cym")):
            paras = ch.get(col) or []
            for pi, p in enumerate(paras):
                if not isinstance(p, str):
                    continue
                toks = TOK.findall(p)
                new = list(toks)
                for i, t in enumerate(toks):
                    if not is_garbled(t) or t in SKIP:
                        continue
                    if t in HAND:
                        new[i] = HAND[t]
                        log.append((ch["id"], col, t, HAND[t], "", "by hand"))
                        n += 1
                        continue
                    before, after = toks[max(0, i - 3):i], toks[i + 1:i + 4]
                    got, why = None, "no page"
                    pages = find_pages(st, idx, toks, i)
                    for pg in pages + [q for p0 in pages for q in (p0 - 1, p0 + 1) if q not in pages]:   # next pages: a word near a page's edge
                        span, sc = align(ocr(ia, pg, lang), before, after)
                        if not span:
                            why = "not lined up"
                            continue
                        rd = " ".join(span)
                        letters = [norm(w) for w in span]
                        if len(span) > 1 and not re.search(r"[A-Za-z][,;:.][^\s]*[A-Za-z]", t):
                            why = f"more words: {rd}"   # a neighbour is garbled too ("J;rm [];erfcct,"): not certain
                            continue
                        if not all(letters) or GARB.search(rd) or re.search(r"\d", rd):
                            why = f"unclear: {rd}"
                            continue
                        if difflib.SequenceMatcher(None, norm(t), "".join(letters)).ratio() < (0.3 if lang == "eng" else 0.5):
                            why = f"unlike: {rd}"
                            continue
                        if lang == "eng":
                            if not all(envocab[w] for w in letters):
                                why = f"not English: {rd}"
                                continue
                        elif not all(cyvocab[w] >= 1 for w in letters):
                            why = f"not in the book's Welsh: {rd}"
                            continue
                        got = rd
                        break
                    log.append((ch["id"], col, t, got or "", "" if got else why, " ".join(before + ["[" + t + "]"] + after)))
                    if got:
                        new[i] = got
                        n += 1
                if new != toks:
                    # rebuild with the paragraph's own spacing
                    out, pos = [], 0
                    for m, w in zip(TOK.finditer(p), new):
                        out.append(p[pos:m.start()] + w)
                        pos = m.end()
                    paras[pi] = "".join(out) + p[pos:]
    if logf:
        with open(logf, "w", encoding="utf-8") as f:
            for row in log:
                f.write("\t".join(row) + "\n")
    print(f"{book}: {len(log)} garbled, {n} mended")
    if not dry:
        json.dump(data, open(path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
