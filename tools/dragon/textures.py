"""Pictures for the dragon (tools/dragon/make_dragon.py), drawn with numpy: scales for the body and leathery skin with
veins for the wings, each a colour picture (pale, so the dragon's own colours, kept on its vertices, show through)
and a normal map for the light. All of them tile, so they can repeat along the body without a seam."""
import os

import numpy as np
from PIL import Image

N = 512
rng = np.random.default_rng(1282)


def _normal(h, strength):
    gx = (np.roll(h, -1, 1) - np.roll(h, 1, 1)) * strength
    gy = (np.roll(h, -1, 0) - np.roll(h, 1, 0)) * strength
    n = np.dstack([-gx, gy, np.ones_like(h)])
    n /= np.linalg.norm(n, axis=2, keepdims=True)
    return ((n * 0.5 + 0.5) * 255).astype(np.uint8)


def _blur(a, k=1):
    for _ in range(k):
        a = (a + np.roll(a, 1, 0) + np.roll(a, -1, 0) + np.roll(a, 1, 1) + np.roll(a, -1, 1)) / 5
    return a


def _noise(scale, octaves=4):
    out = np.zeros((N, N))
    amp = 1.0
    for o in range(octaves):
        g = int(scale * 2 ** o)
        small = rng.random((g, g))
        img = Image.fromarray((small * 255).astype(np.uint8)).resize((N, N), Image.BICUBIC)
        a = np.asarray(img, float) / 255
        # make it tile: blend with its own shifted copy
        a = (a + np.roll(a, N // 2, 0) + np.roll(a, N // 2, 1) + np.roll(np.roll(a, N // 2, 0), N // 2, 1)) / 4
        out += a * amp
        amp *= 0.5
    out -= out.min()
    return out / out.max()


def scales():
    """Overlapping scales in staggered rows, their free edges towards the tail (+v)."""
    cols, rows = 16, 22
    ys, xs = np.mgrid[0:N, 0:N] / N
    best = np.full((N, N), 9.0)
    second = np.full((N, N), 9.0)
    ident = np.zeros((N, N))
    shade = rng.random((rows, cols))
    for r in range(rows):
        for c in range(cols):
            cx = (c + 0.5 * (r % 2) + rng.uniform(-0.12, 0.12)) / cols
            cy = (r + rng.uniform(-0.1, 0.1)) / rows
            dx = (xs - cx + 0.5) % 1 - 0.5
            dy = (ys - cy + 0.5) % 1 - 0.5
            # a scale is wider than long and rounded at its back edge: measure with a stretched, lopsided distance
            d = np.sqrt((dx * cols) ** 2 * 0.9 + (dy * rows * (1.25 if True else 1)) ** 2 * np.where(dy > 0, 1.0, 0.55))
            closer = d < best
            second = np.where(closer, best, np.minimum(second, d))
            ident = np.where(closer, shade[r, c], ident)
            best = np.where(closer, d, best)
    edge = np.clip((second - best) * 3.0, 0, 1)                  # 0 on the crease between two scales
    dome = np.clip(1 - best * 0.9, 0, 1) ** 0.6
    h = dome * 0.7 + edge * 0.5 + _noise(24, 3) * 0.08
    h = _blur(h, 1)
    lum = 0.70 + 0.22 * dome + 0.08 * (ident - 0.5) + 0.06 * (_noise(8, 3) - 0.5)
    lum *= 0.55 + 0.45 * np.clip(edge * 2.2, 0, 1)              # dark creases
    rgb = np.dstack([lum * 1.0, lum * 0.93, lum * 0.88])
    return (np.clip(rgb, 0, 1) * 255).astype(np.uint8), _normal(h, 3.5)


def wing():
    """Leathery skin: fine wrinkles, and veins running from the wrist (v = 0) to the trailing edge (v = 1)."""
    ys, xs = np.mgrid[0:N, 0:N] / N
    h = _noise(40, 3) * 0.25 + _noise(10, 2) * 0.15
    vein = np.zeros((N, N))
    for x0, k in ((0.28, 3), (0.52, 5), (0.76, 7)):
        path = x0 + 0.035 * np.sin(ys * np.pi * k + x0 * 9) + 0.02 * np.sin(ys * np.pi * 2 * k + 1)
        d = np.abs(((xs - path + 0.5) % 1) - 0.5)
        w = 0.010 * (1.2 - ys)
        vein = np.maximum(vein, np.clip(1 - d / np.maximum(w, 0.003), 0, 1))
        for y0 in (0.35, 0.6, 0.82):   # branches
            bx = path + (ys - y0) * 0.35 * (1 if k % 2 else -1)
            d = np.abs(((xs - bx + 0.5) % 1) - 0.5)
            m = (ys > y0) & (ys < y0 + 0.25)
            vein = np.maximum(vein, np.where(m, np.clip(1 - d / 0.006, 0, 1), 0))
    h = h + vein * 0.6
    lum = 0.80 + 0.12 * (_noise(16, 3) - 0.5) - 0.32 * vein
    rgb = np.dstack([lum, lum * 0.9, lum * 0.86])
    return (np.clip(rgb, 0, 1) * 255).astype(np.uint8), _normal(_blur(h, 1), 2.5)


def make(d):
    os.makedirs(d, exist_ok=True)
    out = {}
    for name, fn in (("scales", scales), ("wing", wing)):
        c, n = fn()
        out[name] = os.path.join(d, f"{name}.png")
        out[name + "_n"] = os.path.join(d, f"{name}_n.png")
        Image.fromarray(c).save(out[name])
        Image.fromarray(n).save(out[name + "_n"])
    return out


if __name__ == "__main__":
    print(make("/tmp/dragon_tex"))
