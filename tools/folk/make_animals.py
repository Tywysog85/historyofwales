"""Make the animals of the 3D courts: a Welsh cob, Welsh Mountain sheep, Welsh Black cattle, a hound and a goose.
Each is shaped here from its measurements (a body lofted through cross-sections along the spine, neck and head,
legs through their joints, ears, horns, mane and tail), fused into one skin with Blender's voxel remesh, given a
skeleton (automatic weights) and movements made here (stand, graze, walk, and for the hound, lie).
The colour regions (coat, legs, muzzle, hooves, mane, markings) are kept in the vertex colour, so the browser can
give each animal its own coat (tools/folk/folk3d.js).

    python tools/folk/make_animals.py out/animals.glb [--preview dir]
"""
import os, sys, math, random
import numpy as np
import bpy, bmesh
from mathutils import Vector, Quaternion, Euler, Matrix
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_people as P   # the Blender helpers

ARGS = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else sys.argv[1:]
OUT = next((a for a in ARGS if a.endswith(".glb")), "/tmp/claude-0/folk/out/animals.glb")
PREVIEW = ARGS[ARGS.index("--preview") + 1] if "--preview" in ARGS else None
ONLY = ARGS[ARGS.index("--only") + 1].split(",") if "--only" in ARGS else None
rnd = random.Random(3)

# colour regions, kept in the red of the vertex colour (slot / 8), and shade in the green
COAT, POINTS, HOOF, MANE, WHITE, HORN, EYE, BEAK = range(8)


SQ = 2.0   # 2 = ellipse; more is boxier


def ellipse_ring(c, t, w, h, n=20, up=Vector((0, 0, 1))):
    """a ring of n points round centre c, across the direction t, w wide and h high"""
    t = t.normalized()
    side = t.cross(up)
    if side.length < 1e-4: side = Vector((1, 0, 0))
    side.normalize(); vup = side.cross(t).normalized()
    e = 2 / SQ
    sg = lambda v: math.copysign(abs(v) ** e, v)
    return [c + side * (sg(math.cos(a)) * w) + vup * (sg(math.sin(a)) * h) for a in np.linspace(0, 2 * math.pi, n, endpoint=False)]


def smooth_pts(pts, k=1):
    """more points between the given ones (Catmull-Rom), so legs and necks taper smoothly"""
    A = np.array(pts, dtype=float); out = []
    for i in range(len(A) - 1):
        p0, p1, p2, p3 = A[max(i - 1, 0)], A[i], A[i + 1], A[min(i + 2, len(A) - 1)]
        for t in np.linspace(0, 1, k + 1, endpoint=False):
            out.append(.5 * ((2 * p1) + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t * t + (-p0 + 3 * p1 - 3 * p2 + p3) * t ** 3))
    out.append(A[-1])
    return [tuple(o) for o in out]


def tube(name, pts, n=18, cap=True):
    """a closed tube through [(x, y, z, w, h), ...] (y is forward: the animal faces -y in Blender, so we flip)"""
    pts = smooth_pts(pts, 3)
    C = [Vector((p[0], -p[1], p[2])) for p in pts]
    rings = []
    # carry the ring's sideways direction along the tube (parallel transport), so a ring never twists
    T = [(C[min(i + 1, len(C) - 1)] - C[max(i - 1, 0)]).normalized() for i in range(len(C))]
    side = T[0].cross(Vector((0, 0, 1)) if abs(T[0].z) < .7 else Vector((0, -1, 0))).normalized()
    if abs(T[0].z) >= .7 and side.x < 0: side = -side
    for i, p in enumerate(pts):
        if i: side = (T[i - 1].rotation_difference(T[i]) @ side); side = (side - T[i] * side.dot(T[i])).normalized()
        vup = side.cross(T[i]).normalized()
        if vup.z < 0 and abs(T[i].z) < .7: vup = -vup
        e = 2 / SQ; sg = lambda v: math.copysign(abs(v) ** e, v)
        rings.append([C[i] + side * (sg(math.cos(a)) * p[3]) + vup * (sg(math.sin(a)) * p[4]) for a in np.linspace(0, 2 * math.pi, n, endpoint=False)])
    verts = [v for r in rings for v in r]
    faces = []
    for r in range(len(rings) - 1):
        for i in range(n):
            j = (i + 1) % n
            faces.append((r * n + i, r * n + j, (r + 1) * n + j, (r + 1) * n + i))
    if cap:
        a = len(verts); verts.append(C[0]); b = len(verts); verts.append(C[-1])
        for i in range(n):
            j = (i + 1) % n
            faces.append((a, j, i)); faces.append((b, (len(rings) - 1) * n + i, (len(rings) - 1) * n + j))
    return P.make_mesh(name, verts, faces)


def ball(name, c, r):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1, location=(c[0], -c[1], c[2]), segments=16, ring_count=10)
    ob = bpy.context.active_object; ob.name = name; ob.scale = r
    bpy.ops.object.transform_apply(scale=True)
    return ob


def cone(name, base, tip, r):
    return tube(name, [(*base, r, r * .8), (*[(b * .5 + t * .5) for b, t in zip(base, tip)], r * .7, r * .55), (*tip, r * .08, r * .08)], 10)


