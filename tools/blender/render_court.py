# Render one stop of a 3D court in Blender Cycles, photo-real: see SKILLS.md "Photo-real courts in Blender".
# usage: python render_court.py <glb> <cams.json> <stop> <out.png> <W> <H> <samples> <pano 0/1>
import bpy, sys, json, math, mathutils, os, numpy as np
a = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
glb, camsf, stop, out, W, H, SPP, PANO = a[0], a[1], int(a[2]), a[3], int(a[4]), int(a[5]), int(a[6]), int(a[7])
HERE = os.path.dirname(os.path.abspath(__file__)); PH = os.environ.get('PH') or os.path.join(HERE, 'ph')
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=glb)
sc = bpy.context.scene
cam3 = json.load(open(camsf))[stop]
# three (x, y, z) -> blender (x, -z, y)
px, py, pz = cam3['p']; P = mathutils.Vector((px, -pz, py))
q = mathutils.Quaternion((cam3['q'][3], cam3['q'][0], cam3['q'][1], cam3['q'][2]))
f3 = q @ mathutils.Vector((0, 0, -1)); F = mathutils.Vector((f3.x, -f3.z, f3.y))

# ---- clean up: lights from three, the old card grass, see-through far-tree cards ----
mats = {}; far_cards = []
for o in list(bpy.data.objects):
    if o.type == 'LIGHT' and o.data.type in ('SUN', 'AREA'): bpy.data.objects.remove(o)
    elif o.type == 'LIGHT' and o.data.type == 'POINT': o.data.energy = max(o.data.energy * 1500, 150); o.data.shadow_soft_size = .25   # the hearths: real firelight
    elif o.type == 'MESH' and len(o.data.polygons) <= 8 and o.material_slots and o.material_slots[0].material and any(n.type == 'BSDF_PRINCIPLED' and n.inputs['Emission Strength'].default_value > 0 and sum(n.inputs['Emission Color'].default_value[:3]) > .3 for n in o.material_slots[0].material.node_tree.nodes): bpy.data.objects.remove(o)   # the gold stop markers
for o in bpy.data.objects:
    if o.type == 'MESH':
        for s in o.material_slots:
            if s.material: mats.setdefault(s.material.name, []).append(o)
def imgs(m): return [n.image for n in m.node_tree.nodes if n.type == 'TEX_IMAGE' and n.image]
LMAX = float(os.environ.get('LANDMAX', '1e9'))   # Llys Rhosyr keeps its own photographed far land: only the near land gets the grass
land_mat = max((m for m in bpy.data.materials if m.name in mats), key=lambda m: max(max(o.dimensions) for o in mats[m.name]) if imgs(m) and max(max(o.dimensions) for o in mats[m.name]) < LMAX else 0)
print('land material', land_mat.name)
for name, objs in mats.items():
    if name != land_mat.name and not imgs(bpy.data.materials[name]) and all(max(o.dimensions[0], o.dimensions[1]) > 1000 and o.dimensions[2] > 30 for o in objs):
        for o in objs: o.material_slots[0].material = land_mat
        print('far land given the ground', name)
for name, objs in mats.items():
    m = bpy.data.materials[name]
    if len(objs) > 5000: [bpy.data.objects.remove(o) for o in objs]; print('removed grass cards', name)   # the old tufts
    elif not imgs(m) and len(objs) > 200 and len(objs[0].data.polygons) <= 8: far_cards = objs; print('far cards', name, len(objs))

# ---- far trees: a real tree (one of the near ones, linked, not copied) standing where each picture card stood ----
def wbb(o):
    cs = [o.matrix_world @ mathutils.Vector(c) for c in o.bound_box]; return min(c.x for c in cs), max(c.x for c in cs), min(c.y for c in cs), max(c.y for c in cs), min(c.z for c in cs), max(c.z for c in cs)
treeish = [o for o in bpy.data.objects if o.type == 'MESH' and o.material_slots and o.material_slots[0].material and imgs(o.material_slots[0].material) and imgs(o.material_slots[0].material)[0].size[0] == 512 and o.dimensions.z > 3]
groups = {}
for o in treeish:
    t = o.matrix_world.translation; groups.setdefault((round(t.x * 2), round(t.y * 2)), []).append(o)
