"""The site's own 3D dragon (src/static/dragon.glb), built from nothing in code with Blender (bpy), so it belongs to
History of Wales and nobody else (Ifan, 17 November 2026: the old model's maker and licence could not be found, so
"design a dragon as close as possible to it").

Everything is made here: the body is one long tube from the tip of the snout to the tip of the tail, laid round a
spline with a cross-section that changes along it (skull, slender neck, deep chest, long whip of a tail); the legs,
wing arms, fingers, horns, spines, teeth and claws are tubes and cones; the wing membranes are curved patches stretched
between the fingers with a scalloped trailing edge. The scales, the leathery wings and their veins are pictures drawn
with numpy (tools/dragon/textures.py). The skeleton is placed along the same lines, every vertex is weighted to the
bones by where it sits along its tube, and the flying animation (13 seconds, four wingbeats: wings held high, a fast
stroke down, a slow lift, the tail swinging) is keyed bone by bone.

The bones the site looks for keep their names: spine_05 (the chest, where the model is centred), neck_09 and head
(the line the fire leaves along) and jaw_02 (the mouth). The model faces +Z in glTF (-Y in Blender), up is +Y.

    python3.11 -m venv /tmp/bvenv && /tmp/bvenv/bin/pip install bpy numpy pillow
    /tmp/bvenv/bin/python tools/dragon/make_dragon.py out.glb      # then squeeze it, see SKILLS.md
"""
import math
import os
import sys

import bpy
import numpy as np
from mathutils import Matrix, Quaternion, Vector

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import textures as TX  # noqa: E402

OUT = sys.argv[-1] if sys.argv[-1].endswith(".glb") else "/tmp/dragon.glb"
TEXDIR = os.path.join(os.path.dirname(os.path.abspath(OUT)), "dragon_tex")
FPS, CYCLE, CYCLES = 24, 78, 4         # 78 frames a wingbeat (3.25 s), four of them: 13 s, like the old one
V = Vector


# ---------------------------------------------------------------- curves and tubes
def catmull(pts, n):
    """n points along a Catmull-Rom spline through pts (tuples), evenly in parameter."""
    P = [np.array(p, float) for p in pts]
    P = [P[0] * 2 - P[1]] + P + [P[-1] * 2 - P[-2]]
    out = []
    segs = len(P) - 3
    for k in range(n):
        t = k / (n - 1) * segs
        i = min(int(t), segs - 1)
        u = t - i
        p0, p1, p2, p3 = P[i], P[i + 1], P[i + 2], P[i + 3]
        out.append(0.5 * ((2 * p1) + (-p0 + p2) * u + (2 * p0 - 5 * p1 + 4 * p2 - p3) * u * u + (-p0 + 3 * p1 - 3 * p2 + p3) * u ** 3))
    return np.array(out)


def frames(c, up0=(0, 0, 1)):
    """Tangent, side and up vectors along a polyline (parallel transport from a first up)."""
    T = np.gradient(c, axis=0)
    T /= np.linalg.norm(T, axis=1, keepdims=True)
    up = np.array(up0, float)
    U, S = [], []
    for t in T:
        up = up - t * np.dot(up, t)
        if np.linalg.norm(up) < 1e-6:
            up = np.cross(t, [1, 0, 0])
        up /= np.linalg.norm(up)
        s = np.cross(t, up)
        U.append(up.copy())
        S.append(s)
    return T, np.array(S), np.array(U)


class Part:
    """A bag of vertices, faces, UVs, colours and bone weights, joined into one mesh at the end."""

    def __init__(self):
        self.v, self.f, self.uv, self.col, self.w, self.mat = [], [], [], [], [], []

    def add(self, verts, faces, uvs, cols, weights, mat):
        o = len(self.v)
        self.v += [tuple(x) for x in verts]
        self.uv += uvs
        self.col += cols
        self.w += weights
        for fc in faces:
            self.f.append(tuple(o + i for i in fc))
            self.mat.append(mat)


SKIN, WING, EYE = 0, 1, 2
P = Part()


