/* The shared engine for the courts of Wales in 3D (court-<id>.html, src/courts.py).
   Each court is a small scene file (tools/court-<id>.src.js) that imports run() from here and gives:
     STOPS   where you stand [x, z] and where you look [x, y, z] at each stop, by the stop ids in src/courts.py
     START   { x, z, yaw } where the walker first stands
     LAND    real heights from tools/bake_court.py (optional), and shape(x, z, h) to add the earthworks to them
     floor(x, z)    the height you walk on (ground, bridges, floors), default the land
     blocked(x, z)  true where you cannot walk (water), default nowhere
     colour(x, z, h, c)  tint the land (c is a THREE.Color to change), optional
     build(K)       makes the buildings with the helpers in K (below)
     look           sky, fog, sun and light settings, optional
     indoor(x, z)   true inside a building: the eye opens up to the firelight there and the wind drops (optional)
     grass(x, z)    true where tufts of grass may grow (optional), within grassAt { x, z, r }
     plan           { x, z, r }: the area the little plan (top right) shows; planExtra(ctx, P, k) draws water on it
     sea            0 to 1, how loud the sea is (0 inland); harp { x, z, r }, where the harp plays in the hall
   A stop may give a third number, a narrower field of view (degrees) for far views, as the eye sees mountains.
   Brought up to the Llys Rhosyr engine (tools/llys3d.src.js, November 2026): log depth, sky light, fire shadows,
   grass tufts, smoothed looking and walking, a fade when the straight way to a stop is blocked, the field of view per
   stop, the pixel ratio falling when frames are slow, sound made in code, and the plan.
     fineMore       [[size, x, z], ...]: more pieces of finer land, for a second place seen close
     far            how far the eye sees, in metres (default 3000), for courts with mountains far off
     people         true if the hall has its household (their talk is heard); birds { kind: "gull" | "rook", x, z, r };
                    flock { x, z } and kennel { x, z } for the bleating and the barking; water(x, z), the distance to a stream
   build(K) has, besides the boxes and walls: framed() and framedBox() for timber framing, logWall() for palisades, table()
   and bench(), bblock() for small pieces merged by material, person(), horse(), hound(), sheep(), cow() and goose()
   (from Llys Rhosyr), and hanging() for an embroidered cloth. Surfaces come from src/static/court/tex
   (tools/make_court_textures.py), found from this file's own address.
   x is east and z is south, in metres. Bundle each court with three.js:
     npx esbuild court-<id>.src.js --bundle --minify --format=esm --target=es2020 --outfile=court-<id>.js
   and copy it to src/static/. Everything is made in code: no models or pictures to download. */
import * as THREE from "three";
import { mergeGeometries } from "three/examples/jsm/utils/BufferGeometryUtils.js";
import { Tree } from "./vendor/ez-tree/tree.js";
import { nofolk } from "./folk/nofolk.js";   // no people or animals for now (Ifan); folk3d.js is kept for later
import { softlight } from "./softlight.js";
import { fireLoop } from "./firesound.js";
import { flames } from "./flame.js";
import { harp } from "./harp.js";
import { pushWall } from "./pushwall.js";
import { dragPanel, tabWhereBox } from "./panelmove.js";

