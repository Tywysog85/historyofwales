"""Make the people of the 3D courts: real human bodies (MakeHuman's base mesh, skins, hair, eyes, brows,
lashes, all free to use), dressed in Welsh clothes of the 12th to 14th centuries made here (tunic, gown, cloak,
hood, veil, hose, turnshoes, belt), on a 33-bone skeleton, with movements made here (stand, walk, sit and
eat, talk, work, stand guard, hold a jug, recite).

Run with Blender's Python module (pip install bpy):
    python tools/folk/make_people.py [out.glb] [--preview dir]
Needs the makehuman-data npm package unpacked (MH_DATA, see mh.py).
The result is one GLB with each body's parts as separate skinned meshes and the movements as animations;
tools/folk/folk3d.js puts people together from it in the browser.
"""
import os, sys, math, random
import numpy as np
import bpy, bmesh
from mathutils import Vector, Matrix, Euler, Quaternion

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mh

ARGS = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else sys.argv[1:]
OUT = next((a for a in ARGS if a.endswith(".glb")), "/tmp/claude-0/folk/people.glb")
PREVIEW = ARGS[ARGS.index("--preview") + 1] if "--preview" in ARGS else None
ONLY = ARGS[ARGS.index("--only") + 1].split(",") if "--only" in ARGS else None
TEX = os.path.join(os.path.dirname(OUT), "tex")
os.makedirs(TEX, exist_ok=True)
TWIST_SIGN = float(os.environ.get("TWIST_SIGN", "1"))
D2R = math.pi / 180
SC = 0.1   # MakeHuman decimetres to metres
rnd = random.Random(7)

# ---------------------------------------------------------------- the skeleton
# Our bones, and the MakeHuman bones whose weights each one takes.
SIDES = ("L", "R")
def side_map(stem, mhnames):
    return {f"{stem}.{s}": [f"{n}.{s}" for n in mhnames] for s in SIDES}
BONES = {
    "hips": ["root", "spine05", "pelvis.L", "pelvis.R"],
    "spine": ["spine04", "spine03"],
    "chest": ["spine02", "breast.L", "breast.R"],
    "chest2": ["spine01"],
    "neck": ["neck01", "neck02", "neck03"],
    "head": ["head"],   # and every face bone not given to the jaw
    "jaw": ["jaw", "tongue00", "tongue01", "tongue02", "tongue03", "tongue04", "tongue05.L", "tongue05.R", "tongue06.L", "tongue06.R", "tongue07.L", "tongue07.R", "oris01", "oris03.L", "oris03.R", "oris05", "oris07.L", "oris07.R"],
}
BONES.update(side_map("clavicle", ["clavicle", "shoulder01"]))
BONES.update(side_map("upperarm", ["upperarm01", "upperarm02"]))
BONES.update(side_map("forearm", ["lowerarm01", "lowerarm02"]))
BONES.update(side_map("hand", ["wrist", "metacarpal1", "metacarpal2", "metacarpal3", "metacarpal4"]))
BONES.update(side_map("fingers", ["finger2-1", "finger3-1", "finger4-1", "finger5-1"]))
BONES.update(side_map("fingertips", ["finger2-2", "finger3-2", "finger4-2", "finger5-2", "finger2-3", "finger3-3", "finger4-3", "finger5-3"]))
BONES.update(side_map("thumb", ["finger1-1", "finger1-2", "finger1-3"]))
BONES.update(side_map("thigh", ["upperleg01", "upperleg02"]))
BONES.update(side_map("shin", ["lowerleg01", "lowerleg02"]))
BONES.update(side_map("foot", ["foot"]))
BONES.update(side_map("toes", [f"toe{i}-{j}" for i in range(1, 6) for j in range(1, 4)]))
PARENT = {"hips": None, "spine": "hips", "chest": "spine", "chest2": "chest", "neck": "chest2", "head": "neck", "jaw": "head"}
for s in SIDES:
    PARENT.update({f"clavicle.{s}": "chest2", f"upperarm.{s}": f"clavicle.{s}", f"forearm.{s}": f"upperarm.{s}", f"hand.{s}": f"forearm.{s}",
                   f"fingers.{s}": f"hand.{s}", f"fingertips.{s}": f"fingers.{s}", f"thumb.{s}": f"hand.{s}",
                   f"thigh.{s}": "hips", f"shin.{s}": f"thigh.{s}", f"foot.{s}": f"shin.{s}", f"toes.{s}": f"foot.{s}"})
ORDER = list(PARENT)


def mh_to_ours(base):
    """index of each MakeHuman bone -> index into ORDER"""
    rev = {}
    for ours, lst in BONES.items():
        for n in lst: rev[n] = ORDER.index(ours)
    out = np.zeros(len(base.bones), dtype=np.int32)
    for i, n in enumerate(base.bones):
        n = n.replace("____head", "")
        out[i] = rev.get(n, ORDER.index("head"))   # all other face bones: the head
    return out


def to_b(p):
    """MakeHuman (x, y up, z forward) in decimetres -> Blender (x, -z, y) in metres, feet on the ground"""
    p = np.asarray(p, dtype=np.float64)
    return np.stack([p[..., 0] * SC, -p[..., 2] * SC, p[..., 1] * SC], axis=-1)


# ---------------------------------------------------------------- Blender helpers
def clear():
    bpy.ops.wm.read_factory_settings(use_empty=True)


def link(ob):
    bpy.context.scene.collection.objects.link(ob)
    return ob


def make_mesh(name, verts, faces, uvs=None, uv_faces=None):
    me = bpy.data.meshes.new(name)
    me.from_pydata([tuple(v) for v in verts], [], [tuple(f) for f in faces])
    if uvs is not None:
        lay = me.uv_layers.new(name="UVMap")
        k = 0
        for fi, poly in enumerate(me.polygons):
            for j, li in enumerate(poly.loop_indices):
                lay.data[li].uv = uvs[uv_faces[fi][j]]
    me.validate(); me.update()
    for p in me.polygons: p.use_smooth = True
    ob = bpy.data.objects.new(name, me)
    return link(ob)


def set_weights(ob, si, sw, mapping):
    """MakeHuman skin weights (bone index, weight) per vertex -> our vertex groups"""
    for n in ORDER: ob.vertex_groups.new(name=n)
    acc = {}
    for v in range(len(si)):
        d = {}
        for b, w in zip(si[v], sw[v]):
            if w <= 0: continue
            o = mapping[b]; d[o] = d.get(o, 0) + w
        t = sum(d.values()) or 1
        for o, w in d.items(): acc.setdefault(o, []).append((v, w / t))
    for o, lst in acc.items():
        g = ob.vertex_groups[ORDER[o]]
        for v, w in lst: g.add([v], w, "REPLACE")


def active(ob):
    bpy.context.view_layer.objects.active = ob
    for o in bpy.context.view_layer.objects: o.select_set(False)
    ob.select_set(True)


