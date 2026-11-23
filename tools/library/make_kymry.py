"""R. W. Morgan, The British Kymry, or Britons of Cambria (Ruthin: I. Clarke, 1857), for the library (englishOnly):

    python3 tools/library/make_kymry.py <djvu.txt of archive.org/details/TheBritishKymryOrBritonsOfCambria>

One Google scan, read from its flat text: paragraphs are the blank-line blocks; page furniture ("Digitized by Google",
page numbers, running heads such as "THE TROJAN ERA." or "HISTORY OF THE ANCIENT BRITONS.", sheet letters) is dropped;
a paragraph cut by a page break is joined again; line-end hyphens are closed. The English mending is
make_english2.Mender's (lower-case words only), plus a fix for the scanner's capital R read as E, B or H
("Eome", "Bace", "HOMAN"). Morgan argues the Kymry are not Kelts ("The Kymry do not recognise the name Kelts as
applied to themselves"), so, like Betham, his book keeps every "Kelt" (Ifan's rule, library-no-celts).
One chapter per era; a long era is cut at a paragraph into parts of about 9,000 words.
"""
import collections, json, os, re, sys
if os.environ.get('PYTHONHASHSEED') != '0':
    os.environ['PYTHONHASHSEED'] = '0'
    os.execv(sys.executable, [sys.executable] + sys.argv)
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import make_english2 as E2   # noqa: E402

ERAS = [  # (opening line in the scan, id, English, Welsh)
    ("INTRODUCTION.", "introduction", "Introduction", "Rhagymadrodd"),
    ("THE FIRST, OR GOMERIC ERA.", "gomeric", "The first, or Gomeric era", "Y cyfnod cyntaf, neu gyfnod Gomer"),
    ("THE SECOND, OR TROJAN ERA.", "trojan", "The second, or Trojan era", "Yr ail gyfnod, neu’r cyfnod Troeaidd"),
    ("THE THIRD, OR ROMAN ERA.", "roman", "The third, or Roman era", "Y trydydd cyfnod, neu’r cyfnod Rhufeinig"),
    ("THE ARTHURIAN ERA.", "arthurian", "The Arthurian era", "Cyfnod Arthur"),
    ("THE SAXON ERA— THE DARK AGES.", "saxon", "The Saxon era: the Dark Ages", "Cyfnod y Saeson: yr Oesoedd Tywyll"),
    ("THE NORMAN ERA— THE MIDDLE AGES.", "norman", "The Norman era: the Middle Ages", "Cyfnod y Normaniaid: yr Oesoedd Canol"),
    ("THE TUDOR ERA", "tudor", "The Tudor era", "Cyfnod y Tuduriaid"),
    ("MODERN ERA.", "modern", "The modern era", "Y cyfnod modern"),
]
END = "Kymry vu"
HEADS = re.compile(r"^(\*?[A-Z0-9]{1,3}[A-Z0-9 ]*ERA[.,*]?|.*ANCIENT B.ITONS\.?|.{0,4}INTRODUCTION\.?|[ivxlc]+ INTRODUCTION\.|"
                   r"OUTLINES|OF THE|OB|OR|HISTORY OF THE ANCIENT BRITONS,?)\s*$")


def junk(b):
    t = " ".join(b).strip()
    if not t or "Digitized by" in t or "Google" in t and len(t) < 30 or re.fullmatch(r"[\divxlc\s.*]{1,8}", t):
        return True
    if len(b) == 1 and (HEADS.match(t) or re.fullmatch(r"[A-Z]{1,2}\s*\d*|\d+\s*[A-Z]?", t)):
        return True
    if len(t) < 45 and not re.search(r"[a-z]", t) and re.search(r"E[RBHEN]?A\b|BRITONS|INTRODUCTION", t):
        return True   # a running head the scanner misread ("THE BOMAN EBA.", "THE NOEMAN ERA,")
    return False
    return False


def blocks(lines):
    out, cur = [], []
    for ln in lines + [""]:
        if ln.strip():
            cur.append(ln.strip())
        elif cur:
            out.append(cur)
            cur = []
    return out


def join(b):
    s = ""
    for ln in b:
        if s.endswith("-") and not s.endswith(" -") and re.match(r"[a-z]", ln):
            s = s[:-1] + ln
        else:
            s = (s + " " + ln) if s else ln
    return re.sub(r"\s+", " ", s)