def fuse(objs, name, voxel=None, target=None, keep=()):
    """join the pieces into one skin. With a voxel size the pieces are melted together (voxel remesh), the joins
    rounded (Taubin smoothing) and the mesh thinned to about `target` faces; each new vertex takes the piece
    ("part:<name>" vertex group) of the nearest original vertex, for the weighting."""
    from mathutils import kdtree
    for o in list(objs) + list(keep):
        g = o.vertex_groups.new(name="part:" + o.name.split(".")[0]); g.add(list(range(len(o.data.vertices))), 1, "REPLACE")
        for p in o.data.polygons: p.use_smooth = True
    for o in bpy.context.view_layer.objects: o.select_set(False)
    for o in objs: o.select_set(True)
    bpy.context.view_layer.objects.active = objs[0]
    bpy.ops.object.join()
    ob = bpy.context.active_object; ob.name = name
    if not voxel: return ob
    src = ob.data.copy()
    gname = {g.index: g.name for g in ob.vertex_groups}
    srcpart = [next((gname[g.group] for g in v.groups), "part:body") for v in src.vertices]
    kd = kdtree.KDTree(len(src.vertices))
    for v in src.vertices: kd.insert(v.co, v.index)
    kd.balance()
    m = ob.modifiers.new("r", "REMESH"); m.mode = "VOXEL"; m.voxel_size = voxel; m.use_smooth_shade = True
    P.active(ob); bpy.ops.object.modifier_apply(modifier="r")
    P.smooth(ob, iters=8, k=.5)
    if target and len(ob.data.polygons) > target:
        d = ob.modifiers.new("d", "DECIMATE"); d.ratio = target / len(ob.data.polygons)
        bpy.ops.object.modifier_apply(modifier="d")
    for p in ob.data.polygons: p.use_smooth = True
    for g in list(ob.vertex_groups): ob.vertex_groups.remove(g)
    groups = {}
    for v in ob.data.vertices:
        # the nearest original vertex whose surface faces the same way names the piece
        near = kd.find_n(v.co, 6)
        best = next((i for co, i, d in near if src.vertices[i].normal.dot(v.normal) > .2), near[0][1])
        pn = srcpart[best]
        groups.setdefault(pn, []).append(v.index)
    for pn, ids in groups.items(): ob.vertex_groups.new(name=pn).add(ids, 1, "REPLACE")
    bpy.data.meshes.remove(src)
    if keep:   # thin pieces (antlers) would melt away: they join afterwards as they are
        for o in bpy.context.view_layer.objects: o.select_set(False)
        for o in keep: o.select_set(True)
        ob.select_set(True); bpy.context.view_layer.objects.active = ob
        bpy.ops.object.join(); ob = bpy.context.active_object
    return ob


def paint(ob, region, shade=None):
    """region(co, normal) -> slot; written to the vertex colour (red = slot / 8, green = shade)"""
    me = ob.data
    gname = {g.index: g.name for g in ob.vertex_groups}
    three = region.__code__.co_argcount >= 3
    attr = me.color_attributes.new("Col", "FLOAT_COLOR", "POINT")   # float: exported as it is (byte colours are taken as sRGB)
    for v in me.vertices:
        s = region(v.co, v.normal, next((gname[g.group][5:] for g in v.groups if gname[g.group].startswith("part:")), "")) if three else region(v.co, v.normal)
        g = shade(v.co, v.normal) if shade else (.72 + .28 * (v.normal.z * .5 + .5))
        attr.data[v.index].color = (s / 8 + .01, g, 0, 1)


def armature(name, bones):
    """bones: [(name, head (x, fwd, z), tail, parent)]"""
    arm = bpy.data.armatures.new(name); ob = P.link(bpy.data.objects.new(name, arm))
    P.active(ob); bpy.ops.object.mode_set(mode="EDIT")
    for bn, h, t, par in bones:
        eb = arm.edit_bones.new(bn); eb.head = Vector((h[0], -h[1], h[2])); eb.tail = Vector((t[0], -t[1], t[2]))
        eb.align_roll(Vector((0, 0, 1)) if abs((eb.tail - eb.head).normalized().z) < .8 else Vector((0, -1, 0)))
        if par: eb.parent = arm.edit_bones[par]
    bpy.ops.object.mode_set(mode="OBJECT")
    return ob


def allowed_bones(part, x, names):
    """which bones may move a piece of the animal"""
    p = part.split("_", 1)[-1]
    legs = lambda fh, side: [n for n in names if n.startswith(fh) and n.endswith("." + side)]
    side = "L" if x > 0 else "R"
    if any(k in p for k in ("ear", "horn", "beak", "antler")): return ["head"]
    if "mane" in p: return [n for n in names if n.startswith("neck") or n == "head" or n == "chest"]
    if "tail" in p: return [n for n in names if n.startswith("tail")] + ["hips"]
    if p.startswith(("fl", "fleg", "shoulder")): return legs("f", side) + [n for n in ("chest", "spine") if n in names][:1]
    if p.startswith(("hl", "hleg", "thigh")): return legs("h", side) + ["hips"]
    if p.startswith("leg"): return ["leg" + side, "hips"]
    return [n for n in names if not n.startswith(("flower", "fcannon", "fhoof", "hlower", "hcannon", "hhoof", "leg"))]


def rig(mesh, arm):
    """weights by distance to the bones each piece may follow"""
    mesh.parent = arm
    m = mesh.modifiers.new("Armature", "ARMATURE"); m.object = arm
    bones = {b.name: (b.head_local.copy(), b.tail_local.copy()) for b in arm.data.bones}
    names = list(bones)
    for n in names:
        if n not in mesh.vertex_groups: mesh.vertex_groups.new(name=n)
    gname = {g.index: g.name for g in mesh.vertex_groups}
    for v in mesh.data.vertices:
        part = next((gname[g.group][5:] for g in v.groups if gname[g.group].startswith("part:")), "body")
        ok = allowed_bones(part, v.co.x, names)
        ds = []
        for n in ok:
            h, t = bones[n]; d = t - h; k = max(0, min(1, (v.co - h).dot(d) / max(1e-6, d.length_squared)))
            ds.append(((v.co - (h + d * k)).length, n))
        ds.sort(); ws = [(1 / (d + .03)) ** 4 for d, _ in ds[:3]]; tot = sum(ws)
        for (d, n), w in zip(ds[:3], ws): mesh.vertex_groups[n].add([v.index], w / tot, "REPLACE")
    for g in list(mesh.vertex_groups):
        if g.name.startswith("part:"): mesh.vertex_groups.remove(g)


