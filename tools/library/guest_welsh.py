"""The Welsh text of the Mabinogion as Lady Charlotte Guest printed it (1838-1849), from the scans of her volumes.
Usage: python3 tools/library/guest_welsh.py <folder with the scan texts> -> prints JSON {tale id: [paragraphs]}.
Each tale: the file it is in, the line where the Welsh starts (a regex), the Welsh running head of its pages, and where
it stops (the next English page or the notes). Running heads, page numbers and stray marks are taken out, words broken
at the end of a line are joined, and the text is cut into paragraphs of about 150 words at the end of a sentence
(the scans do not keep the old paragraphs)."""
import difflib, json, os, re, sys

# tale: (file, start regex, Welsh running head regex)
TALES = {
    "owain": ("g-mabinogionfroml03mabigoog-0.txt", r"^[lI1]ARLLES Y FFYNNAWN\.\s*$", r"[lI1][AB]R[LI1][LI1]ES Y FF?YNN?AWN"),
    "peredur": ("g-mabinogionfroml03mabigoog-0.txt", r"^PEREDUR AB EFRAWC\.?\s*$", r"PEREDU[RB] AB EFRAWC"),
    "geraint": ("g-b22012515_0008-0.txt", r"^\s*GERAINT AB ERBIN\.?\s*$", r"GERAINT AB ERBIN"),
    "culhwch": ("g-b22012515_0004-0.txt", r"^YSTORI\s+KUL[HI]+WCH", r"KULHWCH\s+AC\s+OLWEN|NEU\s+Y\s+TWRCH\s+TRWYTH"),
    "rhonabwy": ("g-b22012515_0005-0.txt", r"^\s*BREUDDWYD\s+RHONABWY\.?\s*$", r"BREUDDWYD\s+RHONABWY"),
    "pwyll": ("g-10035526bsb-0.txt", r"^\s*PWYLL\s+PENDEVIG\s+DYVED\.?\s*$", r"PWYLL\s+PE[NX]DE[VY]IG\s+DY[VY]ED"),
    "branwen": ("g-10035526bsb-0.txt", r"^BRANWEN VERCH LLYR[.-]\s*$", r"BRANWEN VERCH LLYR"),
    "manawydan": ("g-10035526bsb-0.txt", r"^\s*MANAWYDDAN VAB LLYR\.?\s*$", r"MANAWYDDAN VAB LLYR"),
    "math": ("g-10035526bsb-0.txt", r"^\s*MATH VAB MATHONWY\.?\s*$", r"MATH VAB MATHONWY"),
    "macsen": ("g-10035526bsb-0.txt", r"^LLYMA VREIDWYT MAXEN", r"BREUDDWYD MAXEN WLEDIG"),
    "lludd": ("g-10035526bsb-0.txt", r"^LLYMA GYFRANC LLUD", r"KYFRANC LLUDD A LLEVELYS"),
    "taliesin": ("g-10035526bsb-0.txt", r"^G\w\w bonheddig oedd gynt", r"HANES TALIESIN"),
}
# any of these on a line of its own means the Welsh has ended: an English running head, notes, a title page
STOP = re.compile(r"^\W*\d*\s*(THE LADY OF THE FOUNTAIN|PEREDU[RB] THE SON|GERAINT THE SON|KILHWCH\s+AND|OR\s+THE\s+TWRCH|THE\s+DREAM|PWYLL\s+PRINCE|BRANWEN THE|MANAWYDDAN THE|MATH THE SON|LLUDD AND LLEVELYS|TALIESIN\.|NOTES?\b|HERE IS|LONDON|PART\s+[IVX]+)", re.I)


def clean_line(s):
    s = s.replace("_", " ").replace("§", " ").replace("|", " ").replace("°", " ").replace("¢", "c")
    s = re.sub(r"\s+", " ", s).strip()
    return s


ENGLISH_HEADS = ["THE LADY OF THE FOUNTAIN", "PEREDUR THE SON OF EVRAWC", "GERAINT THE SON OF ERBIN", "KILHWCH AND OLWEN", "OR THE TWRCH TRWYTH",
                 "THE DREAM OF RHONABWY", "PWYLL PRINCE OF DYVED", "BRANWEN THE DAUGHTER OF LLYR", "MANAWYDDAN THE SON OF LLYR",
                 "MATH THE SON OF MATHONWY", "THE DREAM OF MAXEN WLEDIG", "LLUDD AND LLEVELYS", "TALIESIN", "NOTES", "NOTES TO"]


def head_kind(s, head):
    """'cy' for a running head of the Welsh pages (even one the scan misread, "264 PEBEDUB AB EFBAWC"), 'en' for an
    English page's head (the Welsh has ended), None for a line of text."""
    t = re.sub(r"[^A-Za-z ]", "", s).strip().upper()
    t = re.sub(r"\s+", " ", t)
    if not t or len(s) > 45 or sum(ch.isupper() for ch in s) < len(t.replace(" ", "")) * 0.7:
        return None
    hs = [re.sub(r"\[([A-Z])[^\]]*\]", r"\1", re.sub(r"\\s[+*]", " ", h)).replace("?", "").replace(".", "") for h in head.split("|")]
    cy = max(difflib.SequenceMatcher(None, t, h.upper()).ratio() for h in hs)
    en = max(difflib.SequenceMatcher(None, t, h).ratio() for h in ENGLISH_HEADS)
    if max(cy, en) < 0.6:
        return None
    return "cy" if cy >= en else "en"