# ---------------------------------------------------------------- bodies
BASE = None
MAP = None
JOINTS = {
    "hips": ("pelvis", "spine-4"), "spine": ("spine-4", "spine-2"), "chest": ("spine-2", "spine-1"), "chest2": ("spine-1", "neck"),
    "neck": ("neck", "head"), "head": ("head", "head-2"), "jaw": ("mouth", "jaw"),
}
for s, m in (("L", "l"), ("R", "r")):
    JOINTS.update({f"clavicle.{s}": (f"{m}-clavicle", f"{m}-shoulder"), f"upperarm.{s}": (f"{m}-shoulder", f"{m}-elbow"),
                   f"forearm.{s}": (f"{m}-elbow", f"{m}-hand"), f"hand.{s}": (f"{m}-hand", f"{m}-finger-3-1"),
                   f"fingers.{s}": (f"{m}-finger-3-1", f"{m}-finger-3-2"), f"fingertips.{s}": (f"{m}-finger-3-2", f"{m}-finger-3-4"),
                   f"thumb.{s}": (f"{m}-finger-1-1", f"{m}-finger-1-3"),
                   f"thigh.{s}": (f"{m}-upper-leg", f"{m}-knee"), f"shin.{s}": (f"{m}-knee", f"{m}-ankle"),
                   f"foot.{s}": (f"{m}-ankle", f"{m}-foot-1"), f"toes.{s}": (f"{m}-foot-1", f"{m}-foot-2")})


def sub_mesh(name, v, faces, uv, keep_group, si, sw):
    """the faces of one MakeHuman group as a Blender object, with our weights"""
    gi = BASE.groups.index(keep_group) if isinstance(keep_group, str) else None
    fl = [f for f in faces if (gi is None or f[1] == gi)]
    used = sorted({i for f in fl for i in f[0]})
    re = {o: n for n, o in enumerate(used)}
    ob = make_mesh(name, to_b(v[used]), [[re[i] for i in f[0]] for f in fl], uv, [f[2] for f in fl])
    set_weights(ob, si[used], sw[used], MAP)
    return ob


def build_armature(name, v):
    arm = bpy.data.armatures.new(name)
    ob = link(bpy.data.objects.new(name, arm))
    active(ob)
    bpy.ops.object.mode_set(mode="EDIT")
    for bn in ORDER:
        a, b = JOINTS[bn]
        eb = arm.edit_bones.new(bn)
        eb.head = Vector(to_b(BASE.joint(v, a))); eb.tail = Vector(to_b(BASE.joint(v, b)))
        if (eb.tail - eb.head).length < 0.01: eb.tail = eb.head + Vector((0, 0, 0.05))
        eb.align_roll(Vector((0, -1, 0)) if abs((eb.tail - eb.head).normalized().y) < 0.8 else Vector((0, 0, 1)))
    for bn in ORDER:
        if PARENT[bn]: arm.edit_bones[bn].parent = arm.edit_bones[PARENT[bn]]
    bpy.ops.object.mode_set(mode="OBJECT")
    return ob


def bind(ob, arm):
    ob.parent = arm
    m = ob.modifiers.new("Armature", "ARMATURE"); m.object = arm


def world_rot(arm, bn, axis_angle=None, quat=None):
    """rotate a pose bone by a rotation given in armature space (at rest)"""
    pb = arm.pose.bones[bn]
    R = pb.bone.matrix_local.to_quaternion()
    q = quat if quat is not None else Quaternion(Vector(axis_angle[0]).normalized(), axis_angle[1])
    pb.rotation_mode = "QUATERNION"
    pb.rotation_quaternion = R.inverted() @ q @ R
    return pb


def aim(arm, bn, direction):
    """turn a bone at rest so that it points along direction (armature space)"""
    bpy.context.view_layer.update()
    pb = arm.pose.bones[bn]
    cur = (pb.bone.tail_local - pb.bone.head_local).normalized()
    d = Vector(direction).normalized()
    if pb.parent:   # the parent's turn carries this bone with it: aim in the parent's resting frame
        par = pb.parent
        delta = par.matrix.to_quaternion() @ par.bone.matrix_local.to_quaternion().inverted()
        d = delta.inverted() @ d
    return world_rot(arm, bn, quat=cur.rotation_difference(d))


def apply_rest(arm, meshes):
    """make the current pose the rest pose, for the skeleton and for every mesh bound to it"""
    bpy.context.view_layer.update()
    for ob in meshes:
        active(ob)
        with bpy.context.temp_override(object=ob, active_object=ob):
            bpy.ops.object.modifier_apply(modifier="Armature")
    active(arm)
    bpy.ops.object.mode_set(mode="POSE")
    bpy.ops.pose.armature_apply(selected=False)
    bpy.ops.object.mode_set(mode="OBJECT")
    for ob in meshes:
        m = ob.modifiers.new("Armature", "ARMATURE"); m.object = arm


def fit_proxy(path, v, name, si_fallback=None):
    p = mh.Proxy(path)
    pv = p.fit(v)
    d = mh.load_json(path)
    k = d["influencesPerVertex"]
    si = np.array(d["skinIndices"], dtype=np.int32).reshape(-1, k)
    sw = np.array(d["skinWeights"], dtype=np.float64).reshape(-1, k)
    ob = make_mesh(name, to_b(pv), [f[0] for f in p.faces], p.uv, [f[2] for f in p.faces])
    set_weights(ob, si, sw, MAP)
    ob["tex"] = os.path.join(p.dir, p.tex) if p.tex else ""
    return ob


def body(spec):
    """one person's body: skin, eyes, brows, lashes, hair, beard, on the skeleton, arms down at rest"""
    global BASE, MAP
    if BASE is None:
        BASE = mh.Base(); MAP = mh_to_ours(BASE)
    v = BASE.shape(spec["gender"], spec.get("age", .5), spec.get("muscle", .5), spec.get("weight", .5), spec.get("height", .5))
    v = v - np.array([0, BASE.joint(v, "ground")[1], 0])
    # the feet: rest the soles on the ground
    v[:, 1] -= v[BASE.group_verts("body"), 1].min()
    nm = spec["name"]
    arm = build_armature(nm, v)
    parts = {}
    parts["skin"] = sub_mesh(nm + "_skin", v, BASE.faces, BASE.uv, "body", BASE.si, BASE.sw)
    P = mh.D + "/proxies/"
    parts["eyes"] = fit_proxy(P + "eyes/Low-Poly/Low-Poly.json", v, nm + "_eyes")
    parts["brows"] = fit_proxy(P + "eyebrows/eyebrow001/eyebrow001.json", v, nm + "_brows")
    parts["lashes"] = fit_proxy(P + "eyelashes/Eyelashes01/Eyelashes01.json", v, nm + "_lashes")
    for h in spec.get("hair", []):
        parts["hair_" + h] = fit_proxy(P + f"hair/{h}/{h}.json", v, nm + "_hair_" + h)
    if spec.get("beard"):
        parts["beard"] = fit_proxy(P + "hair/Full_beard/Full_beard.json", v, nm + "_beard")
    for ob in parts.values(): bind(ob, arm)
    # arms down by the sides, a little forward, elbows soft, palms in
    s = spec.get("arm_out", .16)
    for side, sx in (("L", 1), ("R", -1)):
        aim(arm, f"upperarm.{side}", (sx * s, -.06, -1))
        bpy.context.view_layer.update()
        aim(arm, f"forearm.{side}", (sx * .06, -.2, -1))
        aim(arm, f"thigh.{side}", (sx * spec.get("leg_in", -.035), -.02, -1))
        aim(arm, f"shin.{side}", (0, .03, -1))
    apply_rest(arm, list(parts.values()))
    # turn the forearms so the palms face the thighs
    tw = spec.get("twist", 70) * D2R
    for side, sx in (("L", 1), ("R", -1)):
        pb = arm.pose.bones[f"forearm.{side}"]; pb.rotation_mode = "QUATERNION"
        pb.rotation_quaternion = Quaternion((0, 1, 0), sx * tw * TWIST_SIGN)
    apply_rest(arm, list(parts.values()))
    return arm, parts, v


