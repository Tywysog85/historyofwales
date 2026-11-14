/* Glyndyfrdwy: Owain Glyndŵr's house in the Dee valley, where on 16 September 1400 he was proclaimed Prince of Wales.
   Built on the shared court engine (tools/court3d.src.js); the words for each stop are in src/courts.py.
     npx esbuild court-glyndyfrdwy.src.js --bundle --minify --format=esm --target=es2020 --outfile=court-glyndyfrdwy.js
   What it rests on (see the page's "How we know"):
     - Coflein 300518 and Cadw's scheduling (SJ 12526 43136): Owain Glyndŵr's Mount, a motte 36 m across and 6.5 m high
       with a level top 12 m across, on a hillock above the river cliff of the Dee, a ditch about 1 m deep on its west
       and south-west sides towards the road, no bailey ever traced;
     - Coflein 306829, the Gatehouse record and Cadw's scheduling (SJ 1275 4309): about 200 m to the east, a wet moat
       10-15 m wide, up to 22.5 m on the north-east where it still holds water, round a roughly triangular platform about
       40 m north-south by 14-40 m east-west, on a terrace south of the Dee, its south side along the scarp of an
       east-west terrace; held to be the site of Owain's house, burned in 1403; Cadw's plaque at the mound: the manor
       was probably the moated site, defended by a water-filled moat, a palisade and a gate;
     - Prince Henry's letter of 15 May 1403: after Sycharth he went to "his other place of Glyndyfrdwy" and burned "a
       fine lodge in his park" and all the country round;
     - the land: real heights of the valley (tools/bake_court.py), the Dee winding on the flat floor below the terrace.
   Imagined: the buildings on the platform (drawn after Sycharth's timber-framed hall and lofts), the gate, the
   bridge, the bounds of the park, the course of the Dee in its meadows (drawn from the shape of the land), the
   houses of the tenants, the people and the beasts. x is east and z is south, in metres. */
import { run, landHeights, smooth } from "./court3d.src.js";
import { LAND } from "./court-glyndyfrdwy-land.js";

const B = landHeights(LAND);
const bumpC = (v, c, w) => { const k = Math.max(-1, Math.min(1, (v - c) / w)); return .5 * (1 + Math.cos(Math.PI * k)); };
function lineDist(Ln, x, z) {
  let best = 1e9;
  for (let i = 0; i < Ln.length - 1; i++) {
    const [x1, z1] = Ln[i], [x2, z2] = Ln[i + 1], vx = x2 - x1, vz = z2 - z1, k = Math.max(0, Math.min(1, ((x - x1) * vx + (z - z1) * vz) / (vx * vx + vz * vz)));
    best = Math.min(best, Math.hypot(x - x1 - vx * k, z - z1 - vz * k));
  }
  return best;
}

// ----- the mound: 36 m across, 6.5 m high, a level top 12 m across; a shallow ditch on the west and south-west -----
const MC = { x: -112, z: -21, r: 18, top: 6, h: 6.5 };
const ML = B(MC.x, MC.z) - .4;
const MTOP = ML + MC.h;
function moundH(x, z) {
  const d = Math.hypot(x - MC.x, z - MC.z);
  if (d > MC.r + 7) return -1e9;
  const k = Math.max(0, Math.min(1, (d - MC.top) / (MC.r - MC.top)));
  return ML + MC.h * (1 - (.75 * k + .25 * k * k * (3 - 2 * k))) - .35 * smooth(0, MC.top, d) * 0;
}
const SW = [-.92, .38];   // the ditch faces west, a little to the south, towards the road

// ----- the moated platform, held to be the site of Owain's house: local frame about MP -----
const MP = { x: 112, z: 21 };
const POLY = [[-20, 18], [20, 18], [7, -22], [-7, -22]];   // the south side straight along the terrace, narrowing northwards
function sdPoly(px, pz) {
  let d = 1e9, sgn = 0, inside = true;
  for (let i = 0; i < POLY.length; i++) {
    const [ax, az] = POLY[i], [bx, bz] = POLY[(i + 1) % POLY.length], ex = bx - ax, ez = bz - az, wx = px - ax, wz = pz - az;
    const t = Math.max(0, Math.min(1, (wx * ex + wz * ez) / (ex * ex + ez * ez)));
    d = Math.min(d, Math.hypot(wx - ex * t, wz - ez * t));
    const c = ex * wz - ez * wx; if (sgn === 0) sgn = Math.sign(c); else if (Math.sign(c) !== sgn) inside = false;
  }
  return inside ? -d : d;
}
const sdP = (x, z) => sdPoly(x - MP.x, z - MP.z);
const PL = B(MP.x, MP.z) + .3;     // the platform, levelled
const WL = PL - 1.25;              // the water in the moat
// the moat is 10-15 m wide, widening to about 22 m on the north-east, where it still holds water
function moatW(x, z) { const lx = x - MP.x, lz = z - MP.z, L = Math.hypot(lx, lz) || 1; return 12 + 9 * smooth(.35, .85, (lx * .71 - lz * .71) / L); }
const GATE = { x: MP.x, z: MP.z + 18 };   // the gate in the middle of the south side, a bridge over the moat to the road
const BR = { z0: MP.z + 16.5, z1: MP.z + 31.5, w: 1.5, y0: 0, y1: 0, set: false };   // its far end is fitted to the bank in build()
const onBridge = (x, z) => Math.abs(x - MP.x) < BR.w && z > BR.z0 && z < BR.z1;
const bridgeY = (z) => BR.y0 + (BR.y1 - BR.y0) * Math.min(1, Math.max(0, (z - BR.z0) / (BR.z1 - BR.z0)));

// ----- the Dee, winding on the valley floor (its course drawn from the shape of the land) -----
const RIVER = [[-2100, -90], [-1600, -110], [-1300, -260], [-1050, -480], [-800, -540], [-550, -440], [-300, -320], [-120, -195], [60, -150], [250, -122], [500, -90], [800, -30], [1100, 10], [1400, 60], [1700, 150], [2100, 150]];
const riverD = (x, z) => lineDist(RIVER, x, z);
const FORD = [205, -121];
const fordK = (x, z) => 1 - smooth(4, 12, Math.hypot(x - FORD[0], Math.max(0, Math.abs(z - FORD[1]) - 16)));   // 1 along the ford, where the bed is shallow
// the road along the valley, on the terrace above the river: the old way from Corwen to Llangollen, now the A5
const ROAD = [[-2050, 110], [-1600, 60], [-1200, 0], [-900, -90], [-600, -160], [-300, -95], [-200, -25], [-112, 25], [0, 52], [112, 74], [220, 118], [300, 160], [500, 200], [700, 215], [1000, 260], [1300, 285], [1700, 300], [2050, 260]];
// tracks: from the road down to the gate of the house; from the house to the ford and north over the hills towards Ruthin
const TRACKS = [
  [[GATE.x, BR.z1], [GATE.x, BR.z1 + 8], [GATE.x - 4, 74]],
  [[GATE.x - 28, MP.z - 6], [150, -60], [FORD[0], FORD[1] + 10]],
  [[FORD[0], FORD[1] - 10], [230, -260], [262, -420], [300, -640], [340, -900], [380, -1300], [420, -2000]],
  [[-40, 40], [-60, 0], [-88, -10]],
];
const roadD = (x, z) => lineDist(ROAD, x, z);
const trackD = (x, z) => Math.min(...TRACKS.map((Ln) => lineDist(Ln, x, z)));
// the park: the wooded slope south of the road, inside its pale (its bounds are imagined)
const PARK = [[-70, 118], [120, 128], [260, 190], [480, 260], [720, 300], [860, 470], [700, 720], [300, 760], [-80, 690], [-260, 470], [-230, 230], [-70, 118]];
const paleD = (x, z) => lineDist(PARK, x, z);
function inPark(x, z) { let c = false; for (let i = 0, j = PARK.length - 2; i < PARK.length - 1; j = i++) { const [xi, zi] = PARK[i], [xj, zj] = PARK[j]; if ((zi > z) !== (zj > z) && x < (xj - xi) * (z - zi) / (zj - zi) + xi) c = !c; } return c; }

