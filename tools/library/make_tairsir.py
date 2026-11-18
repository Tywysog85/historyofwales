"""Build src/library_texts/hanes-tair-sir.json from the hand files.

Hanes Tair Sir ar Ddeg Cymru (Dafydd Thomas; Shrewsbury, J. Eddowes, 1700s),
transcribed by eye from the archive.org page images (hanestairsirardd00thom):
tools/library/tairsir_cy.txt is the Welsh as printed (long s as s, Bible
references in the margin left out), tools/library/tairsir_en.txt my own English,
one line for each Welsh line. "## " lines are headings, a blank line ends a stanza.

    python3 tools/library/make_tairsir.py
"""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "..", "src", "library_texts", "hanes-tair-sir.json")

# (id, English title, Welsh title, the Welsh heading the part starts at, nth time it appears)
PARTS = [
    ("opening", "The opening: how the Britons came to these shires", "Y dechrau: sut y daeth y Brytaniaid i’r siroedd hyn", "## Dechreu.", 1),
    ("north", "The shires of North Wales: Anglesey to Montgomeryshire", "Siroedd y Gogledd: Môn i Drefaldwyn", "## Hanes Y Siroedd ar amryw Fesurau.", 1),
    ("south", "The shires of South Wales: Radnorshire to Pembrokeshire", "Siroedd y De: Maesyfed i Benfro", "## Sir Faesyfedd. 52 Plwyfydd.", 1),
    ("songs", "Brittany and the Long Knives, and a counsel against swearing", "Llydaw a’r Cyllyll Hirion, a chyngor rhag tyngu", "## Dechreu.", 2),
]


def paras(fn):
    out, cur = [], []
    for line in open(os.path.join(HERE, fn), encoding="utf-8").read().split("\n"):
        line = line.rstrip()
        if line.startswith("## "):
            if cur:
                out.append("\n".join(cur)); cur = []
            out.append(line)
        elif not line:
            if cur:
                out.append("\n".join(cur)); cur = []
        else:
            cur.append(line)
    if cur:
        out.append("\n".join(cur))
    return out


def main():
    cy, en = paras("tairsir_cy.txt"), paras("tairsir_en.txt")
    assert len(cy) == len(en), (len(cy), len(en))
    for a, b in zip(cy, en):
        assert a.startswith("## ") == b.startswith("## ") and a.count("\n") == b.count("\n"), (a, b)
    starts = []
    for _, _, _, head, nth in PARTS:
        hits = [i for i, p in enumerate(cy) if p == head]
        starts.append(hits[nth - 1])
    starts.append(len(cy))
    chapters = []
    for k, (pid, ten, tcy, _, _) in enumerate(PARTS):
        a, b = starts[k], starts[k + 1]
        chapters.append(dict(id=pid, en=ten, cy=tcy, welsh=cy[a:b], english=en[a:b]))
    json.dump({"chapters": chapters}, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    for c in chapters:
        print(c["id"], sum(p.count("\n") + 1 for p in c["welsh"] if not p.startswith("## ")), "lines")


if __name__ == "__main__":
    main()
