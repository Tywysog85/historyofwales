#!/usr/bin/env python3
"""Fetch a photographed sky (a Poly Haven "pure sky" HDRI, CC0) for a 3D court and make it web-sized.

    python3 tools/fetch_court_sky.py <polyhaven-id> [exposure]

Writes src/static/court/sky/<id>.webp (2048 x 1024, desktop) and <id>-s.webp (1024 x 512, phones): the sky as a
plain picture, tone-mapped from the HDR with the sun's disc clipped (the engine's own sun light does the sunlight).
It prints where the sun is in the picture (its height above the horizon and the bearing the engine needs) and the
colour of the haze at the horizon, so the court's `look` can match them: see SKILLS.md "Photographed sky".
The equirectangular layout is three.js's own: u = atan2(dir.z, dir.x) / 2pi + .5, v = asin(dir.y) / pi + .5.
"""
import math, os, sys, urllib.request
import numpy as np
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def read_hdr(data):
    """A small Radiance .hdr (RGBE, new-style run-length) reader."""
    i = 0
    while True:   # the header ends with an empty line
        j = data.index(b"\n", i)
        line = data[i:j]; i = j + 1
        if line == b"":
            break
    j = data.index(b"\n", i); res = data[i:j].split(); i = j + 1
    H, W = int(res[1]), int(res[3])
    out = np.zeros((H, W, 4), np.uint8)
    for y in range(H):
        if data[i] != 2 or data[i + 1] != 2:
            raise SystemExit("old-style HDR not supported")
        i += 4
        for c in range(4):
            x = 0
            while x < W:
                n = data[i]; i += 1
                if n > 128:
                    n -= 128; out[y, x:x + n, c] = data[i]; i += 1
                else:
                    out[y, x:x + n, c] = np.frombuffer(data[i:i + n], np.uint8); i += n
                x += n
    e = out[..., 3].astype(np.int32)
    f = np.where(e > 0, np.ldexp(1.0, e - 136), 0.0)
    return out[..., :3].astype(np.float64) * f[..., None]


def main():
    name = sys.argv[1]; exposure = float(sys.argv[2]) if len(sys.argv) > 2 else 1.0
    url = f"https://dl.polyhaven.org/file/ph-assets/HDRIs/hdr/2k/{name}_2k.hdr"
    cache = f"/tmp/{name}_2k.hdr"
    if not os.path.exists(cache):
        open(cache, "wb").write(urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "court-sky/1.0"})).read())
    img = read_hdr(open(cache, "rb").read())
    H, W, _ = img.shape
    lum = img @ [.2126, .7152, .0722]
    sy, sx = np.unravel_index(np.argmax(lum), lum.shape)
    # three.js equirect: row 0 is the top (v = 1). u = atan2(z, x) / 2pi + .5
    u, v = (sx + .5) / W, 1 - (sy + .5) / H
    elev = (v - .5) * math.pi; az = (u - .5) * 2 * math.pi
    d = (math.cos(elev) * math.cos(az), math.sin(elev), math.cos(elev) * math.sin(az))
    print(f"sun: {math.degrees(elev):.1f} deg up, dir in the picture {tuple(round(c, 3) for c in d)}")
    # scale so the open sky away from the sun sits at a natural brightness, then a gentle filmic curve; the sun clips
    sky = lum[: H // 2]
    med = np.median(sky)
    x = img * (exposure * .55 / med)
    x = x / (1 + x * .18)   # soft shoulder, keeps the cloud tops from burning out
    x = np.clip(x, 0, 1) ** (1 / 2.2)
    band = x[H // 2 - H // 40: H // 2]
    hz = band.reshape(-1, 3).mean(0)
    print("horizon haze: #%02x%02x%02x" % tuple(int(c * 255) for c in hz))
    zen = x[: H // 12].reshape(-1, 3).mean(0)
    print("zenith: #%02x%02x%02x" % tuple(int(c * 255) for c in zen))
    # below the horizon the picture is only the camera's ground, not ours: fade it to the haze so a look down never shows it
    rows = np.arange(H)[:, None, None]
    fade = np.clip((rows - H / 2) / (H * .03), 0, 1)
    x = x * (1 - fade) + hz * fade
    out = os.path.join(ROOT, "src/static/court/sky"); os.makedirs(out, exist_ok=True)
    im = Image.fromarray((x * 255 + .5).clip(0, 255).astype(np.uint8))
    im.resize((2048, 1024), Image.LANCZOS).save(os.path.join(out, name + ".webp"), quality=86, method=6)
    im.resize((1024, 512), Image.LANCZOS).save(os.path.join(out, name + "-s.webp"), quality=84, method=6)
    print("wrote", os.path.join(out, name + ".webp"))


if __name__ == "__main__":
    main()