function shape(x, z, b) {
  let h = b;
  // the mound, and the ditch on its west and south-west
  const md = Math.hypot(x - MC.x, z - MC.z);
  if (md < MC.r + 8) {
    h = Math.max(h, moundH(x, z));
    const face = ((x - MC.x) * SW[0] + (z - MC.z) * SW[1]) / (md || 1);
    h -= 1.0 * bumpC(md, MC.r + 2.6, 2.8) * smooth(.05, .6, face);
  }
  // the moated platform: levelled; the moat round it; a bank outside the moat that holds the water in
  const d = sdP(x, z);
  if (d < 40) {
    const w = moatW(x, z);
    if (d < 0) h = PL + .25 * smooth(-3, 0, d);
    else if (d < w) { const k = Math.min(smooth(0, 2.4, d), 1 - smooth(w - 2.6, w, d)); h = PL - 2.5 * k + .25 * (1 - smooth(0, 1, d)); }
    else { const bank = PL - .25 + .2 * bumpC(d, w + 2, 2.5), k = smooth(w + 3, w + 16, d); h = Math.max(b, bank * (1 - k) + b * k); if (b > bank) h = b; }
  }
  // the river in its bed
  const rd = riverD(x, z);
  h -= 1.8 * (1 - smooth(9, 22, rd)) * (1 - .75 * fordK(x, z));   // shallow at the ford, so riders wade only to the fetlock
  // the road and the tracks: worn a little into the ground
  const rr = roadD(x, z); if (rr < 4) h -= .15 * (1 - rr / 4);
  // the park pale: a bank and a ditch outside it
  const pd = paleD(x, z); if (pd < 4) h += (inPark(x, z) ? .5 : -.4) * (1 - pd / 4);
  return h;
}

// buildings on the platform, in its local frame (x east, z south of MP)
const HALL = { x0: -7.5, x1: 7.5, z0: 2.4, z1: 9.6, h: 4.0 };
const WING = { x0: -12.8, x1: -7.5, z0: .6, z1: 11.4 };
const KIT = { x: 3.2, z: -8, w: 6.2, d: 4.4 };
const STB = { x: -2.6, z: -14.6, w: 5.2, d: 3.4 };
const loc = (x, z) => [x - MP.x, z - MP.z];
const inRect = (lx, lz, R0, p = 0) => lx > R0.x0 + p && lx < R0.x1 - p && lz > R0.z0 + p && lz < R0.z1 - p;

function floor(x, z, ground) {
  if (onBridge(x, z)) return BR.set ? bridgeY(z) : PL + .38;
  const [lx, lz] = loc(x, z);
  if (inRect(lx, lz, HALL)) return lx < HALL.x0 + 2.2 ? PL + .3 : PL + .03;
  if (inRect(lx, lz, WING)) return PL + .06;
  return ground(x, z);
}
function blocked(x, z) {
  if (onBridge(x, z)) return false;
  const d = sdP(x, z), w = moatW(x, z);
  if (d > .8 && d < w - .8) return true;                      // the moat
  if (riverD(x, z) < 9) return Math.hypot(x - FORD[0], z - FORD[1]) > 7;   // the Dee, but for the ford
  return false;
}
function colour(x, z, y, c) {
  const C = c.constructor, d = sdP(x, z);
  if (d < -1.5) c.lerp(new C(0x8a7a5c), .4);                   // the trodden yard
  if (d > 0 && d < moatW(x, z)) c.lerp(new C(0x5f6a3e), .5);   // the moat's banks, rushes
  // the floodplain meadows, lush; the slopes of bracken turning in September; heather on the tops
  if (y < -14) c.lerp(new C(0x7d9a4a), .3);
  if (y > 45) c.lerp(new C(0x8f6a3a), Math.min(.55, (y - 45) / 60));
  if (y > 180) c.lerp(new C(0x6d5a4a), Math.min(.4, (y - 180) / 120));
  if (inPark(x, z)) c.lerp(new C(0x4f6534), .25);
  const md = Math.hypot(x - MC.x, z - MC.z); if (md < MC.r) c.lerp(new C(0x7a8a48), .2);
  const rd = Math.min(roadD(x, z) / 3.2, trackD(x, z) / 2.2); if (rd < 1) c.lerp(new C(0x8f7b58), .72 * (1 - rd));
  if (riverD(x, z) < 14) c.lerp(new C(0x8a8468), .45);         // gravel at the water's edge
}

// stops: where you stand [x, z] and where you look [x, y, z]
const STOPS = {
  arrive: [[5, 58], [MP.x, PL + 2.5, MP.z], 40],
  mound: [[-80, 6], [MC.x, MTOP + 1, MC.z], 56],
  top: [[MC.x + 3.5, MC.z - 1], [600, -10, -60], 50],
  moat: [[MP.x - 36, MP.z - 22], [MP.x, PL + 2.5, MP.z - 2], 56],
  gate: [[GATE.x - 1, BR.z1 + 7], [GATE.x, PL + 2.4, MP.z + 10], 58],
  hall: [[MP.x + 6.2, MP.z + 6.2], [MP.x - 7, PL + 1.6, MP.z + 6], 62],
  proclaim: [[MP.x - 66, MP.z + 26], [MP.x - 68, PL + 1.2, MP.z + 8], 54],
  ruthin: [[FORD[0] - 9, FORD[1] + 17], [230, 30, -600], 52],
  dee: [[-40, -150], [-600, -16, -460], 46],
  park: [[300, 330], [MP.x, PL + 1, MP.z], 44],
  fire: [[MP.x + 52, MP.z - 40], [MP.x, PL + 3, MP.z], 52],
  today: [[MC.x + 34, MC.z + 44], [MC.x, MTOP - 1.5, MC.z], 50],
};
const START = { x: -40, z: 46, yaw: -Math.PI / 2 + .2 };

