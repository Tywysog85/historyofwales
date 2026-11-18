#!/usr/bin/env python3
"""Fetch the Poly Haven (CC0) pieces the Blender court renders use into <folder> (default tools/blender/ph):
the 4k photographed sky (HDR), two grass clumps (glTF) and the ground texture.   python3 fetch_assets.py [folder]"""
import json, os, sys, urllib.request
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "ph")
get = lambda u: urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "court-render/1.0"}))
os.makedirs(OUT, exist_ok=True)
f = json.load(get("https://api.polyhaven.com/files/kloofendal_48d_partly_cloudy_puresky"))
open(os.path.join(OUT, "sky4k.hdr"), "wb").write(get(f["hdri"]["4k"]["hdr"]["url"]).read())
f = json.load(get("https://api.polyhaven.com/files/qwantani_late_afternoon_puresky"))   # low evening sun, for Llys Rhosyr
open(os.path.join(OUT, "sky-evening4k.hdr"), "wb").write(get(f["hdri"]["4k"]["hdr"]["url"]).read())
for mid in ("grass_medium_01", "grass_medium_02"):
    g = json.load(get(f"https://api.polyhaven.com/files/{mid}"))["gltf"]["1k"]["gltf"]
    os.makedirs(os.path.join(OUT, mid, "textures"), exist_ok=True)
    open(os.path.join(OUT, mid, mid + ".gltf"), "wb").write(get(g["url"]).read())
    for path, v in g["include"].items(): open(os.path.join(OUT, mid, path), "wb").write(get(v["url"]).read())
f = json.load(get("https://api.polyhaven.com/files/aerial_grass_rock"))
for k in ("Diffuse", "nor_gl", "Rough"): open(os.path.join(OUT, f"aerial_grass_rock_{k}.jpg"), "wb").write(get(f[k]["2k"]["jpg"]["url"]).read())
print("fetched into", OUT)