def mirror(pts):
    return [(-p[0], *p[1:]) for p in pts]


# ---------------------------------------------------------------- the horse: a Welsh cob, about 14 hands
def horse():
    body = [(0, -.84, 1.24, .05, .05), (0, -.76, 1.2, .14, .16), (0, -.66, 1.15, .24, .29), (0, -.48, 1.16, .28, .32), (0, -.22, 1.12, .29, .32),
            (0, .02, 1.07, .31, .36), (0, .28, 1.08, .29, .37), (0, .48, 1.12, .23, .33), (0, .6, 1.3, .18, .28), (0, .71, 1.5, .15, .22),
            (0, .81, 1.7, .115, .15), (0, .89, 1.79, .095, .115), (0, .99, 1.7, .095, .13), (0, 1.08, 1.56, .072, .095), (0, 1.17, 1.42, .062, .078), (0, 1.22, 1.35, .055, .06)]
    parts = [tube("h_body", body, 22)]
    parts.append(ball("h_shoulder_l", (.12, .42, 1.06), (.12, .2, .26))); parts.append(ball("h_shoulder_r", (-.12, .42, 1.06), (.12, .2, .26)))
    parts.append(ball("h_thigh_l", (.15, -.55, 1.0), (.13, .24, .3))); parts.append(ball("h_thigh_r", (-.15, -.55, 1.0), (.13, .24, .3)))
    fl = [(.15, .44, 1.0, .1, .13), (.155, .41, .8, .08, .09), (.15, .425, .62, .06, .062), (.15, .43, .49, .06, .06), (.15, .44, .32, .046, .046),
          (.15, .445, .17, .052, .054), (.15, .465, .09, .046, .046), (.15, .48, .04, .058, .06), (.15, .49, .0, .064, .068)]
    hl = [(.16, -.52, 1.0, .12, .2), (.185, -.44, .8, .1, .13), (.165, -.58, .64, .07, .08), (.15, -.69, .5, .06, .062), (.15, -.65, .32, .046, .046),
          (.15, -.62, .17, .052, .054), (.15, -.6, .09, .046, .046), (.15, -.59, .04, .058, .06), (.15, -.585, .0, .064, .068)]
    for s, L in (("l", fl), ("r", mirror(fl))): parts.append(tube("h_fleg_" + s, L, 12))
    for s, L in (("l", hl), ("r", mirror(hl))): parts.append(tube("h_hleg_" + s, L, 12))
    # mane along the crest, forelock, tail, ears
    mane = [(0, .52, 1.42, .025, .05), (0, .62, 1.56, .028, .07), (0, .72, 1.7, .028, .07), (0, .82, 1.84, .025, .06), (0, .9, 1.88, .02, .04)]
    parts.append(tube("h_mane", [(x, y, z + .02, w, h) for x, y, z, w, h in mane], 8))
    parts.append(tube("h_tail", [(0, -.82, 1.24, .045, .045), (0, -.9, 1.1, .07, .065), (0, -.93, .85, .085, .07), (0, -.92, .6, .07, .055), (0, -.9, .48, .03, .03)], 10))
    for s in (1, -1): parts.append(cone("h_ear", (s * .05, .87, 1.86), (s * .07, .86, 2.0), .035))
    ob = fuse(parts, "horse", .012, 9000)

    def region(c, n):
        f, z, x = -c.y, c.z, abs(c.x)
        if z < .06: return HOOF
        if f < -.8 and z < 1.25 and x < .12: return MANE   # the tail
        if z > 1.38 and f > .48 and f < .95 and x < .045 and (z - 1.38) > (f - .48) * .9 - .05: return MANE
        if f > 1.12: return POINTS   # the muzzle, darker
        if z < .5 and (f > .3 or f < -.5): return POINTS   # the lower legs
        return COAT
    paint(ob, region)
    arm = armature("horse_rig", [
        ("hips", (0, -.6, 1.15), (0, -.2, 1.15), None), ("spine", (0, -.2, 1.15), (0, .3, 1.16), "hips"), ("chest", (0, .3, 1.16), (0, .58, 1.28), "spine"),
        ("neck1", (0, .58, 1.28), (0, .74, 1.54), "chest"), ("neck2", (0, .74, 1.54), (0, .88, 1.8), "neck1"), ("head", (0, .88, 1.8), (0, 1.22, 1.36), "neck2"),
        ("tail1", (0, -.82, 1.22), (0, -.92, .95), "hips"), ("tail2", (0, -.92, .95), (0, -.91, .5), "tail1"),
    ] + [b for s, sx in (("L", 1), ("R", -1)) for b in [
        (f"fupper.{s}", (sx * .15, .45, 1.15), (sx * .155, .41, .8), "chest"), (f"flower.{s}", (sx * .155, .41, .8), (sx * .15, .43, .49), f"fupper.{s}"),
        (f"fcannon.{s}", (sx * .15, .43, .49), (sx * .15, .445, .17), f"flower.{s}"), (f"fhoof.{s}", (sx * .15, .445, .17), (sx * .15, .49, .0), f"fcannon.{s}"),
        (f"hupper.{s}", (sx * .16, -.55, 1.12), (sx * .19, -.42, .8), "hips"), (f"hlower.{s}", (sx * .19, -.42, .8), (sx * .15, -.69, .5), f"hupper.{s}"),
        (f"hcannon.{s}", (sx * .15, -.69, .5), (sx * .15, -.62, .17), f"hlower.{s}"), (f"hhoof.{s}", (sx * .15, -.62, .17), (sx * .15, -.585, .0), f"hcannon.{s}")]])
    rig(ob, arm)
    return arm, ob