# ---------------------------------------------------------------- preview renders (Cycles on the CPU)
def preview(path, target=(0, 0, .9), dist=3.2, az=20, el=8, lens=50, res=(640, 900)):
    sc = bpy.context.scene
    sc.render.engine = "CYCLES"; sc.cycles.device = "CPU"; sc.cycles.samples = 24
    sc.render.resolution_x, sc.render.resolution_y = res
    sc.render.film_transparent = False
    if not sc.world: sc.world = bpy.data.worlds.new("w")
    sc.world.use_nodes = True
    bg = sc.world.node_tree.nodes["Background"]; bg.inputs[0].default_value = (.55, .62, .7, 1); bg.inputs[1].default_value = .6
    if "Sun" not in bpy.data.objects:
        sun = link(bpy.data.objects.new("Sun", bpy.data.lights.new("Sun", "SUN")))
        sun.data.energy = 3.2; sun.rotation_euler = Euler((math.radians(50), 0, math.radians(35)))
        g = bpy.data.meshes.new("ground"); g.from_pydata([(-5, -5, 0), (5, -5, 0), (5, 5, 0), (-5, 5, 0)], [], [(0, 1, 2, 3)])
        gm = bpy.data.materials.new("groundM"); gm.use_nodes = True
        gm.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (.25, .32, .16, 1)
        go = link(bpy.data.objects.new("ground", g)); go.data.materials.append(gm)
    cam = bpy.data.objects.get("Cam") or link(bpy.data.objects.new("Cam", bpy.data.cameras.new("Cam")))
    cam.data.lens = lens
    t = Vector(target); a, e = math.radians(az), math.radians(el)
    cam.location = t + Vector((math.sin(a) * math.cos(e), -math.cos(a) * math.cos(e), math.sin(e))) * dist
    cam.rotation_euler = (t - cam.location).to_track_quat("-Z", "Y").to_euler()
    sc.camera = cam
    sc.render.filepath = path
    bpy.ops.render.render(write_still=True)


def tex_material(name, path, alpha=False):
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree; bsdf = nt.nodes["Principled BSDF"]
    im = nt.nodes.new("ShaderNodeTexImage"); im.image = bpy.data.images.load(path)
    nt.links.new(im.outputs["Color"], bsdf.inputs["Base Color"])
    if alpha:
        nt.links.new(im.outputs["Alpha"], bsdf.inputs["Alpha"])
    bsdf.inputs["Roughness"].default_value = .6
    return m


GARMENTS_HERE = True
if __name__ == "__main__" and "--test-body" in ARGS and False:
    clear()
    arm, parts, v = body({"name": "man", "gender": 1, "age": .55, "hair": ["short02"], "beard": True})
    S = mh.D + "/skins/young_caucasian_male/textures/young_lightskinned_male_diffuse.png"
    parts["skin"].data.materials.append(tex_material("skin", S))
    for k, ob in parts.items():
        if k != "skin" and ob.get("tex"): ob.data.materials.append(tex_material(k, ob["tex"], True))
    preview(PREVIEW + "/body-front.png", az=15)
    preview(PREVIEW + "/body-face.png", target=(0, 0, 1.62), dist=.9, az=25, el=2, res=(640, 640))


# ---------------------------------------------------------------- clothes
from mathutils import kdtree


def coords(ob):
    a = np.zeros(len(ob.data.vertices) * 3); ob.data.vertices.foreach_get("co", a); return a.reshape(-1, 3)


def set_coords(ob, P):
    ob.data.vertices.foreach_set("co", np.asarray(P, dtype=np.float64).ravel()); ob.data.update()


def vnormals(ob):
    ob.data.update()
    a = np.zeros(len(ob.data.vertices) * 3); ob.data.vertices.foreach_get("normal", a); return a.reshape(-1, 3)


def weights(ob):
    """vertex group weights as an array [vertex, bone in ORDER]"""
    W = np.zeros((len(ob.data.vertices), len(ORDER)))
    gi = {g.index: ORDER.index(g.name) for g in ob.vertex_groups if g.name in ORDER}
    for v in ob.data.vertices:
        for g in v.groups:
            if g.group in gi: W[v.index, gi[g.group]] = g.weight
    return W


def put_weights(ob, W):
    for n in ORDER:
        if n not in ob.vertex_groups: ob.vertex_groups.new(name=n)
    for j, n in enumerate(ORDER):
        g = ob.vertex_groups[n]
        idx = np.where(W[:, j] > 1e-3)[0]
        g.remove(list(range(len(ob.data.vertices))))
        for i in idx: g.add([int(i)], float(W[i, j]), "REPLACE")


def B(*names):
    return [ORDER.index(n) for n in names]


def dup(ob, name):
    o2 = ob.copy(); o2.data = ob.data.copy(); o2.name = name; o2.data.name = name
    for m in list(o2.modifiers): o2.modifiers.remove(m)
    return link(o2)


def keep_verts(ob, keep):
    bm = bmesh.new(); bm.from_mesh(ob.data); bm.verts.ensure_lookup_table()
    bmesh.ops.delete(bm, geom=[v for v in bm.verts if not keep[v.index]], context="VERTS")
    bm.to_mesh(ob.data); bm.free(); ob.data.update()


def neighbours(ob):
    nb = [[] for _ in ob.data.vertices]
    for e in ob.data.edges:
        a, b = e.vertices; nb[a].append(b); nb[b].append(a)
    return nb


def smooth(ob, iters=4, k=.5, mask=None, P=None):
    """Taubin smoothing: a step in, a step out, so a round shape keeps its size"""
    nb = neighbours(ob); P = coords(ob) if P is None else P
    idx = [i for i, n in enumerate(nb) if n and (mask is None or mask[i])]
    for it in range(iters * 2):
        kk = k if it % 2 == 0 else -k * 1.06
        Q = P.copy()
        for i in idx: Q[i] = P[i] + (P[nb[i]].mean(axis=0) - P[i]) * kk
        P = Q
    set_coords(ob, P); return P


def shell(src, name, keep, offset, iters=6):
    """a garment made from part of the body: kept vertices, pushed out along their normals, smoothed of anatomy"""
    ob = dup(src, name)
    keep_verts(ob, keep)
    N = vnormals(ob); P = coords(ob)
    off = offset(P) if callable(offset) else np.full(len(P), offset)
    for _ in range(2):   # push out, smooth, push again (so the smoothing never sinks it into the body)
        P = P + N * off[:, None] * .5
        P = smooth(ob, iters, .5, P=P); N = vnormals(ob)
    return ob


def loft(name, rings, closed=True, cap_top=False):
    """a surface through rings of points (each ring the same count), top ring first"""
    R = np.asarray(rings); nr, n = R.shape[:2]
    verts = R.reshape(-1, 3)
    faces = []
    m = n if closed else n - 1
    for r in range(nr - 1):
        for i in range(m):
            j = (i + 1) % n
            faces.append((r * n + i, r * n + j, (r + 1) * n + j, (r + 1) * n + i))
    ob = make_mesh(name, verts, faces)
    return ob


