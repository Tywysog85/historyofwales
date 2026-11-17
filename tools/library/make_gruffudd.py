"""Make src/library_texts/hanes-gruffudd-ap-cynan.json: The History of Gruffydd ap Cynan, the Welsh text (Peniarth MS 17)
beside Arthur Jones's English, from his edition (Manchester: University Press, 1910).

Usage: python3 tools/library/make_gruffudd.py <the scan: cu31924028052482> (its _djvu.txt, fetched by the research
Action).

The book prints the Welsh on the left-hand pages (head "GRUFFYDD AP CYNAN [§ n") with the readings of other manuscripts
at their foot, and the English on the right ("§ n] TRANSLATION"), whose twelve sections open with a numbered title. The
Welsh is cut into the same parts as the English where the pages' sections change, at the share of the words."""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
import brut_english  # noqa: E402
import brut_welsh  # noqa: E402
import confusions  # noqa: E402

CY_HEAD = re.compile(r"^\W*\S{0,4}\s*GRUFF\S*\s+A\S\s+CYNAN\b.{0,12}$")
EN_HEAD = re.compile(r"^.{0,14}\]\s*TRANSLATION\b.{0,6}$")
TITLE = re.compile(r"^([\dIlo]{1,2})[.,]\s+([A-Z].*)")
FOOT = re.compile(r"\bLL\b|\bomits?\b|\bJ\.|Myf\.\s*Arch|\bV and\b|\badds?\b|Facsimile|\bMS\.")

# (id, first section, last section, English title, Welsh title)
CHAPTERS = [
    ("1-4", 1, 4, "Sections 1–4: his royal descent, his first wars, and Bron yr Erw", "Adrannau 1–4: ei dras frenhinol, ei ryfeloedd cyntaf, a Bron yr Erw"),
    ("5-8", 5, 8, "Sections 5–8: Mynydd Carn, his capture, and the Norman castles", "Adrannau 5–8: Mynydd Carn, ei garcharu, a chestyll y Normaniaid"),
    ("9-12", 9, 12, "Sections 9–12: William Rufus, the winning back of Gwynedd, and his last years", "Adrannau 9–12: William Rufus, adennill Gwynedd, a’i flynyddoedd olaf"),
]


def num(s):
    s = s.translate(str.maketrans("Ilo", "110"))
    return int(s) if s.isdigit() else 0