def tube(centre, rx, rz, ring=20, cols=None, weights=None, shape=None, cap0=True, cap1=True, up=(0, 0, 1), uvscale=1.0, mat=SKIN, vstart=0.0):
    """A tube round the polyline centre, with elliptical rings (rx sideways, rz up). shape(i, a) may bend a ring point.
    cols(i, a) and weights(i) give each ring point its colour and bone weights. UVs: u round, v along (scaled so the
    scale pattern stays square)."""
    T, S, U = frames(centre, up)
    n = len(centre)
    verts, uvs, cl, ws = [], [], [], []
    seg = np.r_[0, np.cumsum(np.linalg.norm(np.diff(centre, axis=0), axis=1))]
    for i in range(n):
        circ = math.pi * (rx[i] + rz[i])
        for j in range(ring + 1):
            a = 2 * math.pi * j / ring          # 0 = top, pi/2 = right side (+S), pi = belly
            dx, dz = math.sin(a), math.cos(a)
            if shape:
                dx, dz = shape(i, a, dx, dz)
            p = centre[i] + S[i] * dx * rx[i] + U[i] * dz * rz[i]
            verts.append(p)
            uvs.append((j / ring * uvscale * max(0.15, circ) / 0.35, (vstart + seg[i]) / 0.35 * uvscale))
            cl.append(cols(i, a) if cols else (1, 1, 1, 1))
            ws.append(weights(i) if weights else {})
    faces = []
    W = ring + 1
    for i in range(n - 1):
        for j in range(ring):
            a, b, c, d = i * W + j, i * W + j + 1, (i + 1) * W + j + 1, (i + 1) * W + j
            faces.append((a, d, c, b))
    # close the ends with a fan to a centre point
    extra = []
    for end, ok in ((0, cap0), (n - 1, cap1)):
        if not ok:
            continue
        k = len(verts)
        verts.append(centre[end] + (T[end] * (-1 if end == 0 else 1)) * 0.3 * min(rx[end], rz[end]))
        uvs.append((0.5, uvs[end * W][1]))
        cl.append(cols(end, 0) if cols else (1, 1, 1, 1))
        ws.append(weights(end) if weights else {})
        for j in range(ring):
            a, b = end * W + j, end * W + j + 1
            extra.append((a, b, k) if end == 0 else (b, a, k))
    P.add(verts, faces + extra, uvs, cl, ws, mat)
    return T, S, U


def cone(base, tip, r, cols, weights, ring=8, bend=None, mat=SKIN):
    """A horn, spine, tooth or claw: a cone from base to tip, optionally bent towards bend (a direction)."""
    base, tip = np.array(base, float), np.array(tip, float)
    mid = (base + tip) / 2 + (np.array(bend) * np.linalg.norm(tip - base) * 0.18 if bend is not None else 0)
    c = catmull([tuple(base), tuple(mid), tuple(tip)], 7)
    rr = [r * (1 - k / 6) ** 1.1 + 0.0015 for k in range(7)]
    axis = tip - base
    up = np.cross(axis, [1, 0, 0]) if abs(axis[0]) < 0.9 * np.linalg.norm(axis) else np.cross(axis, [0, 1, 0])
    tube(c, rr, rr, ring=ring, cols=lambda i, a: cols(i / 6), weights=lambda i: weights, cap0=False, up=tuple(up), uvscale=0.6, mat=mat)


# ---------------------------------------------------------------- the skeleton
BONES = {}   # name -> (head, tail, parent)


def bone(name, h, t, parent=None):
    BONES[name] = (V(h), V(t), parent)


def chain(prefix, pts, parent, n0=1):
    names = []
    for k in range(len(pts) - 1):
        nm = f"{prefix}{k + n0:02d}"
        bone(nm, pts[k], pts[k + 1], parent)
        parent = nm
        names.append(nm)
    return names


# ---------------------------------------------------------------- the body: snout to tail tip
#            y      z     half-width  half-height
BODY = [(-1.74, 0.040, 0.028, 0.022), (-1.68, 0.050, 0.055, 0.045), (-1.59, 0.064, 0.076, 0.066), (-1.50, 0.080, 0.094, 0.084),
        (-1.42, 0.096, 0.116, 0.100), (-1.34, 0.104, 0.132, 0.110), (-1.26, 0.098, 0.124, 0.110), (-1.18, 0.076, 0.096, 0.100),
        (-1.06, 0.048, 0.104, 0.112), (-0.93, 0.026, 0.114, 0.124), (-0.80, 0.010, 0.132, 0.142), (-0.66, 0.000, 0.155, 0.170),
        (-0.50, -0.005, 0.195, 0.220), (-0.32, 0.000, 0.205, 0.225), (-0.14, 0.005, 0.192, 0.195), (0.02, 0.010, 0.172, 0.165),
        (0.20, 0.012, 0.148, 0.140), (0.45, 0.012, 0.122, 0.115), (0.80, 0.010, 0.098, 0.092), (1.25, 0.008, 0.076, 0.072),
        (1.80, 0.006, 0.058, 0.055), (2.45, 0.004, 0.042, 0.040), (3.10, 0.003, 0.028, 0.027), (3.65, 0.002, 0.016, 0.016), (4.00, 0.0, 0.005, 0.005)]
NB = 260
_k = lambda y: 1.55 if y < -1.2 else (1.22 if y < 0.5 else 1.22 - 0.1 * min(1, (y - 0.5) / 2))  # noqa: E731
_b = catmull([(0, y, z, rx * _k(y), rz * _k(y)) for y, z, rx, rz in BODY], NB)
BODYC, BRX, BRZ = _b[:, :3], _b[:, 3], _b[:, 4]
HEAD_Y = -1.20     # in front of this is the head

# bones along the body, from the snout back (each with the y range it covers)
bone("root", (0, 0, 0), (0, 0, 0.3))
bone("pelvis", (0, 0.02, 0.01), (0, -0.14, 0.005), "root")
SP = chain("spine_", [(0, -0.14, 0.005), (0, -0.25, 0.0), (0, -0.36, -0.002), (0, -0.46, -0.004), (0, -0.56, -0.004), (0, -0.66, 0.0)], "pelvis")
NK = chain("neck_", [(0, -0.66, 0.0), (0, -0.73, 0.004), (0, -0.80, 0.010), (0, -0.87, 0.017), (0, -0.93, 0.025), (0, -0.99, 0.034),
                     (0, -1.05, 0.044), (0, -1.10, 0.053), (0, -1.15, 0.062), (0, -1.19, 0.070), (0, -1.22, 0.076)], SP[-1])
