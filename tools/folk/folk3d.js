/* The people (and, from animals.glb, the animals) of the 3D courts.
   Made by tools/folk/make_people.py (MakeHuman bodies, skins and hair, CC0; clothes and movements made there) and
   tools/folk/make_animals.py, packed with gltf-transform (meshopt), kept in src/static/court/folk/.
   Each person is put together in the browser from the parts of one of five bodies (three men of different ages,
   two women): skin (face, neck, hands, eyes), clothes (tunic, skirt or long robe, hose, cloak, hood and cape, veil,
   belt, shoes) and hair (hair, beard, brows, lashes). The parts of each kind are merged into one mesh, so a person is
   three draw calls; clothes take their colours from a small palette per person (a vertex "slot" picks the colour).
   Movements (stand, walk, sit and eat, sit and talk, work, stand guard, hold a jug, recite) are shared by all bodies.

   folk({ THREE, scene, small, base }) returns { person, walker, animal, update, ready, list }. */
import { GLTFLoader } from "three/examples/jsm/loaders/GLTFLoader.js";
import { MeshoptDecoder } from "three/examples/jsm/libs/meshopt_decoder.module.js";
import * as SkeletonUtils from "three/examples/jsm/utils/SkeletonUtils.js";
import { mergeGeometries } from "three/examples/jsm/utils/BufferGeometryUtils.js";

const SLOT = { tunic: 0, skirt: 0, skirt_long: 0, hose: 1, cloak: 2, hood: 3, cape: 3, veil: 4, veil2: 4, belt: 5, shoes: 6 };
const SKIN = { skin: 1, eyes: 1 }, HAIRP = (k) => k.startsWith("hair_") || k === "beard" || k === "brows" || k === "lashes";
const SIT_H = 0.47;          // the seat height the sitting movements were made for (make_people.py)
const WALK_SPEED = 1.29;     // metres a second at the walk's own pace
export const FOLK_V = 1;