protos = [g for g in groups.values() if len(g) >= 2][:40]
print('tree prototypes', len(protos))
import random; random.seed(7)
if protos:
    for c in far_cards:
        x0, x1, y0, y1, z0, z1 = wbb(c); h = z1 - z0; pr = random.choice(protos)
        bz = wbb(pr[0]); ph = max(wbb(o)[5] for o in pr) - bz[4]; k = h / max(ph, 1)
        rz = random.random() * 6.283; base = pr[0].matrix_world.translation.copy(); base.z = bz[4]
        M = mathutils.Matrix.Translation(((x0 + x1) / 2, (y0 + y1) / 2, z0)) @ mathutils.Matrix.Rotation(rz, 4, 'Z') @ mathutils.Matrix.Scale(k, 4) @ mathutils.Matrix.Translation(-base)
        for o in pr:
            n = o.copy(); n.data = o.data; n.parent = None; sc.collection.objects.link(n); n.matrix_world = M @ o.matrix_world
    for c in far_cards: bpy.data.objects.remove(c)

# ---- the sky: the real HDR photograph, turned so its sun sits where the court's sun is ----
w = bpy.data.worlds.new('sky'); sc.world = w; w.use_nodes = True; nt = w.node_tree; nt.nodes.clear()
env = nt.nodes.new('ShaderNodeTexEnvironment'); env.image = bpy.data.images.load(os.path.join(PH, os.environ.get('SKY', 'sky4k.hdr')))
iw, ih = env.image.size; px_ = np.array(env.image.pixels[:], dtype=np.float32).reshape(ih, iw, 4)
lum = px_[..., :3].sum(-1); iy, ix = np.unravel_index(lum.argmax(), lum.shape); u = (ix + .5) / iw
az_hdr = 2 * math.pi * (.5 - u)
sun3 = mathutils.Vector([float(v) for v in os.environ.get('SUN', '-35,58,40').split(',')]).normalized(); sunB = mathutils.Vector((sun3.x, -sun3.z, sun3.y)); az_t = math.atan2(sunB.y, sunB.x)
tc = nt.nodes.new('ShaderNodeTexCoord'); mp = nt.nodes.new('ShaderNodeMapping'); mp.inputs['Rotation'].default_value[2] = az_hdr - az_t
bg = nt.nodes.new('ShaderNodeBackground'); bg.inputs['Strength'].default_value = 1.0; ou = nt.nodes.new('ShaderNodeOutputWorld')
nt.links.new(tc.outputs['Generated'], mp.inputs['Vector']); nt.links.new(mp.outputs['Vector'], env.inputs['Vector']); nt.links.new(env.outputs['Color'], bg.inputs['Color']); nt.links.new(bg.outputs['Background'], ou.inputs['Surface'])
print('sun pixel', ix, iy, 'height', round(90 - 180 * (iy + .5) / ih, 1))

# ---- every material: rough, with bump from its own picture; no hashed transparency on solid things ----
for m in bpy.data.materials:
    if not m.use_nodes: continue
    t = m.node_tree; b = next((n for n in t.nodes if n.type == 'BSDF_PRINCIPLED'), None)
    if not b: continue
    b.inputs['Roughness'].default_value = max(b.inputs['Roughness'].default_value, .75)
    ims = [n for n in t.nodes if n.type == 'TEX_IMAGE']
    if m == land_mat or not ims or not b.inputs['Base Color'].is_linked: continue
    base = b.inputs['Base Color'].links[0].from_socket
    # relief: the stones (or boards, or reed) stand out, from the picture's own light and dark, on top of any normal map
    bump = t.nodes.new('ShaderNodeBump'); bump.inputs['Strength'].default_value = .7; bump.inputs['Distance'].default_value = .05
    if b.inputs['Normal'].is_linked: t.links.new(b.inputs['Normal'].links[0].from_socket, bump.inputs['Normal'])
    t.links.new(base, bump.inputs['Height']); t.links.new(bump.outputs['Normal'], b.inputs['Normal'])
    if m.blend_method in ('HASHED', 'BLEND') and b.inputs['Alpha'].is_linked: continue   # leaves and grass: no weathering
    # weathering: damp and moss gather in the hollows and corners, and at the foot of things
    ao = t.nodes.new('ShaderNodeAmbientOcclusion'); ao.samples = 8; ao.inputs['Distance'].default_value = .6
    mr2 = t.nodes.new('ShaderNodeMapRange'); mr2.inputs['From Min'].default_value = .35; mr2.inputs['From Max'].default_value = 1; mr2.inputs['To Min'].default_value = .55; mr2.inputs['To Max'].default_value = 0
    t.links.new(ao.outputs['AO'], mr2.inputs['Value'])
    mx = t.nodes.new('ShaderNodeMixRGB'); mx.blend_type = 'MULTIPLY'; mx.inputs['Color2'].default_value = (.32, .4, .2, 1)
    t.links.new(mr2.outputs['Result'], mx.inputs['Fac']); t.links.new(base, mx.inputs['Color1']); t.links.new(mx.outputs['Color'], b.inputs['Base Color'])

