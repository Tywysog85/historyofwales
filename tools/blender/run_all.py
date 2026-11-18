"""Render every stop of the courts as 360° pictures, one after another, inside one Blender:
    blender -b --python tools/blender/run_all.py -- <folder with <id>.glb and <id>.cams.json> <out folder> [court ids...]
Each picture is <out>/<id>-<stop>.png; one already there is skipped, so a stopped run carries on where it was."""
import json, os, sys, runpy
a = sys.argv[sys.argv.index('--') + 1:]
SRC, OUT = a[0], a[1]; os.makedirs(OUT, exist_ok=True)
HERE = os.path.dirname(os.path.abspath(__file__))
SUN = {"dinefwr": "-35,58,40", "aber": "-50,75,35", "aberffraw": "-30,55,45", "dolwyddelan": "-40,62,32", "glyndyfrdwy": "40,38,55", "sycharth": "-60,70,40"}
SUN["llys"] = "-0.711,0.292,0.640"   # Llys Rhosyr: evening sky over the sea
EXTRA = {"llys": {"SKY": "sky-evening4k.hdr", "SEA": "-48.9", "LANDMAX": "5000"}}
STOPS = json.load(open(os.path.join(HERE, "stops.json")))
W, H, SPP = os.environ.get("PW", "4096"), os.environ.get("PH_", "2048"), os.environ.get("SPP", "48")
for cid in (a[2:] or list(STOPS)):
    for i, sid in enumerate(STOPS[cid][:int(os.environ.get("FIRST", "99"))]):
        out = os.path.join(OUT, f"{cid}-{sid}.png")
        if os.path.exists(out): continue
        os.environ["SUN"] = SUN.get(cid, "-35,58,40")
        for k in ("SKY", "SEA", "LANDMAX"): os.environ.pop(k, None)
        for k, v in EXTRA.get(cid, {}).items(): os.environ[k] = v
        sys.argv = ["render_court.py", "--", os.path.join(SRC, cid + ".glb"), os.path.join(SRC, cid + ".cams.json"), str(i), out, W, H, SPP, "1"]
        print("rendering", cid, sid, flush=True)
        runpy.run_path(os.path.join(HERE, "render_court.py"), run_name="__main__")
