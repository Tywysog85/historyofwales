"""Lady Charlotte Guest's English Mabinogion, from the plain text of her translation, split into its tales.
Usage: python3 tools/library/guest_english.py <plain text file> -> prints JSON {tale id: [paragraphs]}.
Verse lines (indented) stay as lines, joined with a newline inside one paragraph; footnote marks like {6} are taken out."""
import json, re, sys

HEADS = [("owain", "THE LADY OF THE FOUNTAIN"), ("peredur", "PEREDUR THE SON OF EVRAWC"), ("geraint", "GERAINT THE SON OF ERBIN"),
         ("culhwch", "KILHWCH AND OLWEN"), ("rhonabwy", "THE DREAM OF RHONABWY"), ("pwyll", "PWYLL PRINCE OF DYVED"),
         ("branwen", "BRANWEN THE DAUGHTER OF LLYR"), ("manawydan", "MANAWYDDAN THE SON OF LLYR"), ("math", "MATH THE SON OF MATHONWY"),
         ("macsen", "THE DREAM OF MAXEN WLEDIG"), ("taliesin", "TALIESIN")]


def paras(block):
    out, cur, verse = [], [], False
    for ln in block.split("\n") + [""]:
        if not ln.strip():
            if cur:
                out.append(("\n" if verse else " ").join(cur))
            cur, verse = [], False
            continue
        if ln.startswith("   "):
            if cur and not verse:
                out.append(" ".join(cur)); cur = []
            verse = True
            cur.append(ln.strip())
        else:
            if verse and cur:
                out.append("\n".join(cur)); cur = []
                verse = False
            cur.append(ln.strip())
    out = [re.sub(r"\s*\{\d+\}", "", p) for p in out]
    out = [re.sub(r"(?<=\S)  +", " ", p) for p in out]
    return [p for p in out if p.strip()]


def main(fn):
    t = open(fn, encoding="utf-8-sig").read().replace("\r", "")
    t = t[t.index("*** START"):t.index("*** END")]
    lines = t.split("\n")
    pos = {}
    for tid, h in HEADS:
        pos[tid] = next(i for i, l in enumerate(lines) if l.strip() == h and i > 100)
    order = sorted(pos, key=pos.get)
    res = {}
    for k, tid in enumerate(order):
        a = pos[tid] + 1
        b = pos[order[k + 1]] if k + 1 < len(order) else len(lines)
        res[tid] = paras("\n".join(lines[a:b]))
    # Lludd and Llevelys is printed at the end of Maxen with its own heading line
    m = res["macsen"]
    i = next((j for j, p in enumerate(m) if "STORY OF LLUDD AND LLEVELYS" in p and p.isupper()), None)
    if i is not None:
        res["lludd"] = m[i + 1:]
        res["macsen"] = m[:i]
    t_ = res["taliesin"]
    res["taliesin"] = [p for p in t_[:t_.index("FOOTNOTES")] if p != "* * * * *"]
    for k in res:   # a line all in capitals is a heading in the old book ("HERE IS THE SECOND PORTION OF THE MABINOGI")
        res[k] = [("## " + p.capitalize().replace("mabinogi", "Mabinogi").replace("twrch trwyth", "Twrch Trwyth")) if p.isupper() and len(p) < 90 else p for p in res[k]]
    json.dump(res, sys.stdout, ensure_ascii=False, indent=0)


if __name__ == "__main__":
    main(sys.argv[1])
