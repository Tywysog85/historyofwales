"""The site's own 3D dragon (src/static/draig.glb), built from nothing in code with Blender (bpy), so it belongs to
History of Wales and nobody else. The old model's maker and licence could not be found (17 November 2026), and Ifan
gave a picture of the dragon he wanted: the red dragon of the flag as a living beast, crimson and scaled, with tan
horns, a frill of red spikes, fangs, an arrow-tipped tongue and tail, plated belly, four clawed legs and ribbed wings.

Everything is made here. The body is one long tube from the back of the skull to the end of the tail, laid round a
spline with a cross-section that changes along it (an S of a neck, a deep chest, a tapering tail), with a ring every
2 cm so that the belly plates come out even. The head is two more tubes (skull and lower jaw, the mouth open), with
eyes, horns, frill, teeth, beard and tongue added and then the whole head grown about the back of the skull. Legs,
wing arms and fingers are tubes; horns, teeth, claws and spikes are cones; the fins down the back and the two
arrowheads are flat blades; the wing membranes are curved patches stretched between the fingers with a scalloped
trailing edge. The scales and the leathery, veined wing skin are pictures drawn with numpy (tools/dragon/textures.py);
the red itself is kept on the vertices. Faces are wound anticlockwise seen from outside (get this wrong and the
browser draws the inside of every tube). The skeleton is placed along the same lines, every vertex is weighted to
the bones by where it sits along its tube, and the flying animation (13 seconds, four wingbeats: wings held high, a
fast stroke down, a slow lift, the neck lifting, the tail swinging, the jaw working) is keyed bone by bone.

The bones the site looks for keep their names: spine_05 (the chest, where the model is centred), neck_09 and head
(the line the fire leaves along) and jaw_02 (the mouth). The model faces +Z in glTF (-Y in Blender), up is +Y.
Materials: skin and wing (pictures x vertex colour), eye (glows), plain (vertex colour only: claws, teeth, horns,
tongue, belly plates). tools/dragon3d.src.js and tools/render_dragons.src.js know these names.

    python3.11 -m venv /tmp/bvenv && /tmp/bvenv/bin/pip install bpy numpy pillow
    /tmp/bvenv/bin/python tools/dragon/make_dragon.py out.glb      # then squeeze it, see SKILLS.md
    DRAGON_QUICK=1 ...                                              # one wingbeat only, for a quick look (10 seconds)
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
FPS, CYCLE, CYCLES = 24, 78, (1 if os.environ.get("DRAGON_QUICK") else 4)         # 78 frames a wingbeat (3.25 s), four of them: 13 s, like the old one
V = Vector
UVT = 0.62                             # how much skin one copy of the scale picture covers (13 scales across)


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
        for k, fc in enumerate(faces):
            self.f.append(tuple(o + i for i in fc))
            self.mat.append(mat[k] if isinstance(mat, list) else mat)


SKIN, WING, EYE, PLAIN = 0, 1, 2, 3     # PLAIN: no picture, only the colours on the vertices (claws, teeth, horns, belly plates)
P = Part()


class Skin:
    """A tube that has been made: pt(i, a) is the point on its surface at ring i and angle a (0 = top)."""

    def __init__(self, c, T, S, U, rx, rz, shape):
        self.c, self.T, self.S, self.U, self.rx, self.rz, self.shape = c, T, S, U, rx, rz, shape

    def pt(self, i, a, out=0.0):
        i = int(max(0, min(len(self.c) - 1, round(i))))
        dx, dz = math.sin(a), math.cos(a)
        if self.shape:
            dx, dz = self.shape(i, a, dx, dz)
        return self.c[i] + self.S[i] * dx * (self.rx[i] + out) + self.U[i] * dz * (self.rz[i] + out)


def tube(centre, rx, rz, ring=20, cols=None, weights=None, shape=None, cap0=True, cap1=True, up=(0, 0, 1), uvscale=1.0, mat=SKIN, vstart=0.0, matf=None):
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
            uvs.append((j / ring * uvscale * max(0.15, circ) / UVT, (vstart + seg[i]) / UVT * uvscale))
            cl.append(cols(i, a) if cols else (1, 1, 1, 1))
            ws.append(weights(i) if weights else {})
    faces, fm = [], []
    W = ring + 1
    for i in range(n - 1):
        for j in range(ring):
            a, b, c, d = i * W + j, i * W + j + 1, (i + 1) * W + j + 1, (i + 1) * W + j
            faces.append((a, b, c, d))          # anticlockwise seen from outside
            fm.append(matf(i, j) if matf else mat)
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
            extra.append((b, a, k) if end == 0 else (a, b, k))
            fm.append(matf(min(end, n - 2), j) if matf else mat)
    P.add(verts, faces + extra, uvs, cl, ws, fm)
    return Skin(np.asarray(centre), T, S, U, rx, rz, shape)


def cone(base, tip, r, cols, weights, ring=8, bend=None, mat=SKIN, flat=1.0, up=None, curve=0.18):
    """A horn, spine, tooth or claw: a cone from base to tip, optionally bent towards bend (a direction)."""
    base, tip = np.array(base, float), np.array(tip, float)
    mid = (base + tip) / 2 + (np.array(bend) * np.linalg.norm(tip - base) * curve if bend is not None else 0)
    c = catmull([tuple(base), tuple(mid), tuple(tip)], 7)
    rr = [r * (1 - k / 6) ** 1.1 + 0.0015 for k in range(7)]
    axis = tip - base
    if up is None:
        up = np.cross(axis, [1, 0, 0]) if abs(axis[0]) < 0.9 * np.linalg.norm(axis) else np.cross(axis, [0, 1, 0])
    rr = np.array(rr)
    tube(c, rr * flat, rr, ring=ring, cols=lambda i, a: cols(i / 6), weights=lambda i: weights, cap0=False, up=tuple(up), uvscale=0.6, mat=mat)


def unit(v):
    v = np.array(v, float)
    return v / (np.linalg.norm(v) or 1.0)


def blade(base, axis, wdir, H, T, cols, weights, sweep=0.0, bend=0.0, p=1.0, closed=False, mat=SKIN, NT=4, NW=2, uvs=0.6):
    """A flat pointed fin: the spines down the back, the arrow at the end of the tail and of the tongue. It runs from
    base along axis (whose length is the fin's), is 2 x H wide at its foot along wdir and T thick in the middle.
    sweep pulls the two corners of the foot back to make the barbs of an arrowhead; bend hooks the point over."""
    base, axis, wdir = np.array(base, float), np.array(axis, float), unit(wdir)
    L = np.linalg.norm(axis)
    nrm = unit(np.cross(axis, wdir))
    for side in (1, -1):
        verts, uvl, cl, ws = [], [], [], []
        for i in range(NT + 1):
            t = i / NT
            for j in range(2 * NW + 1):
                w = (j - NW) / NW
                th = T * (1 - w * w) * (1 - t) ** 0.6 * (min(1.0, t / 0.2) if closed else 1.0)
                pos = base + axis * (t - sweep * abs(w) ** 1.5 * (1 - t)) + wdir * (w * H * (1 - t) ** p + bend * L * t * t) + nrm * side * th
                verts.append(pos)
                uvl.append(((w * 0.5 + 0.5) * 2 * H / UVT * uvs, t * L / UVT * uvs))
                cl.append(cols(t, w))
                ws.append(weights)
        faces = []
        Wd = 2 * NW + 1
        for i in range(NT):
            for j in range(2 * NW):
                a = i * Wd + j
                q = (a, a + 1, a + Wd + 1, a + Wd)
                faces.append(q[::-1] if side > 0 else q)
        P.add(verts, faces, uvl, cl, ws, mat)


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


def mix(a, b, t):
    t = max(0.0, min(1.0, t))
    return a * (1 - t) + b * t


def clamp(t):
    return max(0.0, min(1.0, t))


# ---------------------------------------------------------------- colours (as the screen shows them: the site adds no tint)
# The scale picture carries the red itself, so on the scaled skin the colour on a vertex only shades it:
RED = np.array([1.0, 1.0, 1.0])             # the scales as they are
DARK = np.array([0.42, 0.36, 0.36])         # shaded: along the spine, and in the folds
CRIMSON = np.array([0.42, 0.012, 0.014])    # the same red where there is no picture (the plain material)
MAROON = np.array([0.20, 0.006, 0.008])     # and its shadow
BELLY = np.array([0.74, 0.070, 0.028])      # the plates down the throat and belly: an orange red
HORN = np.array([0.36, 0.13, 0.06])         # the two tan horns
IVORY = np.array([0.85, 0.74, 0.52])        # teeth, and the tips of horns and claws
CLAW = np.array([0.035, 0.022, 0.015])      # claws: nearly black
MOUTH = np.array([0.15, 0.012, 0.016])
TONGUE = np.array([0.40, 0.018, 0.028])

# ---------------------------------------------------------------- the body: back of the skull to the end of the tail
#            y      z     half-width  half-height    (the neck stands up in an S from the chest and carries the head high)
BODY = [(-1.40, 0.795, 0.145, 0.155), (-1.30, 0.805, 0.168, 0.185), (-1.20, 0.800, 0.180, 0.202), (-1.10, 0.750, 0.188, 0.212),
        (-1.02, 0.640, 0.196, 0.222), (-0.96, 0.480, 0.204, 0.232), (-0.90, 0.300, 0.214, 0.244), (-0.80, 0.140, 0.226, 0.258),
        (-0.66, 0.035, 0.242, 0.276),
        (-0.48, -0.005, 0.268, 0.310), (-0.28, -0.010, 0.284, 0.322), (-0.08, 0.000, 0.272, 0.298), (0.10, 0.010, 0.250, 0.266),
        (0.28, 0.020, 0.228, 0.232), (0.50, 0.025, 0.200, 0.196), (0.78, 0.025, 0.180, 0.176), (1.16, 0.020, 0.154, 0.150),
        (1.62, 0.012, 0.126, 0.122), (2.16, 0.006, 0.100, 0.097), (2.70, 0.003, 0.076, 0.074), (3.16, 0.0, 0.058, 0.057),
        (3.50, 0.0, 0.044, 0.044)]
TAIL_END = 3.50
_d = catmull([(0, y, z, rx, rz) for y, z, rx, rz in BODY], 3000)
_arc = np.r_[0, np.cumsum(np.linalg.norm(np.diff(_d[:, :3], axis=0), axis=1))]
DS = 0.02                                   # a ring every 2 cm along the body, so that the belly plates come out even
_s = np.arange(0, _arc[-1], DS)
_b = np.array([[np.interp(s, _arc, _d[:, k]) for k in range(5)] for s in _s])
NB = len(_b)
BODYC, BRX, BRZ = _b[:, :3], _b[:, 3], _b[:, 4]
RING = 28
PLATE = 7                                   # rings to a belly plate


def cz(y):
    return float(np.interp(y, BODYC[:, 1], BODYC[:, 2]))


def bi(y):
    return int(np.argmin(np.abs(BODYC[:, 1] - y)))


# the head sits at the end of the neck, its nose a little down
PITCH = math.radians(6)
HB = np.array([0, -1.30, 0.805])                                      # the back of the skull, where the head turns
HF = np.array([0, -math.cos(PITCH), -math.sin(PITCH)])                # forwards along the snout
HU = np.array([0, -math.sin(PITCH), math.cos(PITCH)])                 # up through the crown
HX = np.array([1.0, 0, 0])


def hp(a, b=0.0, c=0.0):
    """A point in the head: a forwards from the back of the skull, b up, c to the dragon's left."""
    return HB + HF * a + HU * b + HX * c


JAW = math.radians(22)                                                # the mouth hangs open
JH = hp(0.10, -0.100)                                                 # the hinge of the jaw
JF = HF * math.cos(JAW) - HU * math.sin(JAW)
JU = HU * math.cos(JAW) + HF * math.sin(JAW)


def jp(a, b=0.0, c=0.0):
    return JH + JF * a + JU * b + HX * c


# bones along the body. The site looks for spine_05, neck_09, head and jaw_02 by name: the fire leaves along the line
# from neck_09 to head, so the last two neck bones lie along the line of the snout.
bone("root", (0, 0, 0), (0, 0, 0.3))
bone("pelvis", (0, 0.16, cz(0.16)), (0, 0.04, cz(0.04)), "root")
SP = chain("spine_", [(0, y, cz(y)) for y in (0.04, -0.10, -0.22, -0.34, -0.48, -0.62)], "pelvis")
_n0, _n1 = bi(-0.62), bi(-1.12)              # eight joints evenly up the neck (by length, since it stands nearly upright)
_nk = [tuple(BODYC[int(round(_n0 + (_n1 - _n0) * k / 7))]) for k in range(8)] + [tuple(HB - HF * 0.14), tuple(HB - HF * 0.07), tuple(HB)]
NK = chain("neck_", _nk, SP[-1])
bone("head", HB, hp(0.35), NK[-1])
bone("jaw_01", JH, jp(0.50), "head")                                  # the lower jaw
bone("jaw_02", hp(0.58, -0.14), hp(0.66, -0.14), "head")              # the mouth: the fire comes out here
_tail_y = [0.16 + (TAIL_END - 0.16) * (k / 18) ** 1.1 for k in range(19)]
TL = chain("tail_", [(0, y, cz(y)) for y in _tail_y], "pelvis")

_axis = [("head", HB[1] - 0.04)] + [(n, (BONES[n][0].y + BONES[n][1].y) / 2) for n in reversed(NK)] + \
        [(n, (BONES[n][0].y + BONES[n][1].y) / 2) for n in reversed(SP)] + [("pelvis", 0.10)] + \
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


def _plates(i):
    """How far through its belly plate ring i is (0 at the front edge, nearly 1 at the free back edge), and how
    strongly the plates show there (they fade out down the tail)."""
    y = BODYC[i, 1]
    return (i % PLATE) / PLATE, clamp((TAIL_END - 0.4 - y) / 1.2)


def body_col(i, a):
    up = math.cos(a)
    y = BODYC[i, 1]
    c = mix(RED, DARK, (up - 0.35) / 0.65 * 0.75)
    c = c * (1 + 0.09 * math.sin(y * 8.3 + 1.3) * math.sin(a * 3 + y * 3.7) + 0.05 * math.sin(y * 21 + a * 5))
    c = mix(c, c * np.array([1.0, 1.25, 0.95]), clamp((-up - 0.30) / 0.30) * 0.6)      # warmer towards the belly
    ph, k = _plates(i)
    if up < -0.60:                                  # the belly: plates (no scale picture there), fading into the tail
        pc = BELLY * (0.62 + 0.42 * ph) * (0.62 if ph == 0 else 1.0)
        c = mix(CRIMSON, pc, k) if BODYC[i, 1] < TAIL_END - 0.4 else RED * 0.9
    return (*c, 1.0)


def _bump(y, aa, y0, sy, a0, sa):
    return math.exp(-((y - y0) / sy) ** 2) * math.exp(-((aa - a0) / sa) ** 2)


def body_shape(i, a, dx, dz):
    y = BODYC[i, 1]
    aa = abs((a + math.pi) % (2 * math.pi) - math.pi)   # angle from the top of the back, 0..pi
    if dz < 0:
        dz *= 0.92                                  # a flatter belly
    dz += 0.08 * max(0.0, math.cos(a)) ** 10        # a ridge along the back
    ph, k = _plates(i)
    g = 1 + 0.11 * ph * k * clamp((-math.cos(a) - 0.50) / 0.15)   # each plate lifts towards its back edge
    # the muscles under the skin: the shoulders that drive the wings, the chest, the haunches, and a hint of ribs between
    g += 0.13 * _bump(y, aa, -0.42, 0.18, 0.80, 0.40) + 0.08 * _bump(y, aa, -0.52, 0.17, 2.15, 0.34) + 0.12 * _bump(y, aa, 0.20, 0.19, 1.50, 0.46)
    g += 0.013 * math.sin((y + 0.22) * 58) * clamp((y + 0.26) / 0.05) * clamp((0.10 - y) / 0.05) * math.exp(-((aa - 1.65) / 0.45) ** 2)
    g -= 0.035 * _bump(y, aa, -0.16, 0.10, 1.25, 0.40)            # the hollow behind the shoulder
    return dx * g, dz * g


BODYS = tube(BODYC, BRX, BRZ, ring=RING, cols=body_col, weights=lambda i: body_w(BODYC[i, 1]), shape=body_shape,
             matf=lambda i, j: PLAIN if 10 <= j < 18 and BODYC[i, 1] < TAIL_END - 0.4 else SKIN)


def surf(y, a, out=0.0):
    """The point on the body's skin at y and angle a (0 = top, + towards the dragon's left), pushed out a little."""
    return BODYS.pt(bi(y), a, out)


# ---------------------------------------------------------------- the head
_h0 = len(P.v)                 # everything from here to the fins on the skull is the head, and is made bigger together below
#          forwards  up   half-width half-height
HEADT = [(-0.09, 0.000, 0.112, 0.120), (0.00, 0.012, 0.146, 0.150), (0.10, 0.026, 0.168, 0.164), (0.20, 0.034, 0.160, 0.158),
         (0.30, 0.028, 0.134, 0.138), (0.42, 0.014, 0.114, 0.120), (0.53, 0.004, 0.106, 0.110), (0.605, -0.010, 0.088, 0.086),
         (0.655, -0.034, 0.044, 0.040)]
NH = 46
_h = catmull(HEADT, NH)
HA = _h[:, 0]
HEADC = np.array([hp(a, b) for a, b in _h[:, :2]])
HR = 24


def hi(a):
    return int(np.argmin(np.abs(HA - a)))


def head_shape(i, a, dx, dz):
    ha, s = HA[i], abs(math.sin(a))
    if dz < 0 and ha > 0.06:
        dz *= mix(1.0, 0.50, (ha - 0.06) / 0.08)                       # the roof of the mouth is flat
        dx *= 1.05                                                      # and the lip stands out a little
    aa = abs((a + math.pi) % (2 * math.pi) - math.pi)                   # angle from the top, 0..pi
    brow = math.exp(-((aa - 0.80) / 0.28) ** 2) * math.exp(-((ha - 0.235) / 0.075) ** 2)
    nose = math.exp(-((aa - 0.62) / 0.30) ** 2) * math.exp(-((ha - 0.555) / 0.035) ** 2)
    cheek = math.exp(-((aa - 1.45) / 0.35) ** 2) * math.exp(-((ha - 0.07) / 0.09) ** 2)
    g = 1 + 0.26 * brow + 0.20 * nose + 0.10 * cheek
    dz += 0.10 * max(0.0, math.cos(a)) ** 8 * clamp((ha - 0.25) / 0.1)   # a ridge down the nose
    return dx * g, dz * g


def head_col(i, a):
    ha, up = HA[i], math.cos(a)
    aa = abs((a + math.pi) % (2 * math.pi) - math.pi)
    c = mix(RED, DARK, (up - 0.3) / 0.7 * 0.5)
    c = c * (1 - 0.45 * math.exp(-((aa - 1.08) / 0.16) ** 2) * math.exp(-((ha - 0.235) / 0.05) ** 2))       # the eye sockets
    c = c * (1 - 0.85 * math.exp(-((aa - 0.72) / 0.13) ** 2) * math.exp(-((ha - 0.585) / 0.016) ** 2))      # the nostrils
    if ha > 0.06:
        c = mix(c, MOUTH, (-up - 0.30) / 0.12)                           # inside the mouth
    return (*c, 1.0)


HEADS = tube(HEADC, _h[:, 2], _h[:, 3], ring=HR, cols=head_col, weights=lambda i: {"head": 1.0}, shape=head_shape, up=tuple(HU),
             matf=lambda i, j: PLAIN if 8 <= j < 16 and HA[i] > 0.08 else SKIN)


def hs(a, ang, sx, out=0.0):
    """A point on the head's skin: a forwards, ang round from the crown, on the dragon's left (sx = 1) or right."""
    return HEADS.pt(hi(a), -sx * ang, out)


# the lower jaw
JAWT = [(-0.05, 0.000, 0.120, 0.064), (0.06, -0.012, 0.142, 0.086), (0.20, -0.012, 0.118, 0.074), (0.34, -0.006, 0.094, 0.062),
        (0.45, 0.000, 0.078, 0.052), (0.515, 0.012, 0.044, 0.030)]
NJ = 30
_j = catmull(JAWT, NJ)
JA = _j[:, 0]
JAWC = np.array([jp(a, b) for a, b in _j[:, :2]])


def jaw_shape(i, a, dx, dz):
    if dz > 0:
        dz *= 0.30                                                      # the floor of the mouth is flat
    return dx, dz


def jaw_col(i, a):
    up = math.cos(a)
    c = RED * 0.94
    c = mix(c, MOUTH, (up - 0.30) / 0.12)
    return (*c, 1.0)


def jaw_w(i):
    t = JA[i]
    return {"head": 0.5, "jaw_01": 0.5} if t < 0.0 else {"jaw_01": 1.0}


JAWS = tube(JAWC, _j[:, 2], _j[:, 3], ring=HR, cols=jaw_col, weights=jaw_w, shape=jaw_shape, up=tuple(JU),
            matf=lambda i, j: PLAIN if (j < 4 or j >= 20) else SKIN)


def js(a, ang, sx, out=0.0):
    return JAWS.pt(int(np.argmin(np.abs(JA - a))), -sx * ang, out)


_ivory = lambda t: (*mix(IVORY * 0.8, IVORY, t), 1.0)                  # noqa: E731
_horn = lambda t: (*(mix(HORN * 0.8, IVORY * 0.8, t ** 2.2) * (0.86 + 0.14 * math.cos(t * 44))), 1.0)   # noqa: E731  ringed
_spike = lambda t: (*mix(DARK * 1.3, RED * 1.15, t ** 0.7), 1.0)       # noqa: E731
HW, JW = {"head": 1.0}, {"jaw_01": 1.0}

for sx in (1, -1):
    X = HX * sx
    # eyes: a glowing amber ball under the brow, with a dark slit
    e = hs(0.235, 1.10, sx, -0.012)
    out = unit(e - hp(0.235, 0.02))
    tube(np.array([e + HF * k * 0.0065 for k in range(-3, 4)]), np.array([0.021 * math.sqrt(max(0.02, 1 - (k / 3.1) ** 2)) for k in range(-3, 4)]),
         np.array([0.019 * math.sqrt(max(0.02, 1 - (k / 3.1) ** 2)) for k in range(-3, 4)]), ring=10, cols=lambda i, a: (1.0, 0.50, 0.03, 1.0),
         weights=lambda i: HW, mat=EYE, up=tuple(HU))
    vu = unit(HU - out * np.dot(HU, out))
    tube(np.array([e + (out * math.cos(q) + vu * math.sin(q)) * 0.0212 for q in np.linspace(-0.62, 0.62, 7)]),
         np.array([0.0052 * math.sqrt(max(0.03, 1 - (k / 3.2) ** 2)) for k in range(-3, 4)]), np.array([0.003] * 7), ring=6,
         cols=lambda i, a: (0.01, 0.005, 0.0, 1.0), weights=lambda i: HW, mat=PLAIN, up=tuple(out))
    # the two tan horns, sweeping back and up from the crown
    b = hs(0.035, 0.52, sx, -0.02)
    cone(b, b - HF * 0.40 + HU * 0.24 + X * 0.10, 0.046, _horn, HW, ring=10, bend=tuple(HU), mat=PLAIN, curve=0.14)
    # the frill: long red spikes fanning back from the crown, the cheek and the corner of the jaw
    for a, ang, d, ln, r in ((-0.01, 0.98, (-1.0, 0.42, 0.34), 0.40, 0.036), (0.02, 1.32, (-1.0, 0.16, 0.52), 0.46, 0.040),
                             (0.03, 1.66, (-1.0, -0.10, 0.58), 0.42, 0.038), (0.04, 2.00, (-1.0, -0.34, 0.52), 0.32, 0.032),
                             (0.11, 1.12, (-1.0, 0.30, 0.50), 0.22, 0.024), (0.12, 1.50, (-1.0, 0.02, 0.62), 0.22, 0.024),
                             (0.13, 1.85, (-1.0, -0.22, 0.60), 0.18, 0.022), (0.17, 0.62, (-1.0, 0.50, 0.25), 0.15, 0.021)):
        b = hs(a, ang, sx, -0.015)
        d = unit(HF * d[0] + HU * d[1] + X * d[2])
        cone(b, b + d * ln, r * 1.3, _spike, HW, ring=8, bend=tuple(HU * 0.6 - X * 0.3), flat=0.45, up=tuple(HU))
    for q, ln in ((-34, 0.30), (-20, 0.40), (-6, 0.47), (8, 0.48), (22, 0.44), (36, 0.36)):      # the fan behind the cheek
        q = math.radians(q)
        b = hs(0.035, 1.57 - q * 1.5, sx, -0.03)
        d = unit(-HF * math.cos(q) + HU * math.sin(q) + X * 0.30)
        blade(b, d * ln, HU * math.cos(q) + HF * math.sin(q), 0.085, 0.014, lambda t, w: _spike(t), HW, bend=0.25, p=0.85, NT=6, NW=2)
    for a, ang, ln in ((0.30, 0.40, 0.09), (0.24, 0.32, 0.11), (0.16, 0.30, 0.13), (0.09, 0.30, 0.15), (0.28, 0.85, 0.08), (0.10, 0.78, 0.14)):
        b = hs(a, ang, sx, -0.012)                                        # rows of spikes over the crown
        cone(b, b + unit(-HF + HU * 0.30 + X * 0.15) * ln, 0.020, _spike, HW, ring=7, flat=0.6, up=tuple(HU), bend=tuple(HU), curve=0.12)
    for a, ang, ln in ((0.00, 2.05, 0.25), (0.07, 2.25, 0.18)):          # from the corner of the jaw
        b = js(a, ang, sx, -0.012)
        cone(b, b + unit(-JF - JU * 0.42 + X * 0.48) * ln, 0.028, _spike, JW, ring=8, bend=tuple(JU * 0.5), flat=0.55, up=tuple(JU))
    # a small spike over each eye and one beside each nostril
    b = hs(0.20, 0.72, sx, -0.01)
    cone(b, b + unit(-HF + HU * 0.55 + X * 0.3) * 0.10, 0.017, _spike, HW, ring=7)
    # teeth: a row along each jaw, with long fangs at the front
    for k in range(9):
        a = 0.275 + k * 0.042
        ln = (0.034, 0.044)[k % 2] if k < 7 else (0.082, 0.050)[k - 7]
        b = hs(a, math.pi / 2 + 0.62, sx, -0.006)
        cone(b, b - HU * ln + HF * ln * 0.12 + X * 0.004, 0.0075 + ln * 0.14, _ivory, HW, ring=6, mat=PLAIN, bend=tuple(HF), curve=0.08)
    for k in range(8):
        a = 0.15 + k * 0.047
        ln = (0.030, 0.040)[k % 2] if k < 7 else 0.072
        b = js(a, math.pi / 2 - 0.62, sx, -0.006)
        cone(b, b + JU * ln + X * 0.004, 0.007 + ln * 0.14, _ivory, JW, ring=6, mat=PLAIN, bend=tuple(JF), curve=0.08)
    # the beard: spikes under the chin
    for a, ln in ((0.20, 0.10), (0.30, 0.12), (0.40, 0.10), (0.47, 0.075)):
        b = js(a, math.pi - 0.45, sx, -0.008)
        cone(b, b + unit(-JU - JF * 0.55 + X * 0.12) * ln, 0.016, _spike, JW, ring=7, flat=0.6, up=tuple(JF))

# the tongue: long and thin, lying in the jaw and out past the teeth, with an arrow at its tip
_tp = [jp(0.02, 0.040), jp(0.24, 0.044), jp(0.44, 0.050), jp(0.58, 0.070), jp(0.70, 0.106)]
_tc = catmull([tuple(p) for p in _tp], 22)
_tr = np.interp(np.linspace(0, 1, 22), [0, 0.5, 0.85, 1], [0.034, 0.026, 0.016, 0.010])
tube(_tc, _tr * 1.5, _tr * 0.6, ring=8, cols=lambda i, a: (*TONGUE, 1.0), weights=lambda i: JW, up=tuple(JU), mat=PLAIN, cap1=False)
_td = unit(_tc[-1] - _tc[-3])
blade(_tc[-1] - _td * 0.004, _td * 0.115, np.cross(_td, HX), 0.040, 0.007, lambda t, w: (*TONGUE * (1 - 0.3 * abs(w)), 1.0), JW,
      sweep=0.42, closed=True, p=0.9, mat=PLAIN, NT=5, NW=3)

# ---------------------------------------------------------------- the fins down the crest, the neck, the back and the tail
for a, ln in ((0.22, 0.085), (0.12, 0.125), (0.02, 0.15)):               # on the skull
    b = hs(a, 0.0, 1, -0.02)
    blade(b, unit(HU - HF * 0.8) * ln, -HF, 0.036, 0.012, lambda t, w: _spike(t), HW, bend=0.25)
HS = 1.25                      # the head, a little bigger than it was drawn: grown about the back of the skull
for _k in range(_h0, len(P.v)):
    P.v[_k] = tuple(HB + (np.array(P.v[_k]) - HB) * HS)
for _n in ("head", "jaw_01", "jaw_02"):
    _hd, _tl, _pa = BONES[_n]
    BONES[_n] = (V(HB + (np.array(_hd) - HB) * HS), V(HB + (np.array(_tl) - HB) * HS), _pa)
_i = bi(-1.30)
while _i < NB - 6:
    y = BODYC[_i, 1]
    neck = y < -0.72
    step = 5 if neck else (4 if y < 0.4 else (5 if y < 2.2 else 6))
    h = (min(0.07 + 1.1 * BRZ[_i], 0.30) if neck else min(0.03 + 0.85 * BRZ[_i], 0.15)) * (0.9 if (_i // step) % 2 else 1.0)
    b = BODYS.pt(_i, 0.0, -0.03)
    blade(b, unit(BODYS.U[_i] + BODYS.T[_i] * (0.85 if neck else 0.45)) * h * 1.2, BODYS.T[_i], (1.25 if neck else 0.80) * step * DS,
          0.012 + 0.07 * h, lambda t, w: _spike(t), body_w(y), bend=0.42 if neck else 0.30, p=0.85 if neck else 1.25)
    _i += step
# the arrow at the end of the tail
blade((0, TAIL_END - 0.05, 0), (0, 0.82, 0), (0, 0, 1), 0.31, 0.045, lambda t, w: (*mix(RED, DARK, abs(w) ** 2 * 0.7 + 0.25 * t), 1.0), {TL[-1]: 1.0},
      sweep=0.40, closed=True, p=0.85, NT=8, NW=4)


# ---------------------------------------------------------------- four legs, tucked up for flight
def leg(s, sx, kind, pts, rads, parent, toe_dir, toe_up):
    """A leg through four points (hip, knee, ankle, foot) with three bones, four clawed toes and fins behind the joint."""
    pts = [np.array((p[0] * sx, p[1], p[2])) for p in pts]
    toe_dir = np.array((toe_dir[0] * sx, toe_dir[1], toe_dir[2]))
    toe_up = np.array((toe_up[0] * sx, toe_up[1], toe_up[2]))
    names = [f"{s}_{kind}_{k:02d}" for k in (1, 2, 3)]
    for k in range(3):
        bone(names[k], pts[k], pts[k + 1], parent if k == 0 else names[k - 1])
    N = 42
    c = catmull([tuple(p) for p in pts], N)
    rr = np.interp(np.linspace(0, 1, N), [0, 0.18, 1 / 3, 0.5, 2 / 3, 0.85, 1], rads) * 1.15
    rr[:4] *= np.array([0.60, 0.82, 0.93, 0.98])

    def lw(i):
        t = i / (N - 1) * 3
        k = min(int(t), 2)
        u = t - k
        if k == 0 and u < 0.3:
            return {parent: 0.55 * (0.3 - u) / 0.3, names[0]: 1 - 0.55 * (0.3 - u) / 0.3}
        if k > 0 and u < 0.15:
            return {names[k - 1]: 0.5 - u / 0.3, names[k]: 0.5 + u / 0.3}
        if k < 2 and u > 0.85:
            return {names[k]: 0.5 + (1 - u) / 0.3, names[k + 1]: 0.5 - (1 - u) / 0.3}
        return {names[k]: 1.0}
    tube(c, rr * 0.84, rr * 1.16, ring=14, cols=lambda i, a: (*mix(RED, DARK, 0.35 * abs(math.sin(a * 0.5 + 0.4)) ** 3), 1.0), weights=lw,
         up=(0, -1, 0), uvscale=0.9)
    FW = {names[2]: 1.0}
    end = pts[3]
    fd = unit(toe_dir)
    fu = unit(toe_up - fd * np.dot(toe_up, fd))
    fs = np.cross(fd, fu)
    claw = lambda t: (*mix(CLAW, IVORY * 0.55, t ** 2.5), 1.0)   # noqa: E731
    for ang, ln in ((-0.55, 0.165), (0.0, 0.19), (0.55, 0.165), (math.pi - 0.5 * sx, 0.10)):
        d = fd * math.cos(ang) + fs * math.sin(ang)
        p0, p1, p2 = end - d * 0.035, end + d * ln * 0.5 + fu * 0.022, end + d * ln - fu * 0.004
        tc = catmull([tuple(p0), tuple(p1), tuple(p2)], 8)
        tr = np.array([0.056, 0.060, 0.056, 0.050, 0.052, 0.048, 0.042, 0.038])     # knuckles
        tube(tc, tr, tr * 0.9, ring=9, cols=lambda i, a: (*RED * 0.95, 1.0), weights=lambda i: FW, up=tuple(fu), uvscale=0.9, cap1=True)
        cone(p2 - d * 0.018, p2 + d * 0.155 - fu * 0.115, 0.045, claw, FW, ring=8, bend=tuple(fu + d * 0.5), mat=PLAIN, curve=0.30, up=tuple(fu))
    # fins behind the joint
    apex = unit(pts[2] - (pts[1] + pts[3]) / 2)
    for t, ln in ((0.56, 0.12), (0.64, 0.19), (0.72, 0.15), (0.80, 0.10)):
        i = int(t * (N - 1))
        cone(c[i] + apex * rr[i] * 0.6, c[i] + apex * (rr[i] + ln) + unit(pts[1] - pts[2]) * ln * 0.3, 0.034, _spike, lw(i), ring=7, flat=0.4,
             up=tuple(unit(pts[2] - pts[1])))
    return names


LEGS = {}
for sx, s in ((1, "l"), (-1, "r")):
    # forelegs: the upper arm back along the chest, the forearm forwards, the paw hanging with its claws spread
    LEGS[s + "f"] = leg(s, sx, "fore", [(0.13, -0.60, -0.10), (0.265, -0.34, -0.40), (0.26, -0.64, -0.56), (0.25, -0.76, -0.64)],
                        [0.110, 0.122, 0.086, 0.084, 0.056, 0.050, 0.056], SP[4], (0.0, -0.75, -0.65), (0, -0.65, 0.75))
    # hind legs: the thigh forwards and down, the shin trailing back, the toes pointing behind
    LEGS[s + "h"] = leg(s, sx, "hind", [(0.10, 0.32, -0.03), (0.27, 0.06, -0.38), (0.275, 0.46, -0.50), (0.265, 0.68, -0.57)],
                        [0.136, 0.152, 0.104, 0.094, 0.058, 0.052, 0.058], "pelvis", (0.0, 0.88, -0.48), (0, 0.48, 0.88))

# ---------------------------------------------------------------- the wings
FINGERS = "ABCDEFG"
FINGER_TIPS = {"A": (3.75, -0.70, 0.14), "B": (3.82, 0.20, 0.12), "C": (3.42, 1.05, 0.09), "D": (2.78, 1.70, 0.07), "E": (2.08, 2.05, 0.05),
               "F": (1.48, 2.15, 0.04), "G": (0.98, 2.12, 0.03)}
FINGER_BENDS = {"A": (0, -0.12, 0.02), "B": (0, -0.09, 0.03), "C": (0, -0.06, 0.03), "D": (-0.04, -0.04, 0.03), "E": (-0.06, -0.03, 0.02),
                "F": (-0.06, -0.02, 0.02), "G": (-0.05, -0.02, 0.02)}
SHOULDER, ELBOW, WRIST = (0.15, -0.42, 0.22), (0.92, -0.20, 0.32), (1.62, -0.80, 0.32)
HIPWEB = (0.17, 0.62, 0.08)
MEMB0, MEMB1 = np.array([0.21, 0.006, 0.008]), np.array([0.35, 0.015, 0.011])    # the skin of the wing: deep red, glowing orange between the ribs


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
        rr = np.interp(np.linspace(0, 1, 40), [0, 0.05, 0.4, 0.8, 1], [0.046, 0.038, 0.027, 0.014, 0.004])
        _t = np.linspace(0, 1, 40)
        rr = rr * (1 + 0.38 * np.exp(-((_t - 0.38) / 0.028) ** 2) + 0.34 * np.exp(-((_t - 0.72) / 0.028) ** 2))      # the knuckles

        def fw(i, names=names):
            t = i / 39 * 3
            k = min(int(t), 2)
            u = t - k
            if k < 2 and u > 0.75:
                return {names[k]: (1 - u) / 0.25, names[k + 1]: (u - 0.75) / 0.25}
            return {names[k]: 1.0}
        tube(c, rr, rr * 0.85, ring=7, cols=lambda i, a: (*mix(RED * 0.95, DARK * 1.4, i / 39), 1.0), weights=fw, uvscale=0.7)
    # the arm: shoulder, elbow, wrist, with a hooked claw (the thumb) at the wrist
    arm = catmull([tuple(sh), tuple((sh + el) / 2 + np.array([0, 0, 0.03])), tuple(el), tuple((el + wr) / 2 + np.array([0, -0.02, 0.02])), tuple(wr)], 50)
    rr = np.interp(np.linspace(0, 1, 50), [0, 0.20, 0.47, 0.52, 0.64, 1], [0.100, 0.108, 0.064, 0.072, 0.078, 0.050])      # muscle on the upper arm and the forearm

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
    cone(wr, wr + np.array([sx * 0.06, -0.20, 0.03]), 0.030, lambda t: (*mix(RED * 0.7, IVORY * 0.6, t ** 1.5), 1.0), {f"{s}_hand": 1.0}, ring=8,
         bend=(0, -0.2, -1), curve=0.25)
    for F in FINGERS:                              # each rib ends in a small dark claw past the edge of the wing
        c = fingers[F][0]
        d = unit(c[-1] - c[-4])
        cone(c[-1] - d * 0.01, c[-1] + d * 0.11, 0.011, lambda t: (*mix(CRIMSON * 0.6, CLAW * 3, t), 1.0), {fingers[F][1][2]: 1.0}, ring=6, mat=PLAIN)
    for dx, dy, dz, ln in ((0.02, -0.10, 0.10, 0.13), (-0.06, -0.12, 0.05, 0.11)):       # spikes on the wrist
        cone(wr, wr + np.array([sx * dx, dy, dz]) / np.linalg.norm([dx, dy, dz]) * ln, 0.022, _spike, {f"{s}_hand": 1.0}, ring=7)
    for k, ln in ((14, 0.07), (27, 0.055)):       # a small spike at each knuckle of the leading finger
        b = fingers["A"][0][k]
        cone(b, b + np.array([0, -ln, 0.015]), 0.012, _spike, {fingers["A"][1][min(k // 13, 2)]: 1.0}, ring=6)

    # membrane patches between the fingers, and from the last finger to the body
    NU, NV = 13, 8
    order = list(FINGERS)
    LAST = order[-1]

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
        c = mix(MEMB0, MEMB1, math.sin(math.pi * v) ** 0.8 * (0.25 + 0.75 * math.sin(math.pi * min(1.0, u * 1.15)) ** 0.7))
        c = mix(c, MAROON * 1.3, near_bone)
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

    for k in range(len(order) - 1):
        F0, F1 = order[k], order[k + 1]
        t0, t1 = fpt(F0, 1), fpt(F1, 1)
        chord = np.linalg.norm(t1 - t0)
        inward = (wr - (t0 + t1) / 2)
        inward /= np.linalg.norm(inward)

        def pt(u, v, F0=F0, F1=F1, t0=t0, t1=t1, chord=chord, inward=inward):
            a, b = fpt(F0, u), fpt(F1, u)
            p = a * (1 - v) + b * v
            edge = t0 * (1 - v) + t1 * v + inward * chord * 0.36 * math.sin(math.pi * v) ** 0.8
            p = p + (edge - (t0 * (1 - v) + t1 * v)) * u ** 2.2
            p = p + np.array([0, 0, -0.10 * chord]) * math.sin(math.pi * v) * math.sin(math.pi * u * 0.9)
            return p
        grid(pt, lambda u, v, F0=F0, F1=F1: addw((fwts(F0, u), 1 - v), (fwts(F1, u), v)),
             lambda u, v: memb_col(u, v, max(0.0, 1 - min(v, 1 - v) * 9) * 0.5), float(k))
    # last patch: arm on top, the last finger on one side, the flank on the other, a scalloped edge from its tip to the hip
    tipD, hip = fpt(LAST, 1), np.array(mirror(HIPWEB, sx))
    root = sh + np.array([sx * 0.03, 0.06, -0.03])
    armpts = catmull([tuple(wr), tuple(el), tuple(root)], 30)
    flank = catmull([tuple(root), (sx * 0.22, 0.05, 0.10), tuple(hip)], 30)
    inward = (np.array(mirror((0.6, 0.2, 0.15), sx)) - (tipD + hip) / 2)
    inward /= np.linalg.norm(inward)
    chord = np.linalg.norm(hip - tipD)

    def T_(v):
        return armpts[min(int(v * 29 + 0.5), 29)]

    def R_(u):
        return flank[min(int(u * 29 + 0.5), 29)]

    def B_(v):
        return tipD * (1 - v) + hip * v + inward * chord * 0.24 * math.sin(math.pi * v)

    def pt(u, v):
        p = (1 - u) * T_(v) + u * B_(v) + (1 - v) * fpt(LAST, u) + v * R_(u) - (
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
        top, bot = armw(v), addw((fwts(LAST, 1), 1 - v), (body_w(float(hip[1])), v))
        w = addw((top, 1 - u), (bot, u), (fwts(LAST, u), (1 - v) * (1 - u) * 1.5), (flankw(u), v * 0.8))
        e = max(0.0, 1 - v / 0.25)                  # along the last finger the skin moves exactly as that finger does, so no gap opens
        return addw((fwts(LAST, u), e), (w, 1 - e))
    grid(pt, lastw, lambda u, v: memb_col(u, v, max(0.0, 1 - min(v, 1 - v) * 8) * 0.4), float(len(order) - 1))


wing(1, "l")
wing(-1, "r")


# ---------------------------------------------------------------- shadow in the folds
def bake_shadow(rays=28, reach=0.26, strength=0.85):
    """Darkens every vertex by how much of the sky the rest of the dragon hides from it: under the jaw, in the mouth,
    between the fins, behind the legs, in the armpits. From each vertex rays go out over the half of the sky above
    its skin, and each one that meets the dragon within reach adds shadow (more, the nearer it meets). It is worked
    out once here and kept in the colour on the vertex, so it costs the browser nothing. The wing skin neither casts
    nor takes it (it moves too far), and the eyes are left bright."""
    from mathutils.bvhtree import BVHTree
    v = np.array(P.v, float)
    nrm = np.zeros_like(v)
    skip = np.zeros(len(v), bool)
    solid = []
    for f, m in zip(P.f, P.mat):
        n = np.cross(v[f[2]] - v[f[0]], v[f[3]] - v[f[1]]) if len(f) == 4 else np.cross(v[f[1]] - v[f[0]], v[f[2]] - v[f[0]])
        for i in f:
            nrm[i] += n
        if m in (WING, EYE):
            skip[list(f)] = True
        else:
            solid.append(f)
    bvh = BVHTree.FromPolygons([V(q) for q in P.v], solid)
    k = np.arange(rays) + 0.5
    r, th = np.sqrt(k / rays), k * math.pi * (3 - math.sqrt(5))          # spread evenly, more of them near straight up
    dirs = np.stack([r * np.cos(th), r * np.sin(th), np.sqrt(1 - r * r)], 1)
    for i in range(len(v)):
        ln = np.linalg.norm(nrm[i])
        if skip[i] or ln < 1e-12:
            continue
        n = nrm[i] / ln
        t = np.cross(n, (0, 0, 1) if abs(n[2]) < 0.9 else (1, 0, 0))
        t /= np.linalg.norm(t)
        b = np.cross(n, t)
        o = V(v[i] + n * 0.006)
        occ = 0.0
        for d in dirs:
            hit = bvh.ray_cast(o, V(t * d[0] + b * d[1] + n * d[2]), reach)
            if hit[0] is not None:
                occ += 1 - hit[3] / reach
        f = 1 - strength * (occ / rays) ** 0.85
        c = P.col[i]
        P.col[i] = (c[0] * f, c[1] * f, c[2] * f, c[3])


bake_shadow()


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
        if not col_img and not emit:
            ca = nt.nodes.new("ShaderNodeVertexColor")
            ca.layer_name = "Col"
            nt.links.new(ca.outputs["Color"], bsdf.inputs["Base Color"])
        if emit:
            bsdf.inputs["Base Color"].default_value = (*emit, 1)
            bsdf.inputs["Emission Color"].default_value = (*emit, 1)
            bsdf.inputs["Emission Strength"].default_value = 0.7
        return m
    me.materials.append(material("skin", imgs["scales"], imgs["scales_n"], 0.46, False))
    me.materials.append(material("wing", imgs["wing"], imgs["wing_n"], 0.62, True))
    me.materials.append(material("eye", None, None, 0.2, False, emit=(0.9, 0.36, 0.01)))
    me.materials.append(material("plain", None, None, 0.38, False))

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
        slow = 2 * math.pi * t / 6.5              # a slow sway, twice in the whole clip, so that the loop closes
        lift, fold = periodic(LIFT, p), periodic(FOLD, p)
        lag = periodic(LIFT, (p - 0.06) % 1)
        for s, sx in (("l", 1), ("r", -1)):
            pb[f"{s}_shoulder"].rotation_quaternion = local(arm, f"{s}_shoulder", rot((0, 1, 0), -sx * lift) @ rot((0, 0, 1), sx * (8 * fold - 3)))
            pb[f"{s}_forearm"].rotation_quaternion = local(arm, f"{s}_forearm", rot((0, 0, 1), sx * 26 * fold) @ rot((0, 1, 0), sx * 0.12 * (lag - lift)))
            pb[f"{s}_hand"].rotation_quaternion = local(arm, f"{s}_hand", rot((0, 0, 1), sx * 22 * fold) @ rot((0, 1, 0), -sx * 0.18 * (lift - lag)))
            for k, F in enumerate(FINGERS):
                spread = (1 - fold) * (k - (len(FINGERS) - 1) / 2) * -2.6
                for n in range(1, 4):
                    pb[f"{s}_finger{F}_{n:02d}"].rotation_quaternion = local(arm, f"{s}_finger{F}_{n:02d}",
                                                                             rot((0, 0, 1), sx * (spread if n == 1 else 2.0 * fold)) @ rot((0, 1, 0), sx * 0.10 * (lag - lift) * (0.6 + 0.2 * n)))
            # the legs hang and swing a little with each beat; the claws of the forelegs open and close slowly
            w = math.sin(2 * math.pi * p + 1.2)
            for n, k in ((f"{s}_hind_01", 1.0), (f"{s}_hind_02", -1.6), (f"{s}_hind_03", 2.0)):
                pb[n].rotation_quaternion = local(arm, n, rot((1, 0, 0), k * 3.5 * w))
            g = math.sin(slow + (0.0 if sx > 0 else 1.3))
            for n, k in ((f"{s}_fore_01", 1.0), (f"{s}_fore_02", -1.8), (f"{s}_fore_03", 2.4)):
                pb[n].rotation_quaternion = local(arm, n, rot((1, 0, 0), k * (2.5 * w + 3.0 * g)))
        # the body rises after each downstroke and tips its nose up; the neck lifts and then bends back down so that
        # the head stays looking ahead; the tail swings in a wave behind
        pb["root"].location = (0, 0, 0)
        pb["pelvis"].location = local_loc(arm, "pelvis", V((0, 0, periodic(BOB, p))))
        h = periodic(HEAD, p)
        pb["pelvis"].rotation_quaternion = local(arm, "pelvis", rot((1, 0, 0), -0.28 * h - 2.0))
        for k, n in enumerate(NK):
            if k < 5:
                nod = -0.22 * h                     # the lower neck lifts
            elif k < 8:
                nod = 0.42 * h                      # the upper neck curls forward again
            else:
                nod = 0.0                           # the last two stay in line with the head (the fire follows them)
            pb[n].rotation_quaternion = local(arm, n, rot((1, 0, 0), nod + 0.6 * math.sin(2 * math.pi * p - k * 0.3)) @ rot((0, 0, 1), 1.4 * math.sin(slow - k * 0.25)))
        pb["head"].rotation_quaternion = local(arm, "head", rot((1, 0, 0), 1.5 * math.sin(slow + 0.6)) @ rot((0, 0, 1), 2.5 * math.sin(slow - 2.6)))
        pb["jaw_01"].rotation_quaternion = local(arm, "jaw_01", rot((1, 0, 0), 5.0 * math.sin(slow * 2 + 0.5) - 0.12 * h))
        for k, n in enumerate(TL):
            # the tail streams out straight behind (Ifan, 17 November 2026: not curled while flying). Its root bends back
            # against the tip of the body, so that it trails level; a wave runs down it with each wingbeat, and a slower
            # one swings it from side to side, both growing towards the arrow
            level = 0.07 * h + 0.5 if k < 4 else 0.0
            pb[n].rotation_quaternion = local(arm, n, rot((1, 0, 0), level + (1.6 + 0.15 * k) * math.sin(2 * math.pi * p - 0.9 - k * 0.34)) @
                                              rot((0, 0, 1), (1.5 + 0.16 * k) * math.sin(slow - k * 0.3)))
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