// ---------- the buildings ----------
function build(K) {
  const { THREE, scene, M, R, tex, hanging, add, limb, ball, mtxF, person, horse, hound, sheep, cow, goose, DYE, block, bblock, cyl, wallLine, framed, framedBox, logWall, table, bench, roof, trees, fire, smoke, posts, anim, ground } = K;
  const G = (x, z) => ground(x, z);
  const CS = { stud: .5 };
  const X = (lx) => MP.x + lx, Z = (lz) => MP.z + lz;

  // ----- the palisade round the platform, on its edge, with the gate in the south side -----
  {
    const inset = 1.0, P = POLY.map(([a, b]) => { const L = Math.hypot(a, b) || 1; return [a - a / L * inset * 1.4, b - b / L * inset]; });
    for (let i = 0; i < P.length; i++) {
      const [a1, b1] = P[i], [a2, b2] = P[(i + 1) % P.length], gaps = [];
      if (i === 0) gaps.push([Math.abs(0 - a1), 3.4]);
      logWall(X(a1), Z(b1), X(a2), Z(b2), 3.0, (x, z) => G(x, z), gaps, 1);
    }
    // the gate: two great posts, a beam, a little roof, and the leaves standing open
    const gz = Z(P[0][1]);
    [-1, 1].forEach((k) => { block(.42, 4.3, .42, M.oak, GATE.x + k * 1.85, PL + 1.9, gz); const lf = block(1.6, 2.9, .1, M.boards, GATE.x + k * 2.45, PL + 1.45, gz - .85, k * 1.35); lf.castShadow = true; });
    block(4.4, .38, .45, M.oak, GATE.x, PL + 3.9, gz);
    roof(GATE.x, gz, 4.8, 2.0, PL + 4.1, .9, M.slate, 0, .3, M.oak, .2);
  }
  // ----- the bridge over the moat: from the gate to the top of the outer bank, its deck on trestles in the water -----
  {
    let ze = MP.z + 18 + 4; while (ze < MP.z + 40 && G(MP.x, ze) < WL + .45) ze += .25;   // where the far bank comes out of the water
    BR.z1 = ze + 1.4; BR.y0 = PL + .38; BR.y1 = Math.max(G(MP.x - 1.2, BR.z1), G(MP.x + 1.2, BR.z1)) + .14; BR.set = true;
    const L = BR.z1 - BR.z0, rise = BR.y1 - BR.y0, run = Math.hypot(L, rise), rx = -Math.atan2(rise, L), zm = (BR.z0 + BR.z1) / 2, ym = (BR.y0 + BR.y1) / 2;
    block(BR.w * 2, .18, run, M.boards, MP.x, ym - .09, zm).rotation.x = rx;
    [-1, 1].forEach((s) => block(.24, .2, run, M.oak, MP.x + s * (BR.w - .12), ym - .26, zm).rotation.x = rx);   // the two beams under the deck
    // trestles standing in the moat, and rail posts on each side, the rail running from the gate to the far end
    const n = Math.max(2, Math.round(L / 3));
    for (let i = 0; i <= n; i++) {
      const z = BR.z0 + .25 + (L - .5) * i / n, y = bridgeY(z);
      [-1, 1].forEach((s) => {
        const x = MP.x + s * (BR.w - .12), gy = G(x, z);
        if (i > 0 && i < n && y - gy > .3) { cyl(.13, .15, y - gy + .6, M.oak, x, (y + gy) / 2 - .3, z, 7); }
        cyl(.065, .065, 1.12, M.oak, x, y + .56, z, 6);
      });
    }
    [-1, 1].forEach((s) => block(.1, .1, run - .3, M.oak, MP.x + s * (BR.w - .12), ym + 1.08, zm).rotation.x = rx);
  }
  // ----- the water of the moat -----
  {
    const Pp = [], I = []; let k = 0;
    for (let lx = -45; lx < 45; lx += 1.5) for (let lz = -50; lz < 45; lz += 1.5) {
      const cx = X(lx + .75), cz = Z(lz + .75), d = sdP(cx, cz); if (d < -1 || d > moatW(cx, cz) + .5) continue;
      Pp.push(X(lx), WL, Z(lz), X(lx + 1.5), WL, Z(lz), X(lx), WL, Z(lz + 1.5), X(lx + 1.5), WL, Z(lz + 1.5)); I.push(k, k + 2, k + 1, k + 1, k + 2, k + 3); k += 4;
    }
    const g = new THREE.BufferGeometry(); g.setAttribute("position", new THREE.Float32BufferAttribute(Pp, 3)); g.setIndex(I); g.computeVertexNormals();
    const wm = M.water.clone(); wm.color.set(0x4f6a62); const m = new THREE.Mesh(g, wm); m.receiveShadow = true; scene.add(m);
    // reeds in the shallows
    for (let i = 0; i < 260; i++) { const a = R() * 6.283, r = 24 + R() * 18, x = MP.x + Math.cos(a) * r, z = MP.z + Math.sin(a) * r, d = sdP(x, z), w = moatW(x, z); if (!(d > .4 && d < 2.2) && !(d > w - 2.2 && d < w - .3)) continue; if (onBridge(x, z) || Math.abs(x - MP.x) < 3) continue; bblock(.04, .9 + R() * .5, .04, M.oak, x, WL + .45, z, R() * 3, (R() - .5) * .3); }
  }

  // ----- Owain's house: a timber-framed hall with a two-storey chamber wing, as at Sycharth -----
  const y0 = PL;
  {
    const H = HALL, hz = Z((H.z0 + H.z1) / 2), HE = y0 + H.h, HR = 3.4, dep = H.z1 - H.z0;
    framed(X(H.x0), Z(H.z1), X(H.x1), Z(H.z1), H.h, y0, [[11.4, 1.3]], 2.3, CS);   // the south wall, the door at the lower (east) end, facing the gate
    framed(X(H.x0), Z(H.z0), X(H.x1), Z(H.z0), H.h, y0, [[11.4, 1.3]], 2.3, CS);   // the north wall, a door opposite: the screens passage
    framed(X(H.x1), Z(H.z0), X(H.x1), Z(H.z1), H.h, y0, [[dep / 2, 1.1]], 2.2, CS); // the east gable, a door to the kitchen way
    roof(X(0), hz, H.x1 - H.x0 + 1.0, dep, HE, HR, M.slate, 0, .7, M.daub, .3);
    // the couples: arch-braced trusses seen from below
    for (let x = H.x0 + 2.2; x < H.x1 - .5; x += 2.1) {
      const half = dep / 2, ang = Math.atan2(HR, half), len = Math.hypot(half, HR);
      [-1, 1].forEach((s) => { const rf = block(.22, .26, len, M.oak, X(x), HE + HR / 2 - .1, hz + s * half / 2); rf.rotation.set(s * ang, 0, 0); const br = block(.18, .2, 2.2, M.oak, X(x), HE - .25, hz + s * (half - .9)); br.rotation.set(-s * .85, 0, 0); });
      block(.22, .24, 2.6, M.oak, X(x), HE + HR * .58, hz); block(.24, .3, dep, M.oak, X(x), HE - .05, hz);
    }
    // the floor of rushes, the dais at the upper (west) end, the high table, a hanging behind
    const fl = new THREE.Mesh(new THREE.PlaneGeometry(H.x1 - H.x0, dep), M.floor); fl.rotation.x = -Math.PI / 2; fl.position.set(X(0), y0 + .02, hz); fl.receiveShadow = true; scene.add(fl);
    block(2.2, .3, dep - .4, M.boards, X(H.x0 + 1.1), y0 + .15, hz);
    table(X(H.x0 + 1.35), hz, 4.6, .8, Math.PI / 2, y0 + .3);
    block(.9, .5, .7, M.oak, X(H.x0 + .55), y0 + .55, hz); block(.12, 1.6, .8, M.oak, X(H.x0 + .25), y0 + 1.1, hz); block(.4, .5, .7, M.red, X(H.x0 + .6), y0 + .85, hz);
    const hm = new THREE.MeshStandardMaterial({ map: hanging("#7a1a14", "#c89a2a", "#e8d9a0", "roundel"), roughness: .95, side: THREE.DoubleSide }); hm.map.repeat.set(2, 1.4);
    const hg = new THREE.Mesh(new THREE.PlaneGeometry(3.6, 2.2), hm); hg.rotation.y = Math.PI / 2; hg.position.set(X(H.x0) + .2, y0 + 2.3, hz); scene.add(hg);
    // the hearth in the middle of the floor, a louvre in the ridge
    const fx = X(1.2); block(2.0, .14, 1.6, M.stone, fx, y0 + .07, hz); fire(fx, y0 + .14, hz, .9, 24, 12, true); posts.push([fx, hz, 1.1]);
    block(1.1, .8, 1.1, M.slate, fx, HE + HR + .2, hz); smoke(fx, HE + HR + .6, hz, 6);
    // tables down the long walls, benches against the walls: clear of the hearth and the doors
    table(X(-2.4), Z(H.z1) - 1.25, 5.2, .75, 0, y0); bench(X(-2.4), Z(H.z1) - .55, 5.0, 0, y0);
    table(X(-2.4), Z(H.z0) + 1.25, 5.2, .75, 0, y0); bench(X(-2.4), Z(H.z0) + .55, 5.0, 0, y0);
    for (let i = 0; i < 6; i++) { const c = cyl(.05, .04, .14, M.gold, X(H.x0 + 1.35), y0 + 1.2, hz - 1.8 + i * .72); c.castShadow = false; }
    // windows of glass in the south wall
    [-4.6, 1.4].forEach((wx) => { block(1.1, 1.1, .06, M.glass, X(wx), y0 + 2.5, Z(H.z1) + .17); block(1.2, .1, .1, M.oak, X(wx), y0 + 1.9, Z(H.z1) + .2); block(1.2, .1, .1, M.oak, X(wx), y0 + 3.1, Z(H.z1) + .2); [-.55, 0, .55].forEach((o) => block(.08, 1.2, .1, M.oak, X(wx + o), y0 + 2.5, Z(H.z1) + .2)); });
    [[X(H.x0 + 1.3), hz - 2], [X(H.x0 + 1.3), hz + 2]].forEach(([x, z]) => { const L = new THREE.PointLight(0xffb36b, 3.4, 8, 1.6); L.position.set(x, y0 + 1.8, z); scene.add(L); });
  }
  // the chamber wing at the upper end: two storeys, the upper jettied out over the lower, glass in the gable
  {
    const Wg = WING, cx = X((Wg.x0 + Wg.x1) / 2), cz = Z((Wg.z0 + Wg.z1) / 2), w = Wg.x1 - Wg.x0, d = Wg.z1 - Wg.z0;
    framed(X(Wg.x0), Z(Wg.z0), X(Wg.x0), Z(Wg.z1), 3, y0, [], 2.1, CS);
    framed(X(Wg.x0), Z(Wg.z0), X(Wg.x1), Z(Wg.z0), 3, y0, [], 2.1, CS);
    framed(X(Wg.x0), Z(Wg.z1), X(Wg.x1), Z(Wg.z1), 3, y0, [[w / 2, 1.2]], 2.1, CS);
    framed(X(Wg.x1), Z(Wg.z0), X(Wg.x1), Z(HALL.z0), 3, y0, [], 2.1, CS); framed(X(Wg.x1), Z(HALL.z1), X(Wg.x1), Z(Wg.z1), 3, y0, [], 2.1, CS);
    framed(X(Wg.x1), Z(HALL.z0), X(Wg.x1), Z(HALL.z1), 3, y0 + .3, [[(HALL.z1 - HALL.z0) / 2 + 1.6, 1.0]], 2.0, CS);   // behind the dais, a door to the chamber
    framedBox(cx, cz, w + .8, d + .8, 2.75, y0 + 3.16, 0, { stud: .5, mid: false });
    block(w + .9, .22, d + .9, M.oak, cx, y0 + 3.05, cz);
    bblock(w - .2, .04, d - .2, M.boards, cx, y0 + 2.92, cz);
    for (let jz = Z(Wg.z0) + .6; jz < Z(Wg.z1) - .3; jz += .9) bblock(w - .2, .16, .14, M.oak, cx, y0 + 2.82, jz);
    roof(cx, cz, d + .8, w + .8, y0 + 5.9, 3.1, M.slate, Math.PI / 2, .45, M.daub, .3);
    [[X(Wg.x0) - .17, y0 + 1.5, Z(Wg.z0 + 2.4)], [X(Wg.x0) - .17, y0 + 1.5, Z(Wg.z1 - 2.4)], [X(Wg.x0) - .57, y0 + 4.4, cz]].forEach(([wx, wy, wz]) => {
      block(.06, .9, 1.1, M.glass, wx, wy, wz); [-.55, 0, .55].forEach((o) => block(.1, .95, .08, M.oak, wx - .03, wy, wz + o)); block(.12, .1, 1.2, M.oak, wx - .03, wy - .5, wz); block(.12, .1, 1.2, M.oak, wx - .03, wy + .5, wz); });
    // inside: a bed with a red cover, a chest, a fire in a stone hood against the west wall with its chimney
    block(1.6, .45, 2.0, M.oak, cx + .6, y0 + .25, Z(Wg.z0 + 1.6)); block(1.5, .18, 1.9, M.red, cx + .6, y0 + .55, Z(Wg.z0 + 1.6)); block(1, .55, .55, M.wood, cx + 1.2, y0 + .3, Z(Wg.z1 - 1.2));
    block(1.1, 9.6, 1.6, M.stone, X(Wg.x0) - .55, y0 + 4.8, Z(Wg.z0 + 6)); smoke(X(Wg.x0) - .55, y0 + 9.8, Z(Wg.z0 + 6), 4);
    fire(X(Wg.x0) + .3, y0 + .05, Z(Wg.z0 + 6), .45, 7, 6); posts.push([X(Wg.x0) + .3, Z(Wg.z0 + 6), .6]);
    const L = new THREE.PointLight(0xffc27a, 1.6, 7, 1.6); L.position.set(cx, y0 + 2.1, cz); scene.add(L);
  }
  // the kitchen, apart from the hall for fear of fire; the stable by the north palisade; a well
  const shed = (S0, h, gaps, mat) => {
    const cx = X(S0.x), cz = Z(S0.z);
    framedBox(cx, cz, S0.w, S0.d, h, y0, 0, { gaps, lintel: 2.0, stud: .7 });
    roof(cx, cz, S0.w, S0.d, y0 + h, Math.min(2.8, S0.d * .6), mat || M.thatch, 0, .6, M.daub, .3);
  };
  shed(KIT, 2.7, [[], [], [[KIT.w / 2, 1.3]], []]);
  { const fx = X(KIT.x + 1.6), fz = Z(KIT.z); fire(fx, y0 + .05, fz, .7, 10, 8); smoke(fx, y0 + 5.4, fz, 5); for (let i = 0; i < 3; i++) cyl(.3, .3, .8, M.wood, X(KIT.x - 4.4 + i * .9), y0 + .4, Z(KIT.z + 1.4), 10); }
  shed(STB, 2.5, [[], [], [[1.6, 1.8], [3.8, 1.8]], []]);
  { const wx = X(-5), wz = Z(-3.5), g = new THREE.CylinderGeometry(1, 1, 1, 16, 1, true), m = new THREE.Mesh(g, M.stone); m.material = M.stone.clone(); m.material.side = THREE.DoubleSide; m.position.set(wx, y0 + .3, wz); m.castShadow = true; scene.add(m); posts.push([wx, wz, 1.05]);
    [-1, 1].forEach((k) => bblock(.14, 1.6, .14, M.oak, wx + k * .85, y0 + 1.0, wz, 0)); bblock(1.9, .14, .14, M.oak, wx, y0 + 1.8, wz, 0); }

  // ----- the tenants' houses along the road, east and west -----
  const HOUSES = [];
  { const put = (Ln, every, off, from, to) => { for (let i = 0; i < Ln.length - 1; i++) { const [x1, z1] = Ln[i], [x2, z2] = Ln[i + 1], L = Math.hypot(x2 - x1, z2 - z1), ux = (x2 - x1) / L, uz = (z2 - z1) / L;
      for (let d = every / 2; d < L; d += every) { const x = x1 + ux * d, z = z1 + uz * d; if (x < from || x > to) continue; [-1, 1].forEach((k) => { if (R() < .45) return; HOUSES.push([x - uz * off * k, z + ux * off * k, -Math.atan2(uz, ux)]); }); } } };
    put(ROAD, 34, 13, 260, 1300); put(ROAD, 40, 13, -1300, -420); }
  const SIGHT = ["arrive", "top", "proclaim", "park", "dee", "ruthin", "today", "fire", "mound", "moat"].map((k) => { const [[sx, sz], [lx, , lz]] = STOPS[k]; const L = Math.hypot(lx - sx, lz - sz), f = Math.min(1, 700 / L); return [[sx, sz], [sx + (lx - sx) * f, sz + (lz - sz) * f]]; });
  const sightClear = (x, z, m) => SIGHT.every((Ln) => lineDist(Ln, x, z) > m) && Object.values(STOPS).every(([[sx, sz]]) => Math.hypot(x - sx, z - sz) > 14);
  const free = (x, z) => sdP(x, z) > 40 && Math.hypot(x - MC.x, z - MC.z) > 32 && roadD(x, z) > 7 && trackD(x, z) > 5 && riverD(x, z) > 18;
  HOUSES.filter(([x, z]) => free(x, z) && sightClear(x, z, 12) && paleD(x, z) > 8).forEach(([x, z, a]) => {
    const gy = G(x, z), w = 7 + R() * 3;
    block(w, 2.2, 4.6, M.daub, x, gy + .9, z, a);
    for (let k = -1; k <= 1; k += 2) bblock(.22, 2.0, .22, M.oak, x + Math.cos(a) * k * w / 2, gy + 1.0, z - Math.sin(a) * k * w / 2, a);
    roof(x, z, w, 4.6, gy + 1.9, 2.5, M.thatch, a, .5, M.daub, .4);
    bblock(.9, 1.6, .1, M.darkwood, x + Math.sin(a) * 2.32, gy + .8, z + Math.cos(a) * 2.32, a);
    posts.push([x, z, 3.3]);
    if (!K.small && R() < .5) smoke(x, gy + 4.6, z, 3);
  });

  // ----- the river Dee -----
  {
    const Pp = [], I = []; let k = 0;
    for (let i = 0; i < RIVER.length - 1; i++) {
      const [x1, z1] = RIVER[i], [x2, z2] = RIVER[i + 1], L = Math.hypot(x2 - x1, z2 - z1), ux = (x2 - x1) / L, uz = (z2 - z1) / L, n = Math.ceil(L / 8);
      for (let j = 0; j < n; j++) {
        const x = x1 + ux * L * j / n, z = z1 + uz * L * j / n, wdt = 11, y = Math.max(G(x, z), G(x - uz * 4, z + ux * 4), G(x + uz * 4, z - ux * 4)) + .7 - .5 * fordK(x, z);
        Pp.push(x + uz * wdt, y, z - ux * wdt, x - uz * wdt, y, z + ux * wdt);
        if (k) { const a = (k - 1) * 2; I.push(a, a + 1, a + 2, a + 1, a + 3, a + 2); } k++;
      }
    }
    const rg = new THREE.BufferGeometry(); rg.setAttribute("position", new THREE.Float32BufferAttribute(Pp, 3)); rg.setIndex(I); rg.computeVertexNormals();
    const wm = new THREE.Mesh(rg, M.water); wm.material.polygonOffset = true; wm.material.polygonOffsetFactor = -2; scene.add(wm);
    // stones of the ford
    for (let i = 0; i < 9; i++) { const x = FORD[0] + (R() - .5) * 3, z = FORD[1] - 10 + i * 2.4; const st = cyl(.5, .6, .5, M.stone, x, G(x, z) + .16, z, 7); st.castShadow = true; }
  }
  // ----- the park pale: a fence of cleft oak on the bank -----
  for (let i = 0; i < PARK.length - 1; i++) {
    const [x1, z1] = PARK[i], [x2, z2] = PARK[i + 1], L = Math.hypot(x2 - x1, z2 - z1), ux = (x2 - x1) / L, uz = (z2 - z1) / L, ry = -Math.atan2(uz, ux);
    for (let d = 0; d < L; d += 2.4) { const x = x1 + ux * d, z = z1 + uz * d, gy = G(x, z); bblock(.14, 1.9, .14, M.oak, x, gy + .8, z, ry); [.7, 1.4].forEach((hh) => bblock(2.5, .1, .07, M.oak, x + ux * 1.2, gy + hh, z + uz * 1.2, ry)); }
  }
  // ----- beyond the surveyed land: the valley going on, east and west, the hills going on north and south -----
  {
    const half = LAND.size / 2, S3 = 16000, n = 90, g = new THREE.PlaneGeometry(S3, S3, n, n); g.rotateX(-Math.PI / 2);
    const p = g.attributes.position, col = [], c = new THREE.Color(), grass = new THREE.Color(0x6a7f42), brown = new THREE.Color(0x7c6644);
    for (let i = 0; i < p.count; i++) {
      const x = p.getX(i), z = p.getZ(i); let y;
      if (Math.abs(x) < half - 1 && Math.abs(z) < half - 1) y = -60;
      else { const cx = Math.max(-half, Math.min(half, x)), cz = Math.max(-half, Math.min(half, z)), e = G(cx, cz), d = Math.hypot(x - cx, z - cz), hill = Math.abs(z) > half - 1 ? 1 : .35;
        y = e + 60 * hill * smooth(0, 2500, d) * (1 + .5 * Math.sin(x * .0009 + 1.3)) + 30 * Math.sin(x * .0011 + 1) * Math.sin(z * .0013 + .4) * smooth(0, 900, d); }
      p.setY(i, y); c.copy(grass).lerp(brown, Math.min(.6, Math.max(0, (y - 60) / 300))); col.push(c.r, c.g, c.b);
    }
    g.setAttribute("color", new THREE.Float32BufferAttribute(col, 3)); g.computeVertexNormals();
    scene.add(new THREE.Mesh(g, new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 1 })));
  }

  // ----- trees: the valley is wooded, oak on the slopes, alder and willow by the Dee; the park has its old oaks -----
  const TR = [];
  const okT = (x, z) => free(x, z) && sightClear(x, z, 9) && paleD(x, z) > 4 && HOUSES.every(([hx, hz]) => Math.hypot(x - hx, z - hz) > 7);
  const slope = (x, z) => Math.abs(G(x + 8, z) - G(x - 8, z)) + Math.abs(G(x, z + 8) - G(x, z - 8));
  // woods on the steep slopes of the valley sides, thickest near the house
  for (let c = 0; c < 400 && TR.length < 2600; c++) {
    const r0 = 150 + Math.pow(R(), 1.4) * 1700, a0 = R() * 6.283, cx = MP.x + Math.cos(a0) * r0, cz = MP.z + Math.sin(a0) * r0 * .85;
    if (Math.abs(cx) > 1950 || Math.abs(cz) > 1950 || slope(cx, cz) < 3.5 || G(cx, cz) > 260) continue;
    const n = 30 + R() * 40, rad = 40 + R() * 45;
    for (let i = 0; i < n; i++) { const x = cx + (R() - .5) * rad * 2, z = cz + (R() - .5) * rad * 2; if (!okT(x, z) || inPark(x, z)) continue; TR.push([x, z, 9 + R() * 7, 3.0 + R() * 2.2]); }
  }
  // oaks along the road, single trees in the fields
  for (let i = 0; i < ROAD.length - 1; i++) { const [x1, z1] = ROAD[i], [x2, z2] = ROAD[i + 1], L = Math.hypot(x2 - x1, z2 - z1); for (let d = 0; d < L; d += 22 + R() * 30) { const k = d / L, sd = R() < .5 ? -1 : 1, x = x1 + (x2 - x1) * k - (z2 - z1) / L * 9 * sd, z = z1 + (z2 - z1) * k + (x2 - x1) / L * 9 * sd; if (okT(x, z) && R() < .7) TR.push([x, z, 10 + R() * 6, 3.4 + R() * 2]); } }
  for (let i = 0; i < 900; i++) { const x = -1900 + R() * 3800, z = -1900 + R() * 3800; if (!okT(x, z) || G(x, z) > 40 || R() < .4) continue; TR.push([x, z, 9 + R() * 6, 3.2 + R() * 2]); }
  // the park: old oaks spread wide, room for the deer between them
  for (let i = 0; i < 700; i++) { const x = -260 + R() * 1120, z = 110 + R() * 660; if (!inPark(x, z) || !okT(x, z) || R() < .55) continue; TR.push([x, z, 12 + R() * 6, 4.6 + R() * 2.4]); }
  for (let i = 0; i < 400; i++) { const s = Math.floor(R() * (RIVER.length - 1)), [x1, z1] = RIVER[s], [x2, z2] = RIVER[s + 1], k = R(), side = R() < .5 ? -1 : 1, L = Math.hypot(x2 - x1, z2 - z1), off = 15 + R() * 8;
    const x = x1 + (x2 - x1) * k - (z2 - z1) / L * off * side, z = z1 + (z2 - z1) * k + (x2 - x1) / L * off * side; if (!okT(x, z) || riverD(x, z) < 13) continue; TR.push([x, z, 7 + R() * 4, 2.6 + R() * 1.4]); }
  trees(TR);

  // ----- the banner of the four lions, gold and red, which Owain bore as Prince of Wales: quarterly, four lions rampant counterchanged -----
  // a lion rampant facing left (to dexter), in a box about 100 wide and 120 high centred on 0,0; y runs down
  function lionRampant(c, cx, cy, k, fg, bg) {
    c.save(); c.translate(cx + 2 * k, cy - 2 * k); c.scale(k, k); c.fillStyle = fg; c.strokeStyle = fg; c.lineCap = "round"; c.lineJoin = "round";
    const leg = (pts, w0, w1) => { for (let i = 0; i < pts.length - 1; i++) { const t = i / (pts.length - 1); c.lineWidth = w0 + (w1 - w0) * t; c.beginPath(); c.moveTo(...pts[i]); c.lineTo(...pts[i + 1]); c.stroke(); } };
    const claws = (x, y, a) => { c.lineWidth = 1.6; for (let i = -1; i <= 1; i++) { const b = a + i * .45; c.beginPath(); c.moveTo(x, y); c.quadraticCurveTo(x + Math.cos(b) * 6, y + Math.sin(b) * 6, x + Math.cos(b + .5) * 8, y + Math.sin(b + .5) * 8); c.stroke(); } };
    // tail: up behind the back in an S, with a tuft
    c.lineWidth = 4; c.beginPath(); c.moveTo(24, 22); c.bezierCurveTo(48, 20, 46, -2, 34, -10); c.bezierCurveTo(24, -18, 30, -36, 40, -40); c.stroke();
    c.beginPath(); c.moveTo(38, -38); c.quadraticCurveTo(44, -52, 52, -50); c.quadraticCurveTo(46, -46, 50, -40); c.quadraticCurveTo(44, -42, 46, -34); c.closePath(); c.fill();
    // body: chest high on the left, haunch low on the right
    c.beginPath(); c.moveTo(-18, -30); c.bezierCurveTo(-28, -16, -18, 4, -6, 14); c.bezierCurveTo(0, 20, 6, 26, 14, 30); c.bezierCurveTo(26, 34, 32, 24, 28, 14);
    c.bezierCurveTo(24, 4, 16, -8, 10, -22); c.bezierCurveTo(6, -34, -4, -40, -18, -30); c.fill();
    // hind legs: the far one standing, the near one raised to strike
    leg([[16, 22], [12, 40], [22, 50], [12, 58]], 15, 6); claws(10, 58, Math.PI * .85);
    leg([[4, 18], [-12, 28], [-8, 40], [-22, 44]], 14, 6); claws(-23, 44, Math.PI * .95);
    // fore legs: both raised, the near one high
    leg([[-8, -24], [-26, -30], [-36, -46]], 10, 6); claws(-37, -47, -Math.PI * .7);
    leg([[-14, -12], [-32, -12], [-42, -22]], 9, 5.5); claws(-43, -23, -Math.PI * .8);
    // mane: locks of hair round the neck and head
    c.beginPath(); const mx = -12, my = -38;
    for (let i = 0; i <= 22; i++) { const a = -Math.PI * 1.05 + i / 22 * Math.PI * 1.75, r = i % 2 ? 15 : 23; c.lineTo(mx + Math.cos(a) * r, my + Math.sin(a) * r * 1.1); } c.closePath(); c.fill();
    // head in profile: skull, muzzle, jaws open, tongue, ear
    c.beginPath(); c.arc(-17, -44, 11.5, 0, 7); c.fill();
    c.beginPath(); c.moveTo(-20, -54); c.lineTo(-33, -51); c.quadraticCurveTo(-37, -47, -35, -42); c.lineTo(-24, -40); c.closePath(); c.fill();   // upper jaw
    c.beginPath(); c.moveTo(-23, -38); c.lineTo(-33, -36); c.quadraticCurveTo(-33, -31, -28, -30); c.lineTo(-18, -32); c.closePath(); c.fill();   // lower jaw
    c.beginPath(); c.moveTo(-12, -54); c.lineTo(-9, -62); c.lineTo(-4, -53); c.closePath(); c.fill();   // ear
    c.lineWidth = 2.4; c.beginPath(); c.moveTo(-32, -39); c.quadraticCurveTo(-39, -38, -42, -33); c.stroke();   // tongue
    c.fillStyle = bg; c.beginPath(); c.arc(-23, -47, 2.1, 0, 7); c.fill();   // eye
    c.lineWidth = 1.2; c.strokeStyle = bg; c.beginPath(); c.moveTo(-12, -16); c.quadraticCurveTo(-6, -4, 2, 2); c.stroke();   // a line of the near shoulder
    c.restore();
  }
  const lionTex = tex(512, (c, s) => {
    const h = s / 2, cols = ["#d4a531", "#a8241c"];
    for (let q = 0; q < 4; q++) { const qx = q % 2, qy = q >> 1, bg = cols[(qx + qy) % 2], fg = cols[(qx + qy + 1) % 2]; c.fillStyle = bg; c.fillRect(qx * h, qy * h, h, h); lionRampant(c, qx * h + h / 2, qy * h + h / 2, h / 138, fg, bg); }
    for (let i = 0; i < 9000; i++) { c.fillStyle = `rgba(0,0,0,${Math.random() * .05})`; c.fillRect(Math.random() * s, Math.random() * s, 1, 2); }   // the weave of the cloth
  });
  function banner(x, y, z, ry, size = 1.5, hPole = 4.2) {
    cyl(.05, .06, hPole, M.oak, x, y + hPole / 2, z, 6);
    const g = new THREE.PlaneGeometry(size, size, 10, 6), m = new THREE.Mesh(g, new THREE.MeshStandardMaterial({ map: lionTex, roughness: .85, side: THREE.DoubleSide }));
    m.position.set(x, y + hPole - size / 2 - .1, z); m.rotation.y = ry; m.castShadow = true; scene.add(m);
    const p = g.attributes.position, base = Float32Array.from(p.array);
    g.translate(0, 0, 0); for (let i = 0; i < p.count; i++) p.setX(i, base[i * 3] + size / 2);
    const bx = Float32Array.from(p.array);
    anim.push((t) => { for (let i = 0; i < p.count; i++) { const u = bx[i * 3] / size; p.setZ(i, Math.sin(t * 3.1 + u * 5) * .14 * u + Math.sin(t * 1.7 + bx[i * 3 + 1] * 2) * .04 * u); } p.needsUpdate = true; });
  }

  // ----- the people, 16 September 1400 -----
  const face = (x, z, tx, tz) => Math.atan2(tx - x, tz - z);   // a person at x, z looking towards tx, tz
  // the gathering in the field below the house: Owain with his banner, his kin and friends before him
  const OW = [MP.x - 60, MP.z + 14];
  person(OW[0], OW[1], face(OW[0], OW[1], OW[0] - 18, OW[1] + 8), { tunic: DYE.madder, hose: DYE.black, cloak: 0x1f3a6a, beard: true, hair: 0x3d2a1b, free: true });
  { const bx = OW[0] + 1.6, bz = OW[1] - .8; person(bx, bz, face(bx, bz, OW[0] - 18, OW[1] + 8), { arms: "hold", tunic: DYE.woad, hose: DYE.black, cloak: DYE.madder, free: true }); banner(bx + .25, G(bx, bz), bz + .2, -.9, 1.6, 4.4); }
  for (let i = 0; i < 34; i++) {
    const a = -1.0 + R() * 1.9, r = 8 + R() * 13, x = OW[0] - Math.cos(a - .4) * r * 1.2, z = OW[1] + Math.sin(a - .4) * r * .9 + 2;
    if (Math.hypot(x - OW[0], z - OW[1]) < 5) continue;
    const kind = R();
    person(x, z, face(x, z, OW[0], OW[1]) + (R() - .5) * .3, { arms: kind < .3 ? "spear" : "down", tunic: [DYE.madder, DYE.woad, DYE.green, DYE.fawn, DYE.rust, DYE.brown, DYE.plum, DYE.grey][i % 8], hose: i % 3 ? DYE.black : DYE.brown, cloak: kind > .6 ? [DYE.woad, DYE.green, DYE.madder, DYE.brown][i % 4] : undefined, hood: kind > .85 ? DYE.fawn : undefined, beard: R() < .55, free: true });
  }
  // horses held behind the crowd: the men had ridden in from all round
  for (let i = 0; i < 7; i++) { const x = OW[0] - 34 - R() * 12, z = OW[1] - 16 + (R() - .5) * 14; horse(x, z, R() * 6.3, [0x6b3d22, 0x2b2420, 0xd8d0c4, 0x8a6a48][i % 4], true); }
  person(OW[0] - 33, OW[1] - 12, .4, { tunic: DYE.fawn, hose: DYE.brown, hood: DYE.green, free: true });
  // at the gate, a guard; in the yard, the cook and a maid; geese and hounds
  person(GATE.x + 2.3, Z(16.5), Math.PI, { arms: "spear", tunic: DYE.madder, hose: DYE.black, cloak: DYE.woad, beard: true });
  person(X(KIT.x - 1), Z(KIT.z + 3), .3, { arms: "work", tunic: DYE.brown, hose: DYE.grey, hood: DYE.fawn });
  person(X(-4), Z(-1.8), 2.4, { arms: "work", woman: true, tunic: DYE.rust, veil: 0xd9cfb8 });
  for (let i = 0; i < 6; i++) goose(X(6 + R() * 5), Z(-14 + R() * 4), R() * 6.3);
  hound(X(-1), Z(13), 1, 0x8f7454, true); hound(X(1.5), Z(13.5), -2, 0xd8cdb8);
  // in the hall: a steward at the high table, a woman laying the board, a harper by the dais
  { const hz = Z((HALL.z0 + HALL.z1) / 2);
    person(X(HALL.x0 + 1.9), hz + .4, -Math.PI / 2, { sit: .47, y: y0 + .3, tunic: DYE.plum, hose: DYE.black, cloak: DYE.green, beard: true, arms: "table" });
    person(X(-.8), Z(HALL.z0) + 2.0, Math.PI / 2, { arms: "work", woman: true, tunic: DYE.weld, veil: DYE.linen, y: y0 });
    const bx = X(HALL.x0 + 3.3), bz = hz - 2.3, ry = face(bx, bz, X(4), hz), fx = Math.sin(ry), fz = Math.cos(ry);
    person(bx, bz, ry, { arms: "hold", tunic: DYE.weld, hose: DYE.brown, beard: true, hair: 0x9a9184, y: y0 });
    const hx = bx + fx * .32, hz2 = bz + fz * .32;
    bblock(.05, .8, .05, M.oak, hx + Math.cos(ry) * .14, y0 + 1.0, hz2 - Math.sin(ry) * .14, ry, 0, .15); bblock(.05, .05, .42, M.oak, hx, y0 + 1.38, hz2, ry + Math.PI / 2, 0, .3); bblock(.09, .74, .12, M.darkwood, hx - Math.cos(ry) * .12, y0 + .98, hz2 + Math.sin(ry) * .12, ry, 0, -.2);
    hound(X(3.6), hz + 1.9, .4, 0x6a5440, true, y0); }
  // people going about: along the road, down to the ford, from the kitchen to the hall, over the bridge
  const { walker } = K;
  walker([[-200, -25], [-112, 25], [0, 52], [112, 74], [220, 118]], { tunic: DYE.brown, hose: DYE.grey, hood: DYE.fawn }, 1.0);
  walker([[-150, -20], [-60, 44], [40, 58]], { woman: true, tunic: DYE.weld, veil: DYE.linen }, .9);
  walker([[MP.x - 28, MP.z - 6], [MP.x - 44, MP.z - 30], [MP.x - 4, MP.z - 66], [150, -60], [FORD[0], FORD[1] + 12]], { tunic: DYE.green, hose: DYE.black, cloak: DYE.brown }, 1.2);
  walker([[X(3.4), Z(-5.4)], [X(3.9), Z(1.9)]], { woman: true, tunic: DYE.rust, veil: 0xd9cfb8 }, .8);
  walker([[GATE.x + .4, Z(13.5)], [GATE.x + .4, BR.z1 + 2], [GATE.x + 6, BR.z1 + 16]], { tunic: DYE.fawn, hose: DYE.brown, hood: DYE.green }, 1.0);
  // a watchman on the old mound
  person(MC.x - 2, MC.z + 1.5, -2.2, { arms: "spear", tunic: DYE.green, hose: DYE.brown, cloak: DYE.fawn, hood: DYE.brown });
  // riders setting out at the ford
  [[0, 0], [3, 7], [-3, 13]].forEach(([dx, dz], i) => { const x = FORD[0] + dx * .6, z = FORD[1] + 4 + dz; horse(x, z, Math.PI + .15, [0x2b2420, 0x6b3d22, 0x8a6a48][i], true); person(x + .9, z + .4, Math.PI + .15, { arms: i === 1 ? "spear" : "down", tunic: [DYE.madder, DYE.woad, DYE.green][i], hose: DYE.black, cloak: DYE.brown, free: true }); });
  // cattle in the meadows by the river, sheep on the hill, a herdsman
  for (let i = 0; i < 18; i++) { const x = -420 + R() * 260, z = -380 + R() * 140; if (riverD(x, z) < 16 || !sightClear(x, z, 4)) continue; cow(x, z, R() * 6.3); }
  for (let i = 0; i < 40; i++) { const a = R() * 6.3, r = Math.sqrt(R()) * 70; sheep(520 + Math.cos(a) * r * 1.4, -480 + Math.sin(a) * r, R() * 6.3, R()); }
  person(-360, -300, 1, { tunic: DYE.grey, hose: DYE.brown, cloak: DYE.fawn, hood: DYE.brown, free: true }); hound(-357, -298, .8, 0x2b2420);
  // the deer of the park
  function deer(x, z, ry, stag) {
    const B0 = mtxF(x, G(x, z), z, ry), c = new THREE.Color(stag ? 0x7a4c2c : 0x8a5a36), pale = new THREE.Color(0xd8c6a2), dk = new THREE.Color(0x2a221c), put = (g, m, t) => add(g, m, B0.clone(), true, t || c);
    const graze = R() < .45;
    put(ball(.3, 0, 1.02, 0, .82, .92, 1.75), M.coat); put(ball(.2, 0, 1.0, -.48, .9, .9, .55), M.coat, pale);
    const nk = graze ? [0, .5, .86] : [0, 1.55, .66];
    put(limb([0, 1.12, .42], nk, .12, .08), M.coat); put(ball(.09, nk[0], nk[1] + .02, nk[2] + .1, .75, .8, 1.6), M.coat);
    put(ball(.03, 0, nk[1] - .02, nk[2] + .25), M.coat, dk);
    for (const s of [-1, 1]) put(limb([s * .04, nk[1] + .08, nk[2] + .02], [s * .14, nk[1] + .2, nk[2] - .04], .03, .01, 4), M.coat);
    for (const [lx, lz] of [[-.11, .36], [.11, .36], [-.11, -.4], [.11, -.4]]) put(limb([lx, .9, lz], [lx, .02, lz + (lz < 0 ? -.03 : 0)], .045, .025, 5), M.coat);
    if (stag && !graze) for (const s of [-1, 1]) { const a = [s * .05, nk[1] + .1, nk[2]], b = [s * .22, nk[1] + .55, nk[2] - .18], e = [s * .3, nk[1] + .85, nk[2] - .05];
      put(limb(a, b, .025, .018, 5), M.coat, new THREE.Color(0xcbbd9d)); put(limb(b, e, .018, .008, 4), M.coat, new THREE.Color(0xcbbd9d));
      put(limb([s * .13, nk[1] + .3, nk[2] - .08], [s * .18, nk[1] + .38, nk[2] + .12], .014, .006, 4), M.coat, new THREE.Color(0xcbbd9d));
      put(limb(b, [s * .36, nk[1] + .6, nk[2] - .3], .014, .006, 4), M.coat, new THREE.Color(0xcbbd9d)); }
  }
  for (let i = 0; i < 30; i++) { const a = R() * 6.283, r = Math.sqrt(R()) * 34, x = 235 + Math.cos(a) * r * 1.3, z = 238 + Math.sin(a) * r; if (!inPark(x, z) || !sightClear(x, z, 3)) continue; deer(x, z, R() * 6.3, i % 6 === 0); }
}

