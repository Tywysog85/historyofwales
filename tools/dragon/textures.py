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
    """Cobbled scales: uneven, domed, each its own shade of crimson with a low keel down its middle and a worn, paler
    edge where the light catches it, grime in the creases, the free edge of each towards the tail (+v)."""
    best, second, ident, ox, oy, n = _cells(13, 15, 0.36)
    edge = np.clip((second - best) * 2.6, 0, 1)                  # 0 on the crease between two scales
    crease = np.clip(edge * 2.4, 0, 1) ** 0.8
    soft = np.clip(edge * 1.1, 0, 1) ** 0.6                       # a wider, softer shadow round each crease
    dome = np.clip(1 - best * 0.75, 0, 1) ** 0.7
    tilt = np.clip(0.5 + oy * 0.45, 0, 1)                         # each scale rises towards its back edge
    keel = np.exp(-(ox / 0.13) ** 2) * np.clip(1 - np.abs(oy) * 1.5, 0, 1) * crease       # a low ridge down the middle of each
    pits = _noise(120, 2)
    h = _blur(dome * 0.55 + crease * 0.55 + tilt * 0.35 * crease + keel * 0.16 + _noise(40, 2) * 0.05 + (pits - 0.5) * 0.05 * crease, 1)
    shade = rng.random(n)[ident]                                  # one shade for each scale
    warm = rng.random(n)[ident]
    lit = np.clip(0.5 - oy * 0.55 - ox * 0.25, 0, 1) * crease    # painted light: the upper edge of each scale catches it
    grain = _noise(48, 2)
    rim = np.clip(1 - np.abs(edge - 0.33) / 0.10, 0, 1) * lit     # the worn edge, just inside the crease, on the lit side
    lum = (0.52 + 0.20 * (shade - 0.5) + 0.13 * dome + 0.05 * keel + 0.05 * (grain - 0.5) + 0.07 * (pits - 0.5)) * (0.22 + 0.78 * crease) * (0.78 + 0.22 * soft)
    r = lum * 1.0 + 0.14 * lit + 0.10 * rim
    g = lum * (0.070 + 0.075 * warm) + 0.20 * lit ** 2 + 0.07 * rim
    b = lum * (0.105 - 0.035 * warm) + 0.18 * lit ** 2 + 0.05 * rim
    rgb = np.dstack([r, g, b])
    return (np.clip(rgb, 0, 1) * 255).astype(np.uint8), _normal(h, 5.5)


def wing():
    """Leathery skin with a net of veins: big uneven cells, smaller ones inside them, fine wrinkles, and long folds
    running the way of the ribs (up the picture), as in skin stretched between fingers."""
    b1, s1, _, _, _, _ = _cells(5, 6, 0.42)
    b2, s2, _, _, _, _ = _cells(12, 14, 0.42)
    v1 = np.clip(1 - (s1 - b1) / 0.040, 0, 1) ** 1.5              # the main veins
    v2 = np.clip(1 - (s2 - b2) / 0.07, 0, 1) ** 1.5 * 0.55        # the fine net between them
    vein = np.maximum(v1, v2)
    ys, xs = np.mgrid[0:N, 0:N] / N
    wob = _noise(6, 2)
    fold = (np.sin(2 * np.pi * (7 * xs + 0.9 * wob)) * 0.5 + np.sin(2 * np.pi * (17 * xs + 1.4 * wob) + 1.0) * 0.3 +
            np.sin(2 * np.pi * (31 * xs + 2.0 * wob) + 2.0) * 0.2)                        # -1..1, the same all the way up
    h = _noise(40, 3) * 0.20 + _noise(10, 2) * 0.12 + vein * 0.5 + fold * 0.16
    thin = _noise(5, 2)                                           # where the skin is thinner, more light comes through
    lum = 0.86 + 0.10 * (_noise(16, 3) - 0.5) - 0.28 * vein + 0.06 * np.clip(b1 * 1.2, 0, 1) + 0.035 * fold + 0.10 * (thin - 0.5)
    rgb = np.dstack([lum, lum * (0.90 + 0.10 * thin), lum * 0.90])
    return (np.clip(rgb, 0, 1) * 255).astype(np.uint8), _normal(_blur(h, 1), 2.8)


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