# ---- the ground: photographed grass and earth in world space, varied by noise ----
def tex(path, nc=False):
    n = lt.nodes.new('ShaderNodeTexImage'); n.image = bpy.data.images.load(path); n.projection = 'BOX'; n.projection_blend = .3
    if nc: n.image.colorspace_settings.name = 'Non-Color'
    return n
lt = land_mat.node_tree; lt.nodes.clear()
co = lt.nodes.new('ShaderNodeTexCoord'); mpp = lt.nodes.new('ShaderNodeMapping'); mpp.inputs['Scale'].default_value = (.22, .22, .22)
lt.links.new(co.outputs['Object'], mpp.inputs['Vector'])
d = tex(os.path.join(PH, 'aerial_grass_rock_Diffuse.jpg')); r = tex(os.path.join(PH, 'aerial_grass_rock_Rough.jpg'), True); nm = tex(os.path.join(PH, 'aerial_grass_rock_nor_gl.jpg'), True)
for n in (d, r, nm): lt.links.new(mpp.outputs['Vector'], n.inputs['Vector'])
mpf = lt.nodes.new('ShaderNodeMapping'); mpf.inputs['Scale'].default_value = (.013, .013, .013); lt.links.new(co.outputs['Object'], mpf.inputs['Vector'])
dfar = tex(os.path.join(PH, 'aerial_grass_rock_Diffuse.jpg')); lt.links.new(mpf.outputs['Vector'], dfar.inputs['Vector'])
cdat = lt.nodes.new('ShaderNodeCameraData'); far = lt.nodes.new('ShaderNodeMapRange'); far.inputs['From Min'].default_value = 40; far.inputs['From Max'].default_value = 250
lt.links.new(cdat.outputs['View Distance'], far.inputs['Value'])
dmix = lt.nodes.new('ShaderNodeMixRGB'); lt.links.new(far.outputs['Result'], dmix.inputs['Fac']); lt.links.new(d.outputs['Color'], dmix.inputs['Color1']); lt.links.new(dfar.outputs['Color'], dmix.inputs['Color2'])
noise = lt.nodes.new('ShaderNodeTexNoise'); noise.inputs['Scale'].default_value = .02; lt.links.new(co.outputs['Object'], noise.inputs['Vector'])
tint = lt.nodes.new('ShaderNodeMixRGB'); tint.blend_type = 'MULTIPLY'; tint.inputs['Fac'].default_value = 1; tint.inputs['Color2'].default_value = (.45, .82, .25, 1)
lt.links.new(dmix.outputs['Color'], tint.inputs['Color1'])
hsv = lt.nodes.new('ShaderNodeHueSaturation'); hsv.inputs['Saturation'].default_value = 1.0; lt.links.new(tint.outputs['Color'], hsv.inputs['Color'])
mr = lt.nodes.new('ShaderNodeMapRange'); mr.inputs['To Min'].default_value = .85; mr.inputs['To Max'].default_value = 1.15; lt.links.new(noise.outputs['Fac'], mr.inputs['Value']); lt.links.new(mr.outputs['Result'], hsv.inputs['Value'])
nmap = lt.nodes.new('ShaderNodeNormalMap'); lt.links.new(nm.outputs['Color'], nmap.inputs['Color'])
bs = lt.nodes.new('ShaderNodeBsdfPrincipled'); lt.links.new(hsv.outputs['Color'], bs.inputs['Base Color']); lt.links.new(r.outputs['Color'], bs.inputs['Roughness']); lt.links.new(nmap.outputs['Normal'], bs.inputs['Normal'])
o2 = lt.nodes.new('ShaderNodeOutputMaterial'); lt.links.new(bs.outputs['BSDF'], o2.inputs['Surface'])

# ---- real grass round the eye: Poly Haven grass clumps scattered over the land near the camera ----
gcol = bpy.data.collections.new('grass'); sc.collection.children.link(gcol)
for gid in ('grass_medium_01', 'grass_medium_02'):
    before = set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=os.path.join(PH, gid, gid + '.gltf'))
    for o in set(bpy.data.objects) - before:
        for c in o.users_collection: c.objects.unlink(o)
        gcol.objects.link(o); o.location = (0, 0, 0)