bone("head", (0, -1.22, 0.076), (0, -1.55, 0.07), NK[-1])
bone("jaw_02", (0, -1.75, 0.040), (0, -1.83, 0.040), "head")      # the mouth: the fire comes out here
_tail_y = [0.02 + k * (4.0 - 0.02) / 18 for k in range(19)]
_tail_y = [0.02 + (4.0 - 0.02) * (k / 18) ** 1.15 for k in range(19)]
TL = chain("tail_", [(0, y, float(np.interp(y, BODYC[::-1, 1], BODYC[::-1, 2]))) for y in _tail_y], "pelvis")

# body weights: by the y of each ring, between the centres of the bones that cover it
_axis = [("head", -1.40)] + [(n, (BONES[n][0].y + BONES[n][1].y) / 2) for n in reversed(NK)] + \
        [(n, (BONES[n][0].y + BONES[n][1].y) / 2) for n in reversed(SP)] + [("pelvis", -0.06)] + \
        [(n, (BONES[n][0].y + BONES[n][1].y) / 2) for n in TL]


def body_w(y):
    if y <= _axis[0][1]:
        return {_axis[0][0]: 1.0}
    if y >= _axis[-1][1]:
        return {_axis[-1][0]: 1.0}
    for (n0, y0), (n1, y1) in zip(_axis, _axis[1:]):
        if y0 <= y <= y1:
            t = (y - y0) / (y1 - y0)
            return {n0: 1 - t, n1: t}
    return {"pelvis": 1.0}


# ---------------------------------------------------------------- colours
RED = np.array([0.32, 0.070, 0.065])        # back and flanks (the site lifts the red a little: colour x (1.7, 0.95, 0.9))
DARK = np.array([0.16, 0.042, 0.038])       # along the spine
BELLY = np.array([0.44, 0.24, 0.19])       # the plated underside, warm and pale
HORN = np.array([0.20, 0.12, 0.09])
IVORY = np.array([0.85, 0.75, 0.58])


def mix(a, b, t):
    t = max(0.0, min(1.0, t))
    return a * (1 - t) + b * t


def body_col(i, a):
    y = BODYC[i, 1]
    up = math.cos(a)
    c = mix(RED, DARK, (up - 0.45) / 0.55)
    c = mix(c, BELLY, (-up - 0.35) / 0.4)
    if y < HEAD_Y:   # the head: a darker mask round the eyes, the line of the mouth, the nostrils
        side = abs(math.sin(a))
        if -1.55 < y < HEAD_Y and side > 0.55 and up > -0.15:
            c = c * 0.78
        if y < -1.28 and abs(up + 0.22) < 0.11:
            c = c * 0.35          # the mouth
        if y < -1.67 and 0.1 < up < 0.7 and 0.3 < side < 0.8:
            c = c * 0.3           # nostrils
    if y > 3.2:
        c = mix(c, DARK, (y - 3.2) / 0.8 * 0.6)
    return (*c, 1.0)


def body_shape(i, a, dx, dz):
    y = BODYC[i, 1]
    if dz < 0:
        dz *= 0.86                                  # a flatter belly
    if y > -1.0:
        dz += 0.10 * max(0.0, math.cos(a)) ** 10    # a ridge along the back
    if y < HEAD_Y:
        if dz < 0:
            dx *= 1.08                              # the jaw is a little wider than the snout's top
        dz += 0.12 * max(0.0, math.cos(a)) ** 6 * (1 if y < -1.30 else 0.4)   # a raised nose ridge
        if -1.46 < y < -1.30 and 0.25 < dz:
            dx *= 1.10                              # brows
    return dx, dz


tube(BODYC, BRX, BRZ, ring=26, cols=body_col, weights=lambda i: body_w(BODYC[i, 1]), shape=body_shape)


def surf(y, a, out=0.0):
    """The point on the body's skin at y and angle a (0 = top), pushed out a little."""
    i = int(np.argmin(np.abs(BODYC[:, 1] - y)))
    T, S, U = frames(BODYC)
    dx, dz = body_shape(i, a, math.sin(a), math.cos(a))
    return BODYC[i] + S[i] * dx * (BRX[i] + out) + U[i] * dz * (BRZ[i] + out)