# ---------------------------------------------------------------- Welsh Mountain sheep: white face, white legs, a thick fleece
def sheep():
    body = [(0, -.47, .6, .04, .04), (0, -.455, .6, .12, .13), (0, -.41, .6, .19, .21), (0, -.32, .59, .24, .26), (0, -.12, .58, .265, .275),
            (0, .08, .58, .26, .27), (0, .2, .6, .225, .24), (0, .28, .63, .17, .18), (0, .34, .68, .11, .12), (0, .41, .74, .075, .085),
            (0, .47, .78, .07, .08), (0, .53, .76, .06, .075), (0, .59, .7, .045, .055), (0, .63, .66, .035, .04)]
    parts = [tube("s_body", body, 18)]
    for s, sx in (("l", 1), ("r", -1)):
        parts.append(tube("s_fl" + s, [(sx * .1, .23, .5, .05, .05), (sx * .1, .24, .3, .03, .03), (sx * .1, .25, .12, .022, .022), (sx * .1, .26, .02, .026, .028), (sx * .1, .265, 0, .026, .028)], 8))
        parts.append(tube("s_hl" + s, [(sx * .1, -.3, .5, .06, .07), (sx * .11, -.36, .3, .035, .035), (sx * .1, -.32, .12, .022, .022), (sx * .1, -.3, .02, .026, .028), (sx * .1, -.3, 0, .026, .028)], 8))
        parts.append(cone("s_ear", (sx * .05, .47, .8), (sx * .13, .45, .79), .02))
    ob = fuse(parts, "sheep", .008, 3600)
    # the fleece: lumpy staples over the body, the face and legs bare
    from mathutils import noise
    for v in ob.data.vertices:
        f, z = -v.co.y, v.co.z
        if z > .36 and f < .4:
            k = min(1, (z - .36) / .06) * min(1, (.4 - f) / .05)
            d = (noise.noise(v.co * 18) * .5 + .5) * .018 + .006
            v.co += v.normal * d * k
    ob.data.update()

    def region(c, n):
        f, z = -c.y, c.z
        if z < .03: return HOOF
        if z > .36 and f < .4: return COAT   # fleece
        return POINTS   # face and legs
    paint(ob, region)
    arm = armature("sheep_rig", [
        ("hips", (0, -.32, .58), (0, -.05, .58), None), ("spine", (0, -.05, .58), (0, .22, .6), "hips"), ("neck1", (0, .22, .6), (0, .42, .74), "spine"),
        ("head", (0, .42, .74), (0, .63, .64), "neck1"), ("tail1", (0, -.42, .58), (0, -.46, .45), "hips")]
        + [b for s, sx in (("L", 1), ("R", -1)) for b in [
            (f"fupper.{s}", (sx * .1, .23, .55), (sx * .1, .24, .3), "spine"), (f"flower.{s}", (sx * .1, .24, .3), (sx * .1, .265, 0), f"fupper.{s}"),
            (f"hupper.{s}", (sx * .1, -.3, .55), (sx * .11, -.36, .3), "hips"), (f"hlower.{s}", (sx * .11, -.36, .3), (sx * .1, -.3, 0), f"hupper.{s}")]])
    rig(ob, arm)
    return arm, ob