gcol.hide_render = False
# wild flowers: daisies and buttercups, a few to the square metre
fcol = bpy.data.collections.new('flowers'); sc.collection.children.link(fcol)
for nm_, col_ in (('daisy', (.9, .9, .85, 1)), ('buttercup', (.95, .75, .05, 1)), ('daisy2', (.92, .92, .9, 1))):
    me = bpy.data.meshes.new(nm_); import bmesh; bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=8, v_segments=4, radius=.012); bmesh.ops.scale(bm, vec=(1, 1, .35), verts=bm.verts); bmesh.ops.translate(bm, vec=(0, 0, .05), verts=bm.verts)
    bm.to_mesh(me); bm.free(); fm = bpy.data.materials.new(nm_); fm.use_nodes = True; fm.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = col_
    me.materials.append(fm); fo = bpy.data.objects.new(nm_, me); fcol.objects.link(fo); fo.location = (0, 0, -500)
land_objs = [o for o in mats.get(land_mat.name, []) if o.name in bpy.data.objects]
R = 70.0
for o in land_objs:
    gn = o.modifiers.new('grass', 'NODES'); g = bpy.data.node_groups.new('grass', 'GeometryNodeTree'); gn.node_group = g
    g.interface.new_socket('Geometry', in_out='INPUT', socket_type='NodeSocketGeometry'); g.interface.new_socket('Geometry', in_out='OUTPUT', socket_type='NodeSocketGeometry')
    N = g.nodes; L = g.links; gi = N.new('NodeGroupInput'); go = N.new('NodeGroupOutput')
    pos = N.new('GeometryNodeInputPosition'); dist = N.new('ShaderNodeVectorMath'); dist.operation = 'DISTANCE'; dist.inputs[1].default_value = o.matrix_world.inverted() @ P
    L.new(pos.outputs[0], dist.inputs[0])
    near = N.new('ShaderNodeMath'); near.operation = 'LESS_THAN'; near.inputs[1].default_value = R; L.new(dist.outputs['Value'], near.inputs[0])
    dens = N.new('ShaderNodeMapRange'); dens.inputs['From Min'].default_value = 3; dens.inputs['From Max'].default_value = R; dens.inputs['To Min'].default_value = 160; dens.inputs['To Max'].default_value = 10; L.new(dist.outputs['Value'], dens.inputs['Value'])
    sel = N.new('GeometryNodeSeparateGeometry'); sel.domain = 'FACE'; L.new(gi.outputs[0], sel.inputs['Geometry']); L.new(near.outputs[0], sel.inputs['Selection'])
    dp = N.new('GeometryNodeDistributePointsOnFaces'); L.new(sel.outputs['Selection'], dp.inputs['Mesh']); L.new(dens.outputs['Result'], dp.inputs['Density'])
    ci = N.new('GeometryNodeCollectionInfo'); ci.inputs['Collection'].default_value = gcol; ci.inputs['Separate Children'].default_value = True; ci.inputs['Reset Children'].default_value = True
    ip = N.new('GeometryNodeInstanceOnPoints'); ip.inputs['Pick Instance'].default_value = True
    L.new(dp.outputs['Points'], ip.inputs['Points']); L.new(ci.outputs[0], ip.inputs['Instance'])
    rr = N.new('FunctionNodeRandomValue'); rr.data_type = 'FLOAT_VECTOR'; rr.inputs['Max'].default_value = (0, 0, 6.283); L.new(rr.outputs['Value'], ip.inputs['Rotation'])
    rs = N.new('FunctionNodeRandomValue'); rs.inputs['Min'].default_value = .22; rs.inputs['Max'].default_value = .5; L.new(rs.outputs['Value'], ip.inputs['Scale'])
    ri = N.new('FunctionNodeRandomValue'); ri.data_type = 'INT'; ri.inputs['Max'].default_value = 9; L.new(ri.outputs['Value'], ip.inputs['Instance Index'])
    dp2 = N.new('GeometryNodeDistributePointsOnFaces'); dp2.inputs['Density'].default_value = 1.5; dp2.inputs['Seed'].default_value = 3; L.new(sel.outputs['Selection'], dp2.inputs['Mesh'])
    ci2 = N.new('GeometryNodeCollectionInfo'); ci2.inputs['Collection'].default_value = fcol; ci2.inputs['Separate Children'].default_value = True; ci2.inputs['Reset Children'].default_value = True
    ip2 = N.new('GeometryNodeInstanceOnPoints'); ip2.inputs['Pick Instance'].default_value = True; L.new(dp2.outputs['Points'], ip2.inputs['Points']); L.new(ci2.outputs[0], ip2.inputs['Instance'])
    ri2 = N.new('FunctionNodeRandomValue'); ri2.data_type = 'INT'; ri2.inputs['Max'].default_value = 2; ri2.inputs['Seed'].default_value = 5; L.new(ri2.outputs['Value'], ip2.inputs['Instance Index'])
    jo = N.new('GeometryNodeJoinGeometry'); L.new(gi.outputs[0], jo.inputs[0]); L.new(ip.outputs[0], jo.inputs[0]); L.new(ip2.outputs[0], jo.inputs[0]); L.new(jo.outputs[0], go.inputs[0])