# ---------------------------------------------------------------- head: eyes, horns, teeth, frills
for sx in (1, -1):
    e = surf(-1.43, sx * 1.12, -0.012)
    eye_c = [tuple(e + np.array([0, k * 0.004, 0])) for k in (-2, -1, 0, 1, 2)]
    tube(np.array(eye_c), [0.003, 0.012, 0.016, 0.012, 0.003], [0.003, 0.009, 0.012, 0.009, 0.003], ring=10,
         cols=lambda i, a: (1.0, 0.62, 0.08, 1.0), weights=lambda i: {"head": 1.0}, mat=EYE)
    hc = lambda t: (*mix(HORN, IVORY, t ** 0.7), 1.0)  # noqa: E731
    # the two great horns, sweeping back from the crown
    cone(surf(-1.29, sx * 0.55, -0.01), surf(-1.29, sx * 0.55) + np.array([sx * 0.10, 0.36, 0.10]), 0.032, hc, {"head": 1.0}, bend=(0, -0.2, 0.9))
    # smaller horns below them, and the frill of spines down the cheeks
    cone(surf(-1.27, sx * 0.95, -0.01), surf(-1.27, sx * 0.95) + np.array([sx * 0.08, 0.22, 0.02]), 0.020, hc, {"head": 1.0}, bend=(0, 0, 0.6))
    for k, (y, a) in enumerate(((-1.33, 1.85), (-1.27, 1.95), (-1.21, 2.0))):
        cone(surf(y, sx * a, -0.01), surf(y, sx * a) + np.array([sx * 0.06, 0.11, -0.02]), 0.012, hc, {"head": 1.0} if y < -1.22 else {"head": 0.5, NK[-1]: 0.5})
    # brow spikes over the eyes
    cone(surf(-1.47, sx * 0.62, -0.01), surf(-1.47, sx * 0.62) + np.array([sx * 0.03, 0.09, 0.035]), 0.012, hc, {"head": 1.0})
    # teeth along the mouth
    for k in range(9):
        y = -1.69 + k * 0.042
        b = surf(y, sx * 1.80, -0.008)
        cone(b, b + np.array([0, 0.004, -0.022 + 0.008 * (k % 2)]), 0.0055, lambda t: (*IVORY, 1.0), {"head": 1.0}, ring=6)

# ---------------------------------------------------------------- spines down the back and tail
for k in range(34):
    y = -1.18 + k * 0.105 if k < 14 else 0.29 + (k - 14) * 0.17
    if y > 3.85:
        break
    i = int(np.argmin(np.abs(BODYC[:, 1] - y)))
    r = BRZ[i]
    h = 0.03 + 0.55 * r if y < 0.6 else 0.02 + 0.5 * r
    b = surf(y, 0.0, -0.02)
    cone(b, b + np.array([0, h * 0.95, h]), 0.25 * r + 0.006, lambda t: (*mix(DARK * 0.8, IVORY * 0.6, t), 1.0), body_w(y), bend=(0, -0.3, 0.5))
# the spade of spines at the end of the tail
for sx in (1, -1):
    for k, y in enumerate((3.55, 3.7, 3.82)):
        b = surf(y, sx * math.pi / 2, -0.003)
        cone(b, b + np.array([sx * (0.07 - 0.015 * k), 0.06, 0.005]), 0.010, lambda t: (*mix(DARK, HORN, t), 1.0), body_w(y))

# ---------------------------------------------------------------- hind legs, tucked under for flight
for sx, s in ((1, "l"), (-1, "r")):
    pts = [(sx * 0.10, 0.04, -0.04), (sx * 0.19, -0.10, -0.20), (sx * 0.21, 0.10, -0.34), (sx * 0.20, 0.27, -0.42)]
    bone(f"{s}_hip", pts[0], pts[1], "pelvis")
    bone(f"{s}_knee", pts[1], pts[2], f"{s}_hip")
    bone(f"{s}_ankle", pts[2], pts[3], f"{s}_knee")
    c = catmull(pts, 30)
    rr = np.interp(np.linspace(0, 1, 30), [0, 0.3, 0.62, 1], [0.085, 0.055, 0.035, 0.03])

    def lw(i, s=s):
        t = i / 29
        if t < 0.3:
            return {f"{s}_hip": 1.0} if t < 0.2 else {f"{s}_hip": (0.3 - t) / 0.1, f"{s}_knee": (t - 0.2) / 0.1}
        if t < 0.62:
            return {f"{s}_knee": 1.0} if t < 0.55 else {f"{s}_knee": (0.62 - t) / 0.07, f"{s}_ankle": (t - 0.55) / 0.07}
        return {f"{s}_ankle": 1.0}
    tube(c, rr, rr, ring=12, cols=lambda i, a: (*mix(RED, BELLY, (-math.cos(a) - 0.2) / 0.6) * 0.95, 1.0), weights=lw, uvscale=0.8)
    foot = np.array(pts[-1])
    for dx, dy in ((-0.035, 0.10), (0.0, 0.12), (0.035, 0.10)):
        tip = foot + np.array([sx * dx, dy, -0.03])
        cone(foot, tip, 0.016, lambda t: (*mix(RED * 0.8, HORN, t * 1.5), 1.0), {f"{s}_ankle": 1.0}, ring=7, bend=(0, 0, -1))
        cone(tip, tip + np.array([0, 0.035, -0.02]), 0.007, lambda t: (*mix(HORN, IVORY * 0.7, t), 1.0), {f"{s}_ankle": 1.0}, ring=6, bend=(0, 0, -1))