# ---------------------------------------------------------------- Welsh Black cattle: deep, short-legged, horned
def cow():
    global SQ
    body = [(0, -.9, 1.2, .05, .05), (0, -.85, 1.14, .2, .2), (0, -.74, 1.08, .27, .3), (0, -.48, 1.04, .3, .34), (0, -.1, 1.0, .32, .37),
            (0, .25, 1.0, .31, .38), (0, .5, 1.02, .26, .37), (0, .66, 1.05, .19, .28)]
    SQ = 2.7
    parts = [tube("c_body", body, 24)]
    SQ = 2.0
    parts.append(tube("c_neck", [(0, .6, 1.06, .17, .25), (0, .78, 1.06, .15, .21), (0, .9, 1.04, .13, .17),
            (0, 1.0, .98, .12, .15), (0, 1.12, .9, .1, .12), (0, 1.22, .84, .085, .09), (0, 1.27, .8, .07, .07)], 18))
    parts.append(tube("c_dewlap", [(0, .55, .7, .05, .1), (0, .7, .78, .04, .12), (0, .86, .88, .03, .08)], 10))
    for s, sx in (("l", 1), ("r", -1)):
        parts.append(tube("c_fl" + s, [(sx * .19, .48, .85, .1, .13), (sx * .19, .47, .58, .075, .08), (sx * .19, .48, .4, .062, .062), (sx * .19, .49, .2, .05, .05), (sx * .19, .5, .07, .058, .06), (sx * .19, .51, .0, .062, .068)], 10))
        parts.append(tube("c_hl" + s, [(sx * .2, -.62, .92, .12, .2), (sx * .21, -.55, .64, .085, .11), (sx * .19, -.7, .42, .062, .062), (sx * .19, -.66, .2, .05, .05), (sx * .19, -.64, .07, .058, .06), (sx * .19, -.63, 0, .062, .068)], 10))
        parts.append(cone("c_ear", (sx * .1, 1.0, 1.08), (sx * .22, .98, 1.06), .04))
        parts.append(tube("c_horn" + s, [(sx * .07, 1.0, 1.12, .03, .03), (sx * .16, .98, 1.15, .022, .022), (sx * .22, 1.03, 1.24, .014, .014), (sx * .23, 1.08, 1.3, .004, .004)], 8, True))
    parts.append(tube("c_tail", [(0, -.88, 1.15, .035, .035), (0, -.92, .9, .03, .03), (0, -.92, .6, .025, .025), (0, -.92, .42, .05, .05), (0, -.92, .32, .02, .02)], 8))
    ob = fuse(parts, "cow", .012, 7000)

    def region(c, n):
        f, z, x = -c.y, c.z, abs(c.x)
        if z < .05: return HOOF
        if z > 1.1 and f > .95 and x > .1: return HORN
        if f > 1.17: return POINTS   # the muzzle
        if f > .95 and z > .98 and x > .14: return POINTS   # the ears
        return COAT
    paint(ob, region)
    arm = armature("cow_rig", [
        ("hips", (0, -.65, 1.05), (0, -.2, 1.0), None), ("spine", (0, -.2, 1.0), (0, .4, 1.0), "hips"), ("chest", (0, .4, 1.0), (0, .7, 1.05), "spine"),
        ("neck1", (0, .7, 1.05), (0, .95, 1.04), "chest"), ("head", (0, .95, 1.04), (0, 1.27, .8), "neck1"),
        ("tail1", (0, -.88, 1.15), (0, -.92, .7), "hips"), ("tail2", (0, -.92, .7), (0, -.92, .32), "tail1")]
        + [b for s, sx in (("L", 1), ("R", -1)) for b in [
            (f"fupper.{s}", (sx * .2, .48, 1.0), (sx * .2, .47, .55), "chest"), (f"flower.{s}", (sx * .2, .47, .55), (sx * .2, .49, .14), f"fupper.{s}"), (f"fhoof.{s}", (sx * .2, .49, .14), (sx * .2, .51, 0), f"flower.{s}"),
            (f"hupper.{s}", (sx * .21, -.62, 1.02), (sx * .22, -.55, .62), "hips"), (f"hlower.{s}", (sx * .22, -.55, .62), (sx * .2, -.66, .14), f"hupper.{s}"), (f"hhoof.{s}", (sx * .2, -.66, .14), (sx * .2, -.63, 0), f"hlower.{s}")]])
    rig(ob, arm)
    return arm, ob


# ---------------------------------------------------------------- a hound: deep chest, tucked waist, long legs
def hound():
    body = [(0, -.43, .6, .03, .03), (0, -.4, .6, .08, .08), (0, -.3, .59, .095, .1), (0, -.12, .58, .085, .09), (0, .06, .56, .105, .15),
            (0, .18, .56, .11, .17), (0, .27, .62, .08, .1), (0, .34, .69, .062, .07), (0, .41, .75, .058, .062), (0, .47, .78, .058, .055),
            (0, .53, .765, .04, .038), (0, .59, .748, .026, .027), (0, .64, .738, .016, .017), (0, .66, .735, .008, .008)]
    parts = [tube("d_body", body, 16)]
    for s, sx in (("l", 1), ("r", -1)):
        parts.append(tube("d_fl" + s, [(sx * .07, .2, .5, .05, .06), (sx * .07, .19, .32, .026, .028), (sx * .07, .2, .12, .018, .018), (sx * .07, .22, .02, .022, .025), (sx * .07, .235, 0, .02, .022)], 8))
        parts.append(tube("d_hl" + s, [(sx * .07, -.3, .58, .045, .07), (sx * .075, -.29, .5, .05, .08), (sx * .085, -.25, .38, .04, .05), (sx * .078, -.36, .2, .022, .024), (sx * .075, -.33, .06, .02, .02), (sx * .075, -.31, .01, .024, .026), (sx * .075, -.3, 0, .022, .024)], 8))
        parts.append(tube("d_ear", [(sx * .03, .45, .815, .02, .008), (sx * .055, .42, .815, .022, .007), (sx * .075, .39, .79, .012, .005)], 8))
    parts.append(tube("d_tail", [(0, -.4, .6, .02, .02), (0, -.5, .48, .015, .015), (0, -.52, .32, .012, .012), (0, -.48, .22, .008, .008)], 6))
    ob = fuse(parts, "hound", .006, 3200)
    paint(ob, lambda c, n: HOOF if c.z < .015 else (POINTS if -c.y > .6 else COAT))
    arm = armature("hound_rig", [
        ("hips", (0, -.3, .58), (0, -.05, .57), None), ("spine", (0, -.05, .57), (0, .22, .6), "hips"), ("neck1", (0, .22, .6), (0, .44, .77), "spine"),
        ("head", (0, .44, .77), (0, .66, .735), "neck1"), ("tail1", (0, -.4, .6), (0, -.51, .4), "hips"), ("tail2", (0, -.51, .4), (0, -.48, .22), "tail1")]
        + [b for s, sx in (("L", 1), ("R", -1)) for b in [
            (f"fupper.{s}", (sx * .07, .2, .56), (sx * .07, .19, .32), "spine"), (f"flower.{s}", (sx * .07, .19, .32), (sx * .07, .235, 0), f"fupper.{s}"),
            (f"hupper.{s}", (sx * .075, -.3, .56), (sx * .085, -.25, .38), "hips"), (f"hlower.{s}", (sx * .085, -.25, .38), (sx * .075, -.3, 0), f"hupper.{s}")]])
    rig(ob, arm)
    return arm, ob


