"""Round 2: walk Commons categories of Welsh inscribed stones and searches for 'Inscribed Stone' titles.
Writes sweep2.json (all files with metadata) and thumbs2\\<n>.jpg for files naming one of our sites. Run: python sweep2.py"""
import json, os, re, time
import stonepics as sp
HERE = os.path.dirname(os.path.abspath(__file__))
ROOTS = ["Category:Inscribed stones in Wales", "Category:Ogham stones in Wales", "Category:Early Christian gravestones in Wales",
         "Category:Latin inscriptions in Wales", "Category:Margam Stones Museum", "Category:Carved stones of Penmachno",
         "Category:Early medieval stone sculpture in Wales", "Category:Early Christian monuments in Wales",
         "Category:Cross slabs in Wales", "Category:Early Christian Celtic crosses in Wales", "Category:Pillar stones in Wales",
         "Category:Carmarthenshire Museum", "Category:Brecknock Museum", "Category:Tenby Museum and Art Gallery",
         "Category:Swansea Museum", "Category:Llandeilo Fawr", "Category:St Davids Cathedral interior"]
SEARCHES = ['"Inscribed Stone" Matera-Byford', 'intitle:"(Inscribed Stone)"', 'intitle:"Inscribed Stone" Wales', 'intitle:"inscribed stone" church Wales',
            'intitle:"ogham stone" Wales', 'intitle:"ECMW"', 'intitle:"Early Christian" stone Wales', 'intitle:"memorial stone" 6th century Wales',
            'intitle:"Inscribed stone" Pembrokeshire', 'intitle:"Inscribed stone" Carmarthenshire', 'intitle:"Inscribed stone" Brecon',
            'intitle:"Inscribed stone" Glamorgan', 'intitle:"Inscribed stone" Gwynedd', 'intitle:"Inscribed stone" Anglesey', 'intitle:"Inscribed stone" Powys']

def members(cat, kind):
    out, cont = [], None
    while True:
        p = dict(action="query", list="categorymembers", cmtitle=cat, cmtype=kind, cmlimit=500)
        if cont: p["cmcontinue"] = cont
        r = sp.api(**p)
        out += [x["title"] for x in r.get("query", {}).get("categorymembers", [])]
        cont = r.get("continue", {}).get("cmcontinue")
        if not cont: return out

files, seen = [], set()
queue = [(c, 0) for c in ROOTS]
while queue:
    cat, depth = queue.pop(0)
    if cat in seen: continue
    seen.add(cat)
    for f in members(cat, "file"):
        if f not in files: files.append(f)
    if depth < 3:
        queue += [(c, depth + 1) for c in members(cat, "subcat")]
    print(cat, len(files), flush=True)
for q in SEARCHES:
    for t in sp.search(q, n=500):
        if t not in files: files.append(t)
    print(q, len(files), flush=True)
recs = sp.info(files)
stones = json.load(open(os.path.join(HERE, "stones.json"), encoding="utf-8"))
keys = set()
for s in stones:
    keys.add(s["site"].split(",")[0].strip().lower())
    for w in s["words"]: keys.add(w.lower())
keys = {k for k in keys if len(k) >= 4}
os.makedirs(os.path.join(HERE, "thumbs2"), exist_ok=True)
n = 0
out = []
for r in recs.values():
    blob = " ".join([r["title"], r["desc"], " ".join(r["cats"])]).lower()
    r["hits"] = sorted(k for k in keys if k in blob)
    if r["hits"] and r.get("thumb"):
        n += 1; r["n"] = f"{n}.jpg"
        f = os.path.join(HERE, "thumbs2", r["n"])
        if not os.path.exists(f):
            d = sp.get(r["thumb"], raw=True)
            if d: open(f, "wb").write(d)
    out.append(r)
json.dump(dict(cats=sorted(seen), files=out), open(os.path.join(HERE, "sweep2.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print("done", len(out), n)
