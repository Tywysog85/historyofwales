"""Print a page's whole write-up as the site builds it (old text plus every top-up), to start a woven rewrite.
python3 tools/page_lines.py person beli-mawr  (kinds: person id, event English title, town town-<slug>, battle id)
Writes /tmp/page_<kind>_<key>.json with en, cy lists and the source keys used (with their notes)."""
import json, os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src"))
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path.insert(0, ".")
kind, key = sys.argv[1], sys.argv[2]
import build  # noqa: E402  (loads every write-up; the site is only written under __main__)
mod = {"person": "person_long", "event": "event_long", "town": "town_long", "battle": "battle_long"}[kind]
import importlib  # noqa: E402
x = importlib.import_module(mod).LONG[key]
import cites  # noqa: E402
keys = sorted({k for a in x["en"] for m in re.findall(r"\[\[cite:([^\]]*)\]\]", a) for k in m.split(",")})
allc = cites.S
out = dict(en=x["en"], cy=x["cy"], refs=[str(r) for r in x.get("refs", [])], cites={k: str(allc.get(k, ""))[:300] for k in keys})
fn = f"/tmp/page_{kind}_{re.sub(r'[^a-z0-9-]', '_', key.lower())[:60]}.json"
json.dump(out, open(fn, "w"), ensure_ascii=False, indent=1)
w = sum(len(re.sub(r"\[\[cite:[^\]]*\]\]", " ", a).split()) for a in x["en"] if not a.startswith(("!! ", "-> ", "|| ")))
print(fn, len(x["en"]), "lines,", w, "English story words")
