"""Make src/library_texts/brut-tywysogion.json: Brut y Tywysogion, the Welsh and the English of John Williams ab Ithel's
edition (Rolls Series, 1860), cut into chapters by years.
Usage: python3 tools/library/make_brut.py <the scan: brutytywysogiono00cara_0> [other scans of the same printing:
brutytywysogiono00cara, BrutYTwysogionOrTheChronicleOfThePrinces] (their _djvu.txt, fetched by the research Action);
the other scans vote with the first, word by word."""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
import brut_english  # noqa: E402
import brut_welsh  # noqa: E402
import confusions  # noqa: E402

# (first year, last year, id, English title, Welsh title)
CHAPTERS = [
    (681, 899, "681-899", "681–899: from Cadwaladr to Rhodri Mawr", "681–899: o Gadwaladr i Rodri Mawr"),
    (900, 1038, "900-1038", "900–1038: Hywel Dda and the sons of Idwal", "900–1038: Hywel Dda a meibion Idwal"),
    (1039, 1099, "1039-1099", "1039–1099: Gruffudd ap Llywelyn and the coming of the Normans", "1039–1099: Gruffudd ap Llywelyn a dyfodiad y Normaniaid"),
    (1100, 1135, "1100-1135", "1100–1135: the sons of Bleddyn and Owain ap Cadwgan", "1100–1135: meibion Bleddyn ac Owain ap Cadwgan"),
    (1136, 1170, "1136-1170", "1136–1170: the great rising and Owain Gwynedd", "1136–1170: y gwrthryfel mawr ac Owain Gwynedd"),
    (1171, 1200, "1171-1200", "1171–1200: the Lord Rhys", "1171–1200: yr Arglwydd Rhys"),
    (1201, 1240, "1201-1240", "1201–1240: Llywelyn the Great", "1201–1240: Llywelyn Fawr"),
    (1241, 1282, "1241-1282", "1241–1282: Llywelyn ap Gruffudd, Prince of Wales", "1241–1282: Llywelyn ap Gruffudd, Tywysog Cymru"),
]


def smooth(rows):
    """A year that breaks the order of the years either side of it was misread: it takes the year before it."""
    ys = [y for y, _ in rows]
    for i in range(1, len(ys) - 1):
        if (ys[i] > ys[i + 1] and ys[i - 1] <= ys[i + 1]) or (ys[i] < ys[i - 1] and ys[i + 1] >= ys[i - 1]):
            ys[i] = ys[i - 1]
    return [(y, p) for y, (_, p) in zip(ys, rows)]


def group(rows):
    """Rows in printed order; a row whose year runs backwards (a Roman figure misread) keeps its place."""
    rows = smooth(rows)
    out = {c[2]: [] for c in CHAPTERS}
    cur = CHAPTERS[0]
    last = 0
    for y, p in rows:
        if y >= last:
            last = y
        for c in CHAPTERS:
            if c[0] <= last <= c[1]:
                cur = c
        out[cur[2]].append(p)
    return out


def by_share(cy_rows, en):
    """Cut the Welsh where the English is cut, by the share of the words gone before (the two run nearly word for
    word, and a misread Roman figure cannot then move a whole run of years into the wrong chapter)."""
    ids = [c[2] for c in CHAPTERS]
    en_n = [sum(len(p.split()) for p in en[i]) for i in ids]
    tot_en = sum(en_n)
    lens = [len(p.split()) for _, p in cy_rows]
    tot_cy = sum(lens)
    cum, acc = [], 0
    for n in lens:
        cum.append(acc)
        acc += n
    ys, top = [], 0
    for y, _ in smooth(cy_rows):   # a run of misread years that falls back (mcxl, then "mcxii") keeps the year before it
        top = max(top, y)
        ys.append(top)
    cuts, done = [0], 0
    for c, n in zip(CHAPTERS[1:], en_n[:-1]):
        done += n
        want = done / tot_en * tot_cy
        # where the Welsh years cross into the chapter; of several such places, the one nearest the share of words
        cross = [k for k in range(1, len(ys)) if ys[k - 1] < c[0] <= ys[k]]
        cuts.append(min(cross or range(len(cum)), key=lambda k: abs(cum[k] - want)))
    cuts.append(len(cy_rows))
    return {i: [p for _, p in cy_rows[a:b]] for i, a, b in zip(ids, cuts, cuts[1:])}


