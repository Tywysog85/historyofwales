"""Print a page's whole write-up as the site builds it (old text plus every top-up), to start a woven rewrite.
python3 tools/page_lines.py person beli-mawr  (kinds: person id, event English title, town town-<slug>, battle id,
  place id, legend id, realm id, book id, mabinogion id, text id; for legend/realm only the part after the opening
  story is woven, for text only the companion story before the old text)
Writes /tmp/page_<kind>_<key>.json with en, cy lists and the source keys used (with their notes)."""
import json, os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src"))
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path.insert(0, ".")
kind, key = sys.argv[1], sys.argv[2]
import build  # noqa: E402  (loads every write-up; the site is only written under __main__)
import importlib  # noqa: E402
if kind in ("person", "event", "town", "battle"):
    x = importlib.import_module(kind + "_long").LONG[key]
elif kind == "place":
    _pl = importlib.import_module("place_long")
    x = _pl.LONG.get(key) or _pl.GROW_REST[key]
elif kind == "legend":
    _r = importlib.import_module("legend_rich").RICH[key]
    x = dict(en=_r["hEn"], cy=_r["hCy"])
elif kind == "realm":
    x = importlib.import_module("realm_rich").ADD[key]
elif kind == "book":
    _r = importlib.import_module("oldbooks").PAGES[key]
    x = dict(en=_r["pEn"], cy=_r["pCy"])
elif kind == "mabinogion":
    _r = importlib.import_module("mabinogi_tales").BY_ID[key]
    x = dict(en=_r["pEn"], cy=_r["pCy"])
elif kind == "text":
    _r = importlib.import_module("welshtexts").PAGES[key]
    _a = next((j for j, s in enumerate(_r["pEn"]) if s.startswith(("## The whole", "## The manuscript", "## The full", "## The text", "## The original"))), len(_r["pEn"]))
    x = dict(en=_r["pEn"][:_a], cy=_r["pCy"][:_a])
    print("text: only these companion lines are woven; the old text after them stays as it is")
import cites  # noqa: E402
keys = sorted({k for a in x["en"] for m in re.findall(r"\[\[cite:([^\]]*)\]\]", a) for k in m.split(",")})
allc = cites.S
out = dict(en=x["en"], cy=x["cy"], refs=[str(r) for r in x.get("refs", [])], cites={k: str(allc.get(k, ""))[:300] for k in keys})
fn = f"/tmp/page_{kind}_{re.sub(r'[^a-z0-9-]', '_', key.lower())[:60]}.json"
json.dump(out, open(fn, "w"), ensure_ascii=False, indent=1)
w = sum(len(re.sub(r"\[\[cite:[^\]]*\]\]", " ", a).split()) for a in x["en"] if not a.startswith(("!! ", "-> ", "|| ")))
print(fn, len(x["en"]), "lines,", w, "English story words")
