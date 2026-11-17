"""The English of Brut y Tywysogion as John Williams ab Ithel printed it (Rolls Series, 1860), out of the archive.org
scan: the right-hand pages ("THE CHRONICLE OF THE PRINCES"), without the footnotes and the marks that point to them.
main(path) returns [(year, paragraph), ...] in order."""
import re, sys

EN_HEAD = re.compile(r"^(?=[^a-z]{6,50}$)\W*\d*\W*(?:T\S{1,3}\s+)?(?:\S*ONICLE\S*(?:\s+O\S\s+T\S{1,3}\s+\S{4,9})?|O\S\s+THE\s+P\S{4,8})\W*\S?\W*\d*\W*$")
CY_HEAD = re.compile(r"^(?=[^a-z]{6,40}$)\W*\d*\W*(?:\S\s)?B?\S{2,4}T\s+Y\s+T\S{4,10}\W*\d*\W*$")


def head(s):
    """ "en" or "cy" if the line is the running head of an English or a Welsh page, however badly the scan read it."""
    if EN_HEAD.match(s):
        return "en"
    if CY_HEAD.match(s):
        return "cy"
    t = re.sub(r"[^A-Za-z ]", "", s).strip()
    if not 10 <= len(t) <= 40 or sum(c.isupper() for c in t) < 0.6 * sum(c.isalpha() for c in t):
        return None
    t = t.upper()
    import difflib
    en = max(difflib.SequenceMatcher(None, t, h).ratio() for h in ("THE CHRONICLE OF THE PRINCES", "CHRONICLE OF THE PRINCES"))
    cy = difflib.SequenceMatcher(None, re.sub(r"^\w{1,3} (?=\w{3,5} [YV] )", "", t), "BRUT Y TYWYSOGION").ratio()
    return "en" if en >= 0.72 and en > cy else "cy" if cy >= 0.72 else None
NOTE = re.compile(r"^(?:[a-h]['’/M]|[a-h]\W?\s?\d{1,2}\s+[A-Z]|\d{1,3}\W*$|\d{1,2}\s+\S+,?\s+(?:[A-Z]\.|MS|a\s*$)|[a-z]\s+In\s+MS|[*|]\s+(?:Not|In|[A-Z][a-z]+,)|\W*Not\s+in\s)")
YEAR = re.compile(r"^(\d{3,4})\.[°.]{0,3}\s+")


OK = re.compile(r"^[A-Za-z0-9,.;:'’‘“”\"()!?\-—&\[\]]+$")


def tidy_word(w):
    """A word the scan made of a reader's pencil marks in the margin, or a stray mark, is left out."""
    if not OK.match(w):
        core = re.sub(r"[^A-Za-z]", "", w)
        return core if len(core) >= 4 and re.fullmatch(r"[A-Z]?[a-z]+", core) else ""
    if re.fullmatch(r"[^A-Za-z0-9]+", w) and w not in ("—", "&"):
        return ""
    if re.fullmatch(r"(?:[B-HJ-NP-Z]|[b-hj-z])[.,]?", w):
        return ""
    return w


# lines a reader's pencil spoilt in the scan, as the other scans of the same page read them
LINE_FIX = [
    (r"^\*f <f ÊT.*?, the feast of St\. Mary of", "1282. The ensuing year, the feast of St. Mary of"),
    (r"the comot ofTlevehydd\.", "the comot of Mevenydd."),
]


def fix_word(w):
    """GrufFudd, killed7, aAnd, 2bTwo, a page number on its own: the marks of the scan taken off."""
    if re.fullmatch(r"\d{1,3}", w):
        return ""
    w = re.sub(r"(?<=[a-z])(?:f|i)?F(?=[a-z]|$)|(?<=[a-z])[fi]T(?=[aeiouy])", "ff", w)
    w = re.sub(r"(?<=[a-z])\d{1,2}(?=[.,;:]?$)", "", w)
    w = re.sub(r"^\d{0,2}[a-h]?(?=[A-Z][a-z])", "", w)
    return {"oF": "of", "ancT": "and", "an(j": "and"}.get(w, w)


def clean(t):
    t = re.sub(r"^(\d{3,4}\.)[°.]+", r"\1", t)
    t = " ".join(filter(None, (fix_word(tidy_word(w)) for w in t.split())))
    t = re.sub(r"(?<=\w)-\s+(?=[a-z])", "", t)            # words broken at line ends
    t = re.sub(r"\s+", " ", t)
    t = re.sub(r"(?<![\w.,])\d{1,2}(?=\s|[A-Z])\s*", "", t)   # footnote figures: "2 Six", "6Osbric"
    t = re.sub(r"(?<=[\s,(])[b-hk-z](?=\s+\w)\s+", "", t)     # letter marks: "c Seven", "h the year" (never a or i)
    t = re.sub(r"(?<=[\s,(])a(?=\s+\d)\s*", "", t)
    t = re.sub(r"\*\s*", "", t)
    t = re.sub(r"(?<=\w)/(?=\s|$|[A-Za-z,.;])", "", t)        # the closing quote of a variant reading
    t = re.sub(r"\s+([,.;:])", r"\1", t)
    t = re.sub(r"\s{2,}", " ", t)
    return t.strip()


def main(path):
    lines = open(path, encoding="utf-8", errors="replace").read().split("\n")
    start = next(i for i, l in enumerate(lines) if re.search(r"Six\s+hundred\s+and\s+eighty\s+\W?\S*\s*one", l))
    body, on, seen = [], True, 0
    for l in lines[start:]:
        s = re.sub(r"\s+", " ", l.strip())
        for a, b in LINE_FIX:
            s = re.sub(a, b, s)
        h = head(s)
        if h == "en":
            on, seen = True, 0
            continue
        if h == "cy":
            on = False
            continue
        if not on or not s:
            continue
        if seen >= 2 and NOTE.match(s):
            on = False
            continue
        seen += 1
        body.append(s)
    text = "\n".join(body)
    out = []
    text = re.sub(r"(?<=[.;,'/’]) (?=(?:6|7|8|9|1[012])\d{2}\.[°.]{0,3}\s+(?:[\da-h*]{1,2}\s+)?[A-Z“\"'‘(])", "\n", text)   # a year that begins mid-line
    for chunk in re.split(r"\n(?=\d{3,4}\.[°.]{0,3}\s+(?:[\da-h*]{1,2}\s+)?[A-Z“\"'‘(])", text):
        m = YEAR.match(chunk)
        if not m and not out:   # the first year, its figure misread
            chunk = "681. " + re.sub(r"^.*?(?=Six\s)", "", chunk, count=1, flags=re.S)
            m = YEAR.match(chunk)
        if not m:
            if out:
                out[-1] = (out[-1][0], out[-1][1] + " " + chunk)
            continue
        out.append((int(m.group(1)), chunk))
    return [(y, clean(c)) for y, c in out]


if __name__ == "__main__":
    r = main(sys.argv[1])
    print(len(r), r[0][0], r[-1][0])
    for y, p in r[:12] + r[400:404] + r[-3:]:
        print(y, "|", p[:300])
