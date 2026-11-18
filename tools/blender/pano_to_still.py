#!/usr/bin/env python3
"""Cut the ordinary still picture (the stop's own view) out of a stop's 360° picture, so the stills match the 360° view.
    python3 pano_to_still.py <pano.png> <cams.json> <stop index> <out.webp> [W H]
The 360° picture is centred on the stop's view direction (render_court.py); this tilts by the view's pitch and uses its field of view."""
import json, math, sys
import numpy as np
from PIL import Image
pano, camsf, i, out = sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4]
W, H = (int(sys.argv[5]), int(sys.argv[6])) if len(sys.argv) > 6 else (960, 540)
c = json.load(open(camsf))[i]; x, y, z, w = c["q"]
fy = 2 * (y * z - w * x) * -1 + 0   # forward = q * (0,0,-1): its y component
fwd = (-(2 * (x * z + w * y)), -(2 * (y * z - w * x)), -(1 - 2 * (x * x + y * y)))
pitch = math.asin(max(-1, min(1, fwd[1])))
P = np.asarray(Image.open(pano).convert("RGB"), dtype=np.float32); ph, pw = P.shape[:2]
t = math.tan(math.radians(c["fov"]) / 2)
u, v = np.meshgrid((np.arange(W) + .5) / W * 2 - 1, 1 - (np.arange(H) + .5) / H * 2)
d = np.stack([u * t * W / H, v * t, -np.ones_like(u)], -1); d /= np.linalg.norm(d, axis=-1, keepdims=True)
cp, sp = math.cos(pitch), math.sin(pitch)
dy = d[..., 1] * cp - d[..., 2] * sp; dz = d[..., 1] * sp + d[..., 2] * cp; dx = d[..., 0]
lon = np.arctan2(dx, -dz); lat = np.arcsin(np.clip(dy, -1, 1))
px = ((.5 + lon / (2 * math.pi)) * pw - .5) % pw; py = np.clip((.5 - lat / math.pi) * ph - .5, 0, ph - 1)
x0 = np.floor(px).astype(int); y0 = np.floor(py).astype(int); fx = (px - x0)[..., None]; fy_ = (py - y0)[..., None]
x1 = (x0 + 1) % pw; y1 = np.minimum(y0 + 1, ph - 1)
img = (P[y0, x0] * (1 - fx) + P[y0, x1] * fx) * (1 - fy_) + (P[y1, x0] * (1 - fx) + P[y1, x1] * fx) * fy_
Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).save(out, quality=78, method=6)
print("wrote", out)