// inside the hall or the chamber
const indoor = (x, z) => { const [lx, lz] = loc(x, z); return inRect(lx, lz, HALL, .9) || inRect(lx, lz, WING, .9); };
const grass = (x, z) => { const d = sdP(x, z); if (d < 0 || (d > 0 && d < moatW(x, z) + .5)) return false; if (roadD(x, z) < 4 || trackD(x, z) < 3 || riverD(x, z) < 12) return false; return true; };
function planExtra(c, P2, k) {
  c.strokeStyle = "rgba(95,122,128,.9)"; c.lineWidth = 7 * k;
  c.beginPath(); RIVER.forEach(([x, z], i) => { const [a, b] = P2(x, z); i ? c.lineTo(a, b) : c.moveTo(a, b); }); c.stroke();
  c.fillStyle = "rgba(95,122,128,.9)"; c.beginPath();
  for (let i = 0; i <= 48; i++) { const a = i / 48 * 6.283; let r = 10; while (sdPoly(Math.cos(a) * r, Math.sin(a) * r) < moatW(MP.x + Math.cos(a) * r, MP.z + Math.sin(a) * r) - 1 && r < 70) r += .5; const [px, pz] = P2(MP.x + Math.cos(a) * r, MP.z + Math.sin(a) * r); i ? c.lineTo(px, pz) : c.moveTo(px, pz); }
  c.fill();
  c.fillStyle = "rgba(140,160,96,1)"; c.beginPath(); POLY.forEach(([a, b], i) => { const [px, pz] = P2(MP.x + a, MP.z + b); i ? c.lineTo(px, pz) : c.moveTo(px, pz); }); c.fill();
}

export function start(host, D) {
  return run(host, D, {
    STOPS, START, land: LAND, autumn: .16, fine: 380, fineAt: [0, 0], shape, floor, blocked, colour, build, bound: 1600, seed: 1400, shadow: 90, far: 9000,
    indoor, grass, grassAt: { x: 0, z: 0, r: 240 }, plan: { x: 0, z: 0, r: 170 }, planExtra, harp: { x: MP.x + HALL.x0 + 3.3, z: MP.z + 4, r: 8 },
    people: true, birds: { kind: "rook", x: 100, z: 200, r: 500 }, flock: { x: 520, z: -480 }, kennel: { x: MP.x, z: MP.z + 13 }, water: (x, z) => Math.min(riverD(x, z) - 10, Math.max(0, sdP(x, z))),
    look: { fog: 0xcfd4d0, fogNear: 300, fogFar: 7500, top: 0x7f9fbf, mid: 0xc2ccd2, low: 0xdcdcd2, sun: [40, 38, 55], sunI: 2.1, hemi: .9, exposure: 1.0 },
  });
}