def support(P, c, angles):
    """for each direction, how far the points reach from c (the outline of their convex hull)"""
    d = P[:, :2] - c[None, :]
    U = np.stack([np.cos(angles), np.sin(angles)], axis=1)
    return (d @ U.T).max(axis=0)


def section(P, z, h=.02):
    s = P[np.abs(P[:, 2] - z) < h]
    return s if len(s) > 4 else P[np.argsort(np.abs(P[:, 2] - z))[:40]]


def transfer(dst, src, Wsrc=None, allowed=None, k=4):
    """weights from the nearest points of another mesh"""
    S = coords(src); W = weights(src) if Wsrc is None else Wsrc
    if allowed is not None:
        mask = np.zeros(len(ORDER)); mask[allowed] = 1
        W = W * mask; t = W.sum(1)
        ok = t > .05
        S, W = S[ok], W[ok] / t[ok, None]
    kd = kdtree.KDTree(len(S))
    for i, p in enumerate(S): kd.insert(p, i)
    kd.balance()
    P = coords(dst); out = np.zeros((len(P), len(ORDER)))
    for i, p in enumerate(P):
        hits = kd.find_n(p, k)
        ws = np.array([1 / (h[2] + 1e-3) for h in hits])
        for (co, j, dist), w in zip(hits, ws / ws.sum()): out[i] += W[j] * w
    return out


def skirt_weights(P, ztop, zhem, knee, share=.75):
    """a skirt hangs from the hips and follows the legs more toward the hem"""
    W = np.zeros((len(P), len(ORDER)))
    k = np.clip((ztop - P[:, 2]) / max(.05, ztop - zhem), 0, 1) ** 1.2 * share
    r = np.maximum(1e-3, np.hypot(P[:, 0], P[:, 1] - P[:, 1].mean()))
    sL = np.clip(.5 + P[:, 0] / r * .9, 0, 1)
    below = np.clip((knee - P[:, 2]) / .25, 0, 1) * .6   # under the knee the shin carries part
    back = np.clip((P[:, 1] - P[:, 1].mean()) / .08, 0, 1)
    k = k * (1 - .55 * back)
    W[:, ORDER.index("hips")] = 1 - k
    for s, f in (("L", sL), ("R", 1 - sL)):
        W[:, ORDER.index(f"thigh.{s}")] = k * f * (1 - below)
        W[:, ORDER.index(f"shin.{s}")] = k * f * below
    return W


def ring_points(c, z, radii, angles):
    return np.stack([c[0] + np.cos(angles) * radii, c[1] + np.sin(angles) * radii, np.full(len(angles), z)], axis=1)


def folds(angles, z, amp, seed, count=11):
    r = random.Random(seed)
    ph = [r.random() * 6.3 for _ in range(4)]
    return 1 + amp * (np.sin(angles * count + ph[0] + z * 3) * .6 + np.sin(angles * (count + 6) + ph[1]) * .25 + np.sin(angles * 5 + ph[2] + z * 7) * .15)