export function folk({ THREE, scene, small = false, base, shadows = true, R = Math.random }) {
  const BASE = base || new URL("court/folk/", import.meta.url).href;
  const loader = new GLTFLoader(); loader.setMeshoptDecoder(MeshoptDecoder);
  const load = (f) => new Promise((ok, no) => loader.load(BASE + f, ok, undefined, no));
  const bodies = {}, clips = {}, animals = {}, list = [], cache = new Map();
  let hairTex = null;

  // ---------- materials
  const clothBase = { roughness: .93, metalness: 0, side: 2 };   // both sides: the skirts are open surfaces
  function clothMat(pal, scale) {
    const m = new THREE.MeshStandardMaterial(clothBase);
    const u = { pal: { value: pal }, restK: { value: scale } };
    m.onBeforeCompile = (sh) => {
      Object.assign(sh.uniforms, u);
      sh.vertexShader = "attribute float slot;\nvarying float vSlot;\nvarying vec3 vRest;\nuniform float restK;\n" +
        sh.vertexShader.replace("#include <begin_vertex>", "#include <begin_vertex>\nvSlot = slot; vRest = position * restK;");
      sh.fragmentShader = "uniform vec3 pal[7];\nvarying float vSlot;\nvarying vec3 vRest;\n" +
        "float fh(vec3 p){ p = fract(p * .3183099 + .1); p *= 17.; return fract(p.x * p.y * p.z * (p.x + p.y + p.z)); }\n" +
        "float fn(vec3 x){ vec3 i = floor(x), f = fract(x); f = f * f * (3. - 2. * f);\n" +
        " return mix(mix(mix(fh(i), fh(i + vec3(1,0,0)), f.x), mix(fh(i + vec3(0,1,0)), fh(i + vec3(1,1,0)), f.x), f.y),\n" +
        "            mix(mix(fh(i + vec3(0,0,1)), fh(i + vec3(1,0,1)), f.x), mix(fh(i + vec3(0,1,1)), fh(i + vec3(1,1,1)), f.x), f.y), f.z); }\n" +
        sh.fragmentShader.replace("#include <color_fragment>", `#include <color_fragment>
          int si = int(vSlot + .5);
          vec3 cc = pal[si];
          float nn = fn(vRest * 26.) * .45 + fn(vRest * 5.) * .55;
          float hem = smoothstep(.0, .5, vRest.y);            // dust toward the hem
          diffuseColor.rgb *= cc * (.8 + .3 * nn) * (.86 + .14 * hem);`);
    };
    m.customProgramCacheKey = () => "folk-cloth";
    return m;
  }
  const C = (h) => new THREE.Color(h);

  // ---------- loading
  const ready = Promise.all([load("people.glb"), load("moves.glb")]).then(([pg, mg]) => {
    pg.scene.updateMatrixWorld(true);
    pg.scene.children.forEach((root) => {
      root.traverse((o) => { if (o.isBone) o.name = o.name.replace(/_\d+$/, ""); });   // the loader numbers repeated names
      const parts = {};
      root.traverse((o) => { if (o.isSkinnedMesh) parts[o.name.replace(root.name + "_", "")] = o; });
      if (!parts.skin) return;
      const hips = root.getObjectByName("hips");
      bodies[root.name] = { root, parts, hip: hips.position.clone(), skinMat: parts.skin.material };
      parts.skin.material.roughness = .58; parts.skin.material.metalness = 0;
      if (!hairTex) for (const k in parts) if (HAIRP(k)) { hairTex = parts[k].material.map; break; }
    });
    const ref = bodies.m1.hip;
    const boneNames = new Set(); bodies.m1.root.traverse((o) => { if (o.isBone) boneNames.add(o.name); });
    for (const cl of mg.animations) {
      cl.tracks = cl.tracks.filter((t) => boneNames.has(t.name.split(".")[0]) && (t.name.endsWith(".quaternion") || t.name === "hips.position"));
      clips[cl.name] = { m1: cl };
      for (const b in bodies) if (b !== "m1") {   // each body stands at its own hip height
        const c2 = cl.clone(), d = bodies[b].hip.clone().sub(ref);
        const tr = c2.tracks.find((t) => t.name === "hips.position");
        if (tr) { tr.values = tr.values.slice(); for (let i = 0; i < tr.values.length; i += 3) { tr.values[i] += d.x; tr.values[i + 1] += d.y; tr.values[i + 2] += d.z; } }
        clips[cl.name][b] = c2;
      }
    }
    list.forEach(make);
    return true;
  }).catch((e) => { console.warn("folk", e); return false; });

  // the parts of one kind, merged (cached by body and parts)
  const GET = ["getX", "getY", "getZ", "getW"];
  const comp = (a, i, j) => a[GET[j]](i);
  function floatAttr(a, size) {
    const n = a.count, out = new Float32Array(n * size);
    for (let i = 0; i < n; i++) for (let j = 0; j < size; j++) out[i * size + j] = comp(a, i, j);
    return new THREE.BufferAttribute(out, size);
  }
  function merged(body, names, kind) {
    const key = body + ":" + kind + ":" + names.join(",");
    if (cache.has(key)) return cache.get(key);
    const gs = names.map((k) => {
      const src = bodies[body].parts[k].geometry, g = new THREE.BufferGeometry(), n = src.attributes.position.count;
      g.setIndex(src.index ? Array.from(src.index.array) : null);
      g.setAttribute("position", floatAttr(src.attributes.position, 3));
      g.setAttribute("normal", floatAttr(src.attributes.normal, 3));
      g.setAttribute("uv", src.attributes.uv ? floatAttr(src.attributes.uv, 2) : new THREE.BufferAttribute(new Float32Array(n * 2), 2));
      const si = new Uint16Array(n * 4); for (let i = 0; i < n; i++) for (let j = 0; j < 4; j++) si[i * 4 + j] = comp(src.attributes.skinIndex, i, j);
      g.setAttribute("skinIndex", new THREE.Uint16BufferAttribute(si, 4));
      g.setAttribute("skinWeight", floatAttr(src.attributes.skinWeight, 4));
      if (kind === "cloth") g.setAttribute("slot", new THREE.BufferAttribute(new Float32Array(n).fill(SLOT[k]), 1));
      return g;
    });
    const g = mergeGeometries(gs);
    g.computeBoundingSphere(); g.boundingSphere.radius += 1.2;   // room for the movements
    cache.set(key, g);
    return g;
  }

  // ---------- a person
  // o: as the old court person(): woman, sit (seat height), arms ("down", "table", "work", "spear", "hold", "recite", "talk"),
  //    tunic, hose, cloak, hood, veil, girdle, beard, hair (colour), long (a robe to the ground), old, shield (material), jug
  const HAIRC = [0x2b1f16, 0x3d2a1b, 0x5a3c22, 0x6e5a40, 0x231a14, 0x7a4a26];
  function pickBody(o) {
    if (o.body) return o.body;
    if (o.woman) return o.old || R() < .35 ? "w2" : "w1";
    const grey = o.hair === 0x8a7a68 || o.old;
    if (grey) return "m3";
    return o.beard && R() < .55 ? "m2" : "m1";
  }
  function person(x, y, z, ry, o = {}) {
    const p = { x, y, z, ry, o, body: pickBody(o), seed: R(), obj: null };
    list.push(p);
    if (bodies.m1) make(p);
    return p;
  }
  function clipFor(o) {
    if (o.walk) return "walk";
    if (o.sit) return o.arms === "talk" || (o.arms !== "table" && R() < .4) ? "sittalk" : "sit";
    return { work: "work", spear: "guard", hold: "hold", recite: "recite", talk: "recite" }[o.arms] || "idle";
  }
  function make(p) {
    const o = p.o, b = bodies[p.body], woman = p.body[0] === "w";
    const root = SkeletonUtils.clone(b.root);
    const ref = root.getObjectByName(p.body + "_skin") || [...root.children].find((c) => c.isSkinnedMesh);
    const skel = ref.skeleton, bindM = ref.bindMatrix.clone(), local = ref.matrix.clone();
    const drop = []; root.traverse((c) => { if (c.isSkinnedMesh) drop.push(c); }); drop.forEach((c) => c.parent.remove(c));
    // which parts this person wears
    const has = (k) => !!b.parts[k];
    const cloth = ["tunic", "belt", "shoes"];
    cloth.push(o.long && has("skirt_long") ? "skirt_long" : "skirt");
    if (!woman && !o.long) cloth.push("hose");
    if (o.cloak) cloth.push("cloak");
    if (woman) cloth.push("veil", "veil2");
    else if (o.hood) cloth.push("hood", "cape");
    const hair = ["brows", "lashes"];
    if (!woman && !o.hood) {
      const hs = Object.keys(b.parts).filter((k) => k.startsWith("hair_"));
      hair.push(hs[(p.seed * hs.length) | 0]);
    }
    if (!woman && o.beard && has("beard")) hair.push("beard");
    const sk = ["skin", "eyes"].filter(has);
    const mk = (g, mat) => {
      const m = new THREE.SkinnedMesh(g, mat);
      m.matrix.copy(local); m.matrix.decompose(m.position, m.quaternion, m.scale);
      m.bind(skel, bindM); m.castShadow = shadows; m.receiveShadow = !small; m.frustumCulled = true;
      root.add(m); return m;
    };
    const pal = [o.tunic || 0xa6936f, o.hose || 0x6a5038, o.cloak || 0x6a5038, o.hood || 0x6a5038, o.veil || 0xd6cfbf, woman ? (o.girdle || 0x8a5532) : 0x3d2b1e, 0x2e2119].map(C);
    mk(merged(p.body, sk, "skin"), b.skinMat);
    mk(merged(p.body, cloth.filter(has), "cloth"), clothMat(pal, ref.scale.x));
    const hc = C(o.hair || HAIRC[(p.seed * 97 | 0) % HAIRC.length]).multiplyScalar(1.7);
    mk(merged(p.body, hair.filter(has), "hair"), new THREE.MeshStandardMaterial({ map: hairTex, color: hc, alphaTest: .45, side: THREE.DoubleSide, roughness: .75 }));
    root.position.set(p.x, p.y + (o.sit ? o.sit - SIT_H : 0), p.z); root.rotation.set(0, p.ry, 0);
    if (o.h) root.scale.setScalar(o.h);
    scene.add(root);
    const mixer = new THREE.AnimationMixer(root);
    p.obj = root; p.mixer = mixer; p.acts = {};
    p.play = (name, fade = .35, scale = 1) => {
      const cl = clips[name] && clips[name][p.body]; if (!cl) return;
      let a = p.acts[name]; if (!a) { a = p.acts[name] = mixer.clipAction(cl); }
      a.timeScale = scale;
      if (p.cur === a) return;
      a.reset(); a.play();
      if (p.cur) p.cur.crossFadeTo(a, fade, false); else a.time = p.seed * cl.duration;
      p.cur = a;
    };
    p.play(clipFor(o), 0);
    // what they hold: kept upright, carried by the hand
    p.props = [];
    const hold = (obj, bone, off) => { root.add(obj); p.props.push({ obj, bone: root.getObjectByName(bone), off: new THREE.Vector3(...off) }); };
    if (o.arms === "spear" && PROPS.spear) { hold(PROPS.spear(), "fingersR", [0, 0, 0]); if (PROPS.shield) hold(PROPS.shield(o.shield), "handL", [-.06, -.05, .1]); }
    if (o.arms === "hold" && o.jug && PROPS.jug) hold(PROPS.jug(), "fingersR", [0, -.12, 0]);
    p.acc = 0; p.k = list.indexOf(p) % 4;
    mixer.update(0); placeProps(p);
  }
  const PROPS = {};
  const _v = new THREE.Vector3(), _m = new THREE.Matrix4();
  function placeProps(p) {
    if (!p.props.length) return;
    p.obj.updateMatrixWorld(true);
    _m.copy(p.obj.matrixWorld).invert();
    for (const q of p.props) { q.bone.getWorldPosition(_v); _v.applyMatrix4(_m); q.obj.position.copy(_v).add(q.off); }
  }

  // ---------- each frame: move the near ones every frame, the far ones now and then, hide the very far
  let frameN = 0;
  function update(dt, cam) {
    frameN++;
    for (const p of list) {
      if (!p.obj) continue;
      const d = Math.hypot(p.obj.position.x - cam.x, p.obj.position.z - cam.z);
      const vis = d < (small ? 110 : 180); p.obj.visible = vis; if (!vis) continue;
      p.acc += dt;
      const every = d < 25 ? 1 : d < 60 ? 2 : 4;
      if ((frameN + p.k) % every === 0) { p.mixer.update(p.acc); p.acc = 0; if (d < 40) placeProps(p); }
    }
    updateBeasts(dt, cam);
  }

  // ---------- animals (animals.glb, made by make_animals.py: a Welsh cob, Welsh Mountain sheep, Welsh Black cattle,
  // a hound, a goose and red deer, each with its movements "kind:clip"). The colour regions are in the vertex colour (red = region / 8,
  // green = a little shading), so one model takes any coat. Horses, hounds and geese near the court are alive (a skeleton and
  // their movements); the flocks and herds out on the land are still poses, baked once and drawn together (one draw call a
  // pose), so forty sheep cost hardly more than one.
  const REG = 8;   // coat, points (legs, muzzle, ears, face), hoof, mane and tail, white, horn, eye, beak
  const animalsList = [], herds = new Map(), beasts = {};
  function beastMat(pal, inst) {
    const m = new THREE.MeshStandardMaterial({ roughness: .86, metalness: 0, vertexColors: true });
    const u = { apal: { value: pal } };
    m.onBeforeCompile = (sh) => {
      Object.assign(sh.uniforms, u);
      sh.vertexShader = (inst ? "attribute vec3 coat;\n" : "") + "varying vec3 vCoat;\nvarying vec3 vP;\nuniform vec3 apal[8];\n" +
        sh.vertexShader.replace("#include <begin_vertex>", "#include <begin_vertex>\nvP = position;\n" + (inst ? "vCoat = coat;" : "vCoat = apal[0];"));
      sh.fragmentShader = "uniform vec3 apal[8];\nvarying vec3 vCoat;\nvarying vec3 vP;\n" +
        "float bh(vec3 p){ p = fract(p * .3183099 + .1); p *= 17.; return fract(p.x * p.y * p.z * (p.x + p.y + p.z)); }\n" +
        sh.fragmentShader.replace("#include <color_fragment>", `
          int ri = int(vColor.r * 8.);
          vec3 cc = ri == 0 ? vCoat : apal[ri];
          float hh = bh(floor(vP * 60.)) * .08 + bh(floor(vP * 9.)) * .08;     // a little life in the coat
          diffuseColor.rgb = cc * vColor.g * (.92 + hh);`);
    };
    m.customProgramCacheKey = () => "folk-beast" + (inst ? "-i" : "");
    return m;
  }
  const aready = ready.then(() => load("animals.glb")).then((ag) => {
    ag.scene.children.forEach((root) => {
      const kind = root.name.replace(/_rig$/, ""); let mesh = null;
      root.traverse((o) => { if (o.isSkinnedMesh) mesh = o; });
      if (!mesh) return;
      beasts[kind] = { root, mesh, clips: {} };
    });
    for (const cl of ag.animations) { const [k, n] = cl.name.split(":"); if (beasts[k]) beasts[k].clips[n] = cl; }
    animalsList.forEach(makeBeast);
    for (const h of herds.values()) { h.dirty = false; buildHerd(h); }
    return true;
  }).catch((e) => { console.warn("folk animals", e); return false; });

  // the default colours of each animal: [coat, points, hoof, mane/tail, white, horn, eye, beak]
  const AP = {
    horse: [0x6b3d22, 0x1c1612, 0x2a2420, 0x1a1512, 0xe8e2d6, 0, 0x100c0a, 0], cow: [0x1f1c1a, 0x1f1c1a, 0x26221e, 0, 0, 0xd6cbb0, 0x0c0a08, 0],
    sheep: [0xf2ecdf, 0xd2c6b0, 0x2a2420, 0, 0, 0xc8bca0, 0x0c0a08, 0], hound: [0x8f7454, 0x5a4a3c, 0x2a2420, 0, 0, 0, 0x0c0a08, 0],
    goose: [0xf2efe6, 0, 0xe08a2a, 0, 0, 0, 0x0c0a08, 0xe08a2a],
    deer: [0x8a5a36, 0x3a2a20, 0x2a2420, 0, 0xe0d4b8, 0xcbbd9d, 0x0c0a08, 0], stag: [0x7a4c2c, 0x3a2a20, 0x2a2420, 0, 0xe0d4b8, 0xcbbd9d, 0x0c0a08, 0],
  };
  function palette(kind, o) {
    const p = AP[kind].slice();
    if (o.coat != null) p[0] = o.coat;
    if (kind === "horse" && o.coat != null && o.coat !== 0x6b3d22) {   // only the bay has black legs; a grey keeps a pale mane
      const c = C(o.coat), light = c.r + c.g + c.b > 1.2;
      p[1] = c.clone().multiplyScalar(light ? .82 : .7).getHex(); p[3] = light ? 0xcfc8bc : 0x16120f;
    }
    if (kind === "hound" && o.coat != null) p[1] = C(o.coat).multiplyScalar(.72).getHex();
    if (o.points != null) p[1] = o.points;
    return p.map(C);
  }
  // animal(kind, x, y, z, ry, o): o.coat, o.points, o.pose ("stand", "graze", "walk", "lie"), o.live (moving, near the court),
  // o.s (size), o.saddle
  function animal(kind, x, y, z, ry, o = {}) {
    if (!o.live) {
      const pose = o.pose || (R() < .6 ? "graze" : "stand"), pts = o.points != null ? o.points : -1;
      const key = kind + ":" + pose + ":" + pts;
      let h = herds.get(key); if (!h) herds.set(key, h = { kind, pose, o, items: [], mesh: null });
      h.items.push({ x, y, z, ry, s: o.s || 1, coat: o.coat != null ? o.coat : AP[kind][0] });
      h.dirty = true;
      return null;
    }
    const a = { kind, x, y, z, ry, o, seed: R(), obj: null };
    animalsList.push(a);
    if (beasts[kind]) makeBeast(a);
    return a;
  }
  // a still pose as a plain mesh
  const baked = new Map(), _p = new THREE.Vector3();
  function bake(kind, pose, t) {
    const key = kind + ":" + pose; if (baked.has(key)) return baked.get(key);
    const b = beasts[kind], root = SkeletonUtils.clone(b.root); let mesh = null;
    root.traverse((o) => { if (o.isSkinnedMesh) mesh = o; });
    const mixer = new THREE.AnimationMixer(root), cl = b.clips[pose] || b.clips.stand;
    mixer.clipAction(cl).play(); mixer.update(t * cl.duration); root.updateMatrixWorld(true);
    const src = mesh.geometry, n = src.attributes.position.count, P = new Float32Array(n * 3), Cc = new Float32Array(n * 3);
    for (let i = 0; i < n; i++) {
      _p.fromBufferAttribute(src.attributes.position, i); mesh.applyBoneTransform(i, _p); _p.applyMatrix4(mesh.matrixWorld);
      P[i * 3] = _p.x; P[i * 3 + 1] = _p.y; P[i * 3 + 2] = _p.z;
      for (let j = 0; j < 3; j++) Cc[i * 3 + j] = comp(src.attributes.color, i, j);
    }
    const g = new THREE.BufferGeometry();
    g.setAttribute("position", new THREE.BufferAttribute(P, 3)); g.setAttribute("color", new THREE.BufferAttribute(Cc, 3));
    g.setIndex(Array.from(src.index.array)); g.computeVertexNormals();
    baked.set(key, g); return g;
  }
  function buildHerd(h) {
    if (h.mesh) { scene.remove(h.mesh); h.mesh.dispose(); }
    const g = bake(h.kind, h.pose, h.pose === "graze" ? .35 : .2).clone(), n = h.items.length;
    const coat = new Float32Array(n * 3);
    h.items.forEach((it, i) => { const c = C(it.coat); coat[i * 3] = c.r; coat[i * 3 + 1] = c.g; coat[i * 3 + 2] = c.b; });
    g.setAttribute("coat", new THREE.InstancedBufferAttribute(coat, 3));
    const pal = palette(h.kind, h.o.points != null ? { points: h.o.points } : {});
    const m = new THREE.InstancedMesh(g, beastMat(pal, true), n), M4 = new THREE.Matrix4(), q = new THREE.Quaternion(), up = new THREE.Vector3(0, 1, 0);
    h.items.forEach((it, i) => { q.setFromAxisAngle(up, it.ry); M4.compose(_p.set(it.x, it.y, it.z), q, new THREE.Vector3(it.s, it.s, it.s)); m.setMatrixAt(i, M4); });
    m.castShadow = shadows; m.receiveShadow = !small; m.computeBoundingSphere();
    h.mesh = m; scene.add(m);
  }
  function makeBeast(a) {
    const b = beasts[a.kind], o = a.o, root = SkeletonUtils.clone(b.root);
    let mesh = null; root.traverse((c) => { if (c.isSkinnedMesh) mesh = c; });
    mesh.material = beastMat(palette(a.kind, o), false); mesh.castShadow = shadows; mesh.receiveShadow = !small;
    root.position.set(a.x, a.y, a.z); root.rotation.set(0, a.ry, 0); if (o.s) root.scale.setScalar(o.s);
    if (o.saddle && a.kind === "horse") saddle(root);
    scene.add(root);
    const mixer = new THREE.AnimationMixer(root);
    a.obj = root; a.mixer = mixer; a.acts = {};
    a.play = (name, fade = .4, scale = 1) => {
      const cl = b.clips[name]; if (!cl) return;
      let ac = a.acts[name]; if (!ac) ac = a.acts[name] = mixer.clipAction(cl);
      ac.timeScale = scale; if (a.cur === ac) return;
      ac.reset(); ac.play();
      if (a.cur) a.cur.crossFadeTo(ac, fade, false); else ac.time = a.seed * cl.duration;
      a.cur = ac;
    };
    a.pose = o.pose || (a.kind === "goose" || R() < .45 ? "graze" : "stand");
    a.play(a.pose, 0); a.acc = 0; a.k = animalsList.indexOf(a) % 4; a.t = 4 + R() * 10;
    mixer.update(0);
  }
  // a saddle cloth and a saddle, shaped to the cob's back and carried by its spine
  function saddle(root) {
    let sp = null; root.traverse((o) => { if (!sp && o.isBone && /^spine(_\d+)?$/.test(o.name)) sp = o; });
    if (!sp) return;
    root.updateMatrixWorld(true);
    const toBone = new THREE.Matrix4().copy(sp.matrixWorld).invert().multiply(root.matrixWorld);
    const sleeve = (rx, ry, len, half, col) => {   // a piece of an oval tube over the back (theta = PI is the top)
      const g = new THREE.CylinderGeometry(1, 1, len, 20, 1, true, Math.PI - half, half * 2); g.rotateX(Math.PI / 2); g.scale(rx, ry, 1); g.translate(0, 1.08, -.05);
      const m = new THREE.Mesh(g, new THREE.MeshStandardMaterial({ color: col, roughness: .9, side: THREE.DoubleSide }));
      m.castShadow = shadows; m.applyMatrix4(toBone); sp.add(m);
    };
    sleeve(.33, .38, .62, 1.25, 0x9a3f2c); sleeve(.34, .395, .42, .75, 0x3d2b1e);
  }
  function updateBeasts(dt, cam) {
    if (beasts.sheep) for (const h of herds.values()) if (h.dirty) { h.dirty = false; buildHerd(h); }
    for (const a of animalsList) {
      if (!a.obj) continue;
      const d = Math.hypot(a.obj.position.x - cam.x, a.obj.position.z - cam.z);
      const vis = d < (small ? 110 : 180); a.obj.visible = vis; if (!vis) continue;
      // now and then a standing animal puts its head down to graze, and a grazing one looks up
      if (a.pose !== "lie" && a.pose !== "walk" && (a.t -= dt) < 0) { a.t = 6 + R() * 14; a.pose = a.pose === "graze" ? "stand" : "graze"; a.play(a.pose, 1.2); }
      a.acc += dt;
      const every = d < 25 ? 1 : d < 60 ? 2 : 4;
      if ((frameN + a.k) % every === 0) { a.mixer.update(a.acc); a.acc = 0; }
    }
  }

  return { person, update, ready: Promise.all([ready, aready]), list, props: PROPS, animal, play: (p, n, f, s) => p.play && p.play(n, f, s), WALK_SPEED };
}