def with_years(rows):
    """Each Welsh annal opens with its year, as the English does, where the Roman figure was read safely: in order
    with the years either side of it."""
    sm = smooth(rows)
    out, top = [], 0
    for (y, p), (y2, _) in zip(rows, sm):
        ok = y == y2 and y > top
        top = max(top, y2)
        out.append((y, f"{y}. {p}" if ok else p))
    return out


BAD = re.compile(r"[a-z][A-Z]|^\W*[A-Z]{2}[a-z]|j|vv|[0-9]|[^\w’'.,;:!?()\-“”‘\[\]&—]")


def _key(w):
    return re.sub(r"[^\w’']", "", w.lower())


def vote(rows, others):
    """The three scans of the book read the same printed page: where they differ over a word, take the reading two of
    them agree on, or else the one that is commoner in the whole book and not a misreading (j, a figure, fF)."""
    from collections import Counter
    import difflib
    freq = Counter(_key(w) for rs in [rows] + others for _, p in rs for w in p.split())
    toks = [w for _, p in rows for w in p.split() + ["\u00b6"]]
    keys = [_key(w) if w != "\u00b6" else "\u00b6" for w in toks]
    seen = [[] for _ in toks]   # what each other scan reads for each word
    for o in others:
        ot = [w for _, p in o for w in p.split()]
        ok = [_key(w) for w in ot]
        sm = difflib.SequenceMatcher(None, keys, ok, autojunk=False)
        for op, i1, i2, j1, j2 in sm.get_opcodes():
            if op == "equal" or (op == "replace" and i2 - i1 == j2 - j1):
                for a, b in zip(range(i1, i2), range(j1, j2)):
                    seen[a].append(ot[b])
    bad = lambda w: 2 if BAD.search(w) else (1 if freq[_key(w)] <= 1 else 0)
    changed = 0
    for a, t in enumerate(toks):
        if t == "\u00b6" or not seen[a]:
            continue
        ka = keys[a]
        alts = [w for w in seen[a] if _key(w) and _key(w) != ka]
        if not alts:
            continue
        pick = None
        if (len(alts) == 2 and _key(alts[0]) == _key(alts[1]) and bad(alts[0]) <= bad(t)
                and (bad(t) > 0 or freq[_key(alts[0])] >= freq[ka])):
            pick = alts[0]
        else:
            for w in alts:
                if bad(w) < bad(t) or (bad(w) == bad(t) == 0 and freq[_key(w)] >= 3 * max(1, freq[ka])):
                    pick = w
                    break
        if pick:
            core, rc = re.search(r"[\w’']+", t), re.search(r"[\w’']+", pick)
            toks[a] = (t[:core.start()] + rc.group(0) + t[core.end():]) if core and rc else pick
            changed += 1
            if os.environ.get("SHOW_VOTE"):
                print("  ", t, "->", toks[a], file=sys.stderr)
    out, cur, k = [], [], 0
    for t in toks:
        if t == "\u00b6":
            out.append((rows[k][0], " ".join(cur)))
            cur, k = [], k + 1
        else:
            cur.append(t)
    print("vote: changed", changed, "words", file=sys.stderr)
    return out


def main(scan, *more):
    en = group(vote(brut_english.main(scan), [brut_english.main(m) for m in more]) if more else brut_english.main(scan))
    cy_rows = brut_welsh.main(scan)
    if more:
        cy_rows = vote(cy_rows, [brut_welsh.main(m) for m in more])
    cy = by_share(with_years(cy_rows), en)
    chapters = [dict(id=c[2], en=c[3], cy=c[4], welsh=[p for p in cy[c[2]] if p.strip()], english=en[c[2]]) for c in CHAPTERS]
    for c in chapters[-1:]:   # the chronicle ends with its blessing; what follows is the foot of the page
        for k in ("welsh", "english"):
            c[k][-1] = re.sub(r"(Deo gra[ct]ia\.).*", r"\1", c[k][-1])
    brut_welsh.mend_li(chapters)
    confusions.mend(chapters, skip=())
    out = os.path.join(ROOT, "src", "library_texts", "brut-tywysogion.json")
    json.dump({"chapters": chapters}, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=0)
    for c in chapters:
        print(c["id"], len(c["welsh"]), sum(len(p.split()) for p in c["welsh"]), len(c["english"]), sum(len(p.split()) for p in c["english"]))


if __name__ == "__main__":
    main(*sys.argv[1:])