def dress(arm, parts, v, spec):
    """make the clothes for one body and split its skin into what shows (face, neck, hands), legs (hose) and feet (shoes)"""
    nm = spec["name"]; woman = spec["gender"] < .5
    skin = parts["skin"]
    P = coords(skin); W = weights(skin)
    J = lambda bn: arm.data.bones[bn].head_local.copy()
    z_knee = (J("shin.L").z + J("shin.R").z) / 2
    z_ankle = J("foot.L").z
    z_hip = J("thigh.L").z
    z_waist = J("spine").z + .02
    z_neck = J("neck").z
    z_sh = J("upperarm.L").z
    wsum = lambda *bn: W[:, B(*bn)].sum(1)
    head_w = wsum("head", "jaw", "neck")
    hand_w = wsum("hand.L", "hand.R", "fingers.L", "fingers.R", "fingertips.L", "fingertips.R", "thumb.L", "thumb.R")
    fore_w = wsum("forearm.L", "forearm.R")
    leg_w = wsum("thigh.L", "thigh.R", "shin.L", "shin.R")
    foot_w = wsum("foot.L", "foot.R", "toes.L", "toes.R")
    # the wrist: a sleeve ends a little above the hand
    wrist = {s: J(f"hand.{s}") for s in SIDES}
    near_wrist = np.minimum(*[np.linalg.norm(P - wrist[s], axis=1) for s in SIDES])
    torso_c = np.array([0, P[np.abs(P[:, 2] - z_waist) < .03, 1].mean()])
    out = {}
    # ---- the upper body of the tunic or gown, with long sleeves to the wrist
    upper = (head_w < .45) & (P[:, 2] > z_hip - .06) & (hand_w < .2) & ~((fore_w > .3) & (near_wrist < .045)) & (leg_w < .5)
    # neckline: a round neck, a little lower at the front
    nk = J("neck"); dn = np.hypot(P[:, 0] - nk.x, (P[:, 1] - nk.y) * .9)
    upper &= ~((P[:, 2] > z_neck - .035 - np.clip(-(P[:, 1] - nk.y), 0, .1) * .4) & (dn < .085))
    top = shell(skin, nm + "_tunic", upper, lambda Q: np.where(Q[:, 2] > z_sh - .25, .016, .024), iters=14)
    out["tunic"] = top
    # ---- the skirt: from the waist to the knee (a man's tunic) or to the ground (a gown, or a man's long robe)
    angles = np.linspace(0, 2 * np.pi, 49)[:-1]
    arm_w = wsum("upperarm.L", "upperarm.R", "forearm.L", "forearm.R", "clavicle.L", "clavicle.R") + hand_w
    body_pts = P[(arm_w < .3)]

    def skirt(name, zhem, flare_k, seed):
        rings, prev = [], None
        for zi in np.linspace(z_waist + .03, zhem, 16 if zhem > .3 else 22):
            h = support(section(body_pts, zi, .025), torso_c, angles) + .022
            if prev is not None: h = np.maximum(h, prev)   # a skirt never narrows as it falls
            prev = h
            hh = (h + (z_waist - zi) * flare_k) * folds(angles, zi, min(.06, .025 + (z_waist - zi) * .05), seed)
            rings.append(ring_points(torso_c, zi, hh, angles))
        sk = loft(nm + "_" + name, rings)
        put_weights(sk, skirt_weights(coords(sk), z_waist, zhem, z_knee, .8 if zhem < .3 else .7))
        return sk
    if woman:
        sk = out["skirt"] = skirt("skirt", .05, .16, 3)
    else:
        sk = out["skirt"] = skirt("skirt", z_knee - .04, .13, 5)
        out["skirt_long"] = skirt("skirt_long", .07, .12, 6)
    # ---- a belt (a man's) or a girdle (a woman's) at the waist
    zb = z_waist + .01
    hb = support(section(body_pts, zb, .02), torso_c, angles) + .028
    belt = loft(nm + "_belt", [ring_points(torso_c, zb + .02, hb, angles), ring_points(torso_c, zb - .015, hb + .004, angles)])
    put_weights(belt, transfer(belt, skin, allowed=B("hips", "spine")))
    out["belt"] = belt
    # ---- a cloak, open at the front, pinned at the right shoulder
    th = np.linspace(-np.pi * .83, np.pi * .83, 31) + np.pi / 2   # 0 = toward +x; the back is +y (pi/2)
    allp = np.concatenate([P[(head_w < .3)], coords(out.get("skirt_long", sk))])
    rings, prev = [], None
    zc = list(np.linspace(z_neck + .01, z_sh + .02, 4)) + list(np.linspace(z_sh - .02, (z_knee - .12) if not woman else .3, 14))
    for i, zi in enumerate(zc):
        sec = section(allp, zi, .03)
        h = support(sec, torso_c, th) + (.025 if zi > z_sh else .045)
        if prev is not None and zi < z_sh: h = np.maximum(h, prev)
        prev = h if zi < z_sh else None
        if zi < z_sh: h = h * folds(th, zi, min(.05, (z_sh - zi) * .05), 11, 9) + (z_sh - zi) * .05
        rings.append(ring_points(torso_c, zi, h, th))
    ck = loft(nm + "_cloak", rings, closed=False)
    Wc = transfer(ck, skin, allowed=B("chest2", "clavicle.L", "clavicle.R", "neck", "chest", "spine", "hips"))
    Cp = coords(ck); lo = np.clip((z_sh - Cp[:, 2]) / (z_sh - .4), 0, 1)
    Wc = Wc * (1 - lo[:, None] * .5); Wc[:, ORDER.index("hips")] += lo * .5
    put_weights(ck, Wc / Wc.sum(1, keepdims=True))
    out["cloak"] = ck
    # ---- the head: a hood with a shoulder cape (men), a veil and wimple (women)
    face = (P[:, 1] < J("head").y - .02) & (P[:, 2] > arm.data.bones["jaw"].tail_local.z - .02) & (P[:, 2] < J("head").z + (.11 if woman else .085)) & (np.abs(P[:, 0]) < .062)
    headpart = (head_w > .5) & ~face
    if woman:
        hv = shell(skin, nm + "_veil", headpart | ((head_w > .2) & (P[:, 2] > z_neck - .05) & ~face), .018, iters=10)
        out["veil"] = hv
        # the veil falls behind the head over the neck and shoulders, hugging them
        th2 = np.linspace(-np.pi * .62, np.pi * .62, 25) + np.pi / 2
        hc = np.array([0, J("head").y + .005])
        Vp = coords(hv); pts = np.concatenate([Vp, P[(head_w < .5) & (arm_w < .5)]])
        rings, prev = [], None
        zt = J("head").z + .02
        for i, zi in enumerate(np.linspace(zt, z_sh - .07, 10)):
            h = support(section(pts, zi, .02), hc, th2) + .012 + i * .004
            if prev is not None: h = np.maximum(h, prev * .97)
            prev = h
            rings.append(ring_points(hc, zi, h * folds(th2, zi, .02 + i * .004, 2, 7), th2))
        dr = loft(nm + "_veil2", rings, closed=False)
        smooth(dr, 3, .4)
        put_weights(dr, transfer(dr, skin, allowed=B("head", "neck", "chest2", "clavicle.L", "clavicle.R")))
        out["veil2"] = dr
    else:
        hd = shell(skin, nm + "_hood", headpart | ((head_w > .25) & (P[:, 2] > z_neck - .03) & ~face), .02, iters=10)
        out["hood"] = hd
        rings = []
        for i, zi in enumerate(np.linspace(z_neck + .02, z_sh - .1, 7)):
            sec = section(P[head_w < .6], zi, .03)
            h = support(sec, torso_c, angles) + .05 + i * .004
            rings.append(ring_points(torso_c, zi, h * folds(angles, zi, .03, 4, 8), angles))
        cp = loft(nm + "_cape", rings)
        put_weights(cp, transfer(cp, skin, allowed=B("neck", "chest2", "clavicle.L", "clavicle.R", "upperarm.L", "upperarm.R", "chest")))
        out["cape"] = cp
    # ---- split the skin: what shows (head, neck, hands), the legs (hose), the feet (shoes)
    shoes = shell(skin, nm + "_shoes", (foot_w > .3) | ((leg_w > .3) & (P[:, 2] < z_ankle + .07)), .007, iters=14)
    out["shoes"] = shoes
    if not woman:
        hose = shell(skin, nm + "_hose", (leg_w > .25) & (P[:, 2] > z_ankle + .02) & (P[:, 2] < z_hip + .08), .003, iters=2)
        out["hose"] = hose
    keep = (head_w > .2) | (hand_w > .05) | ((fore_w > .2) & (near_wrist < .07)) | ((P[:, 2] > z_neck - .07) & (np.hypot(P[:, 0], P[:, 1] - nk.y) < .1))
    keep_verts(skin, keep)
    for k, ob in out.items():
        for m in list(ob.modifiers): ob.modifiers.remove(m)
        bind(ob, arm)
        parts[k] = ob
    return parts


DYES = {"madder": (.6, .22, .14), "woad": (.24, .36, .55), "weld": (.62, .58, .28), "fawn": (.62, .54, .4), "green": (.28, .38, .22),
        "brown": (.36, .26, .18), "linen": (.86, .83, .76), "grey": (.5, .48, .45), "leather": (.2, .13, .08), "black": (.14, .13, .12)}


def flat(name, rgb, rough=.9):
    m = bpy.data.materials.get(name) or bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]; b.inputs["Base Color"].default_value = (*[c ** 2.2 for c in rgb], 1); b.inputs["Roughness"].default_value = rough
    return m


if __name__ == "__main__" and "--test-dress" in ARGS:
    clear()
    looks = {"man": {"tunic": "woad", "skirt": "woad", "cloak": "madder", "belt": "leather", "hose": "brown", "shoes": "leather", "hood": "green", "cape": "green"},
             "woman": {"tunic": "green", "skirt": "green", "cloak": "fawn", "belt": "madder", "shoes": "leather", "veil": "linen", "veil2": "linen"}}
    for i, sp in enumerate([{"name": "man", "gender": 1, "age": .55, "muscle": .6, "hair": ["short02"], "beard": True},
                            {"name": "woman", "gender": 0, "age": .5, "hair": ["Braid01"]}]):
        arm, parts, v = body(sp)
        parts = dress(arm, parts, v, sp)
        arm.location.x = (i - .5) * 1.1
        S = mh.D + ("/skins/young_caucasian_male/textures/young_lightskinned_male_diffuse.png" if i == 0 else "/skins/young_caucasian_female/textures/young_lightskinned_female_diffuse.png")
        parts["skin"].data.materials.append(tex_material("skin" + sp["name"], S))
        for k, ob in parts.items():
            if k in looks[sp["name"]]: ob.data.materials.append(flat(k + sp["name"], DYES[looks[sp["name"]][k]]))
            elif k != "skin" and ob.get("tex"): ob.data.materials.append(tex_material(k, ob["tex"], True))
        hide = {"man": ["hood", "cape", "cloak"], "woman": ["hair_Braid01"]}[sp["name"]]
        for k in hide:
            if k in parts: parts[k].hide_render = True
    preview(PREVIEW + "/dress-front.png", target=(0, 0, .9), dist=4.2, az=15, res=(900, 900))
    for o in bpy.data.objects:
        if o.name.endswith(("_hood", "_cape", "_cloak")): o.hide_render = False
        if o.name.endswith("_hair_short02"): o.hide_render = True
    preview(PREVIEW + "/dress-cloak.png", target=(0, 0, .9), dist=4.2, az=200, res=(900, 900))
    preview(PREVIEW + "/dress-heads.png", target=(0, 0, 1.55), dist=1.6, az=25, res=(900, 600))
    preview(PREVIEW + "/dress-feet.png", target=(0, 0, .15), dist=1.4, az=25, res=(900, 500))


