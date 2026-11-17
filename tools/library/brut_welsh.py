"""The Welsh of Brut y Tywysogion as John Williams ab Ithel printed it (Rolls Series, 1860), out of the archive.org
scan: the left-hand pages ("BRUT Y TYWYSOGION"), without the readings of other manuscripts at the foot of each page.
Ab Ithel printed the old w as a special letter; the scan reads it as O, G, 6, ò, ù and the like, put back to w here.
main(path) returns [(year, paragraph), ...]: the year from the Roman figure that opens each annal."""
import re, sys

from brut_english import head

ROMAN = re.compile(r"^\W{0,3}[\dA-Za-z]{0,2}?\s?((?:[mMdDcClLxXvViI]){2,12})\.\s+")
NOTE = re.compile(r"^(?:[a-h]\W?\s?\d|[a-h][M/'’]|[a-h]\s\d|\d{1,2}\s+(?:[A-Z][a-z]*,|[A-Z]\.|Not\b|om\.)|\W*Not\s+in\s|\d{1,3}\W*$|[*|]\s)|^\W*[a-h]\W{0,2}\d*\s.*[ýŷÿ]")


def roman(s):
    v = {"m": 1000, "d": 500, "c": 100, "l": 50, "x": 10, "v": 5, "i": 1}
    s = re.sub(r"(?<=[vVi])l|l(?=i)", "i", s).lower()   # an i read as l: DCLXXXVlii
    t = 0
    for i, ch in enumerate(s):
        n = v.get(ch, 0)
        t += -n if i + 1 < len(s) and v.get(s[i + 1], 0) > n else n
    return t


def w_letter(word):
    """Ab Ithel's w, as the scan reads it, made w again."""
    word = re.sub(r"[6òùúẃŵǒó]", "w", word).replace("Ó", "W")
    word = re.sub(r"[ýỳ]", "y", word)
    word = re.sub(r"fí|í[fFí]", "ff", word)                       # the long f and ff of the old type
    word = word.replace("í", "f").replace("ì", "i").replace("î", "i")
    word = re.sub(r"(?<=\[)O(?=[yrlnt])", "w", word)              # [Oynt]
    word = re.sub(r"(?<=[a-zâêîôûw])[OG0]", "w", word)            # uaOr, gGrth, dGy
    word = re.sub(r"^O(?=[yrln]|t(?!t))", "w", word)             # (but Otto the cardinal is Otto)
    word = re.sub(r"^(?:\[)?(?:GO|GG|OO)(?=[aeiouy])", lambda m: m.group(0)[:-2] + "Gw", word)   # GOilim, GOenllian                    # Oyth, Orth -> wyth, wrth
    return word


def fix_word(w):
    """The marks the scan makes of single letters, put right; the figures of footnotes stuck to a word, taken off."""
    if re.fullmatch(r"\d{1,3}", w):
        return ""
    w = re.sub(r"j\^|\}T|\}\^|\}|jT", "y", w)                   # vrwydj^r, R}Tderch, vlwydjTi
    w = re.sub(r"(?<=[a-z])(?:f|i|ii)?F(?=[a-z]|$)|(?<=[a-z])(?:f|i|ii)T(?=[aeiouwy])", "ff", w)   # GrufFud, GruiFud, difFeithawd, corfF
    w = re.sub(r"^i[FT](?=[a-z])", "ff", w)                         # iFo
    w = re.sub(r"(?<=[a-z])l?L$", "ll", w)                          # ereilL, kastelL
    w = re.sub(r"(?<=[a-z])C(?=[a-z])", "w", w)                     # diruaCr, gCedy
    w = re.sub(r"(?<=[a-z])»(?=[a-z])", "w", w).replace("»", "")
    w = re.sub(r"(?<=[A-Za-z])1(?=[a-z])", "l", w)                   # E1dryt
    w = re.sub(r"(?<=[A-Za-z])0(?=[a-z])", "o", w)                   # M0rchath
    w = re.sub(r"^\d{1,2}(?=[A-Za-z\[])", "", w)                     # 4y, 50naeth (a footnote figure)
    w = re.sub(r"(?<=[a-z])\d{1,2}(?=[.,;:]?$)", "", w)              # Einawn7, gantunt3
    w = re.sub(r"^[a-h](?=[A-Z][a-z])", "", w)                       # aAc, bDeg: a letter mark
    w = re.sub(r"^!(?=\[)", "", w).replace("Ác", "Ac").replace("^", "")
    return w if re.search(r"[A-Za-z0-9—&\[\]]", w) else ""