for o in gcol.objects:
    for sl in o.material_slots:
        m = sl.material; t = m.node_tree; b = next((n for n in t.nodes if n.type == 'BSDF_PRINCIPLED'), None); out_ = next(n for n in t.nodes if n.type == 'OUTPUT_MATERIAL')
        if not b or m.get('lit'): continue
        m['lit'] = 1; tr = t.nodes.new('ShaderNodeBsdfTranslucent'); mx = t.nodes.new('ShaderNodeMixShader'); mx.inputs['Fac'].default_value = .35
        if b.inputs['Base Color'].is_linked:
            src = b.inputs['Base Color'].links[0].from_socket; g2 = t.nodes.new('ShaderNodeMixRGB'); g2.blend_type = 'MULTIPLY'; g2.inputs['Fac'].default_value = 1; g2.inputs['Color2'].default_value = (.62, 1.0, .38, 1); b.inputs['Specular IOR Level'].default_value = .15
            t.links.new(src, g2.inputs['Color1']); t.links.new(g2.outputs['Color'], b.inputs['Base Color']); t.links.new(g2.outputs['Color'], tr.inputs['Color'])
        t.links.new(b.outputs['BSDF'], mx.inputs[1]); t.links.new(tr.outputs['BSDF'], mx.inputs[2]); t.links.new(mx.outputs['Shader'], out_.inputs['Surface'])
gcol.hide_render = True   # the originals at the origin stay hidden; instances still render
for o in gcol.objects: o.hide_render = False
gcol.hide_render = False
for o in gcol.objects: o.location = (0, 0, -500)

# ---- the sea, where a court has one (SEA = its height in the scene): calm water with small waves ----
if os.environ.get('SEA'):
    bpy.ops.mesh.primitive_plane_add(size=1); sea = bpy.context.active_object; sea.name = 'sea'; sea.scale = (90000, 90000, 1); sea.location = (P.x, P.y, float(os.environ['SEA']))
    smat = bpy.data.materials.new('sea'); smat.use_nodes = True; st_ = smat.node_tree; sb = st_.nodes['Principled BSDF']
    sb.inputs['Base Color'].default_value = (.01, .035, .04, 1); sb.inputs['Roughness'].default_value = .06; sb.inputs['IOR'].default_value = 1.33
    wn = st_.nodes.new('ShaderNodeTexNoise'); wn.inputs['Scale'].default_value = .35; wn.inputs['Detail'].default_value = 8
    wb = st_.nodes.new('ShaderNodeBump'); wb.inputs['Strength'].default_value = .12; st_.links.new(wn.outputs['Fac'], wb.inputs['Height']); st_.links.new(wb.outputs['Normal'], sb.inputs['Normal'])
    sea.data.materials.append(smat)

# ---- haze: a low slab of thin air over the land, so far hills go soft and blue; rays upward leave it at once ----
HZ = float(os.environ.get('HAZE', '0.00012'))
if HZ > 0:
    bpy.ops.mesh.primitive_cube_add(size=1); hz = bpy.context.active_object; hz.name = 'haze'
    hz.scale = (30000, 30000, 400); hz.location = (P.x, P.y, P.z - 150 + 200)
    hm = bpy.data.materials.new('haze'); hm.use_nodes = True; ht = hm.node_tree; ht.nodes.clear()
    hv = ht.nodes.new('ShaderNodeVolumePrincipled'); hv.inputs['Density'].default_value = HZ; hv.inputs['Color'].default_value = (.8, .87, 1, 1); hv.inputs['Anisotropy'].default_value = .4
    ho = ht.nodes.new('ShaderNodeOutputMaterial'); ht.links.new(hv.outputs['Volume'], ho.inputs['Volume']); hz.data.materials.append(hm)
    hz.visible_shadow = False