def is_junk(s):
    letters = sum(ch.isalpha() for ch in s)
    return letters < max(3, len(s) * 0.55)


FIX = [
    (r"\b([A-Za-zŵŷâêîôû]+)awe\b", r"\1awc"), (r"\b([A-Za-z]+[^e\W])ee\b", r"\1ec"), (r"weh\b", "wch"), (r"\bIl(?=[aeiouwy])", "Ll"),
    (r"\b[TJ]e heb\b", "Ie heb"), (r"\b[TJ]e arglwyd", "Ie arglwyd"), (r"(?<=\w)\s+-\s*(?=\w)", ""), (r"\s+([.,;:])", r"\1"),
    (r"\b1\b", "l"), (r"(?<=[a-z])1(?=[a-z])", "l"), (r"(?<=[a-z])0(?=[a-z])", "o"), (r"\s*\*\s*", " "), (r"[“”\"]", ""), (r"\\n", ""), (r"\s{2,}", " "),
]


def tale(folder, tid, fn=None):
    """The Welsh of one tale from one scan, as one text: blocks split by newlines, poem lines ending in \\v."""
    fn0, start, head = TALES[tid]
    fn = fn or fn0
    lines = open(os.path.join(folder, fn), encoding="utf-8", errors="replace").read().split("\n")
    start = start.replace(" ", r"\s+")
    i = next(k for k, l in enumerate(lines) if re.search(start, l))
    if tid in ("lludd", "taliesin"):
        i -= 1   # the title line is the first line of the Welsh
    headre = re.compile(r"^\W*\d*\W*(" + head + r")\W*[\dIl]*\W*\w{0,3}\W*$", re.I)
    out, verse, note = [], False, False
    rest = lines[i + 1:]
    for li, l in enumerate(rest):
        s = clean_line(l)
        if not s:
            out.append("")
            note = False
            continue
        if note or re.match(r"^[*t+†]\s+(The|See|This|In|It)\b", s):   # a footnote of the edition, to the end of its paragraph
            note = True
            continue
        if re.fullmatch(r"[+*\s]+", s):
            continue
        if tid == "taliesin" and not verse and s.startswith(("“", "‘‘")):   # a poem has short lines; a speech runs on
            nxt = [clean_line(x) for x in rest[li:li + 8] if clean_line(x)][:4]
            if sum(len(x) for x in nxt) / max(1, len(nxt)) > 44 or any(x.endswith("-") for x in nxt):
                out.append(s)
                continue
        if tid == "taliesin" and (s.startswith(("“", "‘‘")) or verse):   # the poems of the Tale of Taliesin keep their lines
            if s.startswith(("“", "‘‘")):
                verse = True
                out.append("")
            if s.rstrip(" .").endswith(("”", "’’")):
                verse = False
            if not (STOP.match(s) or head_kind(s, head) or re.fullmatch(r"[\dIl.,\s]+", s)):
                out.append("\v" + s.strip("“”‘’ "))
            if not verse:
                out.append("")
            continue
        if STOP.match(s) and len(s) < 60:
            break
        k = "cy" if headre.match(s) else head_kind(s, head)
        if k == "en":
            break
        if k == "cy":
            continue
        if re.fullmatch(r"[\dIl.,\s]+", s) or is_junk(s):
            continue
        if s.isupper() and len(s) > 10:  # a title in capitals: a heading
            out.append("## " + s.capitalize().rstrip("."))
            continue
        out.append(s)
    # join the lines: a word broken at the end of a line ("a-" + "vedylywys") is joined without a space
    text, heads = "", []
    for s in out:
        if not s:
            if text.endswith("\v"):
                pass
            continue
        if s.startswith("\v"):   # a line of verse: its own line, in a block of its own
            text = text.rstrip(" ") + ("" if text.endswith("\v") or not text else "\n") + s[1:] + "\v"
            continue
        if text.endswith("\v"):
            text += "\n"
        if s.startswith("## "):
            text += f"\n{s}\n"
            continue
        if text.endswith("-"):
            text = text[:-1] + s
        else:
            text += (" " if text and not text.endswith("\n") else "") + s
    return "\n".join(fix(b) if not b.startswith("## ") and "\v" not in b else b for b in text.split("\n"))


def fix(block):
    for a, b in FIX:
        block = re.sub(a, b, block)
    return block


def _key(w):
    return re.sub(r"[^\w’']", "", w.lower())


BAD = re.compile(r"[a-z][A-Z]|j|vv|ii|[0-9]|[^\w’'.,;:!?()\-“”‘\[\]&]")