# ---------------------------------------------------------------- movements
FPS = 24
D2R = math.pi / 180


def eul(rx=0, ry=0, rz=0):
    return Euler((rx * D2R, ry * D2R, rz * D2R), "XYZ").to_quaternion()


def set_pose(arm, pose, hips=None):
    for pb in arm.pose.bones:
        pb.rotation_mode = "QUATERNION"; pb.rotation_quaternion = Quaternion(); pb.location = Vector()
    for bn, r in pose.items():
        world_rot(arm, bn, quat=eul(*r))
    if hips is not None:
        pb = arm.pose.bones["hips"]
        pb.location = pb.bone.matrix_local.to_quaternion().inverted() @ Vector(hips)


def add(pose, bn, rx=0, ry=0, rz=0):
    a = pose.get(bn, (0, 0, 0)); pose[bn] = (a[0] + rx, a[1] + ry, a[2] + rz)


def both(pose, stem, rx=0, ry=0, rz=0):
    """the same turn on both sides, mirrored (ry and rz change sign on the right)"""
    add(pose, stem + ".L", rx, ry, rz); add(pose, stem + ".R", rx, -ry, -rz)


def relaxed(pose, curl=18):
    for s, sg in (("L", 1), ("R", -1)):
        add(pose, f"fingers.{s}", curl * .6, 0, 0); add(pose, f"fingertips.{s}", curl, 0, 0); add(pose, f"thumb.{s}", curl * .3, 0, 0)


def grip(pose, s, k=1):
    add(pose, f"fingers.{s}", 70 * k); add(pose, f"fingertips.{s}", 80 * k); add(pose, f"thumb.{s}", 30 * k, 0, 0)


def breathe(pose, t, period=4.0, amt=1.0):
    b = math.sin(2 * math.pi * t / period)
    add(pose, "chest", 1.2 * b * amt); add(pose, "chest2", .8 * b * amt)
    both(pose, "clavicle", 0, 0, .8 * b * amt)


def talk(pose, t, amt=1.0, seed=0):
    r = random.Random(seed + int(t * 7))
    o = (math.sin(t * 17 + seed) * .5 + .5) * (math.sin(t * 2.3 + seed) * .5 + .5)
    add(pose, "jaw", 9 * o * amt)


ARM_DOWN = 0   # arms hang at rest already


def clip_idle(t, L=4.0):
    p = {}; ph = 2 * math.pi * t / L
    breathe(p, t, L)
    sway = math.sin(ph)
    add(p, "hips", 0, 1.4 * sway, 1.5 * math.sin(ph + .6)); add(p, "spine", 0, -.8 * sway, 0); add(p, "chest", 0, -.6 * sway, -1 * math.sin(ph + .6))
    add(p, "thigh.L", 0, -1.4 * sway); add(p, "thigh.R", 0, -1.4 * sway)
    add(p, "shin.L", 3 + 3 * max(0, -sway)); add(p, "shin.R", 3 + 3 * max(0, sway)); add(p, "thigh.L", -2 - 2 * max(0, -sway)); add(p, "thigh.R", -2 - 2 * max(0, sway))
    add(p, "neck", 2 * math.sin(ph * 2 + 1), 0, 6 * math.sin(ph + 2)); add(p, "head", -1.5 * math.sin(ph * 2 + 1), 0, 9 * math.sin(ph + 2))
    both(p, "upperarm", -2 - 1.5 * math.sin(ph + 1), 4, 0); both(p, "forearm", -10 - 2 * math.sin(ph + 1.5))
    relaxed(p)
    return p, (1.0 * sway * .008, 0, -.004 - .003 * abs(sway))


def clip_walk(t, L=26 / 24):
    p = {}; ph = 2 * math.pi * t / L; q = (t / L) % 1
    c = math.cos(ph)
    for s, sg, off in (("L", 1, 0), ("R", -1, .5)):
        pp = (q + off) % 1   # 0: this heel strikes in front
        cc = math.cos(2 * math.pi * pp)
        add(p, f"thigh.{s}", -23 * cc + 3)
        swing = max(0, math.sin(2 * math.pi * (pp - .5))) if pp > .5 else 0
        load = max(0, math.sin(2 * math.pi * pp * 2.2)) if pp < .23 else 0
        add(p, f"shin.{s}", 6 + 58 * swing ** 1.3 + 12 * load)
        foot = -14 * max(0, math.cos(2 * math.pi * pp)) * (1 if pp < .25 or pp > .9 else 0) + 22 * max(0, math.sin(2 * math.pi * (pp - .25) * 2)) * (1 if .25 < pp < .55 else 0) - 6 * swing
        add(p, f"foot.{s}", foot)
        add(p, f"toes.{s}", -25 * max(0, math.sin(2 * math.pi * (pp - .3) * 2.5)) * (1 if .3 < pp < .5 else 0))
        # arms swing against the legs
        add(p, f"upperarm.{s}", 17 * cc - 2, sg * 5, 0); add(p, f"forearm.{s}", -14 - 10 * max(0, -cc))
    add(p, "hips", 0, 2.5 * math.sin(ph), -6 * c); add(p, "spine", 2, 0, 3 * c); add(p, "chest", 0, -1.5 * math.sin(ph), 4 * c)
    add(p, "neck", 0, 0, -1 * c); add(p, "head", 1.5 * math.cos(2 * ph), 0, 0)
    relaxed(p, 14)
    breathe(p, t, L * 2, .6)
    bob = -.018 * math.cos(2 * ph) - .012
    return p, (.012 * math.sin(ph), 0, bob)


SIT_H = 0.47   # seat height the sitting movements are made for


def sit_base(p, lean=4):
    both(p, "thigh", -88, 2.5, 0); both(p, "shin", 84); both(p, "foot", 6)
    add(p, "spine", lean); add(p, "chest", 2)


def clip_sit_eat(t, L=6.0, hip_rest=.93):
    p = {}; ph = 2 * math.pi * t / L
    sit_base(p)
    breathe(p, t, 4.0)
    # forearms on the table, hands before them
    both(p, "upperarm", -14, 8, 0); both(p, "forearm", -78, 0, 0); both(p, "hand", 6)
    relaxed(p, 30)
    # now and then a mouthful: the right hand to the mouth
    e = max(0, math.sin(2 * math.pi * ((t / L) - .25) * 2)) ** 2 if .25 < t / L < .75 else 0
    add(p, "upperarm.R", -26 * e, -8 * e, 6 * e); add(p, "forearm.R", -58 * e); grip(p, "R", e * .7)
    add(p, "head", 6 - 4 * e, 0, 6 * math.sin(ph + 1)); add(p, "neck", 3, 0, 4 * math.sin(ph + 1))
    add(p, "jaw", 6 * max(0, math.sin(t * 9)) * (1 - e) * (1 if t / L > .7 else 0))
    return p, (0, .06, SIT_H + .09 - hip_rest)


