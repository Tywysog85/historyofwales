#!/usr/bin/env python3
"""Fetch a photographed surface straight from Poly Haven (CC0) for the 3D courts.

    python3 tools/fetch_polyhaven.py <our-name> <polyhaven-id> [size]

Writes src/static/court/tex/<our-name>.webp and <our-name>_n.webp (colour and OpenGL normal map; delete the _n ones if unused, `size` pixels, 1024
by default) and the half-size "-s" copies phones use. Poly Haven's download server answers the cloud computer again
(November 2026); if it does not, tools/fetch_court_textures.py gets the older set from a GitHub copy.
"""
import io, json, os, sys, urllib.request
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "src/static/court/tex")
get = lambda url: urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "court-textures/1.0"}))


def main():
    name, pid = sys.argv[1], sys.argv[2]
    size = int(sys.argv[3]) if len(sys.argv) > 3 else 1024
    files = json.load(get(f"https://api.polyhaven.com/files/{pid}"))
    for key, sfx in (("Diffuse", ""), ("nor_gl", "_n")):
        url = files[key]["2k" if size > 1024 else "1k"]["jpg"]["url"]
        im = Image.open(io.BytesIO(get(url).read())).convert("RGB")
        im.resize((size, size), Image.LANCZOS).save(os.path.join(OUT, name + sfx + ".webp"), quality=82, method=6)
        im.resize((size // 2, size // 2), Image.LANCZOS).save(os.path.join(OUT, name + sfx + "-s.webp"), quality=80, method=6)
        print("wrote", name + sfx)


if __name__ == "__main__":
    main()