# ---- flames on the hearths (the browser's flame cards don't come across): glowing tongues of fire under each fire light ----
fm_ = bpy.data.materials.new('flame'); fm_.use_nodes = True; ft = fm_.node_tree; ft.nodes.clear()
fe = ft.nodes.new('ShaderNodeEmission'); fe.inputs['Color'].default_value = (1, .33, .05, 1); fe.inputs['Strength'].default_value = 7
ftr = ft.nodes.new('ShaderNodeBsdfTransparent'); flw = ft.nodes.new('ShaderNodeLayerWeight'); flw.inputs['Blend'].default_value = .6
fmx = ft.nodes.new('ShaderNodeMixShader'); fo2 = ft.nodes.new('ShaderNodeOutputMaterial')
ft.links.new(flw.outputs['Facing'], fmx.inputs['Fac']); ft.links.new(fe.outputs[0], fmx.inputs[1]); ft.links.new(ftr.outputs[0], fmx.inputs[2]); ft.links.new(fmx.outputs[0], fo2.inputs['Surface'])
dg0 = bpy.context.evaluated_depsgraph_get(); import random as _r; _r.seed(3)
for L_ in [o for o in bpy.data.objects if o.type == 'LIGHT' and o.data.type == 'POINT']:
    h_, lc, *_ = sc.ray_cast(dg0, L_.matrix_world.translation, mathutils.Vector((0, 0, -1)), distance=2.5)
    if not h_: continue
    for k in range(5):
        a_ = k * 1.26 + _r.random(); r0 = .08 + _r.random() * .1; ht_ = .35 + _r.random() * .35
        bpy.ops.mesh.primitive_cone_add(vertices=8, radius1=.09 + _r.random() * .05, radius2=0, depth=ht_, location=(lc.x + math.cos(a_) * r0, lc.y + math.sin(a_) * r0, lc.z + .1 + ht_ / 2))
        fo_ = bpy.context.active_object; fo_.data.materials.append(fm_); fo_.visible_shadow = False

# ---- the camera at the stop, at eye height above the ground ----
dg = bpy.context.evaluated_depsgraph_get()
# look down from just above the eye (never from high up, or indoors stops would land on the roof)
hit, loc, *_ = sc.ray_cast(dg, P + mathutils.Vector((0, 0, .4)), mathutils.Vector((0, 0, -1)), distance=6)
if hit: P.z = max(P.z, loc.z + 1.6)
cd = bpy.data.cameras.new('cam'); co_ = bpy.data.objects.new('cam', cd); sc.collection.objects.link(co_); sc.camera = co_
co_.location = P; co_.rotation_euler = F.to_track_quat('-Z', 'Y').to_euler()
if PANO: cd.type = 'PANO'; cd.panorama_type = 'EQUIRECTANGULAR'; co_.rotation_euler = (math.pi / 2, 0, math.atan2(F.y, F.x) - math.pi / 2)
else: cd.sensor_fit = 'VERTICAL'; cd.angle_y = math.radians(cam3['fov'])
cd.clip_start = .1; cd.clip_end = 20000
r_ = sc.render; r_.engine = 'CYCLES'; sc.cycles.device = 'CPU'
try:   # a graphics card, where there is one (Ifan's PC), is many times faster
    cp = bpy.context.preferences.addons['cycles'].preferences
    for kind in ('OPTIX', 'CUDA', 'HIP', 'ONEAPI', 'METAL'):
        try:
            cp.compute_device_type = kind; cp.get_devices()
            if any(d.type == kind for d in cp.devices): [setattr(d, 'use', d.type == kind) for d in cp.devices]; sc.cycles.device = 'GPU'; print('GPU', kind); break
        except TypeError: pass
except Exception as e: print('no GPU', e)
sc.cycles.samples = SPP; sc.cycles.use_denoising = True
sc.cycles.max_bounces = 6; sc.cycles.volume_bounces = 0; sc.cycles.volume_step_rate = 4; sc.cycles.use_adaptive_sampling = True
r_.resolution_x = W; r_.resolution_y = H; r_.resolution_percentage = 100; r_.filepath = out
sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - Medium High Contrast'
bpy.ops.render.render(write_still=True); print('wrote', out)
