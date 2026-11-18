"""After make_dafydd.py: put a line under each poem of the 1789 Barddoniaeth pointing to the same poem in the
modern Swansea edition (tools/library/dafydd_modern.tsv), or saying plainly that the modern edition does not hold it.
Lines are "@@modern <num>|<url_en>|<url_cy>" or "@@notmodern"; library._paras draws them."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "..", "src", "library_texts", "barddoniaeth-dafydd-ab-gwilym.json")
MOD = {}
for line in open(os.path.join(HERE, "dafydd_modern.tsv"), encoding="utf-8"):
    if line.startswith("#") or not line.strip():
        continue
    key, num, en, cy = line.rstrip("\n").split("\t")
    MOD[key] = f"@@modern {num}|{en}|{cy}"
d = json.load(open(OUT, encoding="utf-8"))
found = 0
for c in d["chapters"]:
    new = []
    for p in c["welsh"]:
        if p.startswith("@@"):
            continue
        new.append(p)
        if p.startswith("## ") and not p.startswith("## At y"):
            h = p[3:].split(" ")
            key = " ".join(h[:2]) if h[0] == "Ychwanegiad" else h[0]
            if key in MOD:
                found += 1
            new.append(MOD.get(key, "@@notmodern"))
    c["welsh"] = new
assert found == len(MOD), (found, len(MOD))
json.dump(d, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("linked", found, "of", sum(1 for c in d["chapters"] for p in c["welsh"] if p.startswith("@@")))