def clean(t):
    t = re.sub(r"(?<=\w)-\s+(?=[a-zO6G])", "", t)
    t = re.sub(r"\s+", " ", t)
    t = re.sub(r"(?<![\w.,])\d{1,2}(?=\s|[A-Z\[])\s*", "", t)   # footnote figures
    t = re.sub(r"(?<=[\s,(\[])[bcdfgh](?=\s+\w)\s+", "", t)   # letter marks (never a, e, i, o or y: those are Welsh words)
    t = re.sub(r"(?<=[\s,(\[])a(?=\s?\d)\s*", "", t)
    t = re.sub(r"[*/'‘’“”\"]", "", t)
    t = " ".join(filter(None, (fix_word(w_letter(w)) for w in t.split())))
    t = re.sub(r"\s(?:[mdclxvi]{3,10}l?)\s(?=[A-Z\[])", " ", t)     # a year in Roman figures left inside an annal
    t = re.sub(r"\s+([,.;:\]])", r"\1", t).replace("[ ", "[")
    return re.sub(r"\s{2,}", " ", t).strip()


def mend_li(chapters):
    """The scan reads h as li: brenliin, lionno, deutli. Words ending -tli, -cli, -pli are always th, ch, ph; another li
    becomes h when the word with h is printed elsewhere in the book at least as often; lie is lle."""
    from collections import Counter
    seen = Counter(w for c in chapters for p in c["welsh"] for w in re.findall(r"[A-Za-zâêîôûŵŷ]+", p))

    def fix(m):
        w = m.group(0)
        if w == "lie":
            return "lle"
        if w == "Lie":
            return "Lle"
        v = re.sub(r"(?<=[tcpgTCPG])li(?=$|[aeiouwy])", "h", w)
        v = re.sub(r"(?<=[tcp])li$", "h", v)
        if v != w:
            w = v
        for cand in (w.replace("li", "h"), re.sub(r"^li", "h", w), re.sub(r"^Li", "H", w)):
            if cand != w and seen[cand] >= max(2, seen[w]):
                return cand
        return w
    for c in chapters:
        c["welsh"] = [re.sub(r"[A-Za-zâêîôûŵŷ]*li[A-Za-zâêîôûŵŷ]*|\bLie\b", fix, p) for p in c["welsh"]]


def main(path):
    lines = open(path, encoding="utf-8", errors="replace").read().split("\n")
    start = next(i for i, l in enumerate(lines) if re.search(r"Petwar\s+uge\S*\s+mlyned\s+a\s+whechant", l))
    body, on, seen = [], True, 0
    for l in lines[start:]:
        s = re.sub(r"\s+", " ", l.strip())
        h = head(s)
        if h == "cy":
            on, seen = True, 0
            continue
        if h == "en":
            on = False
            continue
        if not on or not s:
            continue
        if seen >= 2 and NOTE.search(s):
            on = False
            continue
        seen += 1
        body.append(s)
    out = []
    for chunk in re.split(r"\n(?=\W{0,3}[\dA-Za-z]?\s?[mMdDcClLxXvViI]{2,12}\.\s+)", "\n".join(body)):
        m = ROMAN.match(chunk)
        y = roman(m.group(1)) if m else 0
        if not out and (not m or not 600 < y < 1300):   # the first annal, its figure misread
            m, y = re.match(r"^\S*\s*", chunk), 681
        if not m or not 600 < y < 1300:
            if out:
                out[-1] = (out[-1][0], out[-1][1] + "\n" + chunk)
            continue
        out.append((y, chunk[m.end():]))
    return [(y, clean(c)) for y, c in out]


if __name__ == "__main__":
    r = main(sys.argv[1])
    print(len(r), r[0][0], r[-1][0])
    for y, p in r[:8] + r[150:153] + r[-3:]:
        print(y, "|", p[:400])