# ---------------------------------------------------------------- red deer of the park: a hind, or a stag with his antlers
def deer(stag=False):
    body = [(0, -.66, 1.02, .04, .04), (0, -.62, 1.0, .11, .14), (0, -.52, .98, .17, .22), (0, -.3, .96, .18, .23), (0, -.05, .95, .19, .26),
            (0, .18, .98, .18, .27), (0, .32, 1.02, .15, .24), (0, .42, 1.12, .11, .17), (0, .5, 1.26, .085, .12), (0, .57, 1.4, .07, .095),
            (0, .62, 1.5, .07, .08), (0, .68, 1.52, .068, .075), (0, .76, 1.47, .05, .06), (0, .84, 1.41, .036, .042), (0, .88, 1.38, .025, .03)]
    parts = [tube("e_body", body, 18)]
    fl = [(.1, .3, .92, .07, .09), (.1, .29, .7, .045, .05), (.1, .3, .5, .03, .032), (.1, .31, .3, .022, .024), (.1, .32, .08, .022, .024), (.1, .33, .02, .026, .028), (.1, .335, 0, .026, .03)]
    hl = [(.11, -.5, .95, .08, .15), (.12, -.42, .72, .06, .08), (.11, -.56, .5, .032, .035), (.1, -.52, .3, .022, .024), (.1, -.5, .08, .022, .024), (.1, -.495, .02, .026, .028), (.1, -.49, 0, .026, .03)]
    for s_, L in (("l", fl), ("r", mirror(fl))): parts.append(tube("e_fleg_" + s_, L, 10))
    for s_, L in (("l", hl), ("r", mirror(hl))): parts.append(tube("e_hleg_" + s_, L, 10))
    for sx in (1, -1): parts.append(tube("e_ear", [(sx * .04, .66, 1.56, .03, .012), (sx * .09, .64, 1.62, .035, .012), (sx * .14, .62, 1.67, .012, .006)], 8))
    parts.append(tube("e_tail", [(0, -.64, 1.0, .03, .03), (0, -.69, .93, .035, .025), (0, -.71, .86, .015, .015)], 8))
    keep = []
    if stag:
        for sx in (1, -1):
            keep.append(tube("e_antler", [(sx * .035, .64, 1.57, .02, .02), (sx * .1, .6, 1.72, .017, .017), (sx * .2, .52, 1.9, .014, .014), (sx * .26, .5, 2.05, .01, .01), (sx * .27, .53, 2.15, .004, .004)], 7))
            keep.append(tube("e_antler", [(sx * .07, .62, 1.64, .013, .013), (sx * .1, .72, 1.71, .009, .009), (sx * .11, .8, 1.74, .003, .003)], 6))
            keep.append(tube("e_antler", [(sx * .17, .54, 1.84, .011, .011), (sx * .2, .63, 1.92, .007, .007), (sx * .21, .68, 1.96, .003, .003)], 6))
            keep.append(tube("e_antler", [(sx * .25, .5, 2.02, .009, .009), (sx * .32, .46, 2.1, .006, .006), (sx * .35, .45, 2.16, .002, .002)], 6))
    ob = fuse(parts, "stag" if stag else "deer", .008, 5000, keep)

    def region(c, n, part):
        f, z, x = -c.y, c.z, abs(c.x)
        if "antler" in part: return HORN
        if z < .03: return HOOF
        if f < -.56 and z > .78 and z < 1.1: return WHITE   # the pale rump
        if f > .82: return POINTS   # the muzzle
        return COAT
    paint(ob, region)
    arm = armature(("stag" if stag else "deer") + "_rig", [
        ("hips", (0, -.55, 1.0), (0, -.15, .97), None), ("spine", (0, -.15, .97), (0, .25, .99), "hips"), ("chest", (0, .25, .99), (0, .42, 1.1), "spine"),
        ("neck1", (0, .42, 1.1), (0, .52, 1.3), "chest"), ("neck2", (0, .52, 1.3), (0, .62, 1.5), "neck1"), ("head", (0, .62, 1.5), (0, .88, 1.38), "neck2"),
        ("tail1", (0, -.65, 1.0), (0, -.71, .85), "hips"),
    ] + [b for s, sx in (("L", 1), ("R", -1)) for b in [
        (f"fupper.{s}", (sx * .1, .3, 1.0), (sx * .1, .29, .7), "chest"), (f"flower.{s}", (sx * .1, .29, .7), (sx * .1, .3, .45), f"fupper.{s}"),
        (f"fcannon.{s}", (sx * .1, .3, .45), (sx * .1, .32, .1), f"flower.{s}"), (f"fhoof.{s}", (sx * .1, .32, .1), (sx * .1, .335, 0), f"fcannon.{s}"),
        (f"hupper.{s}", (sx * .11, -.52, 1.02), (sx * .12, -.42, .72), "hips"), (f"hlower.{s}", (sx * .12, -.42, .72), (sx * .11, -.56, .5), f"hupper.{s}"),
        (f"hcannon.{s}", (sx * .11, -.56, .5), (sx * .1, -.5, .1), f"hlower.{s}"), (f"hhoof.{s}", (sx * .1, -.5, .1), (sx * .1, -.49, 0), f"hcannon.{s}")]])
    rig(ob, arm)
    return arm, ob