# ---------------------------------------------------------------- the wings
FINGER_TIPS = {"A": (3.40, -0.55, 0.12), "B": (3.00, 0.95, 0.08), "C": (2.15, 1.62, 0.06), "D": (1.35, 1.85, 0.04)}
FINGER_BENDS = {"A": (0, -0.10, 0.02), "B": (0, -0.07, 0.03), "C": (-0.05, -0.04, 0.03), "D": (-0.06, -0.02, 0.02)}
SHOULDER, ELBOW, WRIST = (0.13, -0.40, 0.10), (0.82, -0.16, 0.18), (1.45, -0.58, 0.20)
HIPWEB = (0.12, 0.80, 0.02)


def mirror(p, sx):
    return (p[0] * sx, p[1], p[2])


def wing(sx, s):
    sh, el, wr = (np.array(mirror(p, sx)) for p in (SHOULDER, ELBOW, WRIST))
    bone(f"{s}_shoulder", sh, el, SP[3])
    bone(f"{s}_forearm", el, wr, f"{s}_shoulder")
    bone(f"{s}_hand", wr, wr + np.array([sx * 0.06, 0.02, 0.0]), f"{s}_forearm")
    fingers = {}
    for F, tip in FINGER_TIPS.items():
        tip = np.array(mirror(tip, sx))
        bend = np.array(mirror(FINGER_BENDS[F], sx))
        p = [wr + (tip - wr) * t + bend * math.sin(math.pi * t) * 1.0 for t in (0.0, 0.38, 0.72, 1.0)]
        names = chain(f"{s}_finger{F}_", p, f"{s}_hand")
        c = catmull([tuple(x) for x in p], 40)
        fingers[F] = (c, names)
        rr = np.interp(np.linspace(0, 1, 40), [0, 0.05, 0.4, 0.8, 1], [0.034, 0.028, 0.02, 0.011, 0.004])

        def fw(i, names=names):
            t = i / 39 * 3
            k = min(int(t), 2)
            u = t - k
            if k < 2 and u > 0.75:
                return {names[k]: (1 - u) / 0.25, names[k + 1]: (u - 0.75) / 0.25}
            return {names[k]: 1.0}
        tube(c, rr, rr * 0.85, ring=10, cols=lambda i, a: (*mix(RED * 0.9, DARK, i / 39), 1.0), weights=fw, uvscale=0.7)
    # the arm: shoulder, elbow, wrist, with a claw (the thumb) at the wrist
    arm = catmull([tuple(sh), tuple((sh + el) / 2 + np.array([0, 0, 0.03])), tuple(el), tuple((el + wr) / 2 + np.array([0, -0.02, 0.02])), tuple(wr)], 50)
    rr = np.interp(np.linspace(0, 1, 50), [0, 0.15, 0.5, 0.55, 1], [0.085, 0.07, 0.05, 0.052, 0.038])

    def aw(i):
        t = i / 49
        if t < 0.1:
            return {SP[3]: (0.1 - t) / 0.1, f"{s}_shoulder": t / 0.1}
        if t < 0.45:
            return {f"{s}_shoulder": 1.0}
        if t < 0.55:
            return {f"{s}_shoulder": (0.55 - t) / 0.1, f"{s}_forearm": (t - 0.45) / 0.1}
        if t < 0.94:
            return {f"{s}_forearm": 1.0}
        return {f"{s}_forearm": (1 - t) / 0.06, f"{s}_hand": 1 - (1 - t) / 0.06}
    tube(arm, rr, rr * 0.85, ring=12, cols=lambda i, a: (*mix(RED, DARK, (math.cos(a) - 0.3)), 1.0), weights=aw, uvscale=0.8)
    cone(wr, wr + np.array([sx * 0.04, -0.13, 0.02]), 0.02, lambda t: (*mix(RED * 0.8, IVORY * 0.7, t), 1.0), {f"{s}_hand": 1.0}, ring=7, bend=(0, -0.2, -1))
    for F, (c, names) in fingers.items():   # a little claw at each knuckle of the leading finger
        if F == "A":
            for k in (13, 26):
                b = c[k]
                cone(b, b + np.array([0, -0.035, 0.012]), 0.008, lambda t: (*mix(DARK, IVORY * 0.7, t), 1.0), {names[min(k // 13, 2)]: 1.0}, ring=6)

    # membrane patches between the fingers, and from the last finger to the body
    NU, NV = 18, 12
    order = ["A", "B", "C", "D"]

    def fpt(F, u):
        c = fingers[F][0]
        return c[min(int(u * 39 + 0.5), 39)]

    def fwts(F, u):
        names = fingers[F][1]
        t = u * 3
        k = min(int(t), 2)
        f = t - k
        if k < 2 and f > 0.6:
            w = {names[k]: (1 - f) / 0.4, names[k + 1]: (f - 0.6) / 0.4}
        else:
            w = {names[k]: 1.0}
        if u < 0.12:
            w = {kk: vv * u / 0.12 for kk, vv in w.items()}
            w[f"{s}_hand"] = 1 - u / 0.12
        return w

    def addw(*pairs):
        out = {}
        for w, k in pairs:
            for n, x in w.items():
                out[n] = out.get(n, 0) + x * k
        out = {n: x for n, x in out.items() if x > 1e-4}
        tot = sum(out.values()) or 1
        return {n: x / tot for n, x in out.items()}

    def memb_col(u, v, near_bone):
        c = mix(np.array([0.26, 0.05, 0.045]), np.array([0.40, 0.12, 0.10]), math.sin(math.pi * v) * 0.8 * u ** 0.4)
        c = mix(c, DARK, near_bone)
        return (*c, 1.0)

    def grid(pt, wt, ncol, tag):
        verts, uvs, cols, ws = [], [], [], []
        for i in range(NU + 1):
            u = i / NU
            for j in range(NV + 1):
                v = j / NV
                verts.append(pt(u, v))
                uvs.append((tag + v, u))
                cols.append(ncol(u, v))
                ws.append(wt(u, v))
        faces = []
        for i in range(NU):
            for j in range(NV):
                a = i * (NV + 1) + j
                q = (a, a + 1, a + NV + 2, a + NV + 1)
                faces.append(q if sx > 0 else q[::-1])
        P.add(verts, faces, uvs, cols, ws, WING)

    for k in range(3):
        F0, F1 = order[k], order[k + 1]
        t0, t1 = fpt(F0, 1), fpt(F1, 1)
        chord = np.linalg.norm(t1 - t0)
        inward = (wr - (t0 + t1) / 2)
        inward /= np.linalg.norm(inward)

        def pt(u, v, F0=F0, F1=F1, t0=t0, t1=t1, chord=chord, inward=inward):
            a, b = fpt(F0, u), fpt(F1, u)
            p = a * (1 - v) + b * v
            edge = t0 * (1 - v) + t1 * v + inward * chord * 0.30 * math.sin(math.pi * v)
            p = p + (edge - (t0 * (1 - v) + t1 * v)) * u ** 2.2
            p = p + np.array([0, 0, -0.10 * chord]) * math.sin(math.pi * v) * math.sin(math.pi * u * 0.9)
            return p
        grid(pt, lambda u, v, F0=F0, F1=F1: addw((fwts(F0, u), 1 - v), (fwts(F1, u), v)),
             lambda u, v: memb_col(u, v, max(0.0, 1 - min(v, 1 - v) * 9) * 0.5), float(k))
    # last patch: arm on top, finger D on one side, the flank on the other, a scalloped edge from D's tip to the hip
    tipD, hip = fpt("D", 1), np.array(mirror(HIPWEB, sx))
    armpts = catmull([tuple(wr), tuple(el), tuple(sh + np.array([sx * 0.02, 0.05, -0.02]))], 30)
    flank = catmull([tuple(sh + np.array([sx * 0.02, 0.05, -0.02])), (sx * 0.15, 0.05, 0.03), tuple(hip)], 30)
    inward = (np.array(mirror((0.6, 0.2, 0.15), sx)) - (tipD + hip) / 2)
    inward /= np.linalg.norm(inward)
    chord = np.linalg.norm(hip - tipD)

    def T_(v):
        return armpts[min(int(v * 29 + 0.5), 29)]

    def R_(u):
        return flank[min(int(u * 29 + 0.5), 29)]

    def B_(v):
        return tipD * (1 - v) + hip * v + inward * chord * 0.22 * math.sin(math.pi * v)

    def pt(u, v):
        p = (1 - u) * T_(v) + u * B_(v) + (1 - v) * fpt("D", u) + v * R_(u) - (
            (1 - u) * (1 - v) * T_(0) + (1 - u) * v * T_(1) + u * (1 - v) * B_(0) + u * v * B_(1))
        return p + np.array([0, 0, -0.08]) * math.sin(math.pi * u) * math.sin(math.pi * v)

    def armw(v):
        if v < 0.1:
            return {f"{s}_hand": 1 - v / 0.1, f"{s}_forearm": v / 0.1}
        if v < 0.45:
            return {f"{s}_forearm": 1.0}
        if v < 0.6:
            return {f"{s}_forearm": (0.6 - v) / 0.15, f"{s}_shoulder": (v - 0.45) / 0.15}
        if v < 0.92:
            return {f"{s}_shoulder": 1.0}
        return {f"{s}_shoulder": (1 - v) / 0.08, SP[3]: 1 - (1 - v) / 0.08}

    def flankw(u):
        return body_w(float(R_(u)[1]))

    def lastw(u, v):
        top, bot = armw(v), addw((fwts("D", 1), 1 - v), (body_w(float(hip[1])), v))
        return addw((top, 1 - u), (bot, u), (fwts("D", u), (1 - v) * (1 - u) * 1.5), (flankw(u), v * 0.8))
    grid(pt, lastw, lambda u, v: memb_col(u, v, max(0.0, 1 - min(v, 1 - v) * 8) * 0.4), 3.0)


wing(1, "l")
wing(-1, "r")


# ---------------------------------------------------------------- into Blender
def build():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    sc.render.fps = FPS
    sc.frame_start, sc.frame_end = 0, CYCLE * CYCLES

    me = bpy.data.meshes.new("dragon")
    me.from_pydata(P.v, [], P.f)
    me.update()
    uvl = me.uv_layers.new(name="UVMap")
    col = me.color_attributes.new("Col", "FLOAT_COLOR", "POINT")
    for k, c in enumerate(P.col):
        col.data[k].color = c
    for poly in me.polygons:
        poly.material_index = P.mat[poly.index]
        for li in poly.loop_indices:
            uvl.data[li].uv = P.uv[me.loops[li].vertex_index]
    for poly in me.polygons:
        poly.use_smooth = True
    ob = bpy.data.objects.new("Dragon", me)
    sc.collection.objects.link(ob)

    # materials (glTF: base colour picture x vertex colour, normal map; the wings are seen from both sides)
    imgs = TX.make(TEXDIR)

    def material(name, col_img, nrm_img, rough, double, emit=None):
        m = bpy.data.materials.new(name)
        m.use_nodes = True
        m.use_backface_culling = not double
        nt = m.node_tree
        bsdf = nt.nodes["Principled BSDF"]
        bsdf.inputs["Roughness"].default_value = rough
        if col_img:
            it = nt.nodes.new("ShaderNodeTexImage")
            it.image = bpy.data.images.load(col_img)
            ca = nt.nodes.new("ShaderNodeVertexColor")
            ca.layer_name = "Col"
            mx = nt.nodes.new("ShaderNodeMix")
            mx.data_type = "RGBA"
            mx.blend_type = "MULTIPLY"
            mx.inputs["Factor"].default_value = 1.0
            nt.links.new(it.outputs["Color"], mx.inputs[6])
            nt.links.new(ca.outputs["Color"], mx.inputs[7])
            nt.links.new(mx.outputs[2], bsdf.inputs["Base Color"])
        if nrm_img:
            nm = nt.nodes.new("ShaderNodeTexImage")
            nm.image = bpy.data.images.load(nrm_img)
            nm.image.colorspace_settings.name = "Non-Color"
            nmap = nt.nodes.new("ShaderNodeNormalMap")
            nt.links.new(nm.outputs["Color"], nmap.inputs["Color"])
            nt.links.new(nmap.outputs["Normal"], bsdf.inputs["Normal"])
        if emit:
            bsdf.inputs["Base Color"].default_value = (*emit, 1)
            bsdf.inputs["Emission Color"].default_value = (*emit, 1)
            bsdf.inputs["Emission Strength"].default_value = 1.5
        return m
    me.materials.append(material("skin", imgs["scales"], imgs["scales_n"], 0.55, False))
    me.materials.append(material("wing", imgs["wing"], imgs["wing_n"], 0.7, True))
    me.materials.append(material("eye", None, None, 0.2, False, emit=(1.0, 0.55, 0.05)))

    # skeleton
    arm_d = bpy.data.armatures.new("skeleton")
    arm = bpy.data.objects.new("skeleton", arm_d)
    sc.collection.objects.link(arm)
    bpy.context.view_layer.objects.active = arm
    bpy.ops.object.mode_set(mode="EDIT")
    eb = {}
    for name, (h, t, parent) in BONES.items():
        b = arm_d.edit_bones.new(name)
        b.head, b.tail = h, t
        if (t - h).length < 1e-4:
            b.tail = h + V((0, 0, 0.05))
        b.roll = 0.0
        eb[name] = b
    for name, (h, t, parent) in BONES.items():
        if parent:
            eb[name].parent = eb[parent]
            eb[name].use_connect = False
    bpy.ops.object.mode_set(mode="OBJECT")

    # weights: at most four bones a vertex
    groups = {n: ob.vertex_groups.new(name=n) for n in BONES}
    for k, w in enumerate(P.w):
        items = sorted(((n, x) for n, x in w.items() if x > 1e-4), key=lambda q: -q[1])[:4] or [("root", 1.0)]
        tot = sum(x for _, x in items)
        for n, x in items:
            groups[n].add([k], x / tot, "REPLACE")
    ob.parent = arm
    mod = ob.modifiers.new("arm", "ARMATURE")
    mod.object = arm
    animate(arm)
    return ob, arm


# ---------------------------------------------------------------- the flight
def periodic(keys, p):
    """Smooth periodic curve through (phase, value) keys, 0 <= p < 1."""
    ks = sorted(keys)
    xs = [k[0] - 1 for k in ks[-2:]] + [k[0] for k in ks] + [k[0] + 1 for k in ks[:2]]
    ys = [k[1] for k in ks[-2:]] + [k[1] for k in ks] + [k[1] for k in ks[:2]]
    for i in range(1, len(xs) - 2):
        if xs[i] <= p <= xs[i + 1]:
            u = (p - xs[i]) / (xs[i + 1] - xs[i])
            p0, p1, p2, p3 = ys[i - 1], ys[i], ys[i + 1], ys[i + 2]
            return 0.5 * ((2 * p1) + (-p0 + p2) * u + (2 * p0 - 5 * p1 + 4 * p2 - p3) * u * u + (-p0 + 3 * p1 - 3 * p2 + p3) * u ** 3)
    return ys[2]


# wings up (degrees above level) through one beat: held high, a fast stroke down, a slow lift
LIFT = [(0.00, 46), (0.16, 47), (0.30, 43), (0.40, 30), (0.47, 0), (0.53, -38), (0.58, -44), (0.66, -32), (0.76, -6), (0.88, 26)]
FOLD = [(0.00, 0.05), (0.20, 0.10), (0.36, 0.32), (0.44, 0.12), (0.52, 0.0), (0.62, 0.05), (0.74, 0.30), (0.86, 0.30), (0.95, 0.12)]
HEAD = [(0.00, -3.0), (0.25, 3.0), (0.42, 14.0), (0.55, 28.0), (0.66, 32.0), (0.78, 15.0), (0.90, -1.0)]
BOB = [(0.00, 0.010), (0.30, 0.0), (0.45, -0.025), (0.60, 0.030), (0.80, 0.025)]


def rot(axis, deg):
    return Quaternion(V(axis), math.radians(deg))


def local(arm, name, q_arm):
    """A rotation given in the armature's axes, as the bone's own rotation."""
    r = arm.data.bones[name].matrix_local.to_quaternion()
    return r.inverted() @ q_arm @ r


def animate(arm):
    pb = arm.pose.bones
    for b in pb:
        b.rotation_mode = "QUATERNION"
    for f in range(0, CYCLE * CYCLES + 1):
        p = (f % CYCLE) / CYCLE
        t = f / FPS
        lift, fold = periodic(LIFT, p), periodic(FOLD, p)
        lag = periodic(LIFT, (p - 0.06) % 1)
        for s, sx in (("l", 1), ("r", -1)):
            pb[f"{s}_shoulder"].rotation_quaternion = local(arm, f"{s}_shoulder", rot((0, 1, 0), -sx * lift) @ rot((0, 0, 1), sx * (8 * fold - 3)))
            pb[f"{s}_forearm"].rotation_quaternion = local(arm, f"{s}_forearm", rot((0, 0, 1), sx * 26 * fold) @ rot((0, 1, 0), sx * 0.12 * (lag - lift)))
            pb[f"{s}_hand"].rotation_quaternion = local(arm, f"{s}_hand", rot((0, 0, 1), sx * 22 * fold) @ rot((0, 1, 0), -sx * 0.18 * (lift - lag)))
            for k, F in enumerate("ABCD"):
                spread = (1 - fold) * (k - 1.5) * -3.0
                for n in range(1, 4):
                    pb[f"{s}_finger{F}_{n:02d}"].rotation_quaternion = local(arm, f"{s}_finger{F}_{n:02d}",
                                                                             rot((0, 0, 1), sx * (spread if n == 1 else 2.0 * fold)) @ rot((0, 1, 0), sx * 0.10 * (lag - lift) * (0.6 + 0.2 * n)))
            for n, k in ((f"{s}_hip", 1.0), (f"{s}_knee", -1.5), (f"{s}_ankle", 2.0)):
                pb[n].rotation_quaternion = local(arm, n, rot((1, 0, 0), k * 4 * math.sin(2 * math.pi * p + 1.2)))
        # the body rises after each downstroke; the neck keeps the head steady; the tail swings in a wave behind
        pb["root"].location = (0, 0, 0)
        pb["pelvis"].location = local_loc(arm, "pelvis", V((0, 0, periodic(BOB, p))))
        h = periodic(HEAD, p)
        pb["pelvis"].rotation_quaternion = local(arm, "pelvis", rot((1, 0, 0), -0.35 * h - 2.0))
        for k, n in enumerate(NK):
            pb[n].rotation_quaternion = local(arm, n, rot((1, 0, 0), -h * 0.30 + 0.6 * math.sin(2 * math.pi * p * 1 - k * 0.3)) @ rot((0, 0, 1), 1.2 * math.sin(2 * math.pi * t / 6.5 - k * 0.25)))
        pb["head"].rotation_quaternion = local(arm, "head", rot((1, 0, 0), h * 0.9))
        for k, n in enumerate(TL):
            amp = 1.4 + 0.12 * k
            pb[n].rotation_quaternion = local(arm, n, rot((1, 0, 0), 0.8 + amp * math.sin(2 * math.pi * p - 0.9 - k * 0.32)) @ rot((0, 0, 1), (1.0 + 0.12 * k) * math.sin(2 * math.pi * t / 6.5 - k * 0.3)))
        for b in pb:
            b.keyframe_insert("rotation_quaternion", frame=f)
        pb["pelvis"].keyframe_insert("location", frame=f)
    act = arm.animation_data.action
    act.name = "flying"


def local_loc(arm, name, d):
    r = arm.data.bones[name].matrix_local.to_quaternion()
    return r.inverted() @ d


if __name__ == "__main__":
    ob, arm = build()
    bpy.ops.object.select_all(action="DESELECT")
    ob.select_set(True)
    arm.select_set(True)
    bpy.ops.export_scene.gltf(filepath=OUT, export_format="GLB", use_selection=True, export_animations=True, export_skins=True,
                              export_yup=True, export_vertex_color="ACTIVE", export_all_vertex_colors=False, export_frame_range=True,
                              export_force_sampling=True, export_optimize_animation_size=True, export_def_bones=False,
                              export_animation_mode="ACTIONS", export_image_format="WEBP")
    print("wrote", OUT, os.path.getsize(OUT) // 1024, "KB,", len(P.v), "vertices,", len(P.f), "faces,", len(BONES), "bones")