export function rng(seed) { return function () { seed |= 0; seed = seed + 0x6D2B79F5 | 0; let t = Math.imul(seed ^ seed >>> 15, 1 | seed); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
export const smooth = (a, b, x) => { const t = Math.max(0, Math.min(1, (x - a) / (b - a))); return t * t * (3 - 2 * t); };

// real land: bilinear heights from the baked grid, in metres, 0 at the court's own ground level
export function landHeights(L, zeroAt = [0, 0]) {
  const raw = atob(L.h), n = L.n, a = new Uint16Array(n * n);
  for (let i = 0; i < n * n; i++) a[i] = raw.charCodeAt(2 * i) | (raw.charCodeAt(2 * i + 1) << 8);
  const step = L.size / (n - 1), half = L.size / 2;
  const at = (x, z) => {
    const fx = Math.max(0, Math.min(n - 1.001, (x + half) / step)), fz = Math.max(0, Math.min(n - 1.001, (z + half) / step));
    const i = Math.floor(fx), j = Math.floor(fz), tx = fx - i, tz = fz - j;
    const h = (ii, jj) => a[jj * n + ii] / 10;
    return h(i, j) * (1 - tx) * (1 - tz) + h(i + 1, j) * tx * (1 - tz) + h(i, j + 1) * (1 - tx) * tz + h(i + 1, j + 1) * tx * tz;
  };
  const z0 = at(zeroAt[0], zeroAt[1]);
  return (x, z) => at(x, z) - z0;
}

export function run(host, D, S) {
  const cy = !!D.cy, T = (p) => (cy ? p[1] : p[0]);
  const small = Math.min(screen.width, screen.height) <= 600;
  const reduce = window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches;
  const R = rng(S.seed || 1237);
  const look = Object.assign({ fog: 0xc9d1cf, fogNear: 60, fogFar: 900, top: 0x8fa9c2, mid: 0xc6d2d6, low: 0xdfe2dc, sun: [-45, 55, 35], sunI: 2.2, hemi: .8, exposure: 1.0 }, S.look || {});

  // the air: haze that thickens with distance the way real air does (more on the far hills, never a wall), measured
  // straight out from the eye, and lit warm and bright toward the sun, cooler away from it
  {
    const sd = new THREE.Vector3(...look.sun).normalize(), f = (v) => v.toFixed(4), C = THREE.ShaderChunk;
    C.fog_pars_vertex = "#ifdef USE_FOG\nvarying float vFogDepth; varying vec3 vFogDir;\n#endif";
    C.fog_vertex = "#ifdef USE_FOG\nvFogDepth = - mvPosition.z; vFogDir = transpose(mat3(viewMatrix)) * mvPosition.xyz;\n#endif";
    C.fog_pars_fragment = "#ifdef USE_FOG\nuniform vec3 fogColor; varying float vFogDepth; varying vec3 vFogDir;\n#ifdef FOG_EXP2\nuniform float fogDensity;\n#else\nuniform float fogNear; uniform float fogFar;\n#endif\n#endif";
    C.fog_fragment = `#ifdef USE_FOG
float fogD = length(vFogDir);
#ifdef FOG_EXP2
float fogFactor = 1.0 - exp(- fogDensity * fogDensity * fogD * fogD);
#else
float fogFactor = 1.0 - exp(- max(fogD - fogNear, 0.) / max(fogFar - fogNear, 1.) * 1.7);
#endif
float fogSun = max(dot(vFogDir / max(fogD, .001), vec3(${f(sd.x)}, ${f(sd.y)}, ${f(sd.z)})), 0.);
vec3 fogC = fogColor * (.95 + .07 * fogSun) + vec3(1., .88, .7) * pow(fogSun, 8.) * .12;
gl_FragColor.rgb = mix(gl_FragColor.rgb, fogC, fogFactor);
#endif`;
  }

  const canvas = document.createElement("canvas");
  canvas.className = "ll-canvas"; canvas.tabIndex = 0;
  canvas.setAttribute("role", "img"); canvas.setAttribute("aria-label", T(D.ui.canvas));
  host.appendChild(canvas);
  let renderer;
  try { renderer = new THREE.WebGLRenderer({ canvas, antialias: true, powerPreference: "high-performance", logarithmicDepthBuffer: true }); }
  catch (e) { host.classList.add("fail"); canvas.remove(); return; }
  const maxDpr = Math.min(devicePixelRatio || 1, small ? 1.6 : 2);
  let dpr = small ? Math.min(maxDpr, 1.25) : maxDpr;
  renderer.setPixelRatio(dpr);
  renderer.outputColorSpace = THREE.SRGBColorSpace;
  renderer.toneMapping = THREE.ACESFilmicToneMapping;
  renderer.toneMappingExposure = look.exposure;
  renderer.shadowMap.enabled = true;
  renderer.shadowMap.type = THREE.PCFSoftShadowMap;

  const scene = new THREE.Scene();
  const FOLK = nofolk();
  scene.fog = new THREE.Fog(look.fog, look.fogNear, look.fogFar);
  const FOV = small ? 68 : 60, camera = new THREE.PerspectiveCamera(FOV, 1, 0.1, S.far || 3000);
  camera.rotation.order = "YXZ";

  // ---------- textures, drawn in code ----------
  const aniso = renderer.capabilities.getMaxAnisotropy ? Math.min(8, renderer.capabilities.getMaxAnisotropy()) : 4;
  function tex(size, draw, rep, srgb = true) {
    const c = document.createElement("canvas"); c.width = c.height = size;
    draw(c.getContext("2d"), size);
    const t = new THREE.CanvasTexture(c);
    t.wrapS = t.wrapT = THREE.RepeatWrapping; t.anisotropy = aniso;
    if (srgb) t.colorSpace = THREE.SRGBColorSpace;
    if (rep) t.repeat.set(rep[0], rep[1]);
    return t;
  }
  const noise = (x, s, n, a, base) => { for (let i = 0; i < n; i++) { const v = base + (R() - .5) * a; x.fillStyle = `rgba(${v},${v},${v},${R() * .35 + .1})`; x.fillRect(R() * s, R() * s, R() * 6 + 1, R() * 6 + 1); } };
  const stoneTex = tex(512, (x, s) => {           // rubble stone, 2 m per tile
    x.fillStyle = "#7d786c"; x.fillRect(0, 0, s, s);
    let y = 0;
    while (y < s) {
      const rh = 26 + R() * 30; let xx = -R() * 40;
      while (xx < s) {
        const w = 34 + R() * 70, g = 105 + R() * 60, warm = R() * 22;
        x.fillStyle = `rgb(${g + warm},${g + warm * .6},${g - 6})`;
        x.beginPath(); x.roundRect ? x.roundRect(xx + 2, y + 2, w - 4, rh - 4, 9) : x.rect(xx + 2, y + 2, w - 4, rh - 4); x.fill();
        x.fillStyle = "rgba(0,0,0,.18)"; x.fillRect(xx + 3, y + rh - 7, w - 6, 4);
        x.fillStyle = "rgba(255,255,255,.08)"; x.fillRect(xx + 4, y + 3, w - 8, 3);
        xx += w;
      }
      y += rh;
    }
    noise(x, s, 3000, 90, 120);
  });
  const limeTex = tex(256, (x, s) => { x.fillStyle = "#e9e3d6"; x.fillRect(0, 0, s, s); noise(x, s, 2500, 60, 205); for (let i = 0; i < 30; i++) { x.fillStyle = "rgba(150,140,120,.06)"; x.beginPath(); x.ellipse(R() * s, R() * s, R() * 40 + 10, R() * 20 + 5, R() * 3, 0, 7); x.fill(); } });
  const thatchTex = tex(256, (x, s) => {
    x.fillStyle = "#8a6a3c"; x.fillRect(0, 0, s, s);
    for (let i = 0; i < 2600; i++) { const g = 120 + R() * 90; x.strokeStyle = `rgba(${g},${g * .78},${g * .45},.55)`; x.lineWidth = R() * 1.6 + .4; const xx = R() * s, yy = R() * s; x.beginPath(); x.moveTo(xx, yy); x.lineTo(xx + (R() - .5) * 4, yy + 14 + R() * 26); x.stroke(); }
    for (let yy = 0; yy < s; yy += 32) { x.fillStyle = "rgba(40,28,10,.25)"; x.fillRect(0, yy, s, 3); }
  });
  const slateTex = tex(512, (x, s) => {           // blue roofing slates in courses, 2 m per tile, smaller towards the ridge is not needed at this scale
    x.fillStyle = "#3d4650"; x.fillRect(0, 0, s, s);
    const rows = 16, rh = s / rows;
    for (let r = 0; r < rows; r++) {
      let xx = (r % 2) * -14 - R() * 10;
      while (xx < s) {
        const w = 22 + R() * 16, g = 70 + R() * 30, b = g + 10 + R() * 14;
        x.fillStyle = `rgb(${g - 6},${g + 2},${b})`; x.fillRect(xx + 1, r * rh, w - 2, rh - 2);
        x.fillStyle = "rgba(0,0,0,.35)"; x.fillRect(xx + 1, r * rh + rh - 4, w - 2, 3);
        x.fillStyle = "rgba(255,255,255,.06)"; x.fillRect(xx + 2, r * rh + 1, w - 4, 2);
        xx += w;
      }
    }
    noise(x, s, 1500, 50, 90);
  });
  const woodTex = tex(256, (x, s) => {
    x.fillStyle = "#6b4a2e"; x.fillRect(0, 0, s, s);
    for (let i = 0; i < 160; i++) { x.strokeStyle = `rgba(${30 + R() * 40},${20 + R() * 25},${10},${R() * .4 + .1})`; x.lineWidth = R() * 2 + .5; const yy = R() * s; x.beginPath(); x.moveTo(0, yy); x.bezierCurveTo(s * .3, yy + (R() - .5) * 10, s * .6, yy + (R() - .5) * 10, s, yy); x.stroke(); }
  });
  const logTex = tex(256, (x, s) => {             // a palisade of split oak logs, 2 m per tile, the logs upright
    x.fillStyle = "#4a3624"; x.fillRect(0, 0, s, s);
    const n = 8, w = s / n;
    for (let i = 0; i < n; i++) {
      const g = 90 + R() * 30;
      const gr = x.createLinearGradient(i * w, 0, i * w + w, 0);
      gr.addColorStop(0, `rgb(${g * .55},${g * .42},${g * .3})`); gr.addColorStop(.45, `rgb(${g},${g * .78},${g * .55})`); gr.addColorStop(1, `rgb(${g * .5},${g * .38},${g * .26})`);
      x.fillStyle = gr; x.fillRect(i * w + 1, 0, w - 2, s);
      for (let k = 0; k < 14; k++) { x.strokeStyle = `rgba(30,20,10,${R() * .3 + .1})`; x.lineWidth = 1; const xx = i * w + 3 + R() * (w - 6); x.beginPath(); x.moveTo(xx, 0); x.lineTo(xx + (R() - .5) * 3, s); x.stroke(); }
    }
  });
  const floorTex = tex(256, (x, s) => { x.fillStyle = "#6e5b42"; x.fillRect(0, 0, s, s); noise(x, s, 3000, 70, 100); for (let i = 0; i < 500; i++) { x.strokeStyle = `rgba(${170 + R() * 40},${150 + R() * 30},${80},.35)`; x.lineWidth = 1; const xx = R() * s, yy = R() * s, a = R() * 6.3; x.beginPath(); x.moveTo(xx, yy); x.lineTo(xx + Math.cos(a) * 18, yy + Math.sin(a) * 18); x.stroke(); } }, [3, 3]);
  const boardTex = tex(256, (x, s) => { x.fillStyle = "#7a5a3a"; x.fillRect(0, 0, s, s); for (let i = 0; i < 8; i++) { const g = 100 + R() * 30; x.fillStyle = `rgb(${g},${g * .75},${g * .5})`; x.fillRect(0, i * 32 + 1, s, 30); } for (let i = 0; i < 300; i++) { x.strokeStyle = `rgba(40,25,10,${R() * .25})`; x.lineWidth = 1; const yy = R() * s; x.beginPath(); x.moveTo(R() * s, yy); x.lineTo(R() * s, yy + (R() - .5) * 2); x.stroke(); } });
  const grassTex = tex(256, (x, s) => { x.fillStyle = "#b5b5b5"; x.fillRect(0, 0, s, s); noise(x, s, 6000, 120, 180); }, [260, 260], false);

  // ---------- materials ----------
  const M = {
    stone: new THREE.MeshStandardMaterial({ map: stoneTex, roughness: .95 }),
    lime: new THREE.MeshStandardMaterial({ map: limeTex, roughness: .92 }),
    thatch: new THREE.MeshStandardMaterial({ map: thatchTex, roughness: 1, side: THREE.DoubleSide }),
    slate: new THREE.MeshStandardMaterial({ map: slateTex, roughness: .55, metalness: .05, side: THREE.DoubleSide }),
    wood: new THREE.MeshStandardMaterial({ map: woodTex, roughness: .85 }),
    oak: new THREE.MeshStandardMaterial({ map: woodTex, color: 0x5a4a3c, roughness: .8 }),
    darkwood: new THREE.MeshStandardMaterial({ map: woodTex, color: 0x8a7a6a, roughness: .8 }),
    logs: new THREE.MeshStandardMaterial({ map: logTex, roughness: .95 }),
    boards: new THREE.MeshStandardMaterial({ map: boardTex, roughness: .9 }),
    floor: new THREE.MeshStandardMaterial({ map: floorTex, roughness: 1 }),
    red: new THREE.MeshStandardMaterial({ color: 0x8e1d18, roughness: .9, side: THREE.DoubleSide }),
    green: new THREE.MeshStandardMaterial({ color: 0x2f5a34, roughness: .9, side: THREE.DoubleSide }),
    gold: new THREE.MeshStandardMaterial({ color: 0xc89a2a, roughness: .45, metalness: .6 }),
    cloth: new THREE.MeshStandardMaterial({ color: 0x2d4a6b, roughness: .95, side: THREE.DoubleSide }),
    glass: new THREE.MeshStandardMaterial({ color: 0x9fb4b8, roughness: .1, metalness: .5, emissive: 0x1d2a2e, emissiveIntensity: .6 }),
    water: new THREE.MeshStandardMaterial({ color: 0x2e474b, roughness: .1, metalness: 0, transparent: true, opacity: .93 }),
    leaf: new THREE.MeshStandardMaterial({ color: 0x4f6b36, roughness: 1, flatShading: true }),
    bark: new THREE.MeshStandardMaterial({ color: 0x4b3b2c, roughness: 1 }),
    ember: new THREE.MeshBasicMaterial({ color: 0xff7a2a }),
    char: new THREE.MeshStandardMaterial({ color: 0x1c130d, emissive: 0x5a1a04, emissiveIntensity: .8, roughness: 1 }),
    flame: new THREE.MeshBasicMaterial({ color: 0xffb347, transparent: true, opacity: .85, blending: THREE.AdditiveBlending, depthWrite: false }),
    smoke: new THREE.MeshBasicMaterial({ color: 0xcfcfcf, transparent: true, opacity: .22, depthWrite: false }),
    mark: new THREE.MeshStandardMaterial({ color: 0xf2c14e, emissive: 0xc8901a, emissiveIntensity: 1.2, roughness: .3, metalness: .4 }),
  };
  M.water.userData.water = true; M.water.userData.env = .7;   // ripples moving on it, and the sky in it (see the cloud shadows below)
  M.daub = M.lime.clone(); M.daub.userData.ts = 1.5;
  M.rubble = M.stone.clone(); M.rubble.userData.ts = 1.15;   // castle walls: smaller stones, grit and slate rubble   // wattle and daub under limewash, between the timbers of a framed wall
  ["oak", "wood", "darkwood"].forEach((k) => { M[k].userData.ts = 1.3; M[k].userData.grain = true; });
  M.boards.userData.grain = true;

  // ---------- real surfaces: colour and bump pictures made by tools/make_court_textures.py (src/static/court/tex), drawn
  // over the canvas ones as soon as they come; phones get the half-size ones ----------
  const TEX = S.texBase || new URL("court/tex/", import.meta.url).href, sfx = small ? "-s" : "", loader = new THREE.TextureLoader();
  function surf(mat, name, o = {}) {
    const rep2 = o.rep || (mat.map && mat.map.repeat ? [mat.map.repeat.x, mat.map.repeat.y] : [1, 1]);
    const set = (t, srgb) => { t.wrapS = t.wrapT = THREE.RepeatWrapping; t.anisotropy = aniso; t.colorSpace = srgb ? THREE.SRGBColorSpace : THREE.NoColorSpace; t.repeat.set(rep2[0], rep2[1]); };
    loader.load(TEX + name + sfx + ".webp", (t) => { set(t, true); mat.map = t; if (o.tint !== undefined) mat.color.set(o.tint); mat.needsUpdate = true; });
    if (o.normal !== false) loader.load(TEX + name + "_n" + sfx + ".webp", (t) => { set(t, false); mat.normalMap = t; mat.normalScale.set(o.n || 1, o.n || 1); mat.needsUpdate = true; });
    // the scanned roughness: dull in the joints and hollows, a little sheen on worn faces (tools/fetch_court_textures.py)
    if (o.rough !== false) loader.load(TEX + name + "_r" + sfx + ".webp", (t) => { set(t, false); mat.roughnessMap = t; mat.roughness = o.r || 1; mat.needsUpdate = true; });
  }
  surf(M.stone, "stone"); surf(M.rubble, "stone", { tint: 0xf2f0ea }); surf(M.lime, "lime", { n: .8, rep: [.5, .5] });   /* limewash brushed over rubble: the stones show through */ surf(M.daub, "daub", { n: .7 }); surf(M.thatch, "thatch"); surf(M.slate, "slate", { n: 1.2, rep: [.4, .4] });   // the photographed slates are small: spread them to about 11 cm courses
  surf(M.wood, "oak", { tint: 0xd8c8b4 }); surf(M.oak, "oak", { tint: 0x9a8a7a }); surf(M.darkwood, "oak", { tint: 0x6e6258 });
  surf(M.logs, "bark", { tint: 0xf4ebe0 }); surf(M.boards, "boards", { tint: 0xe0d0bc }); surf(M.floor, "rushes", { rough: false }); surf(M.bark, "bark", { tint: 0xb0a496 });

  // ---------- helpers for the scene ----------
  const walls = [];   // [x1, z1, x2, z2, half thickness, bottom, top]: what you bump into
  const posts = [];   // [x, z, radius]
  const heads = [];   // [x, z, sill, head] of every opening with a lintel: so that check() can find doors too low to walk through
  const anim = [];    // functions (time, dt) run every frame
  const wT = { value: 0 };   // the wind's clock, shared by the trees, the grass and the water (still when motion is reduced)
  // a box with its texture at true size; a material with grain (oak, boards) has the grain run along each face's longer side
  function boxGeo(w, h, d, mat, ts = 2) {
    const ud = mat.userData || {}; ts = ud.ts || ts;   // a material can set its own tile size in metres
    const g = new THREE.BoxGeometry(w, h, d), uv = g.attributes.uv, ou = R(), ov = R();
    const faces = [[d, h], [d, h], [w, d], [w, d], [w, h], [w, h]];
    for (let f = 0; f < 6; f++) {
      const [fa, fb] = faces[f], sw = ud.grain && fb > fa;
      for (let i = 0; i < 4; i++) { const k = f * 4 + i, u = uv.getX(k), v = uv.getY(k); if (sw) uv.setXY(k, v * fb / ts + ou, u * fa / ts + ov); else uv.setXY(k, u * fa / ts + ou, v * fb / ts + ov); }
    }
    return g;
  }
  function block(w, h, d, mat, x, y, z, ry = 0, ts = 2) {
    const m = new THREE.Mesh(boxGeo(w, h, d, mat, ts), mat); m.position.set(x, y, z); m.rotation.y = ry; m.castShadow = m.receiveShadow = true; scene.add(m); return m;
  }
  // many small fixed pieces (studs, rails, furniture, the logs' rails) are gathered by material and drawn as one mesh each
  const batch = new Map(), mtx = new THREE.Matrix4(), eul = new THREE.Euler(0, 0, 0, "YXZ"), qq = new THREE.Quaternion(), one = new THREE.Vector3(1, 1, 1);
  function bblock(w, h, d, mat, x, y, z, ry = 0, rx = 0, rz = 0) {
    const g = boxGeo(w, h, d, mat); eul.set(rx, ry, rz); mtx.compose(new THREE.Vector3(x, y, z), qq.setFromEuler(eul), one); g.applyMatrix4(mtx);
    if (!batch.has(mat)) batch.set(mat, []); batch.get(mat).push(g);
  }
  // a point along a line turned ry about the up axis: a along it, b across it
  const along = (x, z, ry, a, b) => [x + a * Math.cos(ry) + b * Math.sin(ry), z - a * Math.sin(ry) + b * Math.cos(ry)];
  // furniture: a trestle table (boards on two splayed trestles) and a bench, both standing on y0
  function table(x, z, len, wid, ry, y0) {
    bblock(len, .06, wid, M.wood, x, y0 + .77, z, ry);
    [-1, 1].forEach((s) => {
      const [tx, tz] = along(x, z, ry, s * (len / 2 - .3), 0);
      [-1, 1].forEach((k) => { const [lx, lz] = along(tx, tz, ry, 0, k * wid * .22); bblock(.07, .8, .07, M.oak, lx, y0 + .37, lz, ry, -k * .2); });
      bblock(.08, .07, wid * .82, M.oak, tx, y0 + .7, tz, ry); bblock(.08, .06, wid * .7, M.oak, tx, y0 + .2, tz, ry);
    });
    const [sx, sz] = along(x, z, ry, 0, 0); bblock(len - .7, .06, .06, M.oak, sx, y0 + .25, sz, ry);   // the stretcher between them
  }
  function bench(x, z, len, ry, y0) {
    bblock(len, .05, .3, M.wood, x, y0 + .45, z, ry);
    [-1, 1].forEach((s) => { const [lx, lz] = along(x, z, ry, s * (len / 2 - .22), 0); bblock(.05, .43, .28, M.oak, lx, y0 + .215, lz, ry, 0, s * .06); });
  }
  // a timber-framed wall: daub panels between oak posts, studs and rails that stand a little proud of them on both faces.
  // gaps are [distance along, width] as for wallLine; door heads are at lintel; o.stud is the spacing of the studs
  function framed(x1, z1, x2, z2, h, y0, gaps = [], lintel = 2.1, o = {}) {
    const t = o.t || .26, st = o.stud || .6, L = Math.hypot(x2 - x1, z2 - z1), ux = (x2 - x1) / L, uz = (z2 - z1) / L, ry = -Math.atan2(uz, ux);
    wallLine(x1, z1, x2, z2, h, t - .07, o.infill || M.daub, gaps, y0, lintel);
    const P = (d) => [x1 + ux * d, z1 + uz * d];
    const inGap = (d, pad) => gaps.some(([c, w]) => Math.abs(d - c) < w / 2 + pad);
    const post = (d, w, yA, yB) => { const [px, pz] = P(d); bblock(w, yB - yA, t, M.oak, px, (yA + yB) / 2, pz, ry); };
    const rail = (yc, hh) => {   // a horizontal member along the wall, broken at the doors that rise above it
      let at = 0; const cuts = gaps.filter(([, , top]) => (top || lintel) > yc - y0 - hh / 2).map(([c, w]) => [c - w / 2, c + w / 2]).sort((a, b) => a[0] - b[0]);
      cuts.concat([[L, L]]).forEach(([a, b]) => { if (a - at > .05) { const [cx, cz] = P((at + a) / 2); bblock(a - at, hh, t, M.oak, cx, yc, cz, ry); } at = Math.max(at, b); });
    };
    post(.14, .28, y0, y0 + h); post(L - .14, .28, y0, y0 + h);   // the corner posts
    // the door posts and the head stand 1.5 cm into the opening, past the daub's own edges, so no two faces lie in one plane (they flickered)
    gaps.forEach(([c, w]) => { [-1, 1].forEach((s) => post(c + s * (w / 2 + .1 - .015), .23, y0, y0 + h)); post(c, w + .4, y0 + lintel - .015, y0 + lintel + .2); });
    for (let d = st; d < L - st * .6; d += st) {
      if (inGap(d, .18)) { if (lintel && h - lintel > .5) post(d, .16, y0 + lintel + .2, y0 + h); continue; }
      post(d, .16, y0, y0 + h);
    }
    rail(y0 + .1, .2);                       // the sill
    if (o.mid !== false && h > 2.6) rail(y0 + h * .5, .18);   // a middle rail
    rail(y0 + h - .1, .2);                   // the wall plate
    // the braces: from the corner post, about 1.2 m under the wall plate, up to the plate about 1.1 m along; worked out
    // from where they meet, and run a little into the post and the plate, so both ends are housed (Ifan saw them stop short)
    if (o.brace) { [[.28, 1], [L - .28, -1]].forEach(([d0, s]) => { const ax = d0, ay = y0 + h - 1.3, bx2 = d0 + s * 1.1, by = y0 + h - .2, len = Math.hypot(bx2 - ax, by - ay) + .22, [bx, bz] = P((ax + bx2) / 2); bblock(len, .16, t * .9, M.oak, bx, (ay + by) / 2, bz, ry, 0, Math.atan2(by - ay, bx2 - ax)); }); }
  }
  // a framed box, such as an upper storey: four framed walls round a w by d rectangle centred at (cx, cz), turned ry
  function framedBox(cx, cz, w, d, h, y0, ry = 0, o = {}) {
    const c = [[-w / 2, -d / 2], [w / 2, -d / 2], [w / 2, d / 2], [-w / 2, d / 2]].map(([a, b]) => along(cx, cz, ry, a, b));
    for (let i = 0; i < 4; i++) framed(...c[i], ...c[(i + 1) % 4], h, y0, (o.gaps && o.gaps[i]) || [], o.lintel || 2.1, o);
  }
  // a palisade of upright split logs with sharpened tops, standing on y0 (a number or a function of x and z), with
  // gaps [distance along, width]; rail = 1 or -1 puts a backing rail on the left or the right of the line
  const logs = [];
  function logWall(x1, z1, x2, z2, h, y0, gaps = [], rail = 0) {
    const L = Math.hypot(x2 - x1, z2 - z1), ux = (x2 - x1) / L, uz = (z2 - z1) / L, n = Math.max(1, Math.round(L / .27)), Y = typeof y0 === "function" ? y0 : () => y0;
    const inGap = (d) => gaps.some(([c, w]) => Math.abs(d - c) < w / 2);
    let run = null; const runs = [];
    for (let i = 0; i < n; i++) {
      const d = (i + .5) * L / n;
      if (inGap(d)) { run = null; continue; }
      const x = x1 + ux * d, z = z1 + uz * d; logs.push([x, Y(x, z) - .35, z, .16 + R() * .03, h + .35 + (R() - .5) * .3]);
      if (!run) { run = [d, d]; runs.push(run); } run[1] = d;
    }
    runs.forEach(([a, b]) => {
      a -= L / n / 2; b += L / n / 2;
      const ax = x1 + ux * a, az = z1 + uz * a, bx = x1 + ux * b, bz = z1 + uz * b, yb = Math.min(Y(ax, az), Y(bx, bz));
      walls.push([ax, az, bx, bz, .2, yb, yb + h]);
      // the logs stand closer than their width, and a core of boards runs inside them, so no light shows between (Ifan: no gaps)
      { const ry = -Math.atan2(uz, ux), ya = Math.max(Y(ax, az), Y(bx, bz)) - .3; bblock(b - a - .1, yb + h - .5 - ya, .1, M.darkwood, (ax + bx) / 2, (ya + yb + h - .5) / 2, (az + bz) / 2, ry); }
      if (rail) { const nx = -uz * rail * .24, nz = ux * rail * .24, ry = -Math.atan2(uz, ux); [.25, .62].forEach((f) => bblock(b - a, .14, .1, M.oak, (ax + bx) / 2 + nx, yb + h * f, (az + bz) / 2 + nz, ry)); }
    });
  }
  function cyl(r1, r2, h, mat, x, y, z, seg = 10) { const m = new THREE.Mesh(new THREE.CylinderGeometry(r1, r2, h, seg), mat); m.position.set(x, y, z); m.castShadow = m.receiveShadow = true; scene.add(m); return m; }
  // a straight wall from (x1, z1) to (x2, z2), standing on y0
  function wallSeg(x1, z1, x2, z2, h, t, mat, y0 = 0, solid = true) {
    const L = Math.hypot(x2 - x1, z2 - z1); if (L < .05) return;
    const ry = -Math.atan2(z2 - z1, x2 - x1);
    block(L + .02, h, t, mat, (x1 + x2) / 2, y0 + h / 2, (z1 + z2) / 2, ry);
    if (solid) walls.push([x1, z1, x2, z2, t / 2, y0, y0 + h]);
  }
  // a line of wall with gaps: gaps are [distance along, width]; a lintel closes the gap above that height
  // (the wall over a door fills the gap exactly: overlapping the wall either side put two faces in one plane, and they flickered)
  function wallLine(x1, z1, x2, z2, h, t, mat, gaps = [], y0 = 0, lintel = 0) {
    const L = Math.hypot(x2 - x1, z2 - z1), ux = (x2 - x1) / L, uz = (z2 - z1) / L;
    let at = 0;
    gaps.slice().sort((a, b) => a[0] - b[0]).forEach(([c, w]) => {
      if (c - w / 2 > at) wallSeg(x1 + ux * at, z1 + uz * at, x1 + ux * (c - w / 2), z1 + uz * (c - w / 2), h, t, mat, y0);
      if (lintel) { block(w, h - lintel, t, mat, x1 + ux * c, y0 + lintel + (h - lintel) / 2, z1 + uz * c, -Math.atan2(uz, ux)); heads.push([x1 + ux * c, z1 + uz * c, y0, y0 + lintel]); }
      at = c + w / 2;
    });
    if (L > at) wallSeg(x1 + ux * at, z1 + uz * at, x2, z2, h, t, mat, y0);
  }
  // a gabled roof over a w (along x) by d box centred at (cx, cz), turned ry, eaves at ey, ridge rh above them
  function roof(cx, cz, w, d, ey, rh, mat, ry = 0, oh = .6, gableMat = null, gt = .3) {
    const grp = new THREE.Group(); grp.position.set(cx, 0, cz); grp.rotation.y = ry; scene.add(grp);
    const hw = w / 2 + oh, hd = d / 2 + oh, ry2 = ey + rh;
    const g = new THREE.BufferGeometry(), P = [], U = [], slope = Math.hypot(hd, rh);
    [1, -1].forEach((s) => {
      const a = [-hw, ey, s * hd], b = [hw, ey, s * hd], c = [hw, ry2, 0], dd = [-hw, ry2, 0];
      (s > 0 ? [a, b, c, a, c, dd] : [b, a, dd, b, dd, c]).forEach((v) => P.push(...v));
      const uw = hw, us = slope / 2;
      (s > 0 ? [[0, 0], [uw, 0], [uw, us], [0, 0], [uw, us], [0, us]] : [[uw, 0], [0, 0], [0, us], [uw, 0], [0, us], [uw, us]]).forEach((v) => U.push(...v));
    });
    g.setAttribute("position", new THREE.Float32BufferAttribute(P, 3)); g.setAttribute("uv", new THREE.Float32BufferAttribute(U, 2)); g.computeVertexNormals();
    const m = new THREE.Mesh(g, mat); m.castShadow = m.receiveShadow = true; grp.add(m);
    const ridge = new THREE.Mesh(new THREE.BoxGeometry(2 * hw, .16, .3), mat); ridge.position.set(0, ry2 + .02, 0); ridge.castShadow = true; grp.add(ridge);
    // the roof has a thickness: boards (or the reed of the thatch) seen from under it, and a board along each edge
    const under = new THREE.Mesh(g.clone(), mat === M.thatch ? M.thatch : M.boards); under.position.y = -.14; under.receiveShadow = true; grp.add(under);
    const edge = mat === M.thatch ? M.thatch : M.darkwood, th = mat === M.thatch ? .32 : .2;
    [1, -1].forEach((s) => {
      const f = new THREE.Mesh(boxGeo(2 * hw, th, .07, edge), edge); f.position.set(0, ey - th / 2 + .03, s * hd); f.castShadow = true; grp.add(f);
      [1, -1].forEach((e) => { const b = new THREE.Mesh(boxGeo(.07, th, slope + .05, edge), edge); b.position.set(e * hw, ey + rh / 2 - th / 2 + .03, s * hd / 2); b.rotation.x = s * Math.atan2(rh, hd); b.castShadow = true; grp.add(b); });
    });
    if (gableMat) [-w / 2, w / 2].forEach((gx) => {
      const sh = new THREE.Shape(); sh.moveTo(-d / 2, 0); sh.lineTo(d / 2, 0); sh.lineTo(0, rh * (d / 2) / hd); sh.closePath();
      const gg = new THREE.ExtrudeGeometry(sh, { depth: gt, bevelEnabled: false });
      gg.attributes.uv.array.forEach((v, i, arr) => { arr[i] = v / 2; });
      const gm = new THREE.Mesh(gg, gableMat); gm.rotation.y = Math.PI / 2; gm.position.set(gx - gt / 2, ey, 0); gm.castShadow = gm.receiveShadow = true; grp.add(gm);
      // the roof carried over the top of the gable (a verge of slate or thatch), so from the end it reads as a roof, not a stone triangle
      const ap = rh * (d / 2) / hd, ang = Math.atan2(ap, d / 2), L = Math.hypot(ap, d / 2), vt = mat === M.thatch ? .2 : .16;
      [1, -1].forEach((s) => { const v = new THREE.Mesh(boxGeo(gt + .3, vt, L, mat), mat); v.position.set(gx, ey + ap / 2 + vt / 2 / Math.cos(ang), s * d / 4); v.rotation.x = s * ang; v.castShadow = v.receiveShadow = true; grp.add(v); });
    });
    return grp;
  }
  // leafy cards (a picture of a cluster of leaves), swaying in the wind: used for vines and hedges
  const noFlip = (sh) => { sh.fragmentShader = sh.fragmentShader.replace("#include <normal_fragment_begin>", THREE.ShaderChunk.normal_fragment_begin.replace("normal *= faceDirection;", "")); };
  const leafTex = tex(256, (x, s) => {
    x.clearRect(0, 0, s, s);
    for (let i = 0; i < 520; i++) {
      const r = Math.pow(R(), .6) * s * .46, a = R() * 6.283, d = 1 - r / (s * .46), g = 70 + R() * 50;
      x.fillStyle = `rgb(${g * .62 * (.75 + .25 * (1 - d))},${g * (.85 + .15 * (1 - d))},${g * .42})`;
      x.beginPath(); x.ellipse(s / 2 + Math.cos(a) * r, s / 2 + Math.sin(a) * r * .92, 5 + R() * 4, 2.2 + R() * 1.6, R() * 3.14, 0, 7); x.fill();
    }
  });
  leafTex.wrapS = leafTex.wrapT = THREE.ClampToEdgeWrapping;
  M.leaves = new THREE.MeshStandardMaterial({ map: leafTex, alphaTest: .5, side: THREE.DoubleSide, roughness: .85 });
  const LEAF_SWAY = `#include <begin_vertex>
#ifdef USE_INSTANCING
vec2 wp = instanceMatrix[3].xz;
#else
vec2 wp = vec2(0.);
#endif
float wph = wp.x * .043 + wp.y * .061, wy = max(transformed.y + .7, 0.);
transformed.x += (sin(wtime * 1.1 + wph) * .5 + sin(wtime * 2.3 + wph * 1.9) * .25) * .045 * wy;
transformed.z += sin(wtime * .9 + wph * 1.3) * .03 * wy;
transformed += objectNormal * sin(wtime * 7. + dot(position, vec3(9.1, 7.3, 5.7)) + wph) * .014;`;
  M.leaves.onBeforeCompile = (sh) => { noFlip(sh); sh.uniforms.wtime = wT; sh.vertexShader = "uniform float wtime;\n" + sh.vertexShader.replace("#include <begin_vertex>", LEAF_SWAY); };
  loader.load(TEX + "leaves2" + sfx + ".webp", (t) => { t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = aniso; M.leaves.map = t; M.leaves.needsUpdate = true; });
  // trees: real oaks and ashes, and yews, grown with ez-tree (tools/vendor/ez-tree, MIT, Daniel Greenheck): a trunk
  // that forks into boughs and twigs, with sprays of real leaves on the twigs. Each tree has two forms. Near you it is
  // the whole tree; further off it is a picture of that same tree, taken once as the page opens, on two crossed cards.
  // Every few steps the nearest trees swap in. list of [x, z, height, crown radius]; o.yew for churchyard yews
  const treeList = [];
  function trees(list, y = (x, z) => surfaceY(x, z), o = {}) {
    for (const [x, z, h, r] of list) treeList.push([x, y(x, z) - .25, z, h, r, o.yew ? 4 : R() < .3 ? 3 : R() < .25 ? 2 : R() < .5 ? 1 : 0, R() * 6.283]);
  }
  function growTrees() {
    if (!treeList.length) return;
    const KINDS = [["Oak Medium", 1101, 0], ["Oak Medium", 2202, 0], ["Oak Large", 3303, 0], ["Ash Medium", 4404, 1], ["Bush 1", 5505, 0]];
    const det = small ? .45 : .6, NEAR_R = small ? 70 : 130, CAP = small ? 60 : 170;
    // the wind: the whole tree leans and sways from the root, more at the top; the leaves flutter on their own
    const swayGL = (flutter) => `#include <begin_vertex>
#ifdef USE_INSTANCING
vec2 wp = instanceMatrix[3].xz;
#else
vec2 wp = vec2(0.);
#endif
float wph = wp.x * .043 + wp.y * .061, wy = transformed.y * transformed.y;
transformed.x += (sin(wtime * 1.1 + wph) * .5 + sin(wtime * 2.3 + wph * 1.9) * .25) * .022 * wy;
transformed.z += sin(wtime * .9 + wph * 1.3) * .015 * wy;` + (flutter ? `
transformed += objectNormal * sin(wtime * 6.5 + dot(position, vec3(91., 73., 57.)) + wph) * .0035;` : "");
    const windy = (m, flutter, flip) => { m.onBeforeCompile = (sh) => { if (flip) noFlip(sh); sh.uniforms.wtime = wT; sh.vertexShader = "uniform float wtime;\n" + sh.vertexShader.replace("#include <begin_vertex>", swayGL(flutter)); }; m.customProgramCacheKey = () => "tree" + flutter + flip; return m; };
    const barkM = windy(new THREE.MeshStandardMaterial({ color: 0x8a8076, roughness: .95 }), false, false);
    const leafM = [0, 1].map(() => windy(new THREE.MeshStandardMaterial({ alphaTest: .5, side: THREE.DoubleSide, roughness: .78 }), true, true));
    const load = (name, srgb) => new Promise((ok) => loader.load(TEX + name + sfx + ".webp", (t) => { t.colorSpace = srgb ? THREE.SRGBColorSpace : THREE.NoColorSpace; t.anisotropy = aniso; ok(t); }, undefined, () => ok(null)));
    // grow each kind once, its height made 1 and its trunk at the middle; the leaves lit as if the crown were round
    // the far pictures are taken of a fuller tree (all its leaves, a little larger): a picture costs the same however many
    // leaves are in it, and the thinned trees drawn near by made thin, scraggy far ones that looked like cut-outs (Ifan)
    const grow = ([preset, seed], lm, ls) => {
      const t = new Tree(); t.loadPreset(preset); const op = t.options;
      op.seed = seed; op.leaves.count = Math.round(op.leaves.count * lm); op.leaves.size *= ls;
      for (const k in op.branch.segments) op.branch.segments[k] = Math.max(3, Math.round(op.branch.segments[k] * det));
      for (const k in op.branch.sections) op.branch.sections[k] = Math.max(1, Math.round(op.branch.sections[k] * det));
      t.generate();
      const bg = t.branchesMesh.geometry, lg = t.leavesMesh.geometry;
      bg.computeBoundingBox(); lg.computeBoundingBox();
      const bb = lg.boundingBox.clone().union(bg.boundingBox), H = bb.max.y;
      bg.scale(1 / H, 1 / H, 1 / H); lg.scale(1 / H, 1 / H, 1 / H); lg.computeBoundingBox();
      const c = lg.boundingBox.getCenter(new THREE.Vector3()), e = lg.boundingBox.getSize(new THREE.Vector3()).multiplyScalar(.5), p = lg.attributes.position, n = lg.attributes.normal, v = new THREE.Vector3();
      for (let k = 0; k < p.count; k++) { v.set((p.getX(k) - c.x) / e.x, (p.getY(k) - c.y) / e.y + .35, (p.getZ(k) - c.z) / e.z).normalize(); n.setXYZ(k, v.x, v.y, v.z); }
      const half = Math.max(.52, Math.max(-bb.min.x, bb.max.x, -bb.min.z, bb.max.z) / H * 1.03);
      t.branchesMesh.material.dispose(); t.leavesMesh.material.dispose();
      return { bg, lg, half, cr: (bb.max.x - bb.min.x + bb.max.z - bb.min.z) / 4 / H };
    };
    const forms = KINDS.map((k) => grow(k, small ? .4 : .56, small ? 1.5 : 1.3)), full = KINDS.map((k) => grow(k, 1.3, 1.8));
    forms.forEach((f, k) => { f.half = Math.max(f.half, full[k].half); });
    // the far form: two crossed cards with the tree's picture, front and side, from one picture sheet for all kinds
    // each picture sits inside its cell with a clear margin round it: the small copies a far card uses blur neighbouring
    // cells together, and without the margin a strip of the next tree showed as green streaks above the far trees (Ifan)
    const CELL = small ? 256 : 512, PAD = CELL / 8, PF = PAD / CELL, rows = KINDS.length, rt = new THREE.WebGLRenderTarget(CELL * 2, CELL * rows, { generateMipmaps: true, minFilter: THREE.LinearMipmapLinearFilter, magFilter: THREE.LinearFilter });
    // far off, a picture's small copies average its leaves with the gaps between them and the tree would thin away to
    // nothing: so the further off, the more of each copy counts as leaf
    // and a second sheet with the way each bit of the picture faces (its normal), so a far tree is lit as a round crown
    // with a sunny side and a shaded side, not as a flat cut-out (Ifan: far trees looked like cardboard)
    const rtN = new THREE.WebGLRenderTarget(CELL * 2, CELL * rows, { generateMipmaps: true, minFilter: THREE.LinearMipmapLinearFilter, magFilter: THREE.LinearFilter }), nrmT = { value: rtN.texture };
    const impM = new THREE.MeshStandardMaterial({ map: rt.texture, alphaTest: .42, side: THREE.DoubleSide, roughness: .9 });
    impM.onBeforeCompile = (sh) => {
      noFlip(sh); sh.uniforms.wtime = wT; sh.uniforms.tsz = { value: new THREE.Vector2(CELL * 2, CELL * rows) }; sh.uniforms.tNrm = nrmT;
      sh.vertexShader = "uniform float wtime;\nattribute float aSide; varying vec3 vNX; varying vec3 vNY; varying vec3 vNZ;\n" + sh.vertexShader.replace("#include <begin_vertex>", swayGL(false) + `
{ float sc = cos(aSide * 1.5707963), ss = sin(aSide * 1.5707963); mat3 rs = mat3(sc, 0., -ss, 0., 1., 0., ss, 0., sc);
#ifdef USE_INSTANCING
  mat3 nm = normalMatrix * mat3(instanceMatrix) * rs;
#else
  mat3 nm = normalMatrix * rs;
#endif
  vNX = nm[0]; vNY = nm[1]; vNZ = nm[2]; }`);
      sh.fragmentShader = "uniform vec2 tsz; uniform sampler2D tNrm; varying vec3 vNX; varying vec3 vNY; varying vec3 vNZ;\n" + sh.fragmentShader.replace("#include <normal_fragment_begin>", `#include <normal_fragment_begin>
{ vec3 nb = texture2D(tNrm, vMapUv).xyz * 2. - 1.; nb.z *= gl_FrontFacing ? 1. : -1.; nb.xy += vec2(0., .15);
  normal = normalize(mat3(normalize(vNX), normalize(vNY), normalize(vNZ)) * normalize(nb)); }`).replace("#include <alphatest_fragment>", `vec2 tu = vMapUv * tsz; float mipL = max(0., .5 * log2(max(dot(dFdx(tu), dFdx(tu)), dot(dFdy(tu), dFdy(tu)))));
diffuseColor.a *= 1. + mipL * .28;
if (diffuseColor.a < alphaTest) discard;`);
    };
    impM.customProgramCacheKey = () => "treecard";
    const impGeo = forms.map((f, k) => {
      const parts = [0, 1].map((side) => {
        const g = new THREE.PlaneGeometry(f.half * 2, f.half * 2); g.translate(0, .5, 0); if (side) g.rotateY(Math.PI / 2);
        g.setAttribute("aSide", new THREE.Float32BufferAttribute(new Array(g.attributes.position.count).fill(side), 1));
        const uv = g.attributes.uv, p = g.attributes.position, n = g.attributes.normal;
        for (let i = 0; i < uv.count; i++) {
          uv.setXY(i, (side + PF + uv.getX(i) * (1 - 2 * PF)) / 2, (k + PF + uv.getY(i) * (1 - 2 * PF)) / rows);
          const along = side ? -p.getZ(i) : p.getX(i), nn = new THREE.Vector3(side ? .35 : along / f.half * .5, .9 + (p.getY(i) - .5) * .8, side ? along / f.half * -.5 : .35).normalize(); n.setXYZ(i, nn.x, nn.y, nn.z);
        }
        return g;
      });
      return mergeGeometries(parts);
    });
    // where each tree stands, how big, which way it faces, and its own shade of green
    const N = treeList.length, mt = new THREE.Matrix4(), q = new THREE.Quaternion(), up = new THREE.Vector3(0, 1, 0), col = new THREE.Color(), zero = new THREE.Matrix4().makeScale(0, 0, 0);
    const place = (i) => { const [x, y0, z, h, r, k, a] = treeList[i], w = h * Math.min(1.25, Math.max(.8, r / h / forms[k].cr)); return mt.compose(new THREE.Vector3(x, y0, z), q.setFromAxisAngle(up, a), new THREE.Vector3(w, h, w)); };
    const shade = (i) => { const k = treeList[i][5]; if (k === 4) return col.setRGB(.36 + R() * .05, .46 + R() * .05, .3); if (S.autumn && R() < S.autumn) return col.setRGB(1.05 + R() * .1, .62 + R() * .14, .3); const b = 1.05 + R() * .15; return col.setRGB(b * (.9 + R() * .12), b * (.98 + R() * .08), b * (.8 + R() * .1)); };
    const shades = treeList.map((t2, i) => shade(i).clone());
    const count = KINDS.map(() => 0), slot = new Int32Array(N);
    treeList.forEach((t2, i) => { slot[i] = count[t2[5]]++; });
    const imp = KINDS.map((x, k) => { if (!count[k]) return null; const m = new THREE.InstancedMesh(impGeo[k], impM, count[k]); m.castShadow = true; m.receiveShadow = false; /* crossed cards shading each other drew dark rims round far trees */ m.visible = false; scene.add(m); return m; });
    treeList.forEach((t2, i) => { const m = imp[t2[5]]; m.setMatrixAt(slot[i], place(i)); m.setColorAt(slot[i], shades[i]); });
    const nearB = forms.map((f, k) => { const m = new THREE.InstancedMesh(f.bg, barkM, CAP); m.count = 0; m.frustumCulled = false; m.castShadow = m.receiveShadow = true; m.visible = false; scene.add(m); return m; });
    const nearL = forms.map((f, k) => { const m = new THREE.InstancedMesh(f.lg, leafM[KINDS[k][2]], CAP); m.count = 0; m.frustumCulled = false; m.castShadow = m.receiveShadow = true; m.visible = false; m.setColorAt(0, col.set(0xffffff)); scene.add(m); return m; });
    // every few steps: the trees within reach become whole trees, and their pictures fold away
    const near = new Uint8Array(N), was = new Uint8Array(N), last = new THREE.Vector3(1e9, 0, 0);
    anim.push(() => {
      const cp = camera.position; if (Math.hypot(cp.x - last.x, cp.z - last.z) < 3 && Math.abs(cp.y - last.y) < 3) return; last.copy(cp);
      const cand = [];
      for (let i = 0; i < N; i++) { const t2 = treeList[i], dx = t2[0] - cp.x, dz = t2[2] - cp.z, d2 = dx * dx + dz * dz; if (d2 < NEAR_R * NEAR_R) cand.push([d2, i]); }
      if (cand.length > CAP) { cand.sort((a, b) => a[0] - b[0]); cand.length = CAP; }
      was.set(near); near.fill(0); const used = KINDS.map(() => 0);
      for (const [, i] of cand) { near[i] = 1; const k = treeList[i][5], s = used[k]++; nearB[k].setMatrixAt(s, place(i)); nearL[k].setMatrixAt(s, mt); nearL[k].setColorAt(s, shades[i]); }
      KINDS.forEach((x, k) => { nearB[k].count = nearL[k].count = used[k]; nearB[k].instanceMatrix.needsUpdate = nearL[k].instanceMatrix.needsUpdate = true; if (nearL[k].instanceColor) nearL[k].instanceColor.needsUpdate = true; });
      for (let i = 0; i < N; i++) if (near[i] !== was[i]) { const m = imp[treeList[i][5]]; m.setMatrixAt(slot[i], near[i] ? zero : place(i)); m.instanceMatrix.needsUpdate = true; }
    });
    // once the bark and leaf pictures have come: dress the near trees, and take the far trees' pictures (their own colours,
    // unlit: the far cards are lit by the court's own sun and sky, as the near trees are)
    Promise.all([load("treebark", true), load("treebark_n", false), load("leaf-oak2", true), load("leaf-ash2", true)]).then(([bark, barkN, oak, ash]) => {
      if (bark) { bark.wrapS = bark.wrapT = THREE.RepeatWrapping; barkM.map = bark; }
      if (barkN) { barkN.wrapS = barkN.wrapT = THREE.RepeatWrapping; barkM.normalMap = barkN; }
      leafM[0].map = oak || leafTex; leafM[1].map = ash || leafTex;
      [barkM, ...leafM].forEach((m) => { m.needsUpdate = true; });
      const bs = new THREE.Scene(), bcam = new THREE.OrthographicCamera(-1, 1, 1, -1, .1, 10);
      const bBark = new THREE.MeshBasicMaterial({ map: bark, color: 0x8a8076 }), bLeaf = [oak || leafTex, ash || leafTex].map((map) => new THREE.MeshBasicMaterial({ map, alphaTest: .5, side: THREE.DoubleSide }));
      const keep = [renderer.getRenderTarget(), renderer.getClearColor(new THREE.Color()), renderer.getClearAlpha(), renderer.autoClear];
      renderer.setRenderTarget(rt); renderer.setClearColor(0x6a8446, 0); renderer.autoClear = false; rt.scissorTest = false; renderer.clear();   // the empty part of the sheet is leaf-coloured, so the blurred far copies fade to green at the edges, not to a dark outline
      forms.forEach((f, k) => {
        const mb = new THREE.Mesh(full[k].bg, bBark), ml = new THREE.Mesh(full[k].lg, bLeaf[KINDS[k][2]]); bs.add(mb, ml);
        Object.assign(bcam, { left: -f.half, right: f.half, bottom: .5 - f.half, top: .5 + f.half }); bcam.updateProjectionMatrix();
        [0, 1].forEach((side) => {
          bcam.position.set(side ? 5 : 0, .5, side ? 0 : 5); bcam.lookAt(0, .5, 0);
          rt.viewport.set(side * CELL + PAD, k * CELL + PAD, CELL - 2 * PAD, CELL - 2 * PAD); rt.scissor.copy(rt.viewport); rt.scissorTest = true;
          renderer.setRenderTarget(rt); renderer.render(bs, bcam);
        });
        bs.remove(mb, ml);
      });
      rt.scissorTest = false; rt.viewport.set(0, 0, CELL * 2, CELL * rows);
      { const nmat = (map) => new THREE.ShaderMaterial({ side: THREE.DoubleSide, uniforms: { map: { value: map } },
          vertexShader: "varying vec3 vn; varying vec2 vu; void main(){ vn = normalize(normalMatrix * normal); vu = uv; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.); }",
          fragmentShader: "uniform sampler2D map; varying vec3 vn; varying vec2 vu; void main(){ " + (map ? "if (texture2D(map, vu).a < .5) discard; " : "") + "vec3 n = normalize(vn) * (gl_FrontFacing ? 1. : -1.); if (n.z < 0.) n.z = -n.z; gl_FragColor = vec4(n * .5 + .5, 1.); }" });
        const nB = nmat(null), nL = [oak || leafTex, ash || leafTex].map(nmat);
        renderer.setRenderTarget(rtN); renderer.setClearColor(0x8080ff, 0); rtN.scissorTest = false; renderer.clear();
        forms.forEach((f, k) => {
          const mb = new THREE.Mesh(full[k].bg, nB), ml = new THREE.Mesh(full[k].lg, nL[KINDS[k][2]]); bs.add(mb, ml);
          Object.assign(bcam, { left: -f.half, right: f.half, bottom: .5 - f.half, top: .5 + f.half }); bcam.updateProjectionMatrix();
          [0, 1].forEach((side) => {
            bcam.position.set(side ? 5 : 0, .5, side ? 0 : 5); bcam.lookAt(0, .5, 0);
            rtN.viewport.set(side * CELL + PAD, k * CELL + PAD, CELL - 2 * PAD, CELL - 2 * PAD); rtN.scissor.copy(rtN.viewport); rtN.scissorTest = true;
            renderer.setRenderTarget(rtN); renderer.render(bs, bcam);
          });
          bs.remove(mb, ml);
        });
        rtN.scissorTest = false; rtN.viewport.set(0, 0, CELL * 2, CELL * rows); nB.dispose(); nL.forEach((m) => m.dispose()); full.forEach((f) => { f.bg.dispose(); f.lg.dispose(); }); }
      renderer.setRenderTarget(keep[0]); renderer.setClearColor(keep[1], keep[2]); renderer.autoClear = keep[3];
      bBark.dispose(); bLeaf.forEach((m) => m.dispose());
      imp.forEach((m) => { if (m) m.visible = true; }); nearB.forEach((m) => { m.visible = true; }); nearL.forEach((m) => { m.visible = true; });
      api.treesReady = true;
    });
  }
  // a fire: embers, flames and a flickering light; returns the light
  const fires = [];
  const FL = flames(THREE, scene, { small });   // the flames, glow and sparks of every fire (tools/flame.js)
  function fire(x, y, z, size = 1, power = 30, dist = 14, shadow = false) {
    fires.push([x, z, power]);
    const em = new THREE.Mesh(new THREE.CircleGeometry(.5 * size, 16), M.ember); em.rotation.x = -Math.PI / 2; em.position.set(x, y + .03, z); scene.add(em);
    FL.add(x, y + .02, z, size);
    // a few logs burning on the embers
    for (let i = 0; i < 4; i++) { const lg = new THREE.Mesh(new THREE.CylinderGeometry(.06 * size, .075 * size, .9 * size, 6), M.char); lg.rotation.set(Math.PI / 2 - .2, i * 1.57 + R() * .4, 0, "YXZ"); lg.position.set(x, y + .08 * size, z); scene.add(lg); }
    const L = new THREE.PointLight(0xff8c3a, power, dist, 1.6); L.position.set(x, y + 1, z); scene.add(L);
    if (shadow && !small) { L.castShadow = true; L.shadow.mapSize.set(512, 512); L.shadow.bias = -.002; L.shadow.radius = 3; L.shadow.camera.near = .2; L.shadow.camera.far = dist; }
    let fk = 1; anim.push((t) => { fk += ((1 + Math.sin(t * 7.3) * .07 + Math.sin(t * 13.1 + 1) * .05 + (Math.random() - .5) * .14) - fk) * .35; L.intensity = power * fk; });   // flicker, smoothed so it breathes rather than strobes
    return L;
  }
  // a house of the township that you can walk into (Ifan: "make it so every building can be walked into"): walls of
  // limewashed rubble or daub round a floor of rushes laid level on the slope, the door open in the middle of the front
  // (local +z), a hearth on the floor with its pot, a bed of straw, a bench and a chest. Turned ry like block().
  // o: w, d (outside), h (eaves above the floor), mat (walls), roofMat, posts (oak corner posts), smoke (chance), ghs
  const homes = [];   // the footprints of the cottages so far, so that no two stand in each other or on a wall
  const corners = ([x, z, ry, hw, hd]) => [[-hw, -hd], [hw, -hd], [hw, hd], [-hw, hd]].map(([a, b]) => along(x, z, ry, a, b));
  function overlaps(A, B) {   // two turned rectangles, by their separating axes
    const ca = corners(A), cb = corners(B);
    for (const ry of [A[2], B[2]]) for (const [ux, uz] of [[Math.cos(ry), -Math.sin(ry)], [Math.sin(ry), Math.cos(ry)]]) {
      const pa = ca.map(([px, pz]) => px * ux + pz * uz), pb = cb.map(([px, pz]) => px * ux + pz * uz);
      if (Math.max(...pa) < Math.min(...pb) || Math.max(...pb) < Math.min(...pa)) return false;
    }
    return true;
  }
  function cottage(x, z, ry, o = {}) {
    const w = o.w || 7, d = o.d || 4.5, h = o.h || 2.1, t = .5, mat = o.mat || M.lime, P = (a, b) => along(x, z, ry, a, b);
    // room round it, and in front of its door; a house that would stand in another or across a wall is left out
    { const [fx, fz] = P(0, .9), fp = [fx, fz, ry, w / 2 + .7, d / 2 + 1.6];
      if (homes.some((hm) => overlaps(hm, fp))) return false;
      const inFp = (px, pz) => { const dx = px - fx, dz = pz - fz, a = dx * Math.cos(ry) - dz * Math.sin(ry), b = dx * Math.sin(ry) + dz * Math.cos(ry); return Math.abs(a) < fp[3] && Math.abs(b) < fp[4]; };
      for (const [x1, z1, x2, z2] of walls) { const L = Math.hypot(x2 - x1, z2 - z1), n = Math.max(1, Math.ceil(L / .5)); for (let i = 0; i <= n; i++) if (inFp(x1 + (x2 - x1) * i / n, z1 + (z2 - z1) * i / n)) return false; }
      homes.push(fp); }
    const cs = [[-w / 2, -d / 2], [w / 2, -d / 2], [w / 2, d / 2], [-w / 2, d / 2], [0, 0]].map(([a, b]) => { const [px, pz] = P(a, b); return ground(px, pz); });
    const lo = Math.min(...cs) - .25, fy = Math.max(...cs) + .08, top = fy + h;
    // the walls, as boxes gathered by material, and what you bump into
    const wall = (a1, b1, a2, b2, y0, y1) => { const [x1, z1] = P(a1, b1), [x2, z2] = P(a2, b2), L = Math.hypot(x2 - x1, z2 - z1); bblock(L, y1 - y0, t, mat, (x1 + x2) / 2, (y0 + y1) / 2, (z1 + z2) / 2, -Math.atan2(z2 - z1, x2 - x1)); return [x1, z1, x2, z2]; };
    const solid = (a1, b1, a2, b2) => walls.push([...wall(a1, b1, a2, b2, lo, top), t / 2, lo, top]);
    const ha = w / 2 - t / 2, hb = d / 2 - t / 2, dw = .5;   // dw: half the door's width
    solid(-ha - t / 2, -hb, ha + t / 2, -hb); solid(-ha, -hb, -ha, hb); solid(ha, -hb, ha, hb);
    solid(-ha - t / 2, hb, -dw, hb); solid(dw, hb, ha + t / 2, hb); wall(-dw, hb, dw, hb, fy + 1.8, top);   // the front, with the door
    if (o.posts) [[-1, -1], [1, -1], [1, 1], [-1, 1]].forEach(([i, k]) => { const [px, pz] = P(i * (w / 2 - .05), k * (d / 2 - .05)); bblock(.24, top - lo, .24, M.oak, px, (lo + top) / 2, pz, ry); });
    roof(x, z, w, d, top, o.rh || 2.4, o.roofMat || M.thatch, ry, .5, mat, .35);
    // the floor: a plinth of rubble where the ground falls away, rushes on top, level so you can walk on it
    { const [px, pz] = P(0, 0); bblock(w - .1, fy - lo, d - .1, M.stone, px, (lo + fy) / 2 - .01, pz, ry); bblock(w - 2 * t, .03, d - 2 * t, M.floor, px, fy - .005, pz, ry); }
    flats.push([x, z, ry, w / 2, d / 2, fy]);
    // steps of stone down from the door to the ground in front (a ramp you walk on), and the door, standing open inside
    { const gd = ground(...P(0, d / 2 + .4)), n = Math.max(1, Math.ceil((fy - gd) / .22)), rise = (fy - gd) / n;
      for (let i = 0; i < n; i++) { const [sx, sz] = P(0, d / 2 + .15 + i * .32), top = fy - i * rise; bblock(1.3, Math.max(.05, top - gd + .3), .34, M.stone, sx, (top + gd - .3) / 2, sz, ry); }
      if (n > 1) { const L = n * .32, [rx, rz] = P(0, d / 2 + L / 2); ramps.push([rx, rz, ry, .65, L / 2, fy, gd + rise * .5]); }
      const [hx, hz] = P(dw - .06, hb - .5); bblock(.9, 1.75, .06, M.darkwood, hx, fy + .88, hz, ry + 1.75); }
    // the hearth in the floor at the far end from the bed, its fire low and its pot on a trivet
    const [fx, fz] = P(-w / 4, 0);
    for (let i = 0; i < 8; i++) { const a = i / 8 * Math.PI * 2; bblock(.22, .12, .16, M.stone, fx + Math.cos(a) * .5, fy + .05, fz + Math.sin(a) * .5, -a); }
    { const em = new THREE.Mesh(new THREE.CircleGeometry(.36, 12), M.ember); em.rotation.x = -Math.PI / 2; em.position.set(fx, fy + .02, fz); scene.add(em); }
    for (let i = 0; i < 3; i++) bblock(.55, .07, .07, M.char, fx, fy + .06, fz, i * 2.1 + ry);
    FL.add(fx, fy + .04, fz, .32); fires.push([fx, fz, 6]); rooms.push([x, z, ry, w / 2 - t, d / 2 - t]);
    [0, 2.1, 4.2].forEach((a) => { const [lx, lz] = [fx + Math.cos(a) * .3, fz + Math.sin(a) * .3]; bblock(.03, .5, .03, M.iron, lx, fy + .25, lz, 0, (Math.cos(a)) * .3, (Math.sin(a)) * -.3); });
    { const pot = new THREE.Mesh(new THREE.SphereGeometry(.2, 10, 8), M.iron); pot.position.set(fx, fy + .52, fz); pot.scale.y = .8; scene.add(pot); }
    // a bed of straw under a blanket against the back wall, a chest at its foot, a bench along the back, a stool
    { const [bx, bz] = P(w / 2 - t - 1.0, -d / 2 + t + .5); bblock(1.9, .32, .95, M.wood, bx, fy + .16, bz, ry); bblock(1.6, .1, .9, M.cloth, bx, fy + .37, bz, ry); const [px, pz] = P(w / 2 - t - .25, -d / 2 + t + .5); bblock(.4, .12, .8, M.floor, px, fy + .38, pz, ry); }
    { const [cx, cz] = P(w / 2 - t - .35, d / 2 - t - .55); bblock(.55, .45, .9, M.oak, cx, fy + .23, cz, ry); }
    { const [cx, cz] = P(-w / 4, -d / 2 + t + .25); bench(cx, cz, Math.min(1.6, w * .28), ry, fy); }
    { const [cx, cz] = P(-w / 4 + .9, .7); bblock(.3, .38, .3, M.wood, cx, fy + .19, cz, ry + .4); }
    if (!small && R() < (o.smoke == null ? .6 : o.smoke)) smoke(fx, top + (o.rh || 2.4) - .2, fz, 3);
  }
  // smoke rising from a chimney or a roof
  // a lion passant guardant: walking to the left, the near fore paw raised, the face turned to look out; about 120 wide, 80 high
  function lionPassant(c, cx, cy, k, fg, bg) {
    c.save(); c.translate(cx, cy); c.scale(k, k); c.fillStyle = fg; c.strokeStyle = fg; c.lineCap = "round"; c.lineJoin = "round";
    const leg = (pts, w0, w1) => { for (let i = 0; i < pts.length - 1; i++) { const t = i / (pts.length - 1); c.lineWidth = w0 + (w1 - w0) * t; c.beginPath(); c.moveTo(...pts[i]); c.lineTo(...pts[i + 1]); c.stroke(); } };
    const claws = (x, y, a) => { c.lineWidth = 1.6; for (let i = -1; i <= 1; i++) { const b = a + i * .45; c.beginPath(); c.moveTo(x, y); c.quadraticCurveTo(x + Math.cos(b) * 6, y + Math.sin(b) * 6, x + Math.cos(b + .5) * 8, y + Math.sin(b + .5) * 8); c.stroke(); } };
    // tail: up from the rump and forward over the back, ending in a tuft
    c.lineWidth = 4; c.beginPath(); c.moveTo(34, -4); c.bezierCurveTo(50, -12, 48, -34, 30, -34); c.bezierCurveTo(18, -34, 14, -26, 8, -30); c.stroke();
    c.beginPath(); c.moveTo(10, -30); c.quadraticCurveTo(-2, -42, -6, -34); c.quadraticCurveTo(0, -34, -4, -26); c.quadraticCurveTo(4, -30, 8, -24); c.closePath(); c.fill();
    // body: deep chest to the left, narrow waist, rump to the right
    c.beginPath(); c.moveTo(-34, -12); c.bezierCurveTo(-30, -20, -10, -14, 10, -12); c.bezierCurveTo(26, -12, 38, -12, 38, 0); c.bezierCurveTo(38, 10, 28, 12, 16, 10);
    c.bezierCurveTo(4, 8, -8, 12, -22, 14); c.bezierCurveTo(-34, 14, -38, 2, -34, -12); c.fill();
    // legs: hind legs walking, the far fore leg standing, the near fore leg raised
    leg([[28, 4], [36, 18], [30, 34], [22, 36]], 12, 5.5); claws(20, 36, Math.PI * .95);
    leg([[18, 6], [12, 20], [16, 34], [8, 36]], 11, 5.5); claws(6, 36, Math.PI * .95);
    leg([[-22, 6], [-24, 22], [-26, 34], [-34, 36]], 10, 5.5); claws(-36, 36, Math.PI * .95);
    leg([[-30, 2], [-44, 4], [-48, -6], [-56, -8]], 10, 5.5); claws(-57, -8, Math.PI * 1.05);
    // mane round the face, the face looking out
    c.beginPath(); const mx = -34, my = -18;
    for (let i = 0; i <= 24; i++) { const a = i / 24 * Math.PI * 2, r = i % 2 ? 15 : 21; c.lineTo(mx + Math.cos(a) * r, my + Math.sin(a) * r); } c.closePath(); c.fill();
    c.fillStyle = bg; c.beginPath(); c.arc(mx, my, 12.5, 0, 7); c.fill();
    c.fillStyle = fg; c.beginPath(); c.arc(mx, my, 11, 0, 7); c.fill();
    for (const s of [-1, 1]) { c.beginPath(); c.moveTo(mx + s * 7, my - 10); c.lineTo(mx + s * 12, my - 18); c.lineTo(mx + s * 13, my - 8); c.closePath(); c.fill(); }   // ears
    c.fillStyle = bg; for (const s of [-1, 1]) { c.beginPath(); c.ellipse(mx + s * 4.5, my - 3, 2.2, 1.6, 0, 0, 7); c.fill(); }   // eyes
    c.lineWidth = 1.6; c.strokeStyle = bg; c.beginPath(); c.moveTo(mx, my); c.lineTo(mx, my + 4); c.moveTo(mx - 4, my + 6); c.quadraticCurveTo(mx, my + 8.5, mx + 4, my + 6); c.stroke();   // nose and mouth
    c.beginPath(); c.moveTo(4, -6); c.quadraticCurveTo(14, 0, 24, -2); c.stroke();   // a line of the haunch
    c.restore();
  }
  // the arms of Gwynedd, of Llywelyn and his house: quarterly gold and red, four lions passant guardant, the colours counterchanged
  function gwyneddArms(size = 512) {
    return tex(size, (c, s) => {
      const h = s / 2, cols = ["#d4a531", "#a8241c"];
      for (let q = 0; q < 4; q++) { const qx = q % 2, qy = q >> 1, bg = cols[(qx + qy) % 2], fg = cols[(qx + qy + 1) % 2]; c.fillStyle = bg; c.fillRect(qx * h, qy * h, h, h); lionPassant(c, qx * h + h / 2 + h * .025, qy * h + h / 2 + h * .015, h / 136, fg, bg); }
      for (let i = 0; i < size * 18; i++) { c.fillStyle = `rgba(0,0,0,${R() * .06})`; c.fillRect(R() * s, R() * s, 1, 2); }   // the weave
    });
  }

  // ---------- heraldry: the true arms of each court's house, painted on a shield and worked on a cloth hanging in folds ----------
  // a lion rampant: standing on the sinister hind foot, facing dexter (to the left), the fore paws raised, the tail curled up; about 120 by 160
  function lionRampant(c, cx, cy, k, fg) {
    c.save(); c.translate(cx, cy); c.scale(k, k); c.fillStyle = fg; c.strokeStyle = fg; c.lineCap = "round"; c.lineJoin = "round";
    const leg = (pts, w0, w1) => { for (let i = 0; i < pts.length - 1; i++) { const t = i / (pts.length - 1); c.lineWidth = w0 + (w1 - w0) * t; c.beginPath(); c.moveTo(...pts[i]); c.lineTo(...pts[i + 1]); c.stroke(); } };
    const claws = (x, y, a) => { c.lineWidth = 2.2; for (let i = -1; i <= 1; i++) { const b = a + i * .5; c.beginPath(); c.moveTo(x, y); c.quadraticCurveTo(x + Math.cos(b) * 7, y + Math.sin(b) * 7, x + Math.cos(b + .5) * 10, y + Math.sin(b + .5) * 10); c.stroke(); } };
    // the tail: up from the rump in an S, ending in a tuft
    c.lineWidth = 5; c.beginPath(); c.moveTo(16, 34); c.bezierCurveTo(44, 30, 46, 0, 32, -14); c.bezierCurveTo(22, -26, 34, -44, 44, -46); c.stroke();
    c.beginPath(); c.moveTo(42, -44); c.quadraticCurveTo(56, -58, 50, -66); c.quadraticCurveTo(46, -56, 40, -60); c.quadraticCurveTo(44, -52, 36, -50); c.closePath(); c.fill();
    // the body, upright: deep chest above, narrow waist, the haunch below
    c.beginPath(); c.moveTo(-20, -30); c.bezierCurveTo(-4, -40, 12, -24, 10, -6); c.bezierCurveTo(8, 8, 22, 22, 20, 38); c.bezierCurveTo(16, 50, 0, 50, -4, 38);
    c.bezierCurveTo(-8, 24, -10, 10, -16, 0); c.bezierCurveTo(-24, -12, -28, -24, -20, -30); c.fill();
    // the legs: the sinister hind leg on the ground, the dexter hind leg striking forward, both fore legs raised
    leg([[10, 36], [14, 56], [6, 70], [-6, 74]], 15, 7); claws(-8, 74, Math.PI * .95);
    leg([[-2, 34], [-20, 42], [-26, 56], [-38, 60]], 14, 7); claws(-40, 60, Math.PI * .9);
    leg([[-14, -18], [-34, -30], [-40, -48], [-50, -56]], 12, 6.5); claws(-52, -58, Math.PI * 1.2);
    leg([[-12, -6], [-34, -6], [-44, -18], [-56, -20]], 11, 6.5); claws(-58, -20, Math.PI * 1.05);
    // the head with its mane, in profile looking to the left, the tongue out
    const mx = -22, my = -44; c.beginPath();
    for (let i = 0; i <= 26; i++) { const a = i / 26 * Math.PI * 2, r = i % 2 ? 13 : 20; c.lineTo(mx + 3 + Math.cos(a) * r, my + Math.sin(a) * r); } c.closePath(); c.fill();
    c.beginPath(); c.moveTo(mx - 4, my - 10); c.lineTo(mx - 24, my - 4); c.lineTo(mx - 24, my + 2); c.lineTo(mx - 10, my + 4); c.lineTo(mx - 22, my + 8); c.lineTo(mx - 6, my + 12); c.closePath(); c.fill();   // the muzzle and the open jaw
    c.beginPath(); c.moveTo(mx + 2, my - 14); c.lineTo(mx + 4, my - 26); c.lineTo(mx + 10, my - 14); c.closePath(); c.fill();   // the ear
    c.restore();
  }
  // the outline of a heater shield, as points round it, from the top dexter corner
  function shieldPts(x, y, w, h, n = 24) {
    const P = [[x, y], [x + w, y]], q = (A, C, B, t) => [(1 - t) * (1 - t) * A[0] + 2 * (1 - t) * t * C[0] + t * t * B[0], (1 - t) * (1 - t) * A[1] + 2 * (1 - t) * t * C[1] + t * t * B[1]];
    for (let i = 0; i <= n; i++) P.push(q([x + w, y + h * .42], [x + w, y + h * .86], [x + w / 2, y + h], i / n));
    for (let i = 1; i <= n; i++) P.push(q([x + w / 2, y + h], [x, y + h * .86], [x, y + h * .42], i / n));
    return P;
  }
  const pathOf = (c, P) => { c.beginPath(); P.forEach(([a, b], i) => (i ? c.lineTo(a, b) : c.moveTo(a, b))); c.closePath(); };
  const OR = "#d4a531", GU = "#a8241c";
  // the arms, on a shield at (x, y), w wide and h high:
  //   gwynedd:    quarterly or and gules, four lions passant guardant counterchanged (Llywelyn ab Iorwerth and his house)
  //   deheubarth: gules, a lion rampant or within a bordure indented or (the Lord Rhys and the house of Dinefwr)
  //   powys:      argent, a lion rampant sable (the black lion of Powys Fadog, the house of Owain Glyndŵr's father, lords of Glyndyfrdwy and Cynllaith)
  function shield(c, kind, x, y, w, h) {
    const P = shieldPts(x, y, w, h);
    c.save(); pathOf(c, P); c.clip();
    if (kind === "gwynedd") {
      const cols = [OR, GU];
      for (let q = 0; q < 4; q++) { const qx = q % 2, qy = q >> 1, bg = cols[(qx + qy) % 2], fg = cols[(qx + qy + 1) % 2]; c.fillStyle = bg; c.fillRect(x + qx * w / 2, y + qy * h / 2, w / 2 + 1, h / 2 + 1); lionPassant(c, x + qx * w / 2 + w / 4 + w * .01, y + qy * h / 2 + h * (qy ? .19 : .26), w / 2 / 150, fg, bg); }
    } else if (kind === "deheubarth") {
      c.fillStyle = OR; c.fillRect(x, y, w, h);
      const b = w * .1, I = shieldPts(x + b, y + b, w - 2 * b, h - 2 * b * 1.1);
      c.fillStyle = GU; pathOf(c, I); c.fill();
      // the indenting: gold teeth along the inner edge of the bordure, pointing in
      c.fillStyle = OR; const cxm = x + w / 2, cym = y + h * .45;
      for (let i = 0; i < I.length; i++) { const [a0, b0] = I[i], [a1, b1] = I[(i + 1) % I.length], L = Math.hypot(a1 - a0, b1 - b0); const m = Math.max(1, Math.round(L / (w * .07)));
        for (let j = 0; j < m; j++) { const t0 = j / m, t1 = (j + 1) / m, p0 = [a0 + (a1 - a0) * t0, b0 + (b1 - b0) * t0], p1 = [a0 + (a1 - a0) * t1, b0 + (b1 - b0) * t1], mx2 = (p0[0] + p1[0]) / 2, my2 = (p0[1] + p1[1]) / 2, dd = Math.hypot(cxm - mx2, cym - my2) || 1;
          c.beginPath(); c.moveTo(p0[0] - (cxm - p0[0]) * .01, p0[1] - (cym - p0[1]) * .01); c.lineTo(mx2 + (cxm - mx2) / dd * w * .045, my2 + (cym - my2) / dd * w * .045); c.lineTo(p1[0] - (cxm - p1[0]) * .01, p1[1] - (cym - p1[1]) * .01); c.closePath(); c.fill(); } }
      lionRampant(c, x + w * .54, y + h * .46, w * .0052, OR);
    } else {
      c.fillStyle = "#e9e5db"; c.fillRect(x, y, w, h);
      lionRampant(c, x + w * .54, y + h * .45, w * .0062, "#1d1b19");
    }
    c.restore();
    // the shield's painted edge and a little shading, as on a real one
    c.save(); pathOf(c, P); c.lineWidth = w * .018; c.strokeStyle = "rgba(40,24,10,.75)"; c.stroke();
    const sh = c.createLinearGradient(x, y, x + w, y + h); sh.addColorStop(0, "rgba(255,255,255,.10)"); sh.addColorStop(1, "rgba(0,0,0,.18)"); c.clip(); c.fillStyle = sh; c.fillRect(x, y, w, h); c.restore();
  }
  // a hanging of wool cloth, aw by ah in proportion: a plain ground of the house's colour, a gold braid round it, the
  // shield of arms in the middle (or n shields in a row on a long one), a fringe at the foot, the weave over all
  const armsCache = new Map();
  function armsCloth(kind, ground, aw = 1, ah = 1, n = 1) {
    const key = [kind, ground, aw, ah, n].join(); if (armsCache.has(key)) return armsCache.get(key);
    const H = 512, W = Math.round(Math.min(2048, H * aw / ah)), cv2 = document.createElement("canvas"); cv2.width = W; cv2.height = H; const c = cv2.getContext("2d");
    c.fillStyle = ground; c.fillRect(0, 0, W, H);
    for (let i = 0; i < W * 6; i++) { c.fillStyle = `rgba(${R() < .5 ? "255,255,255" : "0,0,0"},${R() * .05})`; c.fillRect(R() * W, R() * H, 1, 2 + R() * 3); }
    const br = H * .045; c.strokeStyle = "#c79b34"; c.lineWidth = br; c.strokeRect(br * 1.2, br * 1.2, W - br * 2.4, H - br * 4.2);
    c.strokeStyle = "rgba(90,60,20,.6)"; c.lineWidth = 2; c.strokeRect(br * .7, br * .7, W - br * 1.4, H - br * 3.2); c.strokeRect(br * 1.7, br * 1.7, W - br * 3.4, H - br * 5.2);
    for (let x = 0; x < W; x += 6) { c.fillStyle = R() < .5 ? "#b88a2a" : "#8e6a22"; c.fillRect(x, H - br * 1.6, 3, br * 1.6); }   // the fringe
    const sh = H * .66, sw = sh * .8, gap = (W - n * sw) / (n + 1);
    for (let i = 0; i < n; i++) shield(c, kind, gap + i * (sw + gap), H * .12, sw, sh);
    for (let i = 0; i < W * 10; i++) { c.fillStyle = `rgba(0,0,0,${R() * .07})`; c.fillRect(R() * W, R() * H, 1, 2); }   // the weave
    const t = new THREE.CanvasTexture(cv2); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = aniso; armsCache.set(key, t); return t;
  }
  // hang a cloth of arms on a wall: (x, y, z) its middle, facing along ry (its face looks to +z turned by ry), w by h,
  // in soft vertical folds, from an oak rod on two iron hooks
  function armsHanging(x, y, z, ry, w, h, kind, ground = "#2f5a34", n = 0) {
    n = n || Math.max(1, Math.round(w / h / 1.1));
    const g = new THREE.PlaneGeometry(w, h, Math.max(24, Math.round(w * 22)), 6), p = g.attributes.position, folds = Math.max(3, Math.round(w / .32));
    for (let i = 0; i < p.count; i++) { const u = (p.getX(i) / w + .5), v = (p.getY(i) / h + .5); p.setZ(i, .04 + .035 * Math.sin(u * folds * Math.PI * 2) * (.55 + .45 * (1 - v)) + .02 * (1 - v)); }
    g.computeVertexNormals();
    const m = new THREE.Mesh(g, new THREE.MeshStandardMaterial({ map: armsCloth(kind, ground, w, h, n), roughness: .95, side: THREE.DoubleSide }));
    m.position.set(x, y, z); m.rotation.y = ry; m.castShadow = m.receiveShadow = true; scene.add(m);
    const nx = Math.sin(ry), nz = Math.cos(ry), rod = new THREE.Mesh(new THREE.CylinderGeometry(.025, .025, w + .16, 8), M.oak);
    rod.position.set(x + nx * .05, y + h / 2 + .01, z + nz * .05); rod.rotation.set(0, ry, Math.PI / 2); scene.add(rod);
    return m;
  }

  // ---------- a well: a round head of stone on the ground, a shaft going down, water in it, two posts on the head
  // carrying a windlass with its rope and bucket, and a little roof. G(x, z) is the ground; ry turns it ----------
  const wellWater = new THREE.MeshStandardMaterial({ color: 0x0d1513, roughness: .04, metalness: 0 });
  wellWater.userData.water = true; wellWater.userData.env = .9;
  function well(wx, wz, G, ry = 0, RO = 1.0, mat = null) {
    mat = mat || M.rubble; const RI = RO - .3, ts = (mat.userData && mat.userData.ts) || 1.15;
    const ring = []; for (let i = 0; i < 12; i++) { const a = i / 12 * Math.PI * 2; ring.push(G(wx + Math.cos(a) * RO, wz + Math.sin(a) * RO)); }
    const inner = []; for (let i = 0; i < 8; i++) { const a = i / 8 * Math.PI * 2; inner.push(G(wx + Math.cos(a) * RI * .8, wz + Math.sin(a) * RI * .8)); } inner.push(G(wx, wz));
    const gHi = Math.max(...ring), foot = Math.min(...ring) - .35, top = gHi + .75, wet = Math.max(...inner) + .06;
    const tube = (r, y0, h, facingIn) => { const g = new THREE.CylinderGeometry(r, r, h, 28, 1, true), uv = g.attributes.uv;
      if (facingIn) { const ix = g.index.array, nn = g.attributes.normal; for (let i = 0; i < ix.length; i += 3) { const t = ix[i]; ix[i] = ix[i + 2]; ix[i + 2] = t; } for (let i = 0; i < nn.count; i++) nn.setXYZ(i, -nn.getX(i), -nn.getY(i), -nn.getZ(i)); }
      for (let i = 0; i < uv.count; i++) uv.setXY(i, uv.getX(i) * 2 * Math.PI * r / ts, uv.getY(i) * h / ts);
      const m = new THREE.Mesh(g, mat); m.position.set(wx, y0 + h / 2, wz); m.castShadow = !facingIn; m.receiveShadow = true; scene.add(m); return m; };
    tube(RO, foot, top - foot, false);                 // the outside of the head, sunk into the ground all round
    tube(RI, wet - .05, top - wet + .05, true);        // the shaft's stones, facing in, down to the water
    { const g = new THREE.RingGeometry(RI, RO + .04, 28, 1), p2 = g.attributes.position, uv = g.attributes.uv; for (let i = 0; i < uv.count; i++) uv.setXY(i, p2.getX(i) / ts, p2.getY(i) / ts);   // the coping
      const m = new THREE.Mesh(g, mat); m.rotation.x = -Math.PI / 2; m.position.set(wx, top, wz); m.receiveShadow = true; scene.add(m); }
    { const w = new THREE.Mesh(new THREE.CircleGeometry(RI + .01, 28), wellWater); w.rotation.x = -Math.PI / 2; w.position.set(wx, wet, wz); scene.add(w); }   // the water, dark, the sky in it
    // the posts stand on the head, in the middle of its thickness; the windlass between them, its rope down to the bucket
    const pr = RO - .15, yr = top + 1.7, ux = Math.cos(ry), uz = -Math.sin(ry);
    [-1, 1].forEach((k) => { bblock(.16, yr - top + .02, .16, M.oak, wx + ux * k * pr, (yr + top) / 2, wz + uz * k * pr, ry); bblock(.42, .1, .24, M.oak, wx + ux * k * pr, top + .05, wz + uz * k * pr, ry + Math.PI / 2); });
    { const wl = new THREE.Mesh(new THREE.CylinderGeometry(.09, .09, 2 * pr - .1, 10), M.oak); wl.position.set(wx, top + .95, wz); wl.rotation.set(0, ry, Math.PI / 2); wl.castShadow = true; scene.add(wl);
      bblock(.05, .35, .05, M.iron, wx + ux * (pr + .14), top + .95 - .17, wz + uz * (pr + .14), ry); bblock(.05, .05, .2, M.iron, wx + ux * (pr + .14), top + .78, wz + uz * (pr + .14) , ry);   // the crank
      const rope = new THREE.Mesh(new THREE.CylinderGeometry(.012, .012, .55, 5), M.wood); rope.position.set(wx, top + .66, wz); scene.add(rope);
      const bk = new THREE.Mesh(new THREE.CylinderGeometry(.17, .14, .3, 12), M.darkwood); bk.position.set(wx, top + .25, wz); bk.castShadow = true; scene.add(bk);
      bblock(.36, .03, .03, M.iron, wx, top + .4, wz, ry); }
    // the little roof: two boarded slopes on a ridge across the posts
    bblock(2 * pr + .5, .1, .12, M.oak, wx, yr + .05, wz, ry);
    [-1, 1].forEach((s) => { const vx = -uz * s, vz = ux * s, b = new THREE.Mesh(boxGeo(2 * pr + .6, .05, .95, M.boards), M.boards); b.position.set(wx + vx * .38, yr + .02, wz + vz * .38); b.rotation.set(0, ry, 0); b.rotateX(s * .62); b.castShadow = true; scene.add(b); });
    posts.push([wx, wz, RO + .05]);
    return { top, wet };
  }

  // ---------- a cart of the court: two spoked wheels on an oak axle, a boarded bed with rails, shafts resting on the ground ----------
  function cart(cx, cz, ry, G) {
    const grp = new THREE.Group(), WR = .62, ax = .15;
    const wy = Math.min(G(...along(cx, cz, ry, ax, -.86)), G(...along(cx, cz, ry, ax, .86))) + WR - .03;   // the axle's height: the lower wheel on the ground
    grp.position.set(cx, wy, cz); grp.rotation.y = ry; scene.add(grp);
    const put = (m, x, y, z) => { m.position.set(x, y, z); grp.add(m); return m; };
    put(cyl(.06, .06, 1.95, M.oak, 0, 0, 0, 8), ax, 0, 0).rotation.x = Math.PI / 2;   // the axle, right through both hubs
    [-1, 1].forEach((k) => { const w = new THREE.Group(); put(w, ax, 0, k * .86);   // each wheel: the felloes, an iron tyre, a hub, twelve spokes
      const rim = new THREE.Mesh(new THREE.TorusGeometry(WR - .06, .055, 6, 28), M.darkwood); rim.castShadow = true; w.add(rim);
      const tyre = new THREE.Mesh(new THREE.TorusGeometry(WR - .01, .018, 4, 32), M.iron); w.add(tyre);
      const hub = new THREE.Mesh(new THREE.CylinderGeometry(.11, .12, .3, 10), M.darkwood); hub.rotation.x = Math.PI / 2; hub.castShadow = true; w.add(hub);
      for (let i = 0; i < 12; i++) { const a = i / 12 * Math.PI * 2, sp = new THREE.Mesh(new THREE.BoxGeometry(.035, WR - .14, .045), M.oak); sp.position.set(Math.cos(a) * (WR / 2), Math.sin(a) * (WR / 2), 0); sp.rotation.z = a - Math.PI / 2; sp.castShadow = true; w.add(sp); } });
    const tilt = Math.atan2(WR - .1, 2.6);   // at rest it tips forward onto its shafts
    const bed = new THREE.Group(); put(bed, ax, .1, 0); bed.rotation.z = tilt;
    const bx = (w, h, d, mat, x, y, z) => { const m = new THREE.Mesh(boxGeo(w, h, d, mat), mat); m.position.set(x, y, z); m.castShadow = m.receiveShadow = true; bed.add(m); return m; };
    [-1, 1].forEach((k) => { bx(2.6, .12, .12, M.oak, -.3, 0, k * .6); bx(3.1, .08, .08, M.oak, -1.5, -.02, k * .55); });   // side beams, and the shafts going on forward
    [-1.4, -.5, .4, .9].forEach((x) => bx(.1, .08, 1.3, M.oak, x, .1, 0));
    bx(2.5, .05, 1.36, M.boards, -.3, .165, 0);
    for (let i = 0; i < 6; i++) [-1, 1].forEach((k) => bx(.06, .45, .06, M.oak, -1.45 + i * .46, .4, k * .65));
    [-1, 1].forEach((k) => [.35, .6].forEach((hh) => bx(2.5, .06, .05, M.oak, -.3, hh, k * .66)));
    posts.push([cx, cz, 1.4]);
  }

  // ---------- door leaves: two oak leaves of upright boards on ledges, with iron straps, hung in an opening w wide and
  // h high to the springing (with a round head of radius w/2 above if arch), (cx, y, cz) the middle of its foot on the face
  // they hang from; (ax, az) along that face, (nx, nz) the way they open; open 0 (shut) to 1 (swung back to the wall) ----------
  function doorLeaves(cx, y, cz, ax, az, nx, nz, w, h, arch = false, open = .92, t = .1) {
    const lw = w / 2 - .01, sh = new THREE.Shape();
    sh.moveTo(0, 0); sh.lineTo(lw, 0);
    if (arch) { sh.lineTo(lw, h + w / 2 - .02); sh.absarc(w / 2, h, w / 2 - .02, Math.PI / 2, Math.PI, false); } else { sh.lineTo(lw, h); sh.lineTo(0, h); }
    sh.lineTo(0, 0);
    const g = new THREE.ExtrudeGeometry(sh, { depth: t, bevelEnabled: false }); g.translate(0, 0, -t / 2);
    [-1, 1].forEach((k) => {
      const hx = cx + ax * k * w / 2 + nx * (t / 2 + .02), hz = cz + az * k * w / 2 + nz * (t / 2 + .02);
      const a0 = Math.atan2(-az * -k, ax * -k), a1 = Math.atan2(-(nz * .97 - k * az * .24), nx * .97 - k * ax * .24);
      let d = a1 - a0; while (d > Math.PI) d -= 2 * Math.PI; while (d < -Math.PI) d += 2 * Math.PI;
      const grp = new THREE.Group(); grp.position.set(hx, y, hz); grp.rotation.y = a0 + d * open; scene.add(grp);
      const m = new THREE.Mesh(g, M.boards); m.castShadow = m.receiveShadow = true; grp.add(m);
      [.35, h * .5, h - .25].forEach((v) => [-1, 1].forEach((s) => { const st = new THREE.Mesh(new THREE.BoxGeometry(lw * .94, .06, .015), M.iron); st.position.set(lw * .48, v, s * (t / 2 + .008)); grp.add(st); }));
      const ring = new THREE.Mesh(new THREE.TorusGeometry(.07, .012, 5, 12), M.iron); ring.position.set(lw - .14, h * .45, -(t / 2 + .02)); grp.add(ring);
    });
  }

  // ---------- a river: samples down its course [x, z, ux, uz, half width, water height]; the water flows down the line
  // (ripples drawn out along the current), dark where it is deep; wet earth and stones along the edges, reeds in the
  // shallows and boulders in the stream near the court (within near of o) ----------
  const riverM = new THREE.MeshStandardMaterial({ color: 0x1f2e2b, roughness: .06, metalness: 0, transparent: true, opacity: .95 });
  riverM.userData.water = true; riverM.userData.flow = true; riverM.userData.env = .65;
  const wetM = new THREE.MeshStandardMaterial({ color: 0xffffff, vertexColors: true, transparent: true, depthWrite: false, roughness: .5 });   // dark and wet at the water, fading out up the bank
  const pebM = new THREE.MeshStandardMaterial({ color: 0x5e5a51, roughness: .45, flatShading: true });
  const reedM = new THREE.MeshStandardMaterial({ color: 0x6d7a3c, roughness: .8, side: THREE.DoubleSide });
  function river(S2, G, o = {}) {
    const near = o.near || 450, ox = o.x || 0, oz = o.z || 0, P = [], F = [], I = [], B = [], BC = [], BI = [], sg = S2[0][5] >= S2[S2.length - 1][5] ? 1 : -1;   // it flows downhill
    S2.forEach(([x, z, ux, uz, hw, y], k) => {
      P.push(x + uz * hw, y, z - ux * hw, x - uz * hw, y, z + ux * hw); F.push(ux * sg, uz * sg, ux * sg, uz * sg);
      if (k) { const a = (k - 1) * 2; I.push(a, a + 1, a + 2, a + 1, a + 3, a + 2); }
      // the wet bank each side: from under the water's edge up over the ground a metre and a half
      [1, -1].forEach((s) => { const px = uz * s, pz = -ux * s, e0 = hw - .4, e2 = hw + 1.6, xm = x + px * (hw + .5), zm = z + pz * (hw + .5);
        B.push(x + px * e0, y - .12, z + pz * e0, xm, Math.max(G(xm, zm), y - .1) + .04, zm, x + px * e2, G(x + px * e2, z + pz * e2) + .05, z + pz * e2); BC.push(.24, .2, .16, 1, .27, .23, .18, .75, .3, .27, .2, 0); });
      if (k) { const b0 = (k - 1) * 6, b1 = k * 6; for (const off of [0, 3]) { const a = b0 + off, b = b1 + off; BI.push(a, b, a + 1, a + 1, b, b + 1, a + 1, b + 1, a + 2, a + 2, b + 1, b + 2); } }
    });
    const rg = new THREE.BufferGeometry(); rg.setAttribute("position", new THREE.Float32BufferAttribute(P, 3)); rg.setAttribute("flow", new THREE.Float32BufferAttribute(F, 2)); rg.setIndex(I); rg.computeVertexNormals();
    const wm = new THREE.Mesh(rg, riverM); wm.receiveShadow = true; riverM.polygonOffset = true; riverM.polygonOffsetFactor = -2; scene.add(wm);
    const bg = new THREE.BufferGeometry(); bg.setAttribute("position", new THREE.Float32BufferAttribute(B, 3)); bg.setAttribute("color", new THREE.Float32BufferAttribute(BC, 4)); bg.setIndex(BI); bg.computeVertexNormals();
    const bm = new THREE.Mesh(bg, wetM); bm.receiveShadow = true; wetM.polygonOffset = true; wetM.polygonOffsetFactor = -1; wetM.side = THREE.DoubleSide; scene.add(bm);
    // stones along the edges, half in the water; reeds in clumps in the shallows; a few boulders out in the stream
    const st = [], rd = [], geoS = new THREE.IcosahedronGeometry(1, 1);
    S2.forEach(([x, z, ux, uz, hw, y]) => { if (Math.hypot(x - ox, z - oz) > near) return;
      for (let i = 0; i < 6; i++) { const s = R() < .5 ? 1 : -1, d = hw - .6 + R() * 1.4, al = (R() - .5) * 8, px = x + ux * al + uz * s * d, pz = z + uz * al - ux * s * d, r = .12 + R() * .3;
        st.push([px, Math.min(G(px, pz), y - .05) + r * .25, pz, r]); }
      if (R() < .35) { const al = (R() - .5) * 8, d = (R() - .5) * hw * 1.2, px = x + ux * al + uz * d, pz = z + uz * al - ux * d, r = .35 + R() * .45; st.push([px, Math.min(G(px, pz), y - .3) + r * .3, pz, r]); }
      if (R() < .55) { const s = R() < .5 ? 1 : -1, d = hw - .2 - R() * .9, al = (R() - .5) * 8, cx = x + ux * al + uz * s * d, cz = z + uz * al - ux * s * d;
        for (let j = 0; j < 14; j++) { const a = R() * 6.3, rr = R() * .5; rd.push([cx + Math.cos(a) * rr, y - .3, cz + Math.sin(a) * rr, .9 + R() * .9]); } } });
    const m4 = new THREE.Matrix4(), q = new THREE.Quaternion(), e = new THREE.Euler(), v = new THREE.Vector3(), sc = new THREE.Vector3();
    if (st.length) { const im = new THREE.InstancedMesh(geoS, pebM, st.length); st.forEach(([x, y, z, r], i) => { im.setMatrixAt(i, m4.compose(v.set(x, y, z), q.setFromEuler(e.set(R() * 3, R() * 3, R() * 3)), sc.set(r * (1 + R() * .5), r * (.45 + R() * .3), r))); }); im.castShadow = im.receiveShadow = true; scene.add(im); }
    if (rd.length) { const cg = new THREE.ConeGeometry(.018, 1, 3, 1, true); cg.translate(0, .5, 0); const im = new THREE.InstancedMesh(cg, reedM, rd.length);
      rd.forEach(([x, y, z, h], i) => im.setMatrixAt(i, m4.compose(v.set(x, y, z), q.setFromEuler(e.set((R() - .5) * .3, R() * 6, (R() - .5) * .3)), sc.set(1, h, 1)))); scene.add(im); }
    return wm;
  }

  // smoke from a hearth or chimney: soft wisps that rise, spread, drift with the wind and thin out
  const smokeTex = tex(128, (x, s) => {
    for (let i = 0; i < 70; i++) {   // many soft blobs make a ragged, cloudy puff
      const a = R() * 6.3, r = R() * s * .26, px = s / 2 + Math.cos(a) * r, py = s / 2 + Math.sin(a) * r, rr = s * (.08 + R() * .16);
      const g = x.createRadialGradient(px, py, 0, px, py, rr); g.addColorStop(0, `rgba(255,255,255,${.1 + R() * .12})`); g.addColorStop(1, "rgba(255,255,255,0)");
      x.fillStyle = g; x.fillRect(0, 0, s, s);
    }
    const m = x.createRadialGradient(s / 2, s / 2, s * .2, s / 2, s / 2, s / 2); m.addColorStop(0, "rgba(0,0,0,0)"); m.addColorStop(1, "rgba(0,0,0,1)");
    x.globalCompositeOperation = "destination-out"; x.fillStyle = m; x.fillRect(0, 0, s, s); x.globalCompositeOperation = "source-over";
  });
  smokeTex.wrapS = smokeTex.wrapT = THREE.ClampToEdgeWrapping;
  function smoke(x, y, z, n = 7) {
    if (reduce) return;
    const puffs = []; n = Math.round(n * 2.2);
    for (let i = 0; i < n; i++) {
      const p = new THREE.Sprite(new THREE.SpriteMaterial({ map: smokeTex, color: 0xb9b6b0, transparent: true, depthWrite: false, opacity: 0, rotation: R() * 6.3 }));
      scene.add(p); puffs.push([p, i / n, (R() - .5) * .6, .7 + R() * .6]);
    }
    anim.push((t) => puffs.forEach(([p, o, sp, sz]) => {
      const k = (t * .06 + o) % 1;
      p.position.set(x + k * k * 5 + Math.sin(t * .7 + o * 9) * .35 * k, y + .3 + k * 8, z + k * k * 2 + Math.cos(t * .5 + o * 7) * .3 * k);
      const s = (.35 + k * 3.2) * sz; p.scale.set(s, s, s); p.material.rotation += sp * .004;
      p.material.opacity = .5 * Math.min(1, k * 8) * (1 - k) * (1 - k);
    }));
  }

  // ---------- people and animals (from Llys Rhosyr, tools/llys3d.src.js): each piece carries its colour as a tint ----------
  const linenTex = tex(128, (x, s) => { x.fillStyle = "#d8d2c4"; x.fillRect(0, 0, s, s); for (let i = 0; i < s; i += 2) { x.fillStyle = `rgba(255,255,255,${.05 + R() * .06})`; x.fillRect(0, i, s, 1); x.fillStyle = `rgba(0,0,0,${.04 + R() * .05})`; x.fillRect(i, 0, 1, s); } }, [3, 3]);
  const woolTex = tex(128, (x, s) => { x.fillStyle = "#cfc6b2"; x.fillRect(0, 0, s, s); for (let i = 0; i < 900; i++) { const px = R() * s, py = R() * s, r = 1.5 + R() * 3; x.strokeStyle = R() < .5 ? "rgba(255,250,236,.55)" : "rgba(120,108,88,.45)"; x.lineWidth = .8 + R(); x.beginPath(); x.arc(px, py, r, R() * 6, R() * 6 + 3.5); x.stroke(); } });
  const vstd = (o) => new THREE.MeshStandardMaterial(Object.assign({ roughness: .9, vertexColors: true }, o));
  Object.assign(M, { dress: vstd({ map: linenTex, roughness: .95, side: THREE.DoubleSide }), skin: vstd({ roughness: .6 }), coat: vstd({ roughness: .72 }), wool: vstd({ map: woolTex, roughness: 1 }),
    iron: new THREE.MeshStandardMaterial({ color: 0x2b2a28, roughness: .55, metalness: .7 }), glaze: new THREE.MeshStandardMaterial({ color: 0x6f7a35, roughness: .35 }) });
  const figBuckets = new Map(), figs = [];   // figs: where each person and horse stands, for the placement check (api.check)
  let addTo = null;   // while a walker is made, its pieces go to its own buckets
  function add(geo, mat, m4, noShade, tint) {
    if (m4) geo.applyMatrix4(m4);
    if (geo.index) geo = geo.toNonIndexed();
    if (!geo.attributes.normal) geo.computeVertexNormals();
    if (!geo.attributes.uv) geo.setAttribute("uv", new THREE.Float32BufferAttribute(new Float32Array(geo.attributes.position.count * 2), 2));
    const p = geo.attributes.position, c = new Float32Array(p.count * 3);
    for (let i = 0; i < p.count; i++) { c[i * 3] = tint ? tint.r : 1; c[i * 3 + 1] = tint ? tint.g : 1; c[i * 3 + 2] = tint ? tint.b : 1; }
    geo.setAttribute("color", new THREE.Float32BufferAttribute(c, 3));
    for (const k of Object.keys(geo.attributes)) if (!["position", "normal", "uv", "color"].includes(k)) geo.deleteAttribute(k);
    geo.clearGroups();
    const bk = addTo || figBuckets;
    if (!bk.has(mat)) bk.set(mat, []);
    bk.get(mat).push(geo);
  }
  const mtxF = (x, y, z, ry = 0, rx = 0, rz = 0, sc = 1) => new THREE.Matrix4().compose(new THREE.Vector3(x, y, z), new THREE.Quaternion().setFromEuler(new THREE.Euler(rx, ry, rz, "YXZ")), new THREE.Vector3(sc, sc, sc));
  const shieldG = (() => { const sh = new THREE.Shape(); sh.moveTo(-.3, .32); sh.lineTo(.3, .32); sh.quadraticCurveTo(.32, -.1, 0, -.42); sh.quadraticCurveTo(-.32, -.1, -.3, .32); return new THREE.ExtrudeGeometry(sh, { depth: .04, bevelEnabled: true, bevelSize: .015, bevelThickness: .015, bevelSegments: 1 }); })();
  const jugG = new THREE.LatheGeometry([[0, 0], [.08, 0], [.11, .08], [.1, .2], [.06, .28], [.065, .33], [0, .33]].map(([a, b]) => new THREE.Vector2(a, b)), 12);
  // an embroidered hanging: a lozenge pattern on a coloured ground, with a cross or a roundel in each
  function hanging(base, a, b, motif) {
    return tex(256, (x) => {
      x.fillStyle = base; x.fillRect(0, 0, 256, 256);
      for (let j = 0; j < 4; j++) for (let i = 0; i < 4; i++) {
        const cx = 32 + i * 64, cyy = 32 + j * 64;
        x.fillStyle = a; x.beginPath(); x.moveTo(cx, cyy - 26); x.lineTo(cx + 26, cyy); x.lineTo(cx, cyy + 26); x.lineTo(cx - 26, cyy); x.closePath(); x.fill();
        x.fillStyle = base; x.beginPath(); x.moveTo(cx, cyy - 20); x.lineTo(cx + 20, cyy); x.lineTo(cx, cyy + 20); x.lineTo(cx - 20, cyy); x.closePath(); x.fill();
        x.fillStyle = b;
        if (motif === "cross") { x.fillRect(cx - 3, cyy - 12, 6, 24); x.fillRect(cx - 12, cyy - 3, 24, 6); }
        else { x.beginPath(); x.arc(cx, cyy, 8, 0, 7); x.fill(); x.fillStyle = a; x.beginPath(); x.arc(cx, cyy, 3.5, 0, 7); x.fill(); }
      }
      for (let i = 0; i < 2600; i++) { x.fillStyle = `rgba(0,0,0,${R() * .08})`; x.fillRect(R() * 256, R() * 256, 1, 3); }
    });
  }

  // ---------- people and animals ----------
  // Simple figures, like the people in a museum model: dressed in dyed wool and linen, standing at their work or sitting at
  // the tables. Everyone faces the way given by ry (0 = facing +z, south). They are merged into the court like everything else.
  const C3 = (h) => new THREE.Color(h);
  const limb = (a, b, r0, r1, seg = 7) => {   // a tapering cylinder from point a (radius r0) to point b (radius r1)
    const va = new THREE.Vector3(...a), vb = new THREE.Vector3(...b), L = va.distanceTo(vb), g = new THREE.CylinderGeometry(r1, r0, L, seg);
    g.applyQuaternion(new THREE.Quaternion().setFromUnitVectors(new THREE.Vector3(0, 1, 0), vb.clone().sub(va).normalize()));
    g.translate((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, (a[2] + b[2]) / 2); return g;
  };
  const ball = (r, x, y, z, sx = 1, sy = 1, sz = 1, seg = 10) => { const g = new THREE.SphereGeometry(r, seg, Math.max(6, seg * .7 | 0)); g.scale(sx, sy, sz); g.translate(x, y, z); return g; };
  const boxG = (w, h, d, x, y, z) => { const g = new THREE.BoxGeometry(w, h, d); g.translate(x, y, z); return g; };
  const lathe = (pts, seg = 12) => new THREE.LatheGeometry(pts.map(([a, b]) => new THREE.Vector2(a, b)), seg);
  const DYE = { madder: 0x9a3f2c, woad: 0x4a6690, weld: 0x9c9450, fawn: 0xa6936f, grey: 0x868077, brown: 0x6a5038, green: 0x4d6640, black: 0x35322e, linen: 0xe2dccd, rust: 0x8a5532, plum: 0x5e3a4a };
  // People are real bodies now (tools/folk: MakeHuman bodies dressed and moved in Blender), loaded once for all courts.
  // person() keeps its old options; the folk module chooses a body and a movement from them.
  function person(x, z, ry, o = {}) {
    if (FOLK.none) return FOLK.person();
    const y0 = o.y != null ? o.y : ground(x, z);
    if (!addTo) figs.push({ k: o.woman ? "woman" : "man", x, z, y: y0, sit: o.sit || 0 });
    const p = FOLK.person(x, y0, z, ry, o);
    if (!o.free) posts.push([x, z, o.sit ? .26 : .3]);
    return p;
  }
  // what people hold, made here and kept upright in the hand
  Object.assign(FOLK.props, {
    spear: () => { const g = new THREE.Group(); g.add(new THREE.Mesh(limb([0, -1.15, 0], [0, 1.2, 0], .018, .016), M.oak)); g.add(new THREE.Mesh(limb([0, 1.2, 0], [0, 1.43, 0], .028, .002, 5), M.iron)); g.children.forEach((c) => { c.castShadow = true; }); return g; },
    shield: (mat) => { const g = shieldG.clone(); g.rotateY(Math.PI); const m = new THREE.Mesh(g, mat || M.red); m.castShadow = true; return m; },
    jug: () => { const m = new THREE.Mesh(jugG.clone().scale(.75, .75, .75).translate(0, -.04, 0), M.glaze); m.castShadow = true; return m; },
  });
  // a walker: someone going back and forth along a path [[x, z], ...] (round and round if it ends where it began),
  // at speed m/s, stopping a moment at each end.
  const walkers = [];
  function walker(path, o = {}, speed = 1.1) {
    if (FOLK.none) return;
    const p = FOLK.person(path[0][0], floor(path[0][0], path[0][1]), path[0][1], 0, Object.assign({}, o, { walk: true }));
    const closed = Math.hypot(path[0][0] - path[path.length - 1][0], path[0][1] - path[path.length - 1][1]) < .5, segL = [];
    let L = 0; for (let i = 0; i < path.length - 1; i++) { const l = Math.hypot(path[i + 1][0] - path[i][0], path[i + 1][1] - path[i][1]); segL.push(l); L += l; }
    walkers.push({ p, path, segL, L, closed, speed, s: R() * L, dir: 1, wait: 0, ry: 0, walking: true });
  }
  function moveWalkers(dt) {
    for (const w of walkers) {
      const g = w.p.obj; if (!g) continue;
      if (w.wait > 0) { w.wait -= dt; if (w.walking) { w.walking = false; w.p.play("idle", .4); } continue; }
      if (!w.walking) { w.walking = true; w.p.play("walk", .3, w.speed / FOLK.WALK_SPEED); }
      else if (!w.p.cur || w.p.cur.timeScale !== w.speed / FOLK.WALK_SPEED) w.p.play("walk", .3, w.speed / FOLK.WALK_SPEED);
      w.s += w.dir * w.speed * dt;
      if (w.closed) w.s = (w.s + w.L) % w.L;
      else if (w.s > w.L || w.s < 0) { w.s = Math.max(0, Math.min(w.L, w.s)); w.dir = -w.dir; w.wait = 1.5 + R() * 4; }
      let s = w.s, i = 0; while (i < w.segL.length - 1 && s > w.segL[i]) { s -= w.segL[i]; i++; }
      const [x1, z1] = w.path[i], [x2, z2] = w.path[i + 1], k = w.segL[i] ? s / w.segL[i] : 0, x = x1 + (x2 - x1) * k, z = z1 + (z2 - z1) * k;
      const want = Math.atan2((x2 - x1) * w.dir, (z2 - z1) * w.dir); let d = want - w.ry; while (d > Math.PI) d -= 2 * Math.PI; while (d < -Math.PI) d += 2 * Math.PI; w.ry += d * Math.min(1, dt * 6);
      g.position.set(x, floor(x, z), z); g.rotation.y = w.ry;
    }
  }
  // The animals are real shapes now too (tools/folk/make_animals.py): a Welsh cob, hounds, Welsh Mountain sheep, Welsh Black
  // cattle (or the white cattle of Dinefwr) and geese. Horses, hounds and geese stand, graze, sniff about or lie by the fire;
  // the flocks and herds out on the land are still, drawn together.
  // a horse of the Welsh kind, small and strong (about 14 hands)
  function horse(x, z, ry, coat, saddle) {
    if (FOLK.none) return;
    const y = ground(x, z);
    figs.push({ k: "horse", x, z, y });
    FOLK.animal("horse", x, y, z, ry, { coat, saddle, live: true });
    posts.push([x + Math.sin(ry) * .2, z + Math.cos(ry) * .2, .65]);
  }
  // hounds: tall, lean greyhounds and rough-coated hounds; lying by the fire, or standing
  function hound(x, z, ry, coat, lying, y0) {
    if (FOLK.none) return;
    const y = y0 != null ? y0 : ground(x, z);
    FOLK.animal("hound", x, y, z, ry, { coat, live: true, pose: lying ? "lie" : null });
    if (!lying) posts.push([x, z, .35]);
  }
  // sheep, white-faced like the Welsh Mountain breed (a few black ones with dark faces), and black cattle
  function sheep(x, z, ry, k) {
    const black = k < .12;
    FOLK.animal("sheep", x, ground(x, z), z, ry, { coat: black ? 0x4a3a2c : k < .2 ? 0xa59a88 : 0xf2ecdf, points: black ? 0x2a211a : null, s: .9 + R() * .2 });
  }
  // a cow: black Welsh cattle by default; coat and ear colours for others (the white cattle of Dinefwr have black ears and muzzles)
  function cow(x, z, ry, coat, ear) {
    FOLK.animal("cow", x, ground(x, z), z, ry, { coat: coat || 0x1f1c1a, points: ear != null ? ear : null, s: .95 + R() * .1 });
  }
  // red deer in a park: hinds, and now and then a stag
  function deer(x, z, ry, stag, y) {
    FOLK.animal(stag ? "stag" : "deer", x, y != null ? y : ground(x, z), z, ry, { s: .92 + R() * .16 });
  }
  function goose(x, z, ry) {
    FOLK.animal("goose", x, ground(x, z), z, ry, { coat: R() < .7 ? 0xf2efe6 : 0x9a948a, live: true, s: .9 + R() * .2 });
  }

  // ---------- the land ----------
  const base = S.land ? landHeights(S.land, S.landZero || [0, 0]) : () => 0;
  const ground = (x, z) => (S.shape ? S.shape(x, z, base(x, z)) : base(x, z));
  const floor0 = S.floor ? (x, z) => S.floor(x, z, ground) : ground;
  // flat floors laid inside buildings (cottage() below): [x, z, ry, half length, half depth, height]; you walk on them
  const flats = [], rooms = [], ramps = [];   // ramps: [x, z, ry, half width, half length, height at the inner end, at the outer]   // rooms: the insides of those buildings, where the eye opens up to the firelight
  const onFlat = (x, z) => { for (const f of flats) { const dx = x - f[0], dz = z - f[1], a = dx * Math.cos(f[2]) - dz * Math.sin(f[2]), b = dx * Math.sin(f[2]) + dz * Math.cos(f[2]); if (Math.abs(a) < f[3] && Math.abs(b) < f[4]) return f; } return null; };
  const floor = (x, z) => {
    const f = flats.length && onFlat(x, z); if (f) return f[5];
    for (const q of ramps) { const dx = x - q[0], dz = z - q[1], a = dx * Math.cos(q[2]) - dz * Math.sin(q[2]), b = dx * Math.sin(q[2]) + dz * Math.cos(q[2]); if (Math.abs(a) < q[3] && Math.abs(b) < q[4]) return q[5] + (q[6] - q[5]) * (b + q[4]) / (2 * q[4]); }
    return floor0(x, z);
  };
  // the height of the drawn land (its triangles), not of the survey: trees, tufts and rocks stand on what you see
  let pieces = [];
  const surfaceY = (x, z) => {
    for (const q of pieces) {
      const u = (x - q.x0) / q.cell, v = (z - q.z0) / q.cell;
      if (u < 0 || v < 0 || u >= q.n || v >= q.n) continue;
      const ix = Math.floor(u), iz = Math.floor(v), fu = u - ix, fv = v - iz, n1 = q.n + 1, h = q.hs;
      const ha = h[iz * n1 + ix], hb = h[(iz + 1) * n1 + ix], hc = h[(iz + 1) * n1 + ix + 1], hd = h[iz * n1 + ix + 1];
      return fu + fv <= 1 ? ha + (hd - ha) * fu + (hb - ha) * fv : hc + (hb - hc) * (1 - fu) + (hd - hc) * (1 - fv);
    }
    return ground(x, z);
  };
  {
    // two pieces: the whole valley, and a finer piece over the court itself so that moats and banks are sharp.
    // Under the fine piece the coarse one is sunk out of sight.
    const size = S.land ? S.land.size : 1100, N = small ? 150 : 230, fine = S.fine || 0, FN = Math.round(fine / (small ? 1.25 : .9));
    const landM = new THREE.MeshStandardMaterial({ vertexColors: true, map: grassTex, roughness: 1 });
    // the pieces, coarsest first: the whole valley, then (S.mid) a middle piece of a few metres a cell round the court,
    // then the fine piece(s). Where a finer piece lies over a coarser one, the coarser one's points are sunk out of sight,
    // but only those whose every triangle lies inside the finer piece: sinking a point at the edge tilted whole coarse
    // triangles down outside it and left holes and "floating" slabs of land on the hills (Ifan's Dinefwr pictures). A
    // point near the edge is sunk only a little, and each finer piece has a skirt hanging from its edge to hide that.
    const fines = (fine ? [[fine, (S.fineAt || [0, 0])[0], (S.fineAt || [0, 0])[1]]] : []).concat(S.fineMore || []);
    pieces = [];
    const piece = (sz, n, cx, cz, over, skirt) => {
      const g = new THREE.PlaneGeometry(sz, sz, n, n); g.rotateX(-Math.PI / 2); g.translate(cx, 0, cz);
      const p = g.attributes.position, col = [], c = new THREE.Color(), grass = new THREE.Color(0x6f8f45), dark = new THREE.Color(0x55703a), cell = sz / n, hs = new Float32Array(p.count);
      for (let i = 0; i < p.count; i++) {
        const x = p.getX(i), z = p.getZ(i), y = ground(x, z);
        let sink = 0;
        for (const [fs, fx, fz] of over) { const e = Math.max(Math.abs(x - fx), Math.abs(z - fz)); if (e < fs / 2 - cell - 1) sink = Math.max(sink, 6); else if (e < fs / 2 - .5) sink = Math.max(sink, .6); }
        p.setY(i, y - sink); hs[i] = y;
        c.copy(grass).lerp(dark, (Math.sin(x * .05) * Math.sin(z * .04) + 1) / 2 * .6);
        if (S.colour) S.colour(x, z, y, c);
        col.push(c.r, c.g, c.b);
      }
      g.setAttribute("color", new THREE.Float32BufferAttribute(col, 3)); g.computeVertexNormals();
      const land = new THREE.Mesh(g, landM); land.receiveShadow = true; scene.add(land);
      pieces.unshift({ sz, n, x0: cx - sz / 2, z0: cz - sz / 2, cell, hs });
      if (skirt) {   // the skirt: a strip hanging 5 m down all round the edge, coloured and lit as the ground above it
        const P2 = [], C2 = [], N2 = [], I2 = [], ring = [];
        for (let k = 0; k < n; k++) ring.push([k, 0]); for (let k = 0; k < n; k++) ring.push([n, k]); for (let k = n; k > 0; k--) ring.push([k, n]); for (let k = n; k > 0; k--) ring.push([0, k]);
        ring.forEach(([ix, iz], k) => { const i = iz * (n + 1) + ix; [0, 5].forEach((dy) => { P2.push(p.getX(i), hs[i] - dy, p.getZ(i)); C2.push(col[i * 3], col[i * 3 + 1], col[i * 3 + 2]); N2.push(0, 1, 0); });
          const a = k * 2, b = ((k + 1) % ring.length) * 2; I2.push(a, a + 1, b, b, a + 1, b + 1); });
        const sg = new THREE.BufferGeometry(); sg.setAttribute("position", new THREE.Float32BufferAttribute(P2, 3)); sg.setAttribute("color", new THREE.Float32BufferAttribute(C2, 3)); sg.setAttribute("normal", new THREE.Float32BufferAttribute(N2, 3)); sg.setIndex(I2);
        const sm = new THREE.Mesh(sg, landM); sm.receiveShadow = true; scene.add(sm);
      }
    };
    surf(landM, "grass", { n: .55, rough: false });
    // the ground's own look: the grass picture at two sizes (so it never shows a repeat), patches of rough, mossy, stony
    // ground (Poly Haven's aerial_grass_rock, CC0) on the steeper slopes and here and there, and slow swells of richer and
    // paler green across the fields, so no two fields are the same shade
    const roughT = { value: grassTex }, rockT = { value: grassTex };
    if (S.cliffs) loader.load(TEX + "rock" + sfx + ".webp", (t) => { t.wrapS = t.wrapT = THREE.RepeatWrapping; t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = aniso; rockT.value = t; });
    loader.load(TEX + "rough" + sfx + ".webp", (t) => { t.wrapS = t.wrapT = THREE.RepeatWrapping; t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = aniso; roughT.value = t; });
    landM.onBeforeCompile = (sh) => {
      sh.uniforms.tRough = roughT; sh.uniforms.tRock = rockT; sh.uniforms.rockOn = { value: S.cliffs ? 1 : 0 };
      sh.vertexShader = "varying vec3 vWP; varying vec3 vWN; varying float vUp;\n" + sh.vertexShader.replace("#include <begin_vertex>", "#include <begin_vertex>\nvWP = (modelMatrix * vec4(transformed, 1.)).xyz; vWN = normalize(mat3(modelMatrix) * objectNormal); vUp = vWN.y;");
      sh.fragmentShader = `uniform sampler2D tRough, tRock; uniform float rockOn; varying vec3 vWP; varying vec3 vWN; varying float vUp;
float lh(vec2 p) { return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453); }
float ln(vec2 p) { vec2 i = floor(p), f = fract(p); f = f * f * (3. - 2. * f); return mix(mix(lh(i), lh(i + vec2(1, 0)), f.x), mix(lh(i + vec2(0, 1)), lh(i + vec2(1, 1)), f.x), f.y); }
float lf(vec2 p) { return ln(p) * .5 + ln(p * 2.03 + 7.1) * .3 + ln(p * 4.1 + 3.3) * .2; }
` + sh.fragmentShader.replace("#include <map_fragment>", "").replace("#include <color_fragment>", `{
  vec2 w = vWP.xz; float dist = length(vWP - cameraPosition);
  float n1 = lf(w * .011), n2 = lf(w * .043 + 17.), n3 = lf(w * .2 + 5.);
  // on steep ground the picture is laid from the side as well as from above (triplanar), so it is never drawn out
  // into stripes down a bank; on cliffs (S.cliffs) bare rock shows, from a photographed rock face
  vec3 an = abs(normalize(vWN)), tw = an * an * an * an; tw /= tw.x + tw.y + tw.z;
  vec3 d1 = texture2D(map, w * .5).rgb * tw.y + texture2D(map, vWP.zy * .5).rgb * tw.x + texture2D(map, vWP.xy * .5).rgb * tw.z, d2 = texture2D(map, vec2(w.y, -w.x) * .137 + .37).rgb;
  vec3 det = mix(mix(d1, d2, .4), vec3(.3), smoothstep(30., 220., dist)) / .3;
  vec3 c = vColor * mix(vec3(1.), det, .85) * mix(.8, 1.14, n1) * mix(.9, 1.07, n3);
  c = mix(c, c * vec3(1.1, 1.02, .74), smoothstep(.5, .78, n2) * .55);
  float green = clamp((vColor.g - max(vColor.r, vColor.b)) * 6., 0., 1.);
  vec3 r = mix(texture2D(tRough, w * .09).rgb, texture2D(tRough, w * .023 + .5).rgb, .45) * vec3(1.25, 1.3, 1.35);
  float rk = smoothstep(.55, .85, (1. - vUp) * 3.2 + n2 * .6 + (n1 - .5) * .4) * green * .9;
  diffuseColor.rgb *= mix(c, r * mix(vec3(1.), vColor * 2.2, .35), rk);
  if (rockOn > .5) {
    vec3 rc = texture2D(tRock, vWP.zy * .09).rgb * tw.x + texture2D(tRock, w * .09).rgb * tw.y + texture2D(tRock, vWP.xy * .09).rgb * tw.z;
    rc = mix(rc, texture2D(tRock, vWP.zy * .023 + .3).rgb * tw.x + texture2D(tRock, w * .023 + .3).rgb * tw.y + texture2D(tRock, vWP.xy * .023 + .3).rgb * tw.z, .4);
    rc = mix(vec3(dot(rc, vec3(.3, .59, .11))), rc, .18) * vec3(1.02, 1.01, .98);   // the grey shale and sandstone of the Tywi crags, not the photograph's red
    float cliff = smoothstep(.36, .52, 1. - vUp + (n2 - .5) * .26 + (n3 - .5) * .1);
    diffuseColor.rgb = mix(diffuseColor.rgb, rc * 2.1 * mix(.8, 1.1, n1), cliff);
  }
}`);
    };
    const mid = S.mid && fines.length ? [S.mid, fines[0][1], fines[0][2]] : null;
    piece(size, N, 0, 0, mid ? [mid] : fines, false);
    if (mid) piece(mid[0], Math.round(mid[0] / (small ? 8 : 5)), mid[1], mid[2], fines, true);
    fines.forEach(([fs, fx, fz], i) => piece(fs, i === 0 && fine ? FN : Math.round(fs / (small ? 2 : 1.4)), fx, fz, [], true));
    // the sky, with its clouds (skyT is the clouds' clock; still when motion is reduced)
    const skyT = { value: 0 }; if (!reduce) anim.push((t) => { skyT.value = t; });
    const sky = new THREE.Mesh(new THREE.SphereGeometry(2400, 32, 16), new THREE.ShaderMaterial({
      side: THREE.BackSide, depthWrite: false, fog: false,
      uniforms: { top: { value: new THREE.Color(look.top) }, mid: { value: new THREE.Color(look.mid) }, low: { value: new THREE.Color(look.low) }, sd: { value: new THREE.Vector3(...look.sun).normalize() }, ctime: skyT, sMap: { value: null }, sOn: { value: 0 }, sRot: { value: 0 } },
      vertexShader: "#include <common>\n#include <logdepthbuf_pars_vertex>\nvarying vec3 v;void main(){v=normalize(position);gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);\n#include <logdepthbuf_vertex>\n}",
      fragmentShader: `#include <logdepthbuf_pars_fragment>
uniform vec3 top,mid,low,sd;uniform float ctime,sOn,sRot;uniform sampler2D sMap;varying vec3 v;
float kh(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}
float kn(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(kh(i),kh(i+vec2(1,0)),f.x),mix(kh(i+vec2(0,1)),kh(i+vec2(1,1)),f.x),f.y);}
float kf(vec2 p){float a=.5,r=0.;for(int i=0;i<5;i++){r+=a*kn(p);p=p*2.07+vec2(3.1,1.7);a*=.5;}return r;}
void main(){
#include <logdepthbuf_fragment>
vec3 d=normalize(v);float h=d.y;vec3 c=h>.1?mix(mid,top,smoothstep(.1,.7,h)):mix(low,mid,smoothstep(-.02,.1,h));float s=max(dot(d,sd),0.);
c+=vec3(1.,.9,.74)*(pow(s,6.)*.1+pow(s,60.)*.22);
// clouds: a layer of fair-weather cumulus seen from below, drifting on the south-west wind; lit on the sun's side,
// grey underneath, thinning to haze toward the horizon
if(h>0.){vec2 q=d.xz/(h+.12)*1.3+ctime*vec2(-.0042,.0029);
  float n=kf(q),cov=smoothstep(.52,.78,n);
  float lit=clamp(.55+(n-kf(q+sd.xz*.06))*5.,0.,1.);
  vec3 cc=mix(vec3(.62,.65,.7),vec3(1.,.98,.94),lit)+vec3(1.,.85,.6)*pow(s,8.)*.25;
  c=mix(c,cc,cov*.92*smoothstep(.0,.16,h));}
c+=vec3(1.,.97,.9)*smoothstep(.9994,.9998,s)*.9;
// a photographed sky (S.sky): turned so that its sun stands where the court's sun light is
if(sOn>.5){float a=atan(d.z,d.x)-sRot;c=texture2D(sMap,vec2(fract(a/6.2831853+.5),asin(clamp(d.y,-1.,1.))/3.1415927+.5)).rgb;}
gl_FragColor=vec4(c,1.);}`,
    }));
    sky.renderOrder = -1; scene.add(sky);   // drawn first, so far mountains beyond its sphere (S.far) still show
    // soft light from the whole sky (and the green land below it) on every surface, as Llys Rhosyr has
    try {
      const es = new THREE.Scene(); es.add(sky.clone());
      const gnd = new THREE.Mesh(new THREE.CircleGeometry(2000, 24), new THREE.MeshBasicMaterial({ color: 0x4d5e36 })); gnd.rotation.x = -Math.PI / 2; gnd.position.y = -40; es.add(gnd);
      const pm = new THREE.PMREMGenerator(renderer); scene.environment = pm.fromScene(es, 0, 1, 3000).texture; pm.dispose();
      // the photographed sky (S.sky = { name, az }: a picture made by tools/fetch_court_sky.py, and the bearing of the sun in
      // it, atan2(z, x) in degrees): shown in place of the drawn one, and the light from it worked out again once it comes
      if (S.sky) loader.load(new URL("court/sky/" + S.sky.name + (small ? "-s" : "") + ".webp", import.meta.url).href, (t) => {
        t.colorSpace = THREE.NoColorSpace; t.generateMipmaps = false; t.minFilter = THREE.LinearFilter; t.wrapS = THREE.RepeatWrapping;
        const u = sky.material.uniforms, sv = new THREE.Vector3(...look.sun); u.sMap.value = t; u.sOn.value = 1; u.sRot.value = Math.atan2(sv.z, sv.x) - S.sky.az * Math.PI / 180;
        try { const pm2 = new THREE.PMREMGenerator(renderer), old = scene.environment; scene.environment = pm2.fromScene(es, 0, 1, 3000).texture; pm2.dispose(); if (old) old.dispose(); } catch (e) { /* keep the drawn sky's light */ }
      });
    } catch (e) { /* the hemisphere light is enough */ }
    // clouds were soft puffs painted on a canvas, laid flat high up; they are now drawn in the sky itself (above)
    const cloudTex = tex(256, (x, s) => {
      x.clearRect(0, 0, s, s);
      for (let i = 0; i < 14; i++) {
        const cx = s * (.2 + R() * .6), cyy = s * (.35 + R() * .3), r = s * (.1 + R() * .16), gr = x.createRadialGradient(cx, cyy, 0, cx, cyy, r);
        gr.addColorStop(0, "rgba(255,255,255,.55)"); gr.addColorStop(1, "rgba(255,255,255,0)"); x.fillStyle = gr; x.fillRect(0, 0, s, s);
      }
    });
    cloudTex.wrapS = cloudTex.wrapT = THREE.ClampToEdgeWrapping;
    const cm = new THREE.MeshBasicMaterial({ map: cloudTex, transparent: true, opacity: .8, depthWrite: false, fog: false });
    const clouds = [];
    for (let i = 0; i < 0; i++) { const c2 = new THREE.Mesh(new THREE.PlaneGeometry(260 + R() * 260, 160 + R() * 120), cm); c2.rotation.x = Math.PI / 2; c2.rotation.z = R() * 3; const a = R() * 6.3, r = 350 + R() * 900; c2.position.set(Math.cos(a) * r, 260 + R() * 120, Math.sin(a) * r); scene.add(c2); clouds.push(c2); }
    // the clouds drift on the south-west wind, as their shadows do, and come round again
    if (!reduce) anim.push((t, dt) => clouds.forEach((c2) => { c2.position.x -= dt * 6.5; c2.position.z += dt * 4.5; if (c2.position.x < -1500) c2.position.x += 3000; if (c2.position.z > 1500) c2.position.z -= 3000; }));
  }

  // ---------- light ----------
  const hemi = new THREE.HemisphereLight(0xdfe8f2, 0x6a5a3c, look.hemi * .35); scene.add(hemi);
  const sun = new THREE.DirectionalLight(0xfff0d8, look.sunI);
  sun.position.set(...look.sun); sun.target.position.set(0, 0, 0); scene.add(sun, sun.target);
  sun.castShadow = true; sun.shadow.mapSize.set(small ? 1024 : 2048, small ? 1024 : 2048);
  const sr = S.shadow || 60;
  Object.assign(sun.shadow.camera, { left: -sr, right: sr, top: sr, bottom: -sr, near: 1, far: 260 });
  sun.shadow.bias = -.0004; sun.shadow.normalBias = .04;

  // ---------- the court ----------
  // ---------- boulders and crags: [x, z, size] each. Rounded, weathered stones made by pushing the points of a fine
  // ball in and out with 3D noise (four shapes, turned and stretched for each stone), coloured from the photographed rock
  // face laid on from three sides (triplanar), set a third of their height into the drawn land ----------
  const rockM = new THREE.MeshStandardMaterial({ map: grassTex, roughness: .93 });
  function rocks(list, o = {}) {
    if (!list.length) return null;
    loader.load(TEX + "rock" + sfx + ".webp", (t) => { t.wrapS = t.wrapT = THREE.RepeatWrapping; t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = aniso; rockM.map = t; rockM.needsUpdate = true; });
    rockM.onBeforeCompile = (sh) => {
      sh.vertexShader = "varying vec3 vRP; varying vec3 vRN;\n" + sh.vertexShader.replace("#include <begin_vertex>", "#include <begin_vertex>\nvRP = position; vRN = normal;");
      sh.fragmentShader = "varying vec3 vRP; varying vec3 vRN;\n" + sh.fragmentShader.replace("#include <map_fragment>", `{ vec3 an = abs(normalize(vRN)), tw = an * an * an; tw /= tw.x + tw.y + tw.z; vec3 q = vRP * .55;
  vec3 rc = texture2D(map, q.zy).rgb * tw.x + texture2D(map, q.xz).rgb * tw.y + texture2D(map, q.xy).rgb * tw.z;
  rc = mix(vec3(dot(rc, vec3(.3, .59, .11))), rc, .4);
  float moss = smoothstep(.55, .9, normalize(vRN).y) * .55;
  diffuseColor.rgb *= mix(rc * 1.15, vec3(.2, .26, .1), moss); }`);
    };
    rockM.customProgramCacheKey = () => "rock3";
    const h3 = (x, y, z) => { const v = Math.sin(x * 127.1 + y * 311.7 + z * 74.7) * 43758.5453; return v - Math.floor(v); };
    const n3 = (x, y, z) => { const ix = Math.floor(x), iy = Math.floor(y), iz = Math.floor(z), fx = x - ix, fy = y - iy, fz = z - iz, s2 = (t) => t * t * (3 - 2 * t), u = s2(fx), v = s2(fy), w = s2(fz);
      const L = (a, b, t) => a + (b - a) * t, c = (i, j, k) => h3(ix + i, iy + j, iz + k);
      return L(L(L(c(0, 0, 0), c(1, 0, 0), u), L(c(0, 1, 0), c(1, 1, 0), u), v), L(L(c(0, 0, 1), c(1, 0, 1), u), L(c(0, 1, 1), c(1, 1, 1), u), v), w); };
    const shapes = [0, 1, 2, 3].map((k) => {
      const g = new THREE.IcosahedronGeometry(1, small ? 3 : 4), p = g.attributes.position, v = new THREE.Vector3();
      for (let i = 0; i < p.count; i++) {
        v.fromBufferAttribute(p, i); const sd = k * 9.3;
        let d = 1 + (n3(v.x * 1.3 + sd, v.y * 1.3, v.z * 1.3) - .5) * .7 + (n3(v.x * 3.1, v.y * 3.1 + sd, v.z * 3.1) - .5) * .28 + (n3(v.x * 7, v.y * 7, v.z * 7 + sd) - .5) * .08;
        if (v.y < -.2) d *= .9;   // a flatter underside, as a stone lies
        const fl = Math.max(0, Math.abs(v.y) - .55) * .5; d -= fl;   // a flat-ish top: worn by the weather
        p.setXYZ(i, v.x * d, v.y * d, v.z * d);
      }
      g.deleteAttribute("uv"); return mergeVerts(g);
    });
    const per = [[], [], [], []]; list.forEach((r) => per[Math.floor(R() * 4)].push(r));
    const m4 = new THREE.Matrix4(), qn = new THREE.Quaternion(), eu = new THREE.Euler(), col = new THREE.Color();
    per.forEach((L2, k) => {
      if (!L2.length) return;
      const im = new THREE.InstancedMesh(shapes[k], rockM, L2.length);
      L2.forEach(([x, z, sz], i) => {
        const sx = sz * (1 + R() * .5), sy = sz * (.5 + R() * .35), szz = sz * (.8 + R() * .5);
        const lo = Math.min(surfaceY(x - sx * .6, z), surfaceY(x + sx * .6, z), surfaceY(x, z - szz * .6), surfaceY(x, z + szz * .6));
        m4.compose(new THREE.Vector3(x, lo + sy * (o.up === undefined ? .25 : o.up), z), qn.setFromEuler(eu.set((R() - .5) * .3, R() * 6.3, (R() - .5) * .3)), new THREE.Vector3(sx, sy, szz));
        im.setMatrixAt(i, m4); col.setHSL(.08 + R() * .04, .05 + R() * .05, .62 + R() * .14); im.setColorAt(i, col);
      });
      im.castShadow = im.receiveShadow = true; scene.add(im);
    });
  }
  // join the points a ball is made of, so it is shaded smooth (an icosahedron comes with every face's points apart)
  function mergeVerts(g) {
    const p = g.attributes.position, map = new Map(), pos = [], idx = [];
    for (let i = 0; i < p.count; i++) { const key = [p.getX(i), p.getY(i), p.getZ(i)].map((v) => Math.round(v * 1e4)).join(","); let j = map.get(key); if (j === undefined) { j = pos.length / 3; map.set(key, j); pos.push(p.getX(i), p.getY(i), p.getZ(i)); } idx.push(j); }
    const o = new THREE.BufferGeometry(); o.setAttribute("position", new THREE.Float32BufferAttribute(pos, 3)); o.setIndex(idx); o.computeVertexNormals(); return o;
  }

  const K = { rocks, surfaceY, noBeasts: !!FOLK.none, THREE, scene, M, R, tex, hanging, gwyneddArms, armsCloth, armsHanging, shield, well, cart, doorLeaves, river, add, limb, ball, mtxF, person, walker, horse, hound, sheep, cow, goose, deer, DYE, block, bblock, cyl, wallSeg, wallLine, framed, framedBox, logWall, table, bench, along, roof, cottage, FL, trees, fire, smoke, walls, posts, anim, ground, floor, small, reduce, smooth };
  S.build(K);
  growTrees();
  // draw the gathered pieces: one mesh for each material, and one instanced mesh for all the palisade logs
  batch.forEach((list, mat) => { const g = mergeGeometries(list); if (!g) return; const me2 = new THREE.Mesh(g, mat); me2.castShadow = me2.receiveShadow = true; scene.add(me2); });
  figBuckets.forEach((list, mat) => { const g = mergeGeometries(list); if (!g) return; const fm = new THREE.Mesh(g, mat); fm.castShadow = fm.receiveShadow = true; scene.add(fm); });
  if (logs.length) {
    const lg = new THREE.LatheGeometry([new THREE.Vector2(1, 0), new THREE.Vector2(1, .9), new THREE.Vector2(.55, .955), new THREE.Vector2(.08, 1)], 12);
    const uv = lg.attributes.uv; for (let i = 0; i < uv.count; i++) uv.setY(i, uv.getY(i) * 3.4);   // the bark photograph wraps once round a log, about a metre of it up its height
    const li = new THREE.InstancedMesh(lg, M.logs, logs.length), m4 = new THREE.Matrix4(), e2 = new THREE.Euler(), q2 = new THREE.Quaternion();
    logs.forEach(([x, y, z, r, h], i) => { m4.compose(new THREE.Vector3(x, y, z), q2.setFromEuler(e2.set((R() - .5) * .03, R() * 6.3, (R() - .5) * .03)), new THREE.Vector3(r, h, r)); li.setMatrixAt(i, m4); });
    li.castShadow = li.receiveShadow = true; scene.add(li);
  }

  // ---------- tufts of grass round the court: a colour canvas and a separate black-and-white alpha map, lit alike on both sides ----------
  if (S.grass) {
    const ga = S.grassAt || { x: 0, z: 0, r: 80 }, n = small ? 4000 : 16000;
    const col = tex(128, (x, s) => { const gr = x.createLinearGradient(0, s, 0, 0); gr.addColorStop(0, "#4a6228"); gr.addColorStop(.5, "#7a9440"); gr.addColorStop(1, "#b4c46e"); x.fillStyle = gr; x.fillRect(0, 0, s, s); });
    const alpha = tex(256, (x, s) => { x.fillStyle = "#000"; x.fillRect(0, 0, s, s); x.strokeStyle = "#fff"; x.lineCap = "round"; for (let i = 0; i < 46; i++) { const bx = s * (.1 + R() * .8), lean = (R() - .5) * s * .4, h = s * (.35 + R() * .62); x.lineWidth = 2 + R() * 3.5; x.beginPath(); x.moveTo(bx, s); x.quadraticCurveTo(bx + lean * .3, s - h * .6, bx + lean, s - h); x.stroke(); } }, null, false);
    const gm = new THREE.MeshStandardMaterial({ map: col, alphaMap: alpha, alphaTest: .5, side: THREE.DoubleSide, roughness: 1 });
    gm.onBeforeCompile = (sh) => { noFlip(sh); sh.uniforms.wtime = wT; sh.vertexShader = "uniform float wtime;\n" + sh.vertexShader.replace("#include <begin_vertex>", `#include <begin_vertex>
#ifdef USE_INSTANCING
vec2 gp = instanceMatrix[3].xz;
#else
vec2 gp = vec2(0.);
#endif
float gph = gp.x * .21 + gp.y * .17, gw = sin(wtime * 1.6 + gph) * .6 + sin(wtime * 3.1 + gph * 2.3) * .3;
transformed.x += gw * .12 * transformed.y; transformed.z += cos(wtime * 1.3 + gph) * .07 * transformed.y;`); };
    const q1 = new THREE.PlaneGeometry(.55, .42); q1.translate(0, .21, 0); const q2 = q1.clone(); q2.rotateY(Math.PI / 2);
    const P = [...q1.attributes.position.array, ...q2.attributes.position.array], U = [...q1.attributes.uv.array, ...q2.attributes.uv.array], Nn = P.map((v, i) => (i % 3 === 1 ? 1 : 0));   // lit as the ground under them is, from either side
    const I = [...q1.index.array, ...Array.from(q2.index.array, (v) => v + 4)];
    const tg = new THREE.BufferGeometry(); tg.setAttribute("position", new THREE.Float32BufferAttribute(P, 3)); tg.setAttribute("uv", new THREE.Float32BufferAttribute(U, 2)); tg.setAttribute("normal", new THREE.Float32BufferAttribute(Nn, 3)); tg.setIndex(I);
    const inst = new THREE.InstancedMesh(tg, gm, n), m4 = new THREE.Matrix4(), q = new THREE.Quaternion(), c = new THREE.Color(), up = new THREE.Vector3(0, 1, 0);
    let k = 0;
    for (let tries = 0; k < n && tries < n * 4; tries++) {
      const a = R() * Math.PI * 2, r = Math.sqrt(R()) * ga.r, x = ga.x + Math.cos(a) * r, z = ga.z + Math.sin(a) * r;
      if (!S.grass(x, z) || (flats.length && onFlat(x, z))) continue;
      const sc = .55 + R() * .75; q.setFromAxisAngle(up, R() * 6.3);
      m4.compose(new THREE.Vector3(x, surfaceY(x, z) - .03, z), q, new THREE.Vector3(sc, sc * (.8 + R() * .5), sc)); inst.setMatrixAt(k, m4);
      c.setHSL(.2 + R() * .06, .22 + R() * .14, .5 + R() * .14); inst.setColorAt(k, c); k++;
    }
    inst.count = k; inst.receiveShadow = true; scene.add(inst);
    // and a thick sward round the walker's feet: tufts on a fixed world grid of 0.55 m cells within 22 m (14 m on phones),
    // laid again whenever the walker has moved 4 m, smaller towards the edge so it never ends in a line
    const NR = small ? 14 : 22, CELL = .55, NG = Math.ceil(NR * 2 / CELL), near = new THREE.InstancedMesh(tg, gm, NG * NG);
    near.receiveShadow = true; near.frustumCulled = false; near.setColorAt(0, c); near.count = 0; scene.add(near);
    const hash = (i, j, k2) => { const v = Math.sin(i * 127.1 + j * 311.7 + k2 * 74.7) * 43758.5453; return v - Math.floor(v); };
    let nx0 = 1e9, nz0 = 1e9;
    const layNear = (cx, cz) => {
      nx0 = cx; nz0 = cz; let m = 0; const i0 = Math.floor((cx - NR) / CELL), j0 = Math.floor((cz - NR) / CELL);
      for (let i = i0; i < i0 + NG; i++) for (let j = j0; j < j0 + NG; j++) {
        const x = (i + hash(i, j, 1)) * CELL, z = (j + hash(i, j, 2)) * CELL, d = Math.hypot(x - cx, z - cz);
        if (d > NR || !S.grass(x, z) || (flats.length && onFlat(x, z))) continue;
        const sc = (.35 + hash(i, j, 3) * .45) * Math.min(1, (NR - d) / 6 + .25); q.setFromAxisAngle(up, hash(i, j, 4) * 6.3);
        m4.compose(new THREE.Vector3(x, surfaceY(x, z) - .03, z), q, new THREE.Vector3(sc, sc * (.7 + hash(i, j, 5) * .6), sc)); near.setMatrixAt(m, m4);
        c.setHSL(.19 + hash(i, j, 6) * .07, .2 + hash(i, j, 7) * .16, .42 + hash(i, j, 8) * .16); near.setColorAt(m, c); m++;
      }
      near.count = m; near.instanceMatrix.needsUpdate = true; if (near.instanceColor) near.instanceColor.needsUpdate = true;
    };
    anim.push(() => { if (Math.hypot(camera.position.x - nx0, camera.position.z - nz0) > 4) layNear(camera.position.x, camera.position.z); });
  }

  // birds wheeling over the court: gulls by the sea, rooks inland (S.birds: { kind, x, z, r }; moved each frame by moveGulls)
  const BI = S.birds || null, GN = BI ? (small ? 7 : 12) : 0, gullBody = [], gull = [];
  {
    const rook = BI && BI.kind === "rook", gm = new THREE.MeshStandardMaterial({ color: rook ? 0x1d1d22 : 0xf0efe9, roughness: .7, side: THREE.DoubleSide });
    const sh = new THREE.Shape(); sh.moveTo(0, .13); sh.lineTo(.3, .11); sh.lineTo(.74, -.03); sh.lineTo(.6, -.08); sh.lineTo(.3, -.1); sh.lineTo(0, -.1);
    const wr = new THREE.ShapeGeometry(sh); wr.rotateX(Math.PI / 2); const wl = wr.clone(); wl.scale(-1, 1, 1);
    const tip = new THREE.Color(rook ? 0x111114 : 0x3a3a3c), white = new THREE.Color(1, 1, 1);
    for (const w of [wr, wl]) { const p = w.attributes.position, c = new Float32Array(p.count * 3); for (let i = 0; i < p.count; i++) { const k = Math.abs(p.getX(i)) > .58 ? tip : white; c.set([k.r, k.g, k.b], i * 3); } w.setAttribute("color", new THREE.Float32BufferAttribute(c, 3)); }
    const wmat = gm.clone(); wmat.vertexColors = true;
    const bodyG = new THREE.SphereGeometry(.065, 8, 6); bodyG.scale(1, .9, 3.4);
    for (const [g, m] of [[bodyG, gm], [wr, wmat], [wl, wmat]]) { if (!GN) break; const im = new THREE.InstancedMesh(g, m, GN); im.frustumCulled = false; scene.add(im); gullBody.push(im); }
    for (let i = 0; i < GN; i++) gull.push({ c: [BI.x + (R() - .5) * BI.r, ground(BI.x, BI.z) + 16 + R() * 34, BI.z + (R() - .5) * BI.r], r: 25 + R() * 70, w: (R() < .5 ? -1 : 1) * (.09 + R() * .08), a: R() * 6.3, ph: R() * 9 });
  }
  const gM = new THREE.Matrix4(), gW = new THREE.Matrix4(), gQ = new THREE.Quaternion(), gE = new THREE.Euler(), gP = new THREE.Vector3(), gS = new THREE.Vector3(1.4, 1.4, 1.4);
  function moveGulls(t) {
    gull.forEach((b, i) => {
      const a = b.a + t * b.w, sg = Math.sign(b.w);
      gP.set(b.c[0] + Math.cos(a) * b.r, b.c[1] + Math.sin(t * .3 + b.ph) * 3, b.c[2] + Math.sin(a) * b.r);
      gQ.setFromEuler(gE.set(0, Math.atan2(-Math.sin(a) * sg, Math.cos(a) * sg), -sg * .32, "YXZ"));
      gM.compose(gP, gQ, gS); gullBody[0].setMatrixAt(i, gM);
      const flap = (Math.sin(t * 7.5 + b.ph) * .5) * (Math.sin(t * .5 + b.ph) > .25 ? 1 : .12) + .1;
      gullBody[1].setMatrixAt(i, gW.makeRotationZ(flap).premultiply(gM)); gullBody[2].setMatrixAt(i, gW.makeRotationZ(-flap).premultiply(gM));
    });
    for (const im of gullBody) im.instanceMatrix.needsUpdate = true;
  }

  // ---------- the stops: a gold marker over each, and the panel that tells about it ----------
  const STOPS = S.STOPS;
  const stops = D.stops.filter((s) => STOPS[s.id]);
  const marks = [];
  stops.forEach((s, i) => {
    const [[x, z], [lx, ly, lz]] = STOPS[s.id], dx = lx - x, dz = lz - z, L = Math.hypot(dx, dz);
    const mx = x + dx / L * 1.6, mz = z + dz / L * 1.6;
    const m = new THREE.Mesh(new THREE.OctahedronGeometry(.15), M.mark);
    m.position.set(mx, floor(x, z) + 2.1, mz); m.userData.i = i; m.userData.y = m.position.y; scene.add(m); marks.push(m);
  });

  // ---------- the walker ----------
  const me = { x: S.START.x, z: S.START.z, yaw: S.START.yaw || 0, pitch: -.02, vx: 0, vz: 0 }, look2 = { yaw: me.yaw, pitch: me.pitch };
  const eye = (x, z) => floor(x, z) + 1.65;
  const lim = S.bound || 420;
  function bump(nx, nz, ox, oz) {
    const r = .35, fy = floor(nx, nz);
    for (let k = 0; k < 2; k++) {
      walls.forEach(([x1, z1, x2, z2, ht, b, t]) => {
        if (fy + 1.6 < b || fy + .3 > t) return;   // walls below your feet or above your head do not stop you
        const o = pushWall(nx, nz, x1, z1, x2, z2, ht, r); if (o) [nx, nz] = o;
      });
      posts.forEach(([px, pz, pr]) => { const dx = nx - px, dz = nz - pz, d = Math.hypot(dx, dz), min = r + pr; if (d < min && d > 1e-6) { nx = px + dx / d * min; nz = pz + dz / d * min; } });
    }
    if (S.blocked && S.blocked(nx, nz) && !S.blocked(ox, oz)) return [ox, oz];
    if (Math.abs(floor(nx, nz) - floor(ox, oz)) > .9) return [ox, oz];   // no stepping off a bridge or up a wall
    const far = Math.hypot(nx, nz); if (far > lim) { nx *= lim / far; nz *= lim / far; }
    return [nx, nz];
  }

  // is the straight way from a to b through a wall? then going to a stop fades out and in, instead of flying through it
  function pathBlocked(ax, az, bx, bz) {
    const ex = bx - ax, ez = bz - az;
    for (const [x1, z1, x2, z2, , b, t] of walls) {
      const fx = x2 - x1, fz = z2 - z1, den = ex * fz - ez * fx; if (Math.abs(den) < 1e-9) continue;
      const u = ((x1 - ax) * fz - (z1 - az) * fx) / den, v = ((x1 - ax) * ez - (z1 - az) * ex) / den;
      if (u <= .02 || u >= .98 || v < 0 || v > 1) continue;
      const fy = floor(ax + ex * u, az + ez * u);
      if (t > fy + 1.0 && b < fy + 1.6) return true;
    }
    return false;
  }

  // ---------- sound: made in the browser, but for the fire, which is recorded (the wind, the sea, birds, the fire, a harp in the hall) ----------
  let AC = null, snd = null, soundOn = true;
  // the loudness, set with the slider by the Sound button and remembered on this device (Ifan, 17 Nov: cuts in the code
  // were not heard as quieter, so the visitor sets it). The slider's square is the gain: 30 (the first setting) gives .045,
  // a quarter of the loudness that .15 had to the ear
  let vol = 30; try { const v = localStorage.getItem("hw3d-vol"); if (v !== null && v !== "" && !isNaN(+v)) vol = Math.max(0, Math.min(100, +v)); } catch (e) { /* no storage: the default */ }
  const volGain = () => .5 * (vol / 100) ** 2;
  const clamp = (v, a, b) => Math.max(a, Math.min(b, v));
  function startSound() {
    if (AC) { if (soundOn && AC.state === "suspended") AC.resume(); return; }
    if (!soundOn) return;
    try { AC = new (window.AudioContext || window.webkitAudioContext)(); } catch (e) { return; }
    const sr = AC.sampleRate, nb = AC.createBuffer(1, sr * 4, sr), d = nb.getChannelData(0);
    let b0 = 0, b1 = 0, b2 = 0; for (let i = 0; i < d.length; i++) { const w = Math.random() * 2 - 1; b0 = .99765 * b0 + w * .099; b1 = .963 * b1 + w * .2965; b2 = .57 * b2 + w * 1.0527; d[i] = (b0 + b1 + b2 + w * .1848) * .2; }
    const master = AC.createGain(); master.gain.value = volGain(); master.connect(AC.destination);
    const loop = (f, q, type = "bandpass") => { const s = AC.createBufferSource(); s.buffer = nb; s.loop = true; s.playbackRate.value = .5 + Math.random() * .1; const fl2 = AC.createBiquadFilter(); fl2.type = type; fl2.frequency.value = f; fl2.Q.value = q; const g = AC.createGain(); g.gain.value = 0; s.connect(fl2); fl2.connect(g); g.connect(master); s.start(); return { g, f: fl2 }; };
    // the hall's talk: noise shaped by the rise and fall of many voices; a stream where there is water near
    snd = { wind: loop(500, .6), sea: loop(260, .4, "lowpass"), rumble: loop(180, .7, "lowpass"), talk: [loop(420, 1.4), loop(950, 1.6)], brook: loop(2400, .5), fire: fireLoop(AC, master, new URL("court/fire.mp3", import.meta.url).href), harpM: harp(AC, master), master, crackT: 0, harpT: 2, note: 0, birdT: 3, talkT: 0, larkT: 3, larkOn: 0, callT: 5, bleatT: 5, barkT: 6, songT: 4 };
  }
  function crackle(vol) {
    const len = .02 + Math.random() * .05, b = AC.createBuffer(1, Math.ceil(AC.sampleRate * len), AC.sampleRate), d = b.getChannelData(0);
    for (let i = 0; i < d.length; i++) d[i] = (Math.random() * 2 - 1) * Math.pow(1 - i / d.length, 3);
    const s = AC.createBufferSource(); s.buffer = b; const f = AC.createBiquadFilter(); f.type = "highpass"; f.frequency.value = 900 + Math.random() * 2500; const g = AC.createGain(); g.gain.value = vol * (.2 + Math.random() * .5);
    s.connect(f); f.connect(g); g.connect(snd.master); s.start();
  }
  // a footstep: soft on the grass, a knock on boards and rushes indoors
  function footstep(ind) {
    if (!AC || !snd) return;
    const len = .07 + Math.random() * .04, b = AC.createBuffer(1, Math.ceil(AC.sampleRate * len), AC.sampleRate), d = b.getChannelData(0);
    for (let i = 0; i < d.length; i++) d[i] = (Math.random() * 2 - 1) * Math.pow(1 - i / d.length, ind > .5 ? 5 : 2.2);
    const s = AC.createBufferSource(); s.buffer = b; const f = AC.createBiquadFilter(); f.type = ind > .5 ? "bandpass" : "lowpass"; f.frequency.value = ind > .5 ? 700 + Math.random() * 300 : 420 + Math.random() * 380; f.Q.value = ind > .5 ? 1.6 : .7;
    const g = AC.createGain(); g.gain.value = (ind > .5 ? .2 : .15) * (.75 + Math.random() * .4); s.connect(f); f.connect(g); g.connect(snd.master); s.start();
  }
  function chirp(vol) {   // a small bird, somewhere in the hedges
    const t = AC.currentTime, n = 2 + (Math.random() * 4 | 0), base = 2600 + Math.random() * 1800;
    for (let i = 0; i < n; i++) {
      const o = AC.createOscillator(), g = AC.createGain(), t0 = t + i * (.11 + Math.random() * .05);
      o.frequency.setValueAtTime(base, t0); o.frequency.exponentialRampToValueAtTime(base * (1.3 + Math.random() * .4), t0 + .07);
      g.gain.setValueAtTime(0, t0); g.gain.linearRampToValueAtTime(vol, t0 + .015); g.gain.exponentialRampToValueAtTime(.0005, t0 + .09);
      o.connect(g); g.connect(snd.master); o.start(t0); o.stop(t0 + .1);
    }
  }
  // a short tone: a sine (or other wave) sliding from f0 to f1, through a band filter, with a quick rise and a fall
  function tone(type, f0, f1, dur, vol, bp, q = 2, vib = 0) {
    const t = AC.currentTime, o = AC.createOscillator(), g = AC.createGain(), f = AC.createBiquadFilter();
    o.type = type; o.frequency.setValueAtTime(f0, t); o.frequency.exponentialRampToValueAtTime(f1, t + dur * .7);
    if (vib) { const l = AC.createOscillator(), lg = AC.createGain(); l.frequency.value = 7 + Math.random() * 2; lg.gain.value = vib; l.connect(lg); lg.connect(o.frequency); l.start(t); l.stop(t + dur + .05); }
    f.type = "bandpass"; f.frequency.value = bp || f0; f.Q.value = q;
    g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(vol, t + Math.min(.03, dur * .2)); g.gain.exponentialRampToValueAtTime(.0005, t + dur);
    o.connect(f); f.connect(g); g.connect(snd.master); o.start(t); o.stop(t + dur + .05);
  }
  // a blackbird's song: a few fluting phrases, rising and falling
  function blackbird(vol) {
    const n = 4 + (Math.random() * 5 | 0); let at = 0;
    for (let i = 0; i < n; i++) { const f0 = 1500 + Math.random() * 1300, f1 = f0 * (.75 + Math.random() * .6), d = .08 + Math.random() * .16; setTimeout(() => AC && tone("sine", f0, f1, d, vol, f0, .8, Math.random() < .3 ? 60 : 0), at * 1000); at += d + .02 + Math.random() * .06; }
  }
  const SCALE = [146.83, 164.81, 174.61, 196, 220, 246.94, 261.63, 293.66, 329.63, 349.23, 392];   // D, in the Dorian mode
  const TUNE = [7, 5, 4, 5, 7, 7, 8, 7, 5, 4, 2, 4, 5, 4, 2, 0, 2, 4, 5, 7, 5, 4, 2, 4];
  function pluck(freq, vol) {   // a plucked string (Karplus and Strong)
    const sr = AC.sampleRate, n = Math.round(sr / freq), len = Math.ceil(sr * 2.6), b = AC.createBuffer(1, len, sr), d = b.getChannelData(0), ring = new Float32Array(n);
    for (let i = 0; i < n; i++) ring[i] = Math.random() * 2 - 1;
    let p = 0; for (let i = 0; i < len; i++) { const nxt = (p + 1) % n; const v = (ring[p] + ring[nxt]) * .4985; d[i] = ring[p]; ring[p] = v; p = nxt; }
    const s = AC.createBufferSource(); s.buffer = b; const g = AC.createGain(); g.gain.value = vol; const f = AC.createBiquadFilter(); f.type = "lowpass"; f.frequency.value = 2600;
    s.connect(f); f.connect(g); g.connect(snd.master); s.start();
  }
  function sound(dt, ind) {
    if (!AC || !snd) return;
    const t = AC.currentTime, out = 1 - ind;
    let fireV = 0; for (const [x, z, pw] of fires) fireV = Math.max(fireV, clamp(1.3 - Math.hypot(me.x - x, me.z - z) / (pw > 15 ? 8 : 4), 0, 1) * (pw > 15 ? 1 : .5));
    snd.wind.g.gain.setTargetAtTime((1 - ind * .8) * (.3 + .17 * Math.sin(t * .23) + .1 * Math.sin(t * .71)), t, .4);
    snd.wind.f.frequency.setTargetAtTime(380 + 160 * Math.sin(t * .17), t, .5);
    snd.sea.g.gain.setTargetAtTime((S.sea || 0) * (1 - ind * .7) * (.25 + .15 * Math.sin(t * .45)), t, .5);
    // the fire: a recording of a real one; the made-up rumble and crackle only until it has loaded
    const rec = snd.fire.ready; snd.fire.g.gain.setTargetAtTime(fireV * .45, t, .3);
    snd.rumble.g.gain.setTargetAtTime(rec ? 0 : fireV * .6, t, .3);
    snd.crackT -= dt; if (!rec && snd.crackT < 0 && fireV > .02) { crackle(fireV); snd.crackT = Math.random() * .22; }
    // running water: the stream or the river, when the walker is near it (S.water(x, z) gives the distance to it)
    const wd = S.water ? S.water(me.x, me.z) : 1e9; snd.brook.g.gain.setTargetAtTime(out * clamp(1 - wd / 40, 0, 1) * .16, t, .5);
    // the talk of the household in the hall, rising and falling, with the harp
    const H = S.harp, inHall = H && ind > .5 && Math.hypot(me.x - H.x, me.z - H.z) < H.r;
    snd.talkT -= dt; if (snd.talkT < 0) { snd.talkT = .1 + Math.random() * .16; const tv = inHall && S.people && !FOLK.none ? .26 : 0; snd.talk[0].g.gain.setTargetAtTime(tv * (.25 + Math.random() * .75), t, .05); snd.talk[1].g.gain.setTargetAtTime(tv * .45 * Math.random(), t, .04); }
    if (H) snd.harpM.tick(dt, inHall ? clamp(1.2 - Math.hypot(me.x - H.x, me.z - H.z) / H.r, .15, 1) : 0);   // the harper's music (tools/harp.js)
    if (out > .3 && !reduce) {
      // a skylark high over the fields, small birds in the hedges, a blackbird now and then
      snd.larkT -= dt;
      if (snd.larkT < 0) { if (snd.larkOn <= 0) snd.larkOn = 1.5 + Math.random() * 3; snd.larkOn -= dt; tone("sine", 2600 + Math.random() * 2600, 2600 + Math.random() * 3200, .05 + Math.random() * .06, .02 * out, 0, .7); snd.larkT = snd.larkOn > 0 ? .05 + Math.random() * .09 : 3 + Math.random() * 6; }
      snd.birdT -= dt; if (snd.birdT < 0) { chirp(.03 + Math.random() * .03); snd.birdT = 2.5 + Math.random() * 6; }
      snd.songT -= dt; if (snd.songT < 0) { blackbird(.03 * out); snd.songT = 9 + Math.random() * 14; }
      // gulls by the sea, rooks inland
      snd.callT -= dt;
      if (snd.callT < 0 && S.birds) { const n = 1 + (Math.random() * 3 | 0); for (let i = 0; i < n; i++) setTimeout(() => AC && (S.birds.kind === "rook" ? tone("sawtooth", 560, 380, .26, .03 * out, 900, 2.2) : tone("sawtooth", 760, 1250, .32, .028 * out, 1500, 3)), i * 380); snd.callT = 7 + Math.random() * 12; }
      // the sheep on the pasture
      if (S.flock && !FOLK.none) { snd.bleatT -= dt; if (snd.bleatT < 0) { const v = clamp(1.3 - Math.hypot(me.x - S.flock.x, me.z - S.flock.z) / 90, 0, 1) * out; if (v > .02) tone("sawtooth", 290 + Math.random() * 60, 250 + Math.random() * 40, .7, .05 * v, 1000, 2.5, 18); snd.bleatT = 4 + Math.random() * 9; } }
    }
    // the hounds
    if (S.kennel && !FOLK.none) { snd.barkT -= dt; if (snd.barkT < 0) { const v = clamp(1.2 - Math.hypot(me.x - S.kennel.x, me.z - S.kennel.z) / 60, 0, 1) * (1 - ind * .7); if (v > .03) { const n = 1 + (Math.random() * 3 | 0); for (let i = 0; i < n; i++) setTimeout(() => AC && tone("square", 420, 240, .16, .045 * v, 700, 1.5), i * 260); } snd.barkT = 8 + Math.random() * 16; } }
  }

  // ---------- the controls and the panel ----------
  const ui = document.createElement("div"); ui.className = "ll-ui";
  ui.innerHTML = '<div class="ll-panel" hidden><p class="ll-n"></p><h2 tabindex="-1"></h2><div class="ll-txt"></div><p class="ll-src"></p><div class="ll-btns">' +
    '<button type="button" class="btn" data-k="prev">← ' + T(D.ui.prev) + '</button><button type="button" class="btn solid" data-k="next">' + T(D.ui.next) + ' →</button>' +
    '</div><span class="ll-grip" title="' + T(D.ui.move) + '"></span><button type="button" class="ll-hide" data-k="hide">' + T(D.ui.hide) + ' ▾</button></div>' +
    '<button type="button" class="ll-tab" data-k="show" hidden></button>' +
    '<div class="ll-bar"><button type="button" class="btn solid" data-k="tour">' + T(D.ui.tour) + ' →</button>' +
    '<button type="button" class="btn" data-k="snd" aria-pressed="true"></button>' +
    '<label class="ll-vol"><span>' + T(D.ui.vol) + '</span><input type="range" min="0" max="100" step="5" value="' + vol + '" aria-label="' + T(D.ui.vol) + '"></label>' +
    '<button type="button" class="btn" data-k="fs">' + T(D.ui.fs) + '</button><span class="ll-help">' + T(small || matchMedia("(pointer: coarse)").matches ? D.ui.helpTouch : D.ui.help) + "</span></div>" +
    (S.plan ? '<canvas class="ll-plan" width="200" height="160" aria-hidden="true"></canvas>' : "") +
    '<div class="ll-stick" aria-hidden="true"><i></i></div><div class="ll-fade"></div>';
  host.appendChild(ui);
  const panel = ui.querySelector(".ll-panel"), stick = ui.querySelector(".ll-stick"), knob = stick.querySelector("i"), fade = ui.querySelector(".ll-fade"), sndB = ui.querySelector('[data-k="snd"]');
  ui.querySelector(".ll-vol input").addEventListener("input", (e) => {
    vol = +e.target.value; try { localStorage.setItem("hw3d-vol", String(vol)); } catch (er) { /* not remembered */ }
    if (!AC) startSound(); else if (snd) snd.master.gain.setTargetAtTime(volGain(), AC.currentTime, .03);
  });
  const setSnd = () => { sndB.textContent = (soundOn ? "♪ " : "") + T(soundOn ? D.ui.soundOff : D.ui.soundOn); sndB.setAttribute("aria-pressed", soundOn); };
  setSnd();
  let cur = -1, dismissed = -1, fly = null, mini = false;   // mini: the text box hidden to a small tab (Ifan)
  const tab = ui.querySelector(".ll-tab");
  dragPanel(panel, [panel.querySelector(".ll-grip"), panel.querySelector(".ll-n")], host);
  const esc = (p) => p.replace(/[&<>]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;" }[c]));

  function showStop(i) {
    cur = i; const s = stops[i];
    panel.hidden = mini; tab.hidden = !mini; panel.scrollTop = 0;
    tab.textContent = "▴ " + T(D.ui.show) + " · " + T(D.ui.stop).replace("{n}", i + 1).replace("{of}", stops.length);
    panel.querySelector(".ll-n").textContent = T(D.ui.stop).replace("{n}", i + 1).replace("{of}", stops.length);
    panel.querySelector("h2").textContent = T(s.t);
    panel.querySelector(".ll-txt").innerHTML = T(s.p).map((p) => "<p>" + esc(p) + "</p>").join("");
    const src = s.src ? T(s.src) : [];
    panel.querySelector(".ll-src").textContent = src.length ? T(D.ui.src) + ": " + src.join(" · ") : "";
    panel.querySelector('[data-k="prev"]').disabled = i === 0;
    panel.querySelector('[data-k="next"]').textContent = (i === stops.length - 1 ? T(D.ui.again) : T(D.ui.next)) + " →";
  }
  let snapF = false;
  function goStop(i, instant) {
    i = (i + stops.length) % stops.length;
    const [[x, z], [lx, ly, lz]] = STOPS[stops[i].id];
    const yaw = Math.atan2(-(lx - x), -(lz - z)), pitch = Math.atan2(ly - eye(x, z), Math.hypot(lx - x, lz - z));
    let dy = yaw - me.yaw; while (dy > Math.PI) dy -= 2 * Math.PI; while (dy < -Math.PI) dy += 2 * Math.PI;
    const far = Math.hypot(x - me.x, z - me.z), jump = instant || reduce || far > 140 || pathBlocked(me.x, me.z, x, z);
    fly = { t: 0, jump, dur: jump ? .9 : Math.min(3.6, .9 + far / 16), from: { ...me }, to: { x, z, yaw: me.yaw + dy, pitch } };
    if (instant) { Object.assign(me, fly.to); look2.yaw = me.yaw; look2.pitch = me.pitch; fly = null; snapF = true; camera.position.y = 0; }
    showStop(i); dismissed = -1;
  }
  ui.addEventListener("click", (e) => {
    const b = e.target.closest("button"); if (!b) return;
    const k = b.dataset.k;
    if (k === "tour" || k === "next") goStop(cur + 1);
    else if (k === "prev") goStop(cur - 1);
    else if (k === "hide") { mini = true; tabWhereBox(panel, tab, host); panel.hidden = true; tab.hidden = cur < 0; dismissed = cur; tab.focus({ preventScroll: true }); }
    else if (k === "show") { mini = false; tab.hidden = true; panel.hidden = false; panel.querySelector("h2").focus({ preventScroll: true }); }
    else if (k === "snd") { soundOn = !soundOn; setSnd(); if (soundOn) { if (!AC) startSound(); else AC.resume(); } else if (AC) AC.suspend(); }
    else if (k === "fs") { const fs = document.fullscreenElement; if (fs) document.exitFullscreen(); else if (host.requestFullscreen) host.requestFullscreen().catch(() => {}); }
  });

  // the plan of the court, with you on it (top right; bottom right on phones): tap it to go to a stop
  const plan = ui.querySelector(".ll-plan"), pc = plan && plan.getContext("2d");
  const PL = S.plan || { x: 0, z: 0, r: 60 }, PK = 72 / PL.r, PP = (x, z) => [100 + (x - PL.x) * PK, 80 + (z - PL.z) * PK];
  function drawPlan() {
    if (!pc) return;
    pc.clearRect(0, 0, 200, 160); pc.fillStyle = "rgba(8,10,16,.62)"; pc.fillRect(0, 0, 200, 160);
    if (S.planExtra) S.planExtra(pc, PP, PK);
    pc.strokeStyle = "rgba(230,220,200,.8)"; pc.lineWidth = 1.6; pc.beginPath();
    for (const [x1, z1, x2, z2] of walls) { if (Math.abs(x1 - PL.x) > PL.r * 1.5 || Math.abs(z1 - PL.z) > PL.r * 1.2) continue; const [a, b] = PP(x1, z1), [c, d] = PP(x2, z2); pc.moveTo(a, b); pc.lineTo(c, d); }
    pc.stroke();
    stops.forEach((st, i) => { const [[x, z]] = STOPS[st.id]; const [a, b] = PP(x, z); if (a < 3 || a > 197 || b < 3 || b > 157) return; pc.fillStyle = i === cur ? "#fff" : "#f2c14e"; pc.beginPath(); pc.arc(a, b, 3.2, 0, 7); pc.fill(); });
    const [a, b] = PP(clamp(me.x, PL.x - PL.r * 1.35, PL.x + PL.r * 1.35), clamp(me.z, PL.z - PL.r * 1.08, PL.z + PL.r * 1.08));
    pc.save(); pc.translate(a, b); pc.rotate(-me.yaw); pc.fillStyle = "#e8483f"; pc.beginPath(); pc.moveTo(0, -7); pc.lineTo(5, 5); pc.lineTo(0, 2); pc.lineTo(-5, 5); pc.closePath(); pc.fill(); pc.restore();
    pc.fillStyle = "rgba(230,220,200,.85)"; pc.font = "600 10px system-ui, sans-serif"; pc.fillText(cy ? "G" : "N", 188, 14); pc.beginPath(); pc.moveTo(191, 18); pc.lineTo(191, 30); pc.strokeStyle = "rgba(230,220,200,.85)"; pc.lineWidth = 1.2; pc.stroke();
  }
  if (plan) plan.addEventListener("click", (e) => {
    const r = plan.getBoundingClientRect(), x = (e.clientX - r.left) / r.width * 200, y = (e.clientY - r.top) / r.height * 160;
    let best = -1, bd = 14; stops.forEach((st, i) => { const [[sx, sz]] = STOPS[st.id]; const [a, b] = PP(sx, sz); const d = Math.hypot(a - x, b - y); if (d < bd) { bd = d; best = i; } });
    if (best >= 0) goStop(best);
  });

  const keys = {};
  canvas.addEventListener("keydown", (e) => {
    const k = e.key.toLowerCase();
    if (["w", "a", "s", "d", "arrowup", "arrowdown", "arrowleft", "arrowright", "q", "e", "shift"].includes(k)) { keys[k] = 1; e.preventDefault(); if (fly) { look2.yaw = me.yaw; look2.pitch = me.pitch; fly = null; fade.style.opacity = "0"; } }
    if (k === "n") goStop(cur + 1);
    startSound();
  });
  canvas.addEventListener("keyup", (e) => { keys[e.key.toLowerCase()] = 0; });
  canvas.addEventListener("blur", () => { for (const k in keys) keys[k] = 0; });

  let drag = null;
  const ray = new THREE.Raycaster(), ndc = new THREE.Vector2();
  canvas.addEventListener("pointerdown", (e) => { drag = { id: e.pointerId, x: e.clientX, y: e.clientY, moved: 0 }; canvas.setPointerCapture(e.pointerId); canvas.focus({ preventScroll: true }); startSound(); });
  canvas.addEventListener("pointermove", (e) => {
    if (!drag || drag.id !== e.pointerId) return;
    const dx = e.clientX - drag.x, dy = e.clientY - drag.y; drag.x = e.clientX; drag.y = e.clientY; drag.moved += Math.abs(dx) + Math.abs(dy);
    const k = e.pointerType === "touch" ? .006 : .0045;
    if (fly) { look2.yaw = me.yaw; look2.pitch = me.pitch; fly = null; fade.style.opacity = "0"; }
    look2.yaw -= dx * k; look2.pitch = clamp(look2.pitch - dy * k, -1.25, 1.25);   // drag right to turn right, drag up to look up (turned round at Ifan’s request)
  });
  canvas.addEventListener("pointerup", (e) => {
    if (drag && drag.moved < 6) {
      const r = canvas.getBoundingClientRect(); ndc.set((e.clientX - r.left) / r.width * 2 - 1, -(e.clientY - r.top) / r.height * 2 + 1);
      ray.setFromCamera(ndc, camera); const hit = ray.intersectObjects(marks)[0];
      if (hit) goStop(hit.object.userData.i);
    }
    drag = null;
  });
  const mv = { x: 0, y: 0 }; let sid = null;
  const stickAt = (e) => { const r = stick.getBoundingClientRect(), cx = r.left + r.width / 2, cyy = r.top + r.height / 2; let x = (e.clientX - cx) / (r.width / 2), y = (e.clientY - cyy) / (r.height / 2); const l = Math.hypot(x, y); if (l > 1) { x /= l; y /= l; } mv.x = x; mv.y = y; knob.style.transform = `translate(${x * 34}px,${y * 34}px)`; };
  stick.addEventListener("pointerdown", (e) => { sid = e.pointerId; stick.setPointerCapture(sid); stickAt(e); if (fly) { look2.yaw = me.yaw; look2.pitch = me.pitch; fly = null; fade.style.opacity = "0"; } e.preventDefault(); startSound(); });
  stick.addEventListener("pointermove", (e) => { if (e.pointerId === sid) stickAt(e); });
  const stickEnd = () => { sid = null; mv.x = mv.y = 0; knob.style.transform = ""; };
  stick.addEventListener("pointerup", stickEnd); stick.addEventListener("pointercancel", stickEnd);

  // shadows of clouds drifting over the land, the court and the mountains on the south-west wind: every lit material
  // has the sun's light dimmed where a cloud's shadow falls (world position worked out from the view position)
  const cloudT = { value: 0 };
  {
    const CSH = `uniform float ctime;
float csH(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}
float csN(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(csH(i),csH(i+vec2(1.,0.)),f.x),mix(csH(i+vec2(0.,1.)),csH(i+vec2(1.,1.)),f.x),f.y);}
float cloudShade(vec3 v){vec3 w=(vec4(v-viewMatrix[3].xyz,0.)*viewMatrix).xyz;vec2 p=(w.xz+ctime*vec2(-6.5,4.5))/520.+vec2(3.7,1.3);
float n=csN(p)*.55+csN(p*2.07+3.1)*.3+csN(p*4.3+7.7)*.15;return smoothstep(.55,.7,n);}
`;
    const LB = THREE.ShaderChunk.lights_fragment_begin.replace("getDirectionalLightInfo( directionalLight, directLight );", "getDirectionalLightInfo( directionalLight, directLight );\n\t\tdirectLight.color *= csh;");
    const done = new Set();
    scene.traverse((o) => {
      for (const m of [].concat(o.material || [])) {
        if (!m.isMeshStandardMaterial || done.has(m)) continue;
        done.add(m);
        const prev = m.onBeforeCompile, key = prev && prev !== THREE.Material.prototype.onBeforeCompile ? prev.toString() : "";
        const wet = !!m.userData.water;
        m.onBeforeCompile = (sh, r) => {
          if (key) prev.call(m, sh, r);
          sh.uniforms.ctime = cloudT;
          let fs = sh.fragmentShader;
          // water: little waves running on it, so the sky and the banks break up in it; fading out with distance
          if (wet) fs = fs.replace("#include <normal_fragment_maps>", `#include <normal_fragment_maps>
{ vec3 ww = (vec4(-vViewPosition - viewMatrix[3].xyz, 0.) * viewMatrix).xyz; vec2 g = vec2(0.);
  for (int i = 0; i < 5; i++) { float fi = float(i), an = fi * 2.13 + .4; vec2 d = vec2(cos(an), sin(an)); float k = .45 + fi * .62; g += d * cos(dot(d, ww.xz) * k + ctime * (1.1 + fi * .37) + fi * 1.7) * (.055 / (1. + fi * .8)); }
  g *= smoothstep(260., 15., length(vViewPosition));
  normal = normalize((viewMatrix * vec4(normalize(vec3(-g.x, 1., -g.y)), 0.)).xyz); }`);
          // a river: ripples drawn out along the current and carried down it, finer near, so the water is seen to flow
          if (m.userData.flow) {
            sh.vertexShader = "attribute vec2 flow;\nvarying vec2 vFlow;\n" + sh.vertexShader.replace("#include <begin_vertex>", "#include <begin_vertex>\nvFlow = flow;");
            fs = "varying vec2 vFlow;\n" + fs.replace("normal = normalize((viewMatrix * vec4(normalize(vec3(-g.x, 1., -g.y)), 0.)).xyz); }", `{ vec2 f = normalize(vFlow + vec2(1e-4)), nn = vec2(-f.y, f.x); float fd = smoothstep(120., 4., length(vViewPosition));
  for (int j = 0; j < 2; j++) { float sc = j == 0 ? 1. : 2.7; vec2 q = vec2(dot(ww.xz, nn) * 1.1, dot(ww.xz, f) * .32 - ctime * (1.3 + float(j) * .6)) * sc; float e = .12;
    float n0 = csN(q), nx = csN(q + vec2(e, 0.)), ny = csN(q + vec2(0., e)); g += (nn * (nx - n0) + f * (ny - n0)) / e * (.05 / sc) * fd; } }
  normal = normalize((viewMatrix * vec4(normalize(vec3(-g.x, 1., -g.y)), 0.)).xyz); }`);
          }
          sh.fragmentShader = CSH + fs.replace("#include <lights_fragment_begin>", "float cmask = cloudShade(-vViewPosition), csh = 1. - .72 * cmask;\n" + LB)
            .replace("#include <aomap_fragment>", "reflectedLight.indirectDiffuse *= 1. - .3 * cmask; reflectedLight.indirectSpecular *= 1. - .3 * cmask;\n#include <aomap_fragment>");
        };
        m.customProgramCacheKey = () => key + "|cs" + (wet ? "w" : "") + (m.userData.flow ? "f" : "");
        m.needsUpdate = true;
      }
    });
  }

  // ---------- the loop ----------
  // soft shadow in the corners (ambient occlusion) on larger screens; phones keep the plain renderer
  const soft = small ? null : softlight({ THREE, renderer, scene, camera });
  function size() { const w = host.clientWidth, h = host.clientHeight; renderer.setSize(w, h, false); camera.aspect = w / h; camera.updateProjectionMatrix(); if (soft) soft.size(w, h, dpr); }
  size(); new ResizeObserver(size).observe(host);
  let visible = true;
  new IntersectionObserver((en) => { visible = en[0].isIntersecting; if (visible) last = performance.now(); }).observe(host);
  let last = performance.now(), time = 0, fixed = null, showMarks = true;
  let slowT = 0, fastT = 0, bob = 0, indoor = 0, lastStep = 0;
  const allMats = new Set(); scene.traverse((o) => { if (o.material) (Array.isArray(o.material) ? o.material : [o.material]).forEach((m) => { if (m.isMeshStandardMaterial) allMats.add(m); }); });
  function frame(now) {
    requestAnimationFrame(frame);
    if (!visible || document.hidden) return;
    const raw = Math.min(.5, (now - last) / 1000), dt = Math.min(.05, raw); last = now; time += dt;
    // keep it smooth: lower the resolution if frames are slow, raise it again when there is room
    if (raw > .034) { slowT += raw; fastT = 0; } else if (raw < .019) { fastT += raw; slowT = 0; }
    if (slowT > 1.2 && soft && soft.on) { soft.off(); slowT = 0; }   // slow frames: first the soft corners go, then the resolution falls
    if (slowT > 1.2 && dpr > .6) { dpr = Math.max(.6, dpr - .15); renderer.setPixelRatio(dpr); size(); slowT = 0; }
    if (fastT > 4 && dpr < maxDpr) { dpr = Math.min(maxDpr, dpr + .1); renderer.setPixelRatio(dpr); size(); fastT = 0; }
    let moving = 0;
    if (fly) {
      fly.t += raw / fly.dur; const k = fly.t >= 1 ? 1 : (1 - Math.cos(Math.PI * fly.t)) / 2;
      if (fly.jump) {   // through a wall, or far away: fade out, move, fade in
        fade.style.opacity = String(Math.sin(Math.min(1, fly.t) * Math.PI));
        if (fly.t >= .5 && !fly.done) { Object.assign(me, fly.to); fly.done = true; camera.position.y = eye(me.x, me.z); }
      } else ["x", "z", "yaw", "pitch"].forEach((p) => { me[p] = fly.from[p] + (fly.to[p] - fly.from[p]) * k; });
      if (fly.t >= 1) { Object.assign(me, fly.to); fly = null; fade.style.opacity = "0"; }
      look2.yaw = me.yaw; look2.pitch = me.pitch; me.vx = me.vz = 0;
    } else {
      // turn smoothly toward where the visitor is looking, and walk with a little weight
      const kk = 1 - Math.exp(-dt * 16);
      me.yaw += (look2.yaw - me.yaw) * kk; me.pitch += (look2.pitch - me.pitch) * kk;
      if (keys.arrowleft || keys.q) look2.yaw += 1.8 * dt;
      if (keys.arrowright || keys.e) look2.yaw -= 1.8 * dt;
      const run = keys.shift ? 2.1 : 1;
      let f = (keys.w || keys.arrowup ? 1 : 0) - (keys.s || keys.arrowdown ? 1 : 0) - mv.y;
      let s = (keys.d ? 1 : 0) - (keys.a ? 1 : 0) + mv.x;
      const l = Math.max(1, Math.hypot(f, s)); f /= l; s /= l;
      const tx = (-Math.sin(me.yaw) * f + Math.cos(me.yaw) * s) * 3.4 * run, tz = (-Math.cos(me.yaw) * f - Math.sin(me.yaw) * s) * 3.4 * run;
      const a = 1 - Math.exp(-dt * 9); me.vx += (tx - me.vx) * a; me.vz += (tz - me.vz) * a;
      const sp = Math.hypot(me.vx, me.vz);
      if (sp > .02) { const ox = me.x, oz = me.z; [me.x, me.z] = bump(me.x + me.vx * dt, me.z + me.vz * dt, ox, oz); moving = Math.min(1, sp / 3.4); }
      stops.forEach((st, i) => { const [[x, z]] = STOPS[st.id]; if (i !== cur && i !== dismissed && Math.hypot(me.x - x, me.z - z) < 1.8) showStop(i); });
    }
    bob += dt * 9 * moving;
    // the field of view: a stop may narrow it for far views (as the eye sees mountains), and a still may set its own
    const sf = cur >= 0 && !fly ? STOPS[stops[cur].id][2] : 0, wantFov = (fixed && fixed[6]) || sf || FOV;
    if (snapF) { camera.fov = wantFov; camera.updateProjectionMatrix(); snapF = false; }
    if (Math.abs(camera.fov - wantFov) > .05) { camera.fov += (wantFov - camera.fov) * Math.min(1, dt * 2.5); camera.updateProjectionMatrix(); }
    if (fixed) { camera.position.set(fixed[0], fixed[1], fixed[2]); camera.lookAt(fixed[3], fixed[4], fixed[5]); }
    else {
      const ey = eye(me.x, me.z) + (reduce ? 0 : Math.sin(bob) * .025 * moving);
      camera.position.set(me.x, camera.position.y ? camera.position.y + (ey - camera.position.y) * Math.min(1, dt * 10) : ey, me.z);
      camera.rotation.set(me.pitch, me.yaw, 0);
    }
    // indoors or out: inside, the eye opens up to the firelight and the sky's light drops away
    const ix = fixed ? fixed[0] : me.x, iz = fixed ? fixed[2] : me.z;
    const inNow = (S.indoor && S.indoor(ix, iz)) || rooms.some((q) => { const dx = ix - q[0], dz = iz - q[1], a = dx * Math.cos(q[2]) - dz * Math.sin(q[2]), b = dx * Math.sin(q[2]) + dz * Math.cos(q[2]); return Math.abs(a) < q[3] && Math.abs(b) < q[4]; }) ? 1 : 0;
    indoor += (inNow - indoor) * Math.min(1, fixed ? 1 : dt * 2.2);
    renderer.toneMappingExposure = look.exposure * (1 + indoor * .3);
    const env = 1 - indoor * .75; for (const m of allMats) m.envMapIntensity = env * (m.userData.env || 1);
    // the sun's shadows follow the walker, kept to whole shadow pixels so their edges do not swim
    const tx2 = (sr * 2) / sun.shadow.mapSize.x, sx = Math.round((fixed ? fixed[0] : me.x) / tx2) * tx2, sz = Math.round((fixed ? fixed[2] : me.z) / tx2) * tx2;
    sun.position.set(sx + look.sun[0], look.sun[1], sz + look.sun[2]); sun.target.position.set(sx, 0, sz); sun.target.updateMatrixWorld();
    anim.forEach((f) => f(time, dt));
    cloudT.value = time; if (!reduce) wT.value = time; if (GN) moveGulls(time); if (walkers.length) moveWalkers(dt); FOLK.update(dt, camera.position); FL.update(time, renderer);
    // footsteps, at every stride
    const stepN = Math.floor(bob / Math.PI); if (stepN !== lastStep) { lastStep = stepN; if (moving > .25) footstep(indoor); }
    marks.forEach((m, i) => { m.rotation.y = time * 1.4 + i; m.position.y = m.userData.y + Math.sin(time * 2 + i) * .06; m.visible = showMarks && (i !== cur || !!fly) && m.position.distanceTo(camera.position) > 4; });
    sound(dt, indoor);
    if ((time * 10 | 0) % 2 === 0) drawPlan();
    if (soft) soft.render(); else renderer.render(scene, camera);
  }
  requestAnimationFrame(frame);
  host.classList.add("ready");
  camera.position.y = 0;
  canvas.focus({ preventScroll: true });
  if (soundOn) startSound();
  setTimeout(() => goStop(0), 400);
  // for making the still pictures (tools/court_stills.js): stand anywhere and look anywhere, or go back to walking
  // the placement check, for testing: anyone standing in water, floating above the floor or sunk into it, and walkers' ways through water
  function check() {
    const wm = []; scene.traverse((o) => { if (o.isMesh && o.material && o.material.userData && o.material.userData.water) wm.push(o); });
    const rc = new THREE.Raycaster(), dn = new THREE.Vector3(0, -1, 0), wet = (x, z) => { rc.set(new THREE.Vector3(x, 3000, z), dn); const h = rc.intersectObjects(wm, false)[0]; return h ? h.point.y : -1e9; };
    const blockedAt = (x, z, fy) => (S.blocked && S.blocked(x, z)) || walls.some(([x1, z1, x2, z2, ht, b, t]) => { if (fy + 1.6 < b || fy + .3 > t) return false; const vx = x2 - x1, vz = z2 - z1, L2 = vx * vx + vz * vz || 1, tt = Math.max(0, Math.min(1, ((x - x1) * vx + (z - z1) * vz) / L2)); return Math.hypot(x - x1 - vx * tt, z - z1 - vz * tt) < ht + .05; });
    const out = [];
    for (const f of figs) { const fy = floor(f.x, f.z), w = wet(f.x, f.z); if (w - f.y > .12) out.push(["in water", f.k, +f.x.toFixed(1), +f.z.toFixed(1), +(w - f.y).toFixed(2)]); if (!f.sit && Math.abs(f.y - fy) > .2) out.push([f.y > fy ? "floating" : "sunk", f.k, +f.x.toFixed(1), +f.z.toFixed(1), +(f.y - fy).toFixed(2)]); }
    heads.forEach(([x, z, sill, head]) => { const fy = floor(x, z); if (sill - fy < .5 && head - fy < 1.9 && head - fy > -.3) out.push(["low doorway", +x.toFixed(1), +z.toFixed(1), +(head - fy).toFixed(2)]); });
    walkers.forEach((w, i) => { for (let j = 0; j < w.path.length - 1; j++) { const [x1, z1] = w.path[j], [x2, z2] = w.path[j + 1], L = Math.hypot(x2 - x1, z2 - z1); for (let d = 0; d <= L; d += 1) { const x = x1 + (x2 - x1) * d / L, z = z1 + (z2 - z1) * d / L, y = floor(x, z); if (wet(x, z) - y > .12) { out.push(["walker in water", i, +x.toFixed(1), +z.toFixed(1)]); return; } if (blockedAt(x, z, y)) { out.push(["walker through a wall", i, +x.toFixed(1), +z.toFixed(1)]); return; } } } });
    return out;
  }
  function pick(nx, ny) {   // for testing: what is drawn at this point of the picture (-1..1 across, -1..1 up)
    const rc = new THREE.Raycaster(); rc.setFromCamera(new THREE.Vector2(nx, ny), camera);
    return rc.intersectObjects(scene.children, true).slice(0, 3).map((h) => ({ d: +h.distance.toFixed(1), p: [h.point.x, h.point.y, h.point.z].map((v) => +v.toFixed(1)), type: h.object.type, geo: h.object.geometry && h.object.geometry.type, mat: Object.keys(M).find((k) => M[k] === h.object.material) || (h.object.material && h.object.material.type), n: h.object.isInstancedMesh ? h.object.count : undefined }));
  }
  const api = { dbg: { walls, posts, bump, floor, scene, camera }, goStop, me, check, pick, ground: floor, folk: FOLK, soft, view: (v) => { fixed = v; snapF = true; }, panel: (on) => { panel.hidden = !on; ui.style.display = on ? "" : "none"; showMarks = on; } };
  host.__court = api;
  return api;
}