# ---------------------------------------------------------------- a goose
def goose():
    parts = [tube("g_body", [(0, -.24, .32, .02, .02), (0, -.2, .3, .09, .07), (0, -.08, .3, .14, .13), (0, .06, .3, .13, .13), (0, .15, .33, .08, .08)], 14)]
    parts.append(tube("g_neck", [(0, .14, .34, .055, .055), (0, .2, .46, .035, .035), (0, .22, .58, .03, .03), (0, .25, .64, .04, .038), (0, .3, .64, .03, .025)], 10))
    parts.append(tube("g_beak", [(0, .29, .635, .02, .016), (0, .35, .625, .012, .008), (0, .38, .62, .004, .003)], 8))
    for sx in (1, -1): parts.append(tube("g_leg", [(sx * .05, 0, .22, .02, .02), (sx * .05, .0, .1, .009, .009), (sx * .05, .02, .01, .01, .004), (sx * .05, .07, 0, .03, .004)], 6))
    ob = fuse(parts, "goose", .005, 1600)
    paint(ob, lambda c, n: BEAK if (-c.y > .3 or c.z < .2) else COAT)
    arm = armature("goose_rig", [("hips", (0, -.15, .3), (0, .1, .31), None), ("neck1", (0, .12, .34), (0, .22, .58), "hips"), ("head", (0, .22, .58), (0, .38, .62), "neck1"),
                                 ("legL", (.05, 0, .26), (.05, .02, 0), "hips"), ("legR", (-.05, 0, .26), (-.05, .02, 0), "hips")])
    rig(ob, arm)
    return arm, ob


# ---------------------------------------------------------------- movements
FPS = 24


def key_clip(arm, name, L, fn, step=2):
    if not arm.animation_data: arm.animation_data_create()
    act = bpy.data.actions.new(name); act.use_fake_user = True
    arm.animation_data.action = act
    n = max(2, round(L * FPS / step))
    for i in range(n + 1):
        t = L * i / n
        pose, root = fn(t, L)
        P.set_pose(arm, pose, root)
        for pb in arm.pose.bones: pb.keyframe_insert("rotation_quaternion", frame=1 + t * FPS)
        arm.pose.bones[arm.pose.bones[0].name].keyframe_insert("location", frame=1 + t * FPS)
    return act


def has(arm, b): return b in arm.pose.bones


def quad_moves(arm, kind):
    """stand, graze, walk (and lie for the hound): x turns are nods (+ down), legs swing about x (- forward)"""
    legs = [(f"f{p}.{s}", f"h{p}.{s}") for p in ("upper",) for s in ("L", "R")]
    big = kind in ("horse", "cow")
    def tailswish(p, t, k=1):
        if has(arm, "tail1"): P.add(p, "tail1", 0, 0, 14 * k * math.sin(t * 2.3) * (math.sin(t * .7) * .5 + .5))
        if has(arm, "tail2"): P.add(p, "tail2", 0, 0, 18 * k * math.sin(t * 2.3 - .8) * (math.sin(t * .7) * .5 + .5))

    def stand(t, L=6.0):
        p = {}; ph = 2 * math.pi * t / L
        P.add(p, "spine", .8 * math.sin(ph * 1.5)); P.add(p, "neck1", -6 + 4 * math.sin(ph), 0, 6 * math.sin(ph * .5))
        P.add(p, "head", 3 * math.sin(ph * 2 + 1), 0, 4 * math.sin(ph * .5 + .5)); tailswish(p, t)
        return p, (0, 0, .003 * math.sin(ph * 1.5))

    def graze(t, L=5.0):
        p = {}; ph = 2 * math.pi * t / L
        # the turns add up down the neck, so the head turns back up a little to end nose-down, not tucked under
        n1, n2, hd = {"horse": (66, 44, -58), "deer": (60, 40, -25), "stag": (60, 40, -25)}.get(kind, (34, 0, 18) if kind == "cow" else (40, 0, 18))
        P.add(p, "neck1", n1 + 2 * math.sin(ph * 3)); P.add(p, "neck2", n2) if has(arm, "neck2") else None
        if has(arm, "chest"): P.add(p, "chest", 6)
        P.add(p, "head", hd + 6 * math.sin(ph * 4), 0, 8 * math.sin(ph)); tailswish(p, t, .7)
        P.add(p, "fupper.L", -3); P.add(p, "fupper.R", 2)
        if has(arm, "flower.L"): P.add(p, "flower.L", 5)
        return p, (0, 0, -.004)

    def walk(t, L):
        p = {}; q = t / L
        for leg, off in (("hupper.L", 0), ("fupper.L", .25), ("hupper.R", .5), ("fupper.R", .75)):
            pp = (q + off) % 1
            sw = math.cos(2 * math.pi * pp)
            P.add(p, leg, 20 * sw)
            lo = leg.replace("upper", "lower"); fo = leg.replace("upper", "cannon"); ho = leg.replace("upper", "hoof")
            swing = max(0, math.sin(2 * math.pi * (pp - .5))) if pp > .5 else 0
            front = leg[0] == "f"
            if has(arm, lo): P.add(p, lo, (-50 if front else 35) * swing ** 1.2 * (1 if front else 1))
            if has(arm, fo): P.add(p, fo, (60 if front else -40) * swing ** 1.3)
            if has(arm, ho): P.add(p, ho, (-20 if front else 15) * swing)
        P.add(p, "neck1", -4 + 3 * math.cos(4 * math.pi * q)); P.add(p, "head", 2 * math.cos(4 * math.pi * q + 1)); tailswish(p, t, .5)
        P.add(p, "hips", 0, 2 * math.sin(2 * math.pi * q))
        return p, (0, 0, .008 * math.cos(4 * math.pi * q))

    def lie(t, L=6.0):
        # lying like a sphinx: elbows on the ground and forearms forward, hind legs folded under, head up
        p = {}; ph = 2 * math.pi * t / L
        for s, k in (("L", 1), ("R", -1)):
            P.add(p, f"fupper.{s}", 42, 0, k * 3); P.add(p, f"flower.{s}", -128)
            P.add(p, f"hupper.{s}", -52, 0, k * 6); P.add(p, f"hlower.{s}", 140)
        P.add(p, "spine", 2 + .8 * math.sin(ph)); P.add(p, "neck1", 4 + 2 * math.sin(ph)); P.add(p, "head", 10 + 3 * math.sin(ph * .5))
        P.add(p, "tail1", 35, 0, 25); P.add(p, "tail2", 20, 0, 30)
        return p, (0, 0, -.34)

    acts = [key_clip(arm, "stand", 6.0, stand), key_clip(arm, "graze", 5.0, graze)]
    gait = {"horse": 1.3, "cow": 1.5, "sheep": .9, "hound": .7, "deer": 1.2, "stag": 1.2}[kind]
    acts.append(key_clip(arm, "walk", gait, walk, 1))
    if kind == "hound": acts.append(key_clip(arm, "lie", 6.0, lie))
    return acts