def clip_sit_talk(t, L=5.0, hip_rest=.93):
    p = {}; ph = 2 * math.pi * t / L
    sit_base(p, 2)
    breathe(p, t, 4.0)
    g = math.sin(ph) * .5 + .5
    add(p, "upperarm.L", -14, 8, 0); add(p, "forearm.L", -78); add(p, "hand.L", 6)
    add(p, "upperarm.R", -16 - 14 * g, -6 - 8 * g, 0); add(p, "forearm.R", -70 - 18 * math.sin(ph * 2)); add(p, "hand.R", -10 * g, 0, 15 * g)
    relaxed(p, 22)
    add(p, "neck", 2, 0, -14 + 10 * math.sin(ph * .5)); add(p, "head", 4 * math.sin(ph * 2), 3 * math.sin(ph), -10 + 8 * math.sin(ph * .5))
    add(p, "chest", 0, 0, -6)
    talk(p, t, 1, 3)
    return p, (0, .06, SIT_H + .09 - hip_rest)


def clip_work(t, L=2.0):
    p = {}; ph = 2 * math.pi * t / L
    add(p, "spine", 10); add(p, "chest", 6); add(p, "hips", 4)
    both(p, "thigh", -6); both(p, "shin", 10)
    k = math.sin(ph)
    both(p, "upperarm", -24 - 10 * k, 8, 0); both(p, "forearm", -66 + 14 * k); both(p, "hand", 10 * k)
    relaxed(p, 45)
    add(p, "head", 16 + 2 * k); add(p, "neck", 6)
    breathe(p, t, 4.0, .6)
    return p, (0, .02, -.02 + .006 * k)


def clip_guard(t, L=4.0):
    p, hips = clip_idle(t, L)
    for k in ("upperarm.L", "upperarm.R", "forearm.L", "forearm.R"): p.pop(k, None)
    add(p, "upperarm.R", -18, -14, 0); add(p, "forearm.R", -78, 0, 18); add(p, "hand.R", 0, 0, -10); grip(p, "R")
    add(p, "upperarm.L", -14, 6, 0); add(p, "forearm.L", -68, 0, -26); grip(p, "L", .8)
    add(p, "chest", -1); add(p, "head", 0, 0, 6 * math.sin(2 * math.pi * t / L + 1))
    return p, hips


def clip_hold(t, L=4.0):
    p, hips = clip_idle(t, L)
    p.pop("upperarm.R", None); p.pop("forearm.R", None)
    add(p, "upperarm.R", -16, -6, 0); add(p, "forearm.R", -78, 0, 10); grip(p, "R", .9)
    return p, hips


def clip_recite(t, L=6.0):
    p, hips = clip_idle(t, L)
    for k in ("upperarm.L", "upperarm.R", "forearm.L", "forearm.R", "head", "neck"): p.pop(k, None)
    ph = 2 * math.pi * t / L; g = math.sin(ph) * .5 + .5
    add(p, "upperarm.R", -45 - 25 * g, -14 - 14 * g, 0); add(p, "forearm.R", -30 + 10 * math.sin(ph * 2)); add(p, "hand.R", 15, 0, 20 * g)
    add(p, "upperarm.L", -22, 10, 0); add(p, "forearm.L", -100, 0, -20); add(p, "hand.L", -10)
    add(p, "head", -3 + 4 * math.sin(ph * 1.5), 0, 12 * math.sin(ph * .5)); add(p, "neck", 0, 0, 6 * math.sin(ph * .5))
    add(p, "chest", 0, 0, -5 * math.sin(ph * .5))
    talk(p, t, 1.3, 9)
    return p, hips


CLIPS = {"idle": (clip_idle, 4.0), "walk": (clip_walk, 26 / 24), "sit": (clip_sit_eat, 6.0), "sittalk": (clip_sit_talk, 5.0),
         "work": (clip_work, 2.0), "guard": (clip_guard, 4.0), "hold": (clip_hold, 4.0), "recite": (clip_recite, 6.0)}


def make_moves(arm):
    hip_rest = arm.data.bones["hips"].head_local.z
    if not arm.animation_data: arm.animation_data_create()
    acts = []
    for name, (fn, L) in CLIPS.items():
        act = bpy.data.actions.new(name); act.use_fake_user = True
        arm.animation_data.action = act
        n = max(2, round(L * FPS / 2))
        for i in range(n + 1):
            t = L * i / n
            pose, hips = fn(t, L, hip_rest) if name.startswith("sit") else fn(t, L)
            set_pose(arm, pose, hips)
            f = 1 + t * FPS
            for pb in arm.pose.bones:
                pb.keyframe_insert("rotation_quaternion", frame=f)
            arm.pose.bones["hips"].keyframe_insert("location", frame=f)
        acts.append(act)
    return acts


def pose_at(arm, name, t):
    fn, L = CLIPS[name]
    hip_rest = arm.data.bones["hips"].head_local.z
    pose, hips = fn(t, L, hip_rest) if name.startswith("sit") else fn(t, L)
    set_pose(arm, pose, hips)
    bpy.context.view_layer.update()


