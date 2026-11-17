"""Pictures for the dragon (tools/dragon/make_dragon.py), drawn with numpy: scales for the body and leathery skin with
a net of veins for the wings, each a colour picture and a normal map for the light. All of them tile, so they can
repeat along the body without a seam.

The scales are modelled on the picture Ifan gave (17 November 2026): uneven cobbles of crimson, each a little domed
and a little different in colour from its neighbours, lit from above, with dark creases between them. The scale
picture carries the red itself; the dragon's vertices only darken or tint it. The wing picture is pale (the wing's
red and orange are on its vertices) with dark veins."""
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


def _cells(cols, rows, jitter, stretch=1.0):
    """Uneven cells from scattered points (wrapping round the edges): for every pixel the distance to the nearest
    point and the next nearest, which point is nearest, and where the pixel sits inside its cell."""
    ys, xs = np.mgrid[0:N, 0:N] / N
    best = np.full((N, N), 9.0)
    second = np.full((N, N), 9.0)
    ident = np.zeros((N, N), int)
    ox, oy = np.zeros((N, N)), np.zeros((N, N))
    k = 0
    for r in range(rows):
        for c in range(cols):
            cx = (c + 0.5 * (r % 2) + rng.uniform(-jitter, jitter)) / cols
            cy = (r + rng.uniform(-jitter, jitter)) / rows
            dx = ((xs - cx + 0.5) % 1 - 0.5) * cols
            dy = ((ys - cy + 0.5) % 1 - 0.5) * rows * stretch
            d = np.sqrt(dx * dx + dy * dy)
            closer = d < best
            second = np.where(closer, best, np.minimum(second, d))
            ident = np.where(closer, k, ident)
            ox, oy = np.where(closer, dx, ox), np.where(closer, dy, oy)
            best = np.where(closer, d, best)
            k += 1
    return best, second, ident, ox, oy, k


def scales():
    """Cobbled scales: uneven, domed, each its own shade of crimson, the free edge of each towards the tail (+v)."""
    best, second, ident, ox, oy, n = _cells(13, 15, 0.36)
    edge = np.clip((second - best) * 2.6, 0, 1)                  # 0 on the crease between two scales
    crease = np.clip(edge * 2.4, 0, 1) ** 0.8
    dome = np.clip(1 - best * 0.75, 0, 1) ** 0.7
    tilt = np.clip(0.5 + oy * 0.45, 0, 1)                         # each scale rises towards its back edge
    h = _blur(dome * 0.55 + crease * 0.55 + tilt * 0.35 * crease + _noise(40, 2) * 0.05, 1)
    shade = rng.random(n)[ident]                                  # one shade for each scale
    warm = rng.random(n)[ident]
    lit = np.clip(0.5 - oy * 0.55 - ox * 0.25, 0, 1) * crease    # painted light: the upper edge of each scale catches it
    grain = _noise(48, 2)
    lum = (0.54 + 0.18 * (shade - 0.5) + 0.14 * dome + 0.05 * (grain - 0.5)) * (0.26 + 0.74 * crease)
    r = lum * 1.0 + 0.14 * lit
    g = lum * (0.075 + 0.07 * warm) + 0.20 * lit ** 2
    b = lum * (0.105 - 0.03 * warm) + 0.18 * lit ** 2
    rgb = np.dstack([r, g, b])
    return (np.clip(rgb, 0, 1) * 255).astype(np.uint8), _normal(h, 4.5)


def wing():
    """Leathery skin with a net of veins: big uneven cells, smaller ones inside them, and fine wrinkles."""
    b1, s1, _, _, _, _ = _cells(5, 6, 0.42)
    b2, s2, _, _, _, _ = _cells(12, 14, 0.42)
    v1 = np.clip(1 - (s1 - b1) / 0.055, 0, 1) ** 1.5              # the main veins
    v2 = np.clip(1 - (s2 - b2) / 0.07, 0, 1) ** 1.5 * 0.55        # the fine net between them
    vein = np.maximum(v1, v2)
    h = _noise(40, 3) * 0.20 + _noise(10, 2) * 0.12 + vein * 0.5
    lum = 0.90 + 0.10 * (_noise(16, 3) - 0.5) - 0.34 * vein + 0.06 * np.clip(b1 * 1.2, 0, 1)
    rgb = np.dstack([lum, lum * 0.93, lum * 0.90])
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