def goose_moves(arm):
    def stand(t, L=4.0):
        p = {}; ph = 2 * math.pi * t / L
        P.add(p, "neck1", -5 + 6 * math.sin(ph)); P.add(p, "head", 5 * math.sin(ph * 2), 0, 15 * math.sin(ph * .5)); return p, (0, 0, 0)
    def graze(t, L=2.0):
        p = {}; ph = 2 * math.pi * t / L
        k = max(0, math.sin(ph)) ** 2
        P.add(p, "hips", 20 * k); P.add(p, "neck1", 50 * k); P.add(p, "head", 30 * k); return p, (0, 0, 0)
    def walk(t, L=.6):
        p = {}; ph = 2 * math.pi * t / L
        P.add(p, "legL", 25 * math.sin(ph)); P.add(p, "legR", -25 * math.sin(ph)); P.add(p, "hips", 0, 6 * math.sin(ph), 4 * math.sin(ph))
        P.add(p, "neck1", 6 * math.sin(ph * 2)); return p, (0, 0, .01 * abs(math.sin(ph)))
    return [key_clip(arm, "stand", 4.0, stand), key_clip(arm, "graze", 2.0, graze), key_clip(arm, "walk", .6, walk, 1)]


KINDS = {"horse": horse, "sheep": sheep, "cow": cow, "hound": hound, "goose": goose, "deer": deer, "stag": lambda: deer(True)}

if __name__ == "__main__":
    P.clear()
    made = []
    for i, (k, fn) in enumerate(KINDS.items()):
        if ONLY and k not in ONLY: continue
        arm, ob = fn()
        ob.name = k; ob.data.name = k
        ob.data.materials.append(P.flat("animal", (1, 1, 1)))
        made.append((k, arm, ob))
    if PREVIEW:
        for i, (k, arm, ob) in enumerate(made):
            arm.location.x = i * 1.8
            mat = bpy.data.materials.new("vc" + k); mat.use_nodes = True
            nt = mat.node_tree; b = nt.nodes["Principled BSDF"]; at = nt.nodes.new("ShaderNodeVertexColor"); at.layer_name = "Col"
            sep = nt.nodes.new("ShaderNodeSeparateColor"); nt.links.new(at.outputs["Color"], sep.inputs[0])
            ramp = nt.nodes.new("ShaderNodeValToRGB"); nt.links.new(sep.outputs[0], ramp.inputs[0])
            ramp.color_ramp.interpolation = "CONSTANT"
            cols = {COAT: (.25, .12, .05), POINTS: (.05, .04, .03), HOOF: (.08, .07, .06), MANE: (.03, .025, .02), HORN: (.6, .55, .45), BEAK: (.9, .45, .1)}
            if k == "sheep": cols[COAT] = (.75, .72, .62); cols[POINTS] = (.8, .76, .7)
            if k == "cow": cols[COAT] = (.03, .03, .03)
            if k == "goose": cols[COAT] = (.85, .85, .8)
            el = ramp.color_ramp.elements; el[0].color = (*cols[COAT], 1); el[0].position = 0
            el[1].position = .1; el[1].color = (*cols[POINTS], 1)
            for s, pos in ((HOOF, .23), (MANE, .36), (HORN, .61), (BEAK, .86)):
                e = el.new(pos); e.color = (*cols.get(s, (.5, .5, .5)), 1)
            nt.links.new(ramp.outputs["Color"], b.inputs["Base Color"])
            ob.data.materials.clear(); ob.data.materials.append(mat)
        for name in ("stand", "walk", "graze"):
            for k, arm, ob in made:
                act = bpy.data.actions.get(name)  # set below per armature
            P.preview(f"{PREVIEW}/animals-rest.png", target=(len(made) * .9 - .9, 0, .6), dist=5.5, az=60, el=10, res=(1400, 700), lens=40)
    for k, arm, ob in made:
        acts = goose_moves(arm) if k == "goose" else quad_moves(arm, k)
        for a in acts: a.name = f"{k}:{a.name.split('.')[0]}"
    if PREVIEW:
        for clip in ("walk", "graze"):
            for k, arm, ob in made:
                a = bpy.data.actions.get(f"{k}:{clip}")
                if a: arm.animation_data.action = a
            bpy.context.scene.frame_set(8)
            P.preview(f"{PREVIEW}/animals-{clip}.png", target=(len(made) * .9 - .9, 0, .6), dist=5.5, az=60, el=10, res=(1400, 700), lens=40)
    for k, arm, ob in made:
        # several armatures: the exporter finds each one's movements through its NLA tracks
        arm.location.x = 0; arm.animation_data.action = None
        for a in [a for a in bpy.data.actions if a.name.startswith(k + ":")]:
            tr = arm.animation_data.nla_tracks.new(); tr.name = a.name
            st = tr.strips.new(a.name, 1, a); tr.mute = True
    for k, arm, ob in made:
        ob.data.color_attributes.active_color = ob.data.color_attributes["Col"]
        for p in ob.data.polygons: p.use_smooth = True
    P.export(OUT, [o for _, arm, ob in made for o in (arm, ob)], True, export_vertex_color="ACTIVE", export_texcoords=False)