if __name__ == "__main__" and "--test-moves" in ARGS:
    clear()
    looks = {"tunic": "woad", "skirt": "woad", "belt": "leather", "hose": "brown", "shoes": "leather"}
    sp = {"name": "man", "gender": 1, "age": .55, "muscle": .6, "hair": ["short02"], "beard": True}
    arm, parts, v = body(sp); parts = dress(arm, parts, v, sp)
    parts["skin"].data.materials.append(tex_material("skin", mh.D + "/skins/young_caucasian_male/textures/young_lightskinned_male_diffuse.png"))
    for k, ob in parts.items():
        if k in looks: ob.data.materials.append(flat(k, DYES[looks[k]]))
        elif k in ("cloak", "hood", "cape", "skirt_long"): ob.hide_render = True
        elif k != "skin" and ob.get("tex"): ob.data.materials.append(tex_material(k, ob["tex"], True))
    import subprocess
    frames = []
    for name, t in [("idle", 1), ("walk", 0), ("walk", .27), ("sit", 0), ("sit", 3), ("sittalk", 1), ("work", .5), ("guard", 1), ("hold", 1), ("recite", 1.5)]:
        pose_at(arm, name, t)
        fp = f"{PREVIEW}/move-{name}-{t}.png"; frames.append(fp)
        preview(fp, target=(0, 0, .85), dist=3.4, az=55, el=6, res=(420, 640))
    from PIL import Image
    W = Image.new("RGB", (420 * 5, 640 * 2))
    for i, f in enumerate(frames): W.paste(Image.open(f), ((i % 5) * 420, (i // 5) * 640))
    W.save(PREVIEW + "/moves.png")


# ---------------------------------------------------------------- the whole set, packed for the web
PEOPLE = [
    {"name": "m1", "gender": 1, "age": .5, "muscle": .62, "weight": .5, "skin": "young_caucasian_male/textures/young_lightskinned_male_diffuse.png", "hair": ["short02", "short04"], "beard": True},
    {"name": "m2", "gender": 1, "age": .68, "muscle": .5, "weight": .64, "skin": "middleage_caucasian_male/textures/middleage_lightskinned_male_diffuse.png", "hair": ["short04", "short01"], "beard": True},
    {"name": "m3", "gender": 1, "age": .9, "muscle": .42, "weight": .45, "height": .4, "skin": "old_caucasian_male/textures/old_lightskinned_male_diffuse.png", "hair": ["short01"], "beard": True},
    {"name": "w1", "gender": 0, "age": .5, "muscle": .45, "weight": .5, "skin": "young_caucasian_female/textures/young_lightskinned_female_diffuse.png", "hair": ["Braid01"]},
    {"name": "w2", "gender": 0, "age": .72, "muscle": .4, "weight": .62, "skin": "middleage_caucasian_female/textures/middleage_lightskinned_female_diffuse.png", "hair": ["Braid01"]},
]
HAIR_SLOTS = {"short02": (0, 0, 512, 512), "short04": (512, 0, 512, 512), "Braid01": (0, 512, 512, 512), "beard": (512, 512, 256, 256),
              "brows": (768, 512, 256, 256), "lashes": (512, 768, 256, 256), "short01": (768, 768, 256, 256)}


def remap_uv(ob, x0, y0, w, h, W=1024, H=1024):
    lay = ob.data.uv_layers.active
    for d in lay.data:
        u, v = d.uv
        d.uv = ((x0 + u * w) / W, 1 - (y0 + (1 - v) * h) / H)


def hair_atlas(path):
    from PIL import Image
    A = Image.new("RGBA", (1024, 1024), (0, 0, 0, 0))
    src = {"short02": "hair/short02/textures/short02_diffuse.png", "short04": "hair/short04/textures/short04_diffuse.png",
           "short01": "hair/short01/textures/short01_diffuse.png", "Braid01": "hair/Braid01/textures/braid01_diffuse.png",
           "beard": "hair/Full_beard/textures/Full_beard_black_diff.png", "brows": "eyebrows/eyebrow001/textures/eyebrow001.png",
           "lashes": "eyelashes/Eyelashes01/textures/eyelashes01.png"}
    for k, (x, y, w, h) in HAIR_SLOTS.items():
        im = Image.open(mh.D + "/proxies/" + src[k]).convert("RGBA").resize((w, h), Image.LANCZOS)
        a = np.asarray(im).astype(np.float64)
        lum = a[..., :3] @ [.3, .59, .11]
        m = a[..., 3] > 128
        mean = lum[m].mean() if m.any() else 128
        g = np.clip(lum / max(mean, 1) * 140, 0, 255)   # grey, the colour comes from the person
        a[..., 0] = a[..., 1] = a[..., 2] = g
        A.paste(Image.fromarray(a.astype(np.uint8), "RGBA"), (x, y))
    A.save(path)


def skin_atlas(spec, path):
    from PIL import Image
    A = Image.new("RGB", (1024, 512), (200, 160, 140))
    A.paste(Image.open(mh.D + "/skins/" + spec["skin"]).convert("RGB").resize((512, 512), Image.LANCZOS), (0, 0))
    eye = rnd.choice(["brown", "blue", "grey", "bluegreen", "brownlight"])
    A.paste(Image.open(mh.D + f"/proxies/eyes/Low-Poly/textures/{eye}_eye.png").convert("RGB").resize((256, 256), Image.LANCZOS), (512, 0))
    # a little teeth-and-mouth colour for the inside of the lips
    A.paste((70, 30, 30), (768, 0, 1024, 256))
    A.save(path)


def img_mat(name, path, alpha=False):
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree; b = nt.nodes["Principled BSDF"]
    im = nt.nodes.new("ShaderNodeTexImage"); im.image = bpy.data.images.load(path)
    nt.links.new(im.outputs["Color"], b.inputs["Base Color"])
    if alpha:
        nt.links.new(im.outputs["Alpha"], b.inputs["Alpha"]); m.blend_method = "CLIP" if hasattr(m, "blend_method") else None
    b.inputs["Roughness"].default_value = .7
    return m


DECIMATE = {"skin": .36, "shoes": .14, "tunic": .45, "hood": .45, "veil": .45, "hose": .4, "beard": .7, "skirt_long": .8}


def build_all():
    clear()
    hp = os.path.join(TEX, "hair.png"); hair_atlas(hp)
    hairM = img_mat("hair", hp, True)
    clothM = flat("cloth", (1, 1, 1))
    arms, counts = [], {}
    for i, sp in enumerate(PEOPLE):
        if ONLY and sp["name"] not in ONLY: continue
        arm, parts, v = body(sp)
        parts = dress(arm, parts, v, sp)
        sp_path = os.path.join(TEX, f"skin-{sp['name']}.png"); skin_atlas(sp, sp_path)
        skinM = img_mat("skin_" + sp["name"], sp_path)
        for k, ob in parts.items():
            ob.data.materials.clear()
            if k == "skin": remap_uv(ob, 0, 0, 512, 512, 1024, 512); ob.data.materials.append(skinM)
            elif k == "eyes": remap_uv(ob, 512, 0, 256, 256, 1024, 512); ob.data.materials.append(skinM)
            elif k.startswith("hair_") or k in ("beard", "brows", "lashes"):
                slot = HAIR_SLOTS[k[5:] if k.startswith("hair_") else k]
                remap_uv(ob, *slot); ob.data.materials.append(hairM)
            else:
                ob.data.materials.append(clothM)
            ob.name = f"{sp['name']}_{k}"; ob.data.name = ob.name
            counts[ob.name] = sum(len(p.vertices) - 2 for p in ob.data.polygons)
        for k, ob in parts.items():   # fewer triangles where nobody will miss them
            r = DECIMATE.get(k.split("_")[0] if k.startswith("hair_") else k, DECIMATE.get(k))
            if k.startswith("hair_"): r = .5
            if not r or r >= 1: continue
            m = ob.modifiers.new("dec", "DECIMATE"); m.ratio = r; m.use_symmetry = True; m.symmetry_axis = "X"
            ob.modifiers.move(len(ob.modifiers) - 1, 0)
            active(ob)
            with bpy.context.temp_override(object=ob, active_object=ob):
                bpy.ops.object.modifier_apply(modifier="dec")
            counts[ob.name] = sum(len(p.vertices) - 2 for p in ob.data.polygons)
        arm.location.x = i * 1.0
        arms.append(arm)
    for k, n in sorted(counts.items()): print(f"  {k:24s} {n:6d} tris")
    print("TOTAL tris", sum(counts.values()))
    return arms


def export(path, objs, anims, **extra):
    bpy.ops.object.select_all(action="DESELECT")
    for o in objs: o.select_set(True)
    kw = dict(filepath=path, export_format="GLB", use_selection=True, export_skins=True, export_morph=False, export_yup=True,
              export_texcoords=True, export_normals=True, export_tangents=False, export_attributes=False,
              export_animations=anims, export_image_format="WEBP", export_apply=False)
    kw.update(extra)
    if anims:
        kw.update(export_animation_mode="ACTIONS", export_frame_step=1, export_force_sampling=True, export_optimize_animation_size=True)
    bpy.ops.export_scene.gltf(**kw)


if __name__ == "__main__" and "--build" in ARGS:
    arms = build_all()
    for a in arms: a.location.x = 0
    # the bodies (no movements), with every part
    objs = [o for a in arms for o in [a] + list(a.children)]
    export(OUT, objs, False)
    # the movements, on the first man's skeleton (the bones have the same names on every body)
    make_moves(arms[0])
    export(OUT.replace(".glb", "-moves.glb"), [arms[0]], True)