def main(path):
    out = os.path.join(E2.OUTDIR, "british-kymry.json")
    if os.path.exists(out):
        os.remove(out)   # the Mender learns its English from the other library books, never from this one
    raw = open(path, encoding="utf-8", errors="replace").read().replace("\r", "").split("\n")
    starts = []
    for _, cid, en, cy in ERAS:
        pass
    # where each era opens (first line that is exactly its head, after the previous one)
    idx, pos = [], 0
    for head, cid, en, cy in ERAS:
        while raw[pos].strip() != head:
            pos += 1
        idx.append(pos)
        pos += 1
    end = next(i for i in range(idx[-1], len(raw)) if raw[i].strip().startswith("“ " + END) or END in raw[i])
    intro_end = next(i for i in range(idx[0], idx[1]) if "AUTHORITIES CONSULTED" in raw[i] or raw[i].startswith("•oiray"))
    spans = [(idx[0] + 1, intro_end)] + [(idx[k] + 1, idx[k + 1] if k + 1 < len(idx) else end + 1) for k in range(1, len(idx))]
    texts = []
    for a, b in spans:
        ps = []
        for bl in blocks(raw[a:b]):
            if junk(bl):
                continue
            p = join(bl)
            p = re.sub(r"\s*\b(?:THE |TELE |\*HE )?[A-Z][A-Za-z0-9>]{2,8}[ ,]?E[RBHE]A[.,*]\s*(?=[a-z])", " ", p).strip()   # a running head read into the text
            if ps and (re.match(r"[a-z—,;]", p) or not re.search(r"[.!?:”\"’)]\s*$", ps[-1]) and re.match(r"[(]", p)):
                ps[-1] = join([ps[-1], p]) if ps[-1].endswith("-") else ps[-1] + " " + p
            else:
                ps.append(p)
        ps = [re.sub(r"(\w)- (?=[a-z])", r"\1", re.sub(r"\s*\b(?:THE |TELE )?[A-Z][A-Za-z0-9>]{2,8} ?E[RBHE]A[.,*]\s*(?=[a-z])", " ", p)).strip() for p in ps]
        texts.append(ps)
    if "AUTHORITIES" not in raw[intro_end]:
        texts[0] = [p for p in texts[0] if "Digitized" not in p]
    alltext = "\n".join(p for ps in texts for p in ps)
    M = E2.Mender([alltext])
    both = M.both

    def capr(m):
        w = m.group(0)
        voc = M.vocab
        for r in ("R" + w[1:], w[0] + "r" + w[2:], "F" + w[1:]):   # Eome, Bace -> Rome, Race; Fbom -> From; Eeb. -> Feb.
            if voc[r.lower()] >= 3 and voc[w.lower()] * 20 < voc[r.lower()]:
                return r if not w.isupper() else r.upper()
        return w
    chapters = []
    for (head, cid, en, cy), ps in zip(ERAS, texts):
        ps = [re.sub(r"\b[EBH][a-z]{2,}\b|\b[EBH][A-Z]{3,}\b|\b[A-Z]b[a-z]+\b|\bEeb\b", capr, M(p)) for p in ps]
        ps = [p for p in ps if not M.garbled(p)]
        n = sum(len(p.split()) for p in ps)
        k = max(1, round(n / 9000))
        size, cur, part, acc = n / k, [], 1, 0
        parts = []
        for p in ps:
            cur.append(p)
            acc += len(p.split())
            if k > 1 and acc >= size * part and part < k:
                parts.append(cur)
                cur, part = [], part + 1
        parts.append(cur)
        for i, pp in enumerate(parts):
            sid = cid if len(parts) == 1 else f"{cid}-{i + 1}"
            cen = en if len(parts) == 1 else f"{en} ({i + 1} of {len(parts)})"
            ccy = cy if len(parts) == 1 else f"{cy} ({i + 1} o {len(parts)})"
            chapters.append(dict(id=sid, en=cen, cy=ccy, english=(["## " + head.title().replace("Era", "Era").rstrip(".")] if i == 0 else []) + pp))
    for c in chapters:
        print(c["id"], sum(len(p.split()) for p in c["english"]))
    json.dump({"chapters": chapters}, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main(sys.argv[1])