def garbage(words, freq):
    return sum(2 if BAD.search(w) else (1 if freq[_key(w)] <= 1 else 0) for w in words)


def vote(text, others, freq):
    """Where another scan of the same page reads a word differently, keep the reading that is commoner in the whole
    Welsh text (a misread word is nearly always rare): two scans of one printing put right most of each other's slips."""
    toks = re.findall(r"\S+|\s+", text)
    wi = [k for k, t in enumerate(toks) if not t.isspace()]
    keys = [_key(toks[k]) for k in wi]
    changed = 0
    for other in others:
        otoks = [t for t in re.findall(r"\S+", other)]
        okeys = [_key(t) for t in otoks]
        sm = difflib.SequenceMatcher(None, keys, okeys, autojunk=False)
        for op, i1, i2, j1, j2 in reversed(sm.get_opcodes()):
            if op != "replace":
                continue
            if i2 - i1 != j2 - j1:   # a stretch the scans read differently: keep the cleaner reading
                mine = [toks[wi[a]] for a in range(i1, i2)]
                theirs = otoks[j1:j2]
                if 0.5 <= len(theirs) / max(1, len(mine)) <= 2 and garbage(theirs, freq) < garbage(mine, freq):
                    first, last = wi[i1], wi[i2 - 1]
                    toks[first:last + 1] = [" ".join(theirs)]
                    # the token list has changed shape: rebuild the indexes for what is left to do (earlier spans only)
                    wi = [k for k, t in enumerate(toks) if not t.isspace()]
                    keys = [_key(toks[k]) for k in wi]
                    changed += len(theirs)
                continue
            for a, b in zip(range(i1, i2), range(j1, j2)):
                ka, kb = keys[a], okeys[b]
                if ka and kb and ka != kb and freq[kb] >= 3 and freq[kb] > 3 * max(1, freq[ka]):
                    t = toks[wi[a]]
                    core = re.search(r"[\w’']+", t)
                    if core:
                        rep = otoks[b]
                        rc = re.search(r"[\w’']+", rep)
                        toks[wi[a]] = t[:core.start()] + (rc.group(0) if rc else kb) + t[core.end():]
                        keys[a] = kb
                        changed += 1
    return "".join(toks), changed


def paragraphs(text):
    paras = []
    for block in text.split("\n"):
        block = block.strip()
        if not block:
            continue
        if block.startswith("## "):
            paras.append(block)
            continue
        if "\v" in block:   # a poem: one line per line
            paras.append("\n".join(x.strip() for x in block.split("\v") if x.strip()))
            continue
        # paragraphs of about 150 words, ending at the end of a sentence
        sents = re.split(r"(?<=[.?!])\s+(?=[A-ZÂÊÎÔÛŴŶ])", block)
        cur = []
        for se in sents:
            cur.append(se)
            if sum(len(x.split()) for x in cur) >= 150:
                paras.append(" ".join(cur)); cur = []
        if cur:
            paras.append(" ".join(cur))
    return paras


# second scans of the same printing, used to put right the first one's misread words
SECOND = {
    "owain": ["g-mabinogionfromll00unse-0.txt", "g-bub_gb_eVEEAAAAQAAJ-0.txt"],
    "peredur": ["g-mabinogionfromll00unse-0.txt", "g-bub_gb_eVEEAAAAQAAJ-0.txt"],
    "pwyll": ["g-mabinogionfroml01mabigoog-0.txt", "g-b22012515_0005-0.txt"],
    "branwen": ["g-mabinogionfroml01mabigoog-0.txt"], "manawydan": ["g-mabinogionfroml01mabigoog-0.txt"],
    "math": ["g-mabinogionfroml01mabigoog-0.txt"], "macsen": ["g-mabinogionfroml01mabigoog-0.txt"],
    "lludd": ["g-mabinogionfroml01mabigoog-0.txt"], "taliesin": ["g-mabinogionfroml01mabigoog-0.txt"],
}


def main(folder, extra=None):
    import collections
    second = dict(SECOND)
    for k, v in (extra or {}).items():
        second.setdefault(k, []).extend(v)
    texts, others = {}, {}
    for t in TALES:
        texts[t] = tale(folder, t)
        others[t] = []
        for fn in second.get(t, []):
            if not os.path.exists(os.path.join(folder, fn)):
                continue
            try:
                others[t].append(tale(folder, t, fn))
            except StopIteration:
                pass
    freq = collections.Counter()
    for t in TALES:
        for x in [texts[t]] + others[t]:
            freq.update(_key(w) for w in x.split())
    res, n = {}, 0
    for t in TALES:
        v, c = vote(texts[t], others[t], freq)
        n += c
        print(t, "second scans:", len(others[t]), "words put right:", c, file=sys.stderr)
        res[t] = paragraphs(v)
    return res


if __name__ == "__main__":
    folder = sys.argv[1]
    res = main(folder)
    json.dump(res, sys.stdout, ensure_ascii=False, indent=0)