def pages(L):
    """[(lang, [lines])] page by page, the Welsh and the English in turn; a blank line in a page is kept as "" (a new
    paragraph), and the readings of other manuscripts at the foot of a Welsh page are left out."""
    start = next(i for i, l in enumerate(L) if re.match(r"\s*HANES GRUFFYDD AP CYNAN", l)) - 6
    end = next(i for i in range(start, len(L)) if re.fullmatch(r"\s*NOTES\.\s*", L[i]))
    out = []
    for l in L[start:end]:
        s = re.sub(r"\s+", " ", l.strip())
        if CY_HEAD.match(s) or EN_HEAD.match(s):
            out.append(["cy" if CY_HEAD.match(s) else "en", []])
            continue
        if out:
            out[-1][1].append(s)
    res = []
    for lang, ls in out:
        blocks, cur = [], []
        for s in ls + [""]:
            if s:
                cur.append(s)
            elif cur:
                blocks.append(cur)
                cur = []
        if lang == "cy":   # the foot of the page: a block with the sigla of the manuscripts, and all after it
            k = next((i for i, b in enumerate(blocks) if i > 0 and FOOT.search(" ".join(b))), len(blocks))
            blocks = blocks[:k]
        else:              # a page number or a stray mark left at the foot
            while blocks and len(" ".join(blocks[-1])) < 8:
                blocks.pop()
        res.append((lang, blocks))
    langs = [x[0] for x in res]
    assert langs == ["cy", "en"] * (len(res) // 2), langs
    return res


def paragraphs(pgs):
    """Blocks of lines into paragraphs: a paragraph runs on over a page unless the page ended with a full stop on a short
    line. A numbered English section title is a ("##", n, title)."""
    out, cur = [], ""
    for blocks in pgs:
        for bi, b in enumerate(blocks):
            t = TITLE.match(b[0])
            if t and num(t.group(1)):
                if cur:
                    out.append(cur)
                    cur = ""
                head, k = b[0], 1
                while not re.search(r"[.!?]\s*$", head) and k < len(b):
                    head += " " + b[k]
                    k += 1
                out.append(("##", num(t.group(1)), re.sub(r"^\S+\s+", "", head).strip()))
                b = b[k:]
                if not b:
                    continue
            elif cur and not (bi == 0 and not re.search(r"[.!?\"”]\s*$", cur)):
                out.append(cur)
                cur = ""
            for s in b:
                cur = cur[:-1] + s if cur.endswith("-") else (cur + " " + s).strip()
    if cur:
        out.append(cur)
    return out


EN_FIX = [(r"\bGrufl?[fil]{1,2}ydd", "Gruffydd"), (r"\bGruff ydd", "Gruffydd"), (r"Waterf ord", "Waterford"), (r"\bwifh\b", "with"),
          (r"\bBr on yr Erw", "Bron yr Erw"), (r"Mynydd Cam\b", "Mynydd Carn"), (r"difiSculty", "difficulty"),
          (r"Caradocap", "Caradoc ap"), (r"KingTrahaiarn", "King Trahaiarn"), (r"OwenandCadwaladr\.i", "Owen and Cadwaladr."),
          (r"\blago\b", "Iago"), (r"p>ossession", "possession"), (r"\bfi fth\b", "fifth"), (r"(?<=[.,;:])\d{1,2}['’]?(?=\s|$)", "")]
CY_FIX = [(r"(?<=[a-z])C\b", "w"), (r"\bC[nm]\b", "un"), (r"(?<=[a-z])Mt\b", "wt"), (r"11", "ll"), (r"\bGruff ud", "Gruffud"),
          (r"\bRuff udd", "Ruffudd"), (r"\bGruff udd", "Gruffudd"), (r"praesagitMT uenturM5", "praesagitur uenturus"),
          (r"\bU(?=[aeo])", "ll"), (r"\bI(?=l[wy]|wy)", "l"), (r"\bIan Armawn", "Lan Armawn"), (r"\bH(?=ad\b|ong\b|aw\b|all\b|ygat\b)", "ll"),
          (r"\bHe(?=[ ,.])", "lle"), (r"\bUa\b", "lle"), (r"arvoH", "arvoll"), (r"pUth", "plith"), (r"swUt", "swllt"),
          (r"gwIedychu", "gwledychu"), (r"\bgwyrPowys", "gwyr Powys"), (r"hwn«allan", "hwnn allan"), (r"[«<]", ""),
          (r",-", ","), (r"Ilys", "llys")]


def fix(t, rules):
    for a, b in rules:
        t = re.sub(a, b, t)
    return re.sub(r"\s{2,}", " ", t).strip()


def main(scan):
    L = open(scan, encoding="utf-8", errors="replace").read().split("\n")
    P = pages(L)
    cy = [b for lang, b in P if lang == "cy"]
    en = [b for lang, b in P if lang == "en"]
    # each Welsh page faces its English page: a chapter that begins part way down an English page begins as far down
    # the Welsh page, at the paragraph nearest that share of the lines
    cy_parts, en_parts = [[] for _ in CHAPTERS], [[] for _ in CHAPTERS]
    ch = 0
    for wp, ep in zip(cy, en):
        cut_en, cut_cy = {}, {}
        for i, b in enumerate(ep):
            t = TITLE.match(b[0])
            n = num(t.group(1)) if t else 0
            for k, c in enumerate(CHAPTERS):
                if k > ch and n == c[1]:
                    done = sum(len(x) for x in ep[:i]) / max(1, sum(len(x) for x in ep))
                    tot = sum(len(x) for x in wp)
                    cum = [sum(len(x) for x in wp[:j]) / max(1, tot) for j in range(len(wp) + 1)]
                    cut_en[k], cut_cy[k] = i, min(range(len(cum)), key=lambda j: abs(cum[j] - done))
        e0 = w0 = 0
        for k in sorted(cut_en):
            en_parts[ch].append(ep[e0:cut_en[k]])
            cy_parts[ch].append(wp[w0:cut_cy[k]])
            e0, w0, ch = cut_en[k], cut_cy[k], k
        en_parts[ch].append(ep[e0:])
        cy_parts[ch].append(wp[w0:])
    chapters = []
    for c, ws, es in zip(CHAPTERS, cy_parts, en_parts):
        english = []
        for p in paragraphs(es):
            if isinstance(p, tuple):
                english.append("## " + f"{p[1]}. " + fix(brut_english.clean(p[2]), EN_FIX).rstrip("."))
            else:
                english.append(fix(brut_english.clean(re.sub(r'(^|\s)"\s+(?=\w)', r'\1"', p)), EN_FIX))
        welsh = [fix(brut_welsh.clean(p if isinstance(p, str) else p[2]), CY_FIX) for p in paragraphs(ws)]
        chapters.append(dict(id=c[0], en=c[3], cy=c[4], welsh=[p for p in welsh if p], english=[p for p in english if p]))
    first = chapters[0]   # the titles the book opens with
    assert first["english"][0].startswith("THE HISTORY") and first["welsh"][0].startswith("HANES"), first["english"][:2]
    first["english"][0:2] = ["## The History of Gruffydd son of Cynan"]
    first["welsh"][0:3] = ["## Hanes Gruffydd ap Cynan", "## " + " ".join(first["welsh"][1:3]).rstrip(".")]
    brut_welsh.mend_li(chapters)
    confusions.mend(chapters, skip=())
    out = os.path.join(ROOT, "src", "library_texts", "hanes-gruffudd-ap-cynan.json")
    json.dump({"chapters": chapters}, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=0)
    for c in chapters:
        print(c["id"], len(c["welsh"]), sum(len(p.split()) for p in c["welsh"]), len(c["english"]), sum(len(p.split()) for p in c["english"]))


if __name__ == "__main__":
    main(sys.argv[1])
