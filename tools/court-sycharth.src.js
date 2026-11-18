/* Sycharth, the court of Owain Glyndŵr, as it might have looked around 1390, when Iolo Goch sang about it.
   Built on the shared court engine (tools/court3d.src.js); the words for each stop are in src/courts.py.
     npx esbuild court-sycharth.src.js --bundle --minify --format=esm --target=es2020 --outfile=court-sycharth.js
   What it rests on (see the page's "How we know"):
     - the earthworks, from the Royal Commission (Coflein NPRN 306999) and Cadw: a ditched motte about 50 m across and
       10.6 m high with a summit 26 m across; a crescent-shaped bailey 64 m across and 32 m deep on the south-west;
     - the 1962-63 excavation (Hague and Warhurst, Archaeologia Cambrensis 1966): two timber-framed buildings on the
       motte top, one about 13 m (43 ft) long, burnt oak, blue roofing slates;
     - Iolo Goch's poem: the moat, the bridge, the gate, the timber "couples", lofts on pillars, a chimney, glass,
       tiled (slate) roofs, a house shaped like a church with its arms (an H plan: a hall with a wing at each end,
       G. A. Williams), the mill, dovecot, orchard, vineyard, fishpond, warren and deer park;
     - the land itself: real heights of the Cynllaith valley (tools/bake_court.py), the river where the survey puts it,
       and the later Pont Sycharth mill site (Coflein NPRN 308885) for the mill.
   The palisades follow the usual way of timber castles and the artist's reconstruction Ifan shared. Sizes of
   buildings, their heights and the layout of the bailey are imagined. x is east and z is south, in metres, with the
   centre of the motte at 0, 0. */
import { mergeGeometries } from "three/examples/jsm/utils/BufferGeometryUtils.js";
import { run, landHeights, smooth } from "./court3d.src.js";
import { LAND } from "./court-sycharth-land.js";

const STOPS = {
  bridge: [[-58, 58], [-44, 3.2, 44]],
  bailey: [[-38, 40], [-6, 7, 6]],
  motte: [[-27.6, 27.6], [0, 13.5, -1]],
  frame: [[-6.2, 7.6], [-2, 13.6, -1.5]],
  hall: [[2.4, -1.4], [0, 11.2, -6.1]],
  lofts: [[7.2, 5.6], [6.2, 13.4, 1.6]],
  table: [[0.4, -3.2], [-3.4, 10.9, -3]],
  estate: [[8.6, 8.2], [58, 0, 72]],
  park: [[11.3, 2.4], [230, 70, -10], 48],
  prince: [[-11.3, 2.6], [-320, 60, -240], 48],
  fire: [[-37, 30], [0, 14, -3]],
  spade: [[-18, 96], [0, 9, 0]],
};
const START = { x: -58, z: 58, yaw: Math.atan2(-14, 14) };   // Ifan: load at stop 1, on the approach looking straight at the bridge and the gate

// ---------- the land ----------
const B = landHeights(LAND);
// the valley floor around the court is made level (the survey smears the motte into a low hump)
let ring = 0; for (let i = 0; i < 24; i++) { const a = i / 24 * Math.PI * 2; ring += B(Math.cos(a) * 110, Math.sin(a) * 110); } ring /= 24;
const valley = (x, z) => { const r = Math.hypot(x, z); return (B(x, z) - ring) * smooth(70, 130, r); };

// the river Cynllaith, flowing south down the valley west of the court, along the lowest ground in the survey
const RIVER = [[-30, -560], [-60, -470], [-98, -400], [-112, -300], [-140, -200], [-188, -100], [-204, 0], [-192, 100], [-158, 200], [-90, 300], [-112, 400], [-108, 560]];
function riverAt(z) {
  for (let i = 0; i < RIVER.length - 1; i++) { const [x1, z1] = RIVER[i], [x2, z2] = RIVER[i + 1]; if (z >= z1 && z <= z2) { const t = (z - z1) / (z2 - z1), k = t * t * (3 - 2 * t); return x1 + (x2 - x1) * (k * .5 + t * .5); } }
  return RIVER[z < 0 ? 0 : RIVER.length - 1][0];
}

// the earthworks, measured from the motte's centre
const SW = Math.PI * .75, HALF = .56;                  // the bailey lies to the south-west, about 64 m across
const M_TOP = 9.6, M_R = 13, M_FOOT = 25, MOAT = 8;    // motte top 26 m across, foot 50 m across, about 10.6 m above the moat bottom
const B_IN = 33, B_OUT = 64, B_Y = 1.0;                // the bailey platform, from the motte's moat out to 64 m
function baileyEdge(x, z) {                            // > 0 inside the bailey, metres from its nearest edge
  const r = Math.hypot(x, z); let d = Math.atan2(z, x) - SW; while (d > Math.PI) d -= 2 * Math.PI; while (d < -Math.PI) d += 2 * Math.PI;
  return Math.min(r - B_IN, B_OUT - r, (HALF - Math.abs(d)) * r);
}
const POND = { x: 64, z: 76, w: 56, d: 26, a: -.35 };   // the fishpond, below the court to the south-east, with a dam at its lower end
function pondLocal(x, z) { const c = Math.cos(POND.a), s = Math.sin(POND.a), dx = x - POND.x, dz = z - POND.z; return [dx * c - dz * s, dx * s + dz * c]; }
// the bridges: [start x, z, start height, end x, z, end height, half width]
const ax = Math.cos(SW), az = Math.sin(SW);
const BRIDGES = [
  [ax * 75, az * 75, .05, ax * (B_OUT - 3.5), az * (B_OUT - 3.5), B_Y + .12, 1.4],          // over the outer moat, landing on the flat of the bailey inside the gate
  [ax * (B_IN + 4.5), az * (B_IN + 4.5), B_Y + .12, ax * (M_R - .2), az * (M_R - .2), M_TOP + .12, 1.15],   // from the flat of the bailey, over the inner bank and moat, up to the motte
];
// how high a bridge's deck is over (x, z), within its half width plus m; null if no bridge is there
function deckAt(x, z, m = 0) {
  for (const [x1, z1, y1, x2, z2, y2, w] of BRIDGES) {
    const vx = x2 - x1, vz = z2 - z1, L2 = vx * vx + vz * vz, t = ((x - x1) * vx + (z - z1) * vz) / L2;
    if (t < 0 || t > 1) continue;
    const px = x1 + vx * t, pz = z1 + vz * t;
    if (Math.hypot(x - px, z - pz) < w + m) return y1 + (y2 - y1) * t;
  }
  return null;
}
const onBridge = (x, z) => deckAt(x, z);
function shape(x, z) {
  const r = Math.hypot(x, z);
  let h = valley(x, z);
  // the river channel
  const rx = x - riverAt(z), rw = Math.abs(rx);
  h -= 1.7 * (1 - smooth(3, 7, rw));
  // the fishpond, dug into the valley floor
  const [px, pz] = pondLocal(x, z), pe = Math.min(POND.w / 2 - Math.abs(px), POND.d / 2 - Math.abs(pz));
  if (pe > 0) h -= 1.8 * smooth(0, 3, pe);
  else if (pe > -5) h += .7 * Math.sin(Math.PI * -pe / 5);   // its banks
  // the motte and its moat
  const be = baileyEdge(x, z);
  if (r < M_FOOT) h = Math.max(h, M_TOP * Math.pow(1 - smooth(M_R, M_FOOT + 1, r), 1.15));
  let moat = r >= M_FOOT - 1 && r <= M_FOOT + MOAT ? Math.sin(Math.PI * (r - (M_FOOT - 1)) / (MOAT + 1)) : 0;
  if (be > -MOAT && be < 0 && r > M_FOOT) moat = Math.max(moat, Math.sin(Math.PI * -be / MOAT));
  if (moat > 0) h = Math.min(h, -2.2 * moat + h * (1 - moat));
  // the bailey platform
  if (be > 0) h = Math.max(h, B_Y * smooth(0, 2.5, be));
  // a cutting under each bridge, so no bank or motte rim comes up through the deck (Ifan's check)
  const dk = deckAt(x, z, .6); if (dk !== null) h = Math.min(h, dk - .14);
  return h;
}
const WATER = -.7;   // the water in the moat
const PONDW = -.45;

const LANE = [[-53, 53], [-80, 90], [-72, 160], [-42, 260], [-22, 420], [-10, 560]];
function laneDist(x, z) {
  let best = 1e9;
  for (let i = 0; i < LANE.length - 1; i++) {
    const [x1, z1] = LANE[i], [x2, z2] = LANE[i + 1], vx = x2 - x1, vz = z2 - z1, t = Math.max(0, Math.min(1, ((x - x1) * vx + (z - z1) * vz) / (vx * vx + vz * vz)));
    best = Math.min(best, Math.hypot(x - x1 - vx * t, z - z1 - vz * t));
  }
  return best;
}
// the house on the motte: an H, a hall between two wings (x from -8.1 to 8.1, z from -7.8 to 1.8)
const STEP = .85;   // a timber fire-step round the inside of the motte palisade, from which you see over it
function inStep(x, z) { const r = Math.hypot(x, z); if (r < M_R - 2.1 || r > M_R - .5) return false; let d = Math.atan2(z, x) - SW; while (d > Math.PI) d -= 2 * Math.PI; while (d < -Math.PI) d += 2 * Math.PI; return Math.abs(d) > .32; }
const HALL = { x0: -4.3, x1: 4.3, z0: -6.1, z1: .1 }, WING = { w: 3.8, z0: -7.8, z1: 1.8 };
function floor(x, z, ground) {
  const b = onBridge(x, z); if (b !== null) return b;
  let y = ground(x, z);
  if (x > HALL.x0 && x < HALL.x0 + 2 && z > HALL.z0 && z < HALL.z1) y = M_TOP + .3;   // the dais at the upper end of the hall
  if (inStep(x, z)) y = M_TOP + STEP;   // the fire-step behind the motte palisade
  return y;
}
function blocked(x, z) {
  if (onBridge(x, z) !== null) return false;
  const h = shape(x, z), [px, pz] = pondLocal(x, z);
  if (Math.abs(px) < POND.w / 2 && Math.abs(pz) < POND.d / 2) return true;
  if (Math.abs(x - riverAt(z)) < 3.5) return true;
  return h < WATER + .15;
}
function colour(x, z, y, c) {
  // the lane up the valley to the gate, worn earth
  const lane = laneDist(x, z);
  if (lane < 2.6) c.lerp(new (c.constructor)(0x8a7656), .75 * (1 - lane / 2.6));
  // fields: ridge and furrow down the valley, and hay meadows by the river
  if (Math.abs(z) > 130 && x < 120 && x > -260) { const rf = (Math.sin(x * .9 + z * .05) + 1) / 2; c.lerp(new (c.constructor)(z > 0 ? 0x8b8f45 : 0x7d8a40), .25 + rf * .15); }
  // the bare moat banks and the motte's flanks keep their grass; the bailey yard is trodden
  if (baileyEdge(x, z) > 2) c.lerp(new (c.constructor)(0x8c7a5c), .45);
  if (Math.hypot(x, z) < M_R - .5) c.lerp(new (c.constructor)(0x8c7a5c), .35);
  // the wooded hill of the deer park
  if (x > 150 && y > 18) c.lerp(new (c.constructor)(0x41562c), .5);
}

// ---------- the buildings ----------
function build(K) {
  const { THREE, scene, M, R, hanging, add, limb, ball, mtxF, person, horse, hound, sheep, cow, goose, DYE, block, bblock, cyl, wallLine, wallSeg, framed, framedBox, logWall, table, bench, roof, trees, fire, smoke, posts, walls, anim, ground } = K;
  // people going about: along the lane to the bridge, across the bailey
  K.walker([[-60, 62], [-80, 90], [-72, 160]], { tunic: K.DYE.brown, hose: K.DYE.grey, hood: K.DYE.fawn }, 1.0);
  K.walker([[-31, 43], [-36, 39], [-41, 34]], { woman: true, tunic: K.DYE.weld, veil: K.DYE.linen }, .8);
  // close-studded timber framing, the way of the March in Owain's day: oak posts and studs, limewashed daub between them
  M.frame = M.daub;
  const CS = { stud: .5 };
  const MT = M_TOP;

  // ----- the house on the motte -----
  // the hall: two long walls between the wings, 8.6 m long and 6.2 m wide, open to the roof
  const hz = (HALL.z0 + HALL.z1) / 2;
  framed(HALL.x0, HALL.z1, HALL.x1, HALL.z1, 4.2, MT, [[7.4, 1.3]], 2.3, CS);   // south wall, with the door at the lower (east) end, away from the high table
  framed(HALL.x0, HALL.z0, HALL.x1, HALL.z0, 4.2, MT, [], 2.3, CS);              // north wall, with the chimney
  // the two wings, two storeys, the upper floor jettied out over the lower
  [-1, 1].forEach((s) => {
    const cx = s * (HALL.x1 + WING.w / 2), w = WING.w, x0 = cx - w / 2, x1 = cx + w / 2, z0 = WING.z0, z1 = WING.z1, zc = (z0 + z1) / 2, dd = z1 - z0;
    const inner = s < 0 ? x1 : x0, outer = s < 0 ? x0 : x1;
    framed(outer, z0, outer, z1, 3, MT, [], 2.1, CS);
    framed(x0, z0, x1, z0, 3, MT, [], 2.1, CS);
    framed(x0, z1, x1, z1, 3, MT, [[w / 2, 1.2]], 2.1, CS);
    framed(inner, z0, inner, z1, 3, MT, [[dd / 2 + (hz - zc), 1.3]], 2.4, CS);   // the door into the hall: it opens onto the dais, 0.3 m up, so its head is higher
    framedBox(cx, zc, w + .8, dd + .8, 2.75, MT + 3.16, 0, { stud: .5, mid: false });   // the upper floor, the lofts, jettied out over the lower
    block(w + .9, .22, dd + .9, M.oak, cx, MT + 3.05, zc);                    // the jetty bressumer
    bblock(w - .2, .04, dd - .2, M.boards, cx, MT + 2.92, zc);                // the boards of the loft floor, seen from below, on joists
    for (let jz = z0 + .6; jz < z1 - .3; jz += .9) bblock(w - .2, .16, .14, M.oak, cx, MT + 2.82, jz);
    [[x0, z0], [x1, z0], [x0, z1], [x1, z1]].forEach(([px, pz]) => { block(.3, 3, .3, M.oak, px, MT + 1.5, pz); });   // corner posts: Iolo's pillars
    roof(cx, zc, dd + .8, w + .8, MT + 5.9, 3.1, M.slate, Math.PI / 2, .45, M.frame, .3);
    // windows: glass in oak mullions, on the outer wall and the gable
    [[outer + s * .17, MT + 1.4, z0 + 2.4], [outer + s * .17, MT + 1.4, z1 - 2.4], [outer + s * .57, MT + 4.4, zc]].forEach(([wx, wy, wz]) => {
      block(.06, .9, 1.1, M.glass, wx, wy, wz); [-.55, 0, .55].forEach((o) => block(.1, .95, .08, M.oak, wx + s * .03, wy, wz + o)); block(.12, .1, 1.2, M.oak, wx + s * .03, wy - .5, wz); block(.12, .1, 1.2, M.oak, wx + s * .03, wy + .5, wz);
    });
    // inside each wing on the ground floor: a bed, a chest
    block(1.6, .45, 2.0, M.oak, cx, MT + .25, z0 + 1.4); block(1.5, .18, 1.9, s < 0 ? M.red : M.green, cx, MT + .55, z0 + 1.4); block(1, .55, .55, M.wood, cx + s * .8, MT + .3, z1 - 1.0);
  });
  // the hall roof, its ridge running between the wings, and its "couples": arch-braced trusses you can see from below
  const HE = MT + 4.2, HR = 3.4;
  roof(0, hz, HALL.x1 - HALL.x0 + 1.2, HALL.z1 - HALL.z0, HE, HR, M.slate, 0, .7);
  for (let x = HALL.x0 + 1.6; x < HALL.x1 - .5; x += 1.8) {
    const half = (HALL.z1 - HALL.z0) / 2, ang = Math.atan2(HR, half), len = Math.hypot(half, HR);
    [-1, 1].forEach((s) => {
      const rf = block(.22, .26, len, M.oak, x, HE + HR / 2 - .1, hz + s * half / 2); rf.rotation.set(s * ang, 0, 0);
      const br = block(.18, .2, 2.2, M.oak, x, HE - .25, hz + s * (half - .9)); br.rotation.set(-s * .85, 0, 0);
    });
    block(.22, .24, 2.6, M.oak, x, HE + HR * .58, hz);       // collar
    block(.24, .3, HALL.z1 - HALL.z0, M.oak, x, HE - .05, hz); // tie beam
  }
  // the chimney: a stone stack on the north wall, the fire in the hearth at its foot
  block(1.8, 10.6, 1.1, M.stone, 0, MT + 5.3, HALL.z0 - .55);
  block(1.3, .9, .5, M.stone, 0, MT + 10.4 - .2, HALL.z0 - .55);
  block(2.2, 1.6, .5, M.stone, -.0, MT + .8, HALL.z0 + .25);   // the fireplace's back and hood
  block(2.4, .35, .9, M.stone, 0, MT + 1.75, HALL.z0 + .45);
  fire(0, MT, HALL.z0 + .55, .9, 26, 12, true);
  smoke(0, MT + 10.6, HALL.z0 - .55);
  posts.push([0, HALL.z0 + .5, .9]);
  // the hall windows: glass, which Iolo praised
  [-2.2, 1.0].forEach((wx) => { block(1.1, 1.1, .06, M.glass, wx, MT + 2.4, HALL.z1 + .17); block(1.2, .1, .1, M.oak, wx, MT + 1.8, HALL.z1 + .2); block(1.2, .1, .1, M.oak, wx, MT + 3.0, HALL.z1 + .2); [-.55, 0, .55].forEach((o) => block(.08, 1.2, .1, M.oak, wx + o, MT + 2.4, HALL.z1 + .2)); });
  [-2.6, 2.6].forEach((wx) => block(1.0, 1.0, .06, M.glass, wx, MT + 2.6, HALL.z0 - .17));
  // the hall floor of rushes, the dais at the upper (west) end, the high table, Owain's chair, the benches and the tables
  const fl = new THREE.Mesh(new THREE.PlaneGeometry(HALL.x1 - HALL.x0, HALL.z1 - HALL.z0), M.floor); fl.rotation.x = -Math.PI / 2; fl.position.set(0, MT + .02, hz); fl.receiveShadow = true; scene.add(fl);
  block(2, .3, HALL.z1 - HALL.z0 - .4, M.boards, HALL.x0 + 1, MT + .15, hz);
  table(HALL.x0 + 1.25, hz, 4.2, .8, Math.PI / 2, MT + .3);   // the high table on the dais
  block(.9, .5, .7, M.oak, HALL.x0 + .5, MT + .55, hz); block(.12, 1.6, .8, M.oak, HALL.x0 + .2, MT + 1.1, hz); block(.4, .5, .7, M.red, HALL.x0 + .55, MT + .85, hz);
  const hangM = new THREE.MeshStandardMaterial({ map: hanging("#7a1a14", "#c89a2a", "#e8d9a0", "roundel"), roughness: .95, side: THREE.DoubleSide }); hangM.map.repeat.set(2, 1.4);
  const hang = new THREE.Mesh(new THREE.PlaneGeometry(3.2, 2.2), hangM); hang.rotation.y = Math.PI / 2; hang.position.set(HALL.x0 + .2, MT + 2.2, hz); scene.add(hang);
  // the household's tables down the long walls, with benches against the walls: kept clear of the fire and the door
  table(.1, HALL.z1 - 1.2, 3.6, .75, 0, MT); bench(.1, HALL.z1 - .52, 3.4, 0, MT);
  table(2.85, HALL.z0 + 1.2, 2.0, .75, 0, MT); bench(2.85, HALL.z0 + .52, 1.9, 0, MT);
  bench(-1.3, HALL.z1 - 1.95, 2.0, 0, MT);
  for (let i = 0; i < 6; i++) { const c = cyl(.05, .04, .14, M.gold, HALL.x0 + 1.25, MT + 1.2, hz - 1.6 + i * .64); c.castShadow = false; }
  [[HALL.x0 + 1.25, hz - 1.9], [HALL.x0 + 1.25, hz + 1.9]].forEach(([x, z]) => { const L = new THREE.PointLight(0xffb36b, 4, 7, 1.6); L.position.set(x, MT + 1.6, z); scene.add(L); });
  // the second building on the motte: the kitchen, with its own hearth
  const KX = 1.6, KZ = 6.9;
  framed(KX - 2.8, KZ - 1.9, KX + 2.8, KZ - 1.9, 2.8, MT, [[1.5, 1.3]], 2.1, CS);
  framed(KX - 2.8, KZ + 1.9, KX + 2.8, KZ + 1.9, 2.8, MT, [], 2.1, CS);
  framed(KX - 2.8, KZ - 1.9, KX - 2.8, KZ + 1.9, 2.8, MT, [], 2.1, CS);
  framed(KX + 2.8, KZ - 1.9, KX + 2.8, KZ + 1.9, 2.8, MT, [], 2.1, CS);
  roof(KX, KZ, 6.2, 3.8, MT + 2.8, 2.4, M.slate, 0, .5, M.frame, .3);
  block(1.2, 1.4, .6, M.stone, KX + 2.2, MT + 4.6, KZ); smoke(KX + 2.2, MT + 5.4, KZ, 5);
  fire(KX + 1.8, MT, KZ, .6, 8, 6);
  // the palisade round the top of the motte, with a gate where the bridge comes in
  palisade(0, 0, M_R - .4, MT - .2, 2.2, [SW, .18]);
  {   // the fire-step: boards on posts round the inside of the palisade
    const N = 40, r = M_R - 1.3;
    for (let i = 0; i < N; i++) {
      const a = i / N * Math.PI * 2 + Math.PI / N; let d = a - SW; while (d > Math.PI) d -= 2 * Math.PI; while (d < -Math.PI) d += 2 * Math.PI;
      if (Math.abs(d) < .36) continue;
      block(1.6, .12, r * Math.PI * 2 / N + .05, M.boards, Math.cos(a) * r, MT + STEP - .06, Math.sin(a) * r, -a);
      block(1.5, STEP - .1, .14, M.oak, Math.cos(a) * r, MT + (STEP - .1) / 2, Math.sin(a) * r, -a + Math.PI / 2);
    }
  }
  // the gate on the motte
  const gx = Math.cos(SW) * (M_R - .4), gz = Math.sin(SW) * (M_R - .4);
  [-1, 1].forEach((s) => block(.35, 3.6, .35, M.oak, gx + Math.cos(SW + Math.PI / 2) * s * 1.35, MT + 1.6, gz + Math.sin(SW + Math.PI / 2) * s * 1.35));
  block(3.2, .35, .4, M.oak, gx, MT + 3.3, gz, -SW - Math.PI / 2);

  // ----- the bridges -----
  BRIDGES.forEach(([x1, z1, y1, x2, z2, y2, w]) => {
    const L = Math.hypot(x2 - x1, z2 - z1), ry = -Math.atan2(z2 - z1, x2 - x1), pitch = Math.atan2(y2 - y1, L);
    const deck = block(L + .4, .18, w * 2, M.boards, (x1 + x2) / 2, (y1 + y2) / 2 - .09, (z1 + z2) / 2); deck.rotation.set(0, ry, pitch, "YXZ");
    const ux = (x2 - x1) / L, uz = (z2 - z1) / L, nx = -uz, nz = ux;
    for (let t = 0; t <= L; t += 3) {   // trestles and handrail posts
      const px = x1 + ux * t, pz = z1 + uz * t, py = y1 + (y2 - y1) * t / L, gy = ground(px, pz);
      [-1, 1].forEach((s) => {
        const qx = px + nx * s * (w - .1), qz = pz + nz * s * (w - .1);
        if (py - gy > .3) cyl(.14, .16, py - gy + .6, M.oak, qx, (py + gy) / 2 - .3, qz, 7);
        cyl(.07, .07, 1.1, M.oak, qx, py + .55, qz, 6);
      });
    }
    [-1, 1].forEach((s) => {   // handrails, which you cannot step over
      const r = block(L, .1, .1, M.oak, (x1 + x2) / 2 + nx * s * (w - .1), (y1 + y2) / 2 + 1.05, (z1 + z2) / 2 + nz * s * (w - .1)); r.rotation.set(0, ry, pitch, "YXZ");
    });
  });

  // ----- the bailey -----
  // the palisade round the bailey: the outer curve, the two ends, and the inner curve facing the motte, with two gates
  {
    const a0 = SW - HALF, a1 = SW + HALF, Ro = B_OUT - 1.2, Ri = B_IN + 1.3, pts = [];
    for (let i = 0; i <= 19; i++) { const a = a0 + (a1 - a0) * i / 19; pts.push([Math.cos(a) * Ro, Math.sin(a) * Ro]); }
    for (let i = 0; i <= 11; i++) { const a = a1 - (a1 - a0) * i / 11; pts.push([Math.cos(a) * Ri, Math.sin(a) * Ri]); }
    pts.push(pts[0]);
    const gates = [[Math.cos(SW) * Ro, Math.sin(SW) * Ro, 3.6], [Math.cos(SW) * Ri, Math.sin(SW) * Ri, 2.4]];
    for (let i = 0; i < pts.length - 1; i++) {
      const [x1, z1] = pts[i], [x2, z2] = pts[i + 1], L = Math.hypot(x2 - x1, z2 - z1);
      const gaps = [];
      gates.forEach(([gx2, gz2, gw]) => { const t = ((gx2 - x1) * (x2 - x1) + (gz2 - z1) * (z2 - z1)) / (L * L); if (t > -.05 && t < 1.05 && Math.hypot(x1 + (x2 - x1) * t - gx2, z1 + (z2 - z1) * t - gz2) < .5) gaps.push([t * L, gw]); });
      logWall(x1, z1, x2, z2, 3.3, B_Y, gaps, 1);
    }
    // the gatehouse over the outer gate: a framed room on four oak posts, floored with boards, roofed with slate,
    // and the two leaves of the gate standing open against the inside of the palisade
    const gxo = Math.cos(SW) * Ro, gzo = Math.sin(SW) * Ro, ry = -SW - Math.PI / 2;
    const px = Math.cos(SW + Math.PI / 2), pz = Math.sin(SW + Math.PI / 2), qx = Math.cos(SW), qz = Math.sin(SW);
    [[-1, -1], [-1, 1], [1, -1], [1, 1]].forEach(([a, b]) => { const x = gxo + px * a * 2 + qx * b * 1.3, z = gzo + pz * a * 2 + qz * b * 1.3; block(.36, 6.1, .36, M.oak, x, B_Y + 3.05, z); posts.push([x, z, .3]); });
    [-1, 1].forEach((b) => bblock(4.4, .3, .3, M.oak, gxo + qx * b * 1.3, B_Y + 3.75, gzo + qz * b * 1.3, ry));   // the beams the floor rests on
    for (let k = -3; k <= 3; k++) bblock(.18, .2, 3.0, M.oak, gxo + px * k * .62, B_Y + 4.0, gzo + pz * k * .62, ry);   // the joists
    bblock(4.6, .08, 3.2, M.boards, gxo, B_Y + 4.14, gzo, ry);                                                           // the floor
    framedBox(gxo, gzo, 4.6, 3.2, 2.15, B_Y + 4.18, ry, { stud: .5, mid: false });
    roof(gxo, gzo, 4.6, 3.2, B_Y + 6.33, 2.2, M.slate, ry, .4, M.daub, .3);
    [-1, 1].forEach((s2) => {   // the gate leaves: boards on ledges and a brace, hung on the jambs, opened inward
      const hx = gxo + px * s2 * 1.8, hz2 = gzo + pz * s2 * 1.8, th = 1.32, dx = -s2 * px * Math.cos(th) - qx * Math.sin(th), dz = -s2 * pz * Math.cos(th) - qz * Math.sin(th);
      const cx = hx + dx * .9, cz = hz2 + dz * .9, lry = -Math.atan2(dz, dx);
      bblock(1.75, 3.0, .09, M.boards, cx, B_Y + 1.55, cz, lry);
      [.6, 2.5].forEach((yy) => bblock(1.6, .16, .07, M.oak, cx - dz * .08, B_Y + yy, cz + dx * .08, lry));
      bblock(1.95, .14, .07, M.oak, cx - dz * .08, B_Y + 1.55, cz + dx * .08, lry, 0, -s2 * .95);
      block(.26, 3.6, .26, M.oak, hx, B_Y + 1.8, hz2); posts.push([hx, hz2, .2]);   // the jamb
    });
  }
  // the ranges round the bailey: lodgings, kitchen and bakehouse, stables, each framed and roofed in slate
  const range = (r, a, len, dep, h) => {
    const cx = Math.cos(a) * r, cz = Math.sin(a) * r, ry = -a - Math.PI / 2;   // long side along the curve
    const ux = Math.cos(a + Math.PI / 2), uz = Math.sin(a + Math.PI / 2), nx = Math.cos(a), nz = Math.sin(a);
    const c = (s, t) => [cx + ux * s * len / 2 + nx * t * dep / 2, cz + uz * s * len / 2 + nz * t * dep / 2];
    const [a1, a2, a3, a4] = [c(-1, -1), c(1, -1), c(1, 1), c(-1, 1)];
    const doors = [];
    for (let d = 2.5; d < len - 1; d += 5) doors.push([d, 1.2]);
    framed(...a1, ...a2, h, B_Y, doors, 2.0, CS);   // the side facing the yard
    framed(...a2, ...a3, h, B_Y, [], 2, CS); framed(...a3, ...a4, h, B_Y, [], 2, CS); framed(...a4, ...a1, h, B_Y, [], 2, CS);
    roof(cx, cz, len, dep, B_Y + h, 2.3, M.slate, ry, .5, M.frame, .3);
  };
  range(54.5, SW - .27, 12, 5.5, 2.8);   // clear of the buildings at the ends of the crescent, so their doors are open
  range(54.5, SW + .27, 12, 5.5, 2.8);
  // along the ends of the crescent
  [[SW - HALF + .1, 1], [SW + HALF - .1, -1]].forEach(([a, s]) => {
    const r = 46, cx = Math.cos(a) * r, cz = Math.sin(a) * r, tx = Math.cos(a + s * Math.PI / 2) * 2.8, tz = Math.sin(a + s * Math.PI / 2) * 2.8;
    const x0 = cx + tx, z0 = cz + tz, ux = Math.cos(a), uz = Math.sin(a), L = 13, dep = 5.4;
    const p1 = [x0 - ux * L / 2, z0 - uz * L / 2], p2 = [x0 + ux * L / 2, z0 + uz * L / 2], nx = -Math.cos(a + s * Math.PI / 2) * dep, nz = -Math.sin(a + s * Math.PI / 2) * dep;
    framed(p1[0] + nx, p1[1] + nz, p2[0] + nx, p2[1] + nz, 2.7, B_Y, [[L / 2, 2.4]], 2.1, CS);
    framed(...p1, ...p2, 2.7, B_Y, [], 2.1, CS);
    framed(...p1, p1[0] + nx, p1[1] + nz, 2.7, B_Y, [], 2.1, CS); framed(...p2, p2[0] + nx, p2[1] + nz, 2.7, B_Y, [], 2.1, CS);
    roof(x0 + nx / 2, z0 + nz / 2, L, dep, B_Y + 2.7, 2.2, M.slate, -a, .5, M.frame, .3);
  });
  // the bakehouse oven, the well, the dovecot of stone with its slate cap, firewood and a cart
  const bx = Math.cos(SW + .32) * 44, bz = Math.sin(SW + .32) * 44;
  const oven = new THREE.Mesh(new THREE.SphereGeometry(1.3, 18, 10, 0, Math.PI * 2, 0, Math.PI / 2), M.stone); oven.position.set(bx, B_Y, bz); oven.castShadow = true; scene.add(oven); posts.push([bx, bz, 1.4]);
  smoke(bx, B_Y + 1.4, bz, 4);
  const wx = Math.cos(SW - .1) * 41, wz = Math.sin(SW - .1) * 41;
  cyl(.8, .85, .8, M.stone, wx, B_Y + .4, wz, 14); posts.push([wx, wz, .9]);
  [-1, 1].forEach((s) => block(.12, 1.6, .12, M.oak, wx + s * .75, B_Y + 1.2, wz)); block(1.7, .12, .12, M.oak, wx, B_Y + 2, wz);
  const dx = Math.cos(SW - .3) * 42, dz = Math.sin(SW - .3) * 42;   // clear of the building at the end of the crescent
  // the dovecot, hollow, with its door towards the hall: inside, rows of nesting holes in the wall and the potence, the
  // post in the middle that turns with its ladder so that every nest can be reached
  { const da = Math.atan2(-dz, -dx), th = Math.PI / 2 - da, gap = .3, hh = 4.6, ts = (M.stone.userData && M.stone.userData.ts) || 2;
    const g = new THREE.CylinderGeometry(2.15, 2.15, hh, 22, 1, true, th + gap, Math.PI * 2 - 2 * gap), uv = g.attributes.uv; for (let i = 0; i < uv.count; i++) uv.setXY(i, uv.getX(i) * 2 * Math.PI * 2.15 / ts, uv.getY(i) * hh / ts);
    const tw = new THREE.Mesh(g, M.stone.clone()); tw.material.side = THREE.DoubleSide; tw.position.set(dx, B_Y + hh / 2, dz); tw.castShadow = tw.receiveShadow = true; scene.add(tw);
    bblock(1.0, hh - 1.9, .45, M.stone, dx + Math.cos(da) * 2.15, B_Y + 1.9 + (hh - 1.9) / 2, dz + Math.sin(da) * 2.15, -da + Math.PI / 2);   // over the door
    for (let i = 0; i < 18; i++) { const b0 = da + gap + (Math.PI * 2 - 2 * gap) * i / 18, b1 = da + gap + (Math.PI * 2 - 2 * gap) * (i + 1) / 18; walls.push([dx + Math.cos(b0) * 2.15, dz + Math.sin(b0) * 2.15, dx + Math.cos(b1) * 2.15, dz + Math.sin(b1) * 2.15, .15, B_Y - 1, B_Y + hh]); }
    const hole = new THREE.MeshBasicMaterial({ color: 0x1e1812 });
    for (let row = 0; row < 7; row++) for (let i = 0; i < 20; i++) { const a = da + gap + .15 + (Math.PI * 2 - 2 * gap - .3) * (i + (row % 2) * .5) / 20; if (row < 2 && Math.abs(Math.sin((a - da) / 2)) < .2) continue;
      const q = new THREE.Mesh(new THREE.PlaneGeometry(.16, .15), hole); q.position.set(dx + Math.cos(a) * 2.11, B_Y + .7 + row * .5, dz + Math.sin(a) * 2.11); q.lookAt(dx, B_Y + .7 + row * .5, dz); scene.add(q); }
    cyl(.1, .1, hh, M.oak, dx, B_Y + hh / 2, dz, 8); posts.push([dx, dz, .15]);
    { const ux = Math.cos(.7), uz = -Math.sin(.7), nx = Math.sin(.7), nz = Math.cos(.7), lx = dx + ux * 1.75, lz = dz + uz * 1.75;
      [4.2, .3].forEach((y) => bblock(1.8, .1, .1, M.oak, dx + ux * .9, B_Y + y, dz + uz * .9, .7));   // the arms of the potence
      [-1, 1].forEach((k) => bblock(.06, 4.0, .06, M.oak, lx + nx * k * .22, B_Y + 2.2, lz + nz * k * .22, .7));
      for (let j = 0; j < 9; j++) bblock(.06, .05, .5, M.oak, lx, B_Y + .5 + j * .42, lz, .7); }
  }
  const cap = new THREE.Mesh(new THREE.ConeGeometry(2.6, 2.2, 18), M.slate); cap.position.set(dx, B_Y + 5.7, dz); cap.castShadow = true; scene.add(cap);
  cyl(.35, .35, .6, M.wood, dx, B_Y + 7, dz, 8);
  for (let i = 0; i < 6; i++) { const a = i / 6 * Math.PI * 2; block(.25, .2, .05, M.oak, dx + Math.cos(a) * 2.13, B_Y + 3.6, dz + Math.sin(a) * 2.13, -a + Math.PI / 2); }
  // doves on the dovecot roof, and peacocks in the yard (left out while the tours have no people or animals)
  const birdM = new THREE.MeshStandardMaterial({ color: 0xdedbd4, roughness: .9 }), peaM = new THREE.MeshStandardMaterial({ color: 0x1f5a6e, roughness: .6, metalness: .2 }), tailM = new THREE.MeshStandardMaterial({ roughness: .55, side: THREE.DoubleSide, alphaTest: .4, map: K.tex(256, (c, sz) => {
    // the train: feathers fanning out from the base, each with its eye of blue, bronze and green
    const cx = sz / 2, cy = sz; c.clearRect(0, 0, sz, sz);
    for (let i = 0; i <= 40; i++) { const a = Math.PI * (.04 + .92 * i / 40), L = sz * (.42 + .07 * Math.sin(i * 1.7)), ex = cx + Math.cos(a) * L, ey = cy - Math.sin(a) * L;
      c.strokeStyle = "#5d6b2c"; c.lineWidth = 2; c.beginPath(); c.moveTo(cx, cy); c.lineTo(ex, ey); c.stroke();
      c.fillStyle = "rgba(60,110,50,.95)"; c.beginPath(); c.ellipse((cx + ex) / 2 + Math.cos(a) * L * .1, (cy + ey) / 2 - Math.sin(a) * L * .1, L * .38, sz * .028, -a, 0, 7); c.fill();
      [["#2f7a3a", 13], ["#b08a2a", 10], ["#1e6f8a", 7.5], ["#16234a", 4]].forEach(([col, r]) => { c.fillStyle = col; c.beginPath(); c.ellipse(ex, ey, r * sz / 256, r * 1.25 * sz / 256, -a + Math.PI / 2, 0, 7); c.fill(); }); }
  }) });
  if (!K.noBeasts) for (let i = 0; i < 5; i++) { const a = R() * 6.3, b = new THREE.Mesh(new THREE.SphereGeometry(.12, 8, 6), birdM); b.scale.set(1.5, 1, 1); b.position.set(dx + Math.cos(a) * 1.3, B_Y + 5.4 + R() * .3, dz + Math.sin(a) * 1.3); scene.add(b); }
  if (!K.noBeasts) [[SW + .12, 39], [SW - .2, 49]].forEach(([a, r], i) => {
    const x = Math.cos(a) * r, z = Math.sin(a) * r, grp = new THREE.Group(); grp.position.set(x, B_Y, z); grp.rotation.y = i * 2.2; scene.add(grp);
    const body = new THREE.Mesh(new THREE.SphereGeometry(.22, 10, 8), peaM); body.scale.set(1.5, 1, 1); body.position.y = .55; grp.add(body);
    const neck = new THREE.Mesh(new THREE.CylinderGeometry(.04, .06, .45, 6), peaM); neck.position.set(.28, .85, 0); neck.rotation.z = -.3; grp.add(neck);
    const head = new THREE.Mesh(new THREE.SphereGeometry(.07, 10, 8), peaM); head.position.set(.36, 1.08, 0); grp.add(head);
    const beak = new THREE.Mesh(new THREE.ConeGeometry(.022, .08, 6), M.oak); beak.rotation.z = -Math.PI / 2; beak.position.set(.45, 1.07, 0); grp.add(beak);
    for (let k = -1; k <= 1; k++) { const cr = new THREE.Mesh(new THREE.CylinderGeometry(.004, .004, .1, 3), peaM); cr.position.set(.34, 1.17, k * .02); cr.rotation.x = k * .3; grp.add(cr); }   // the crest
    const tail = new THREE.Mesh(new THREE.PlaneGeometry(1.5, .75).translate(0, .375, 0), tailM); tail.position.set(-.3, .45, 0); tail.rotation.set(0, Math.PI / 2, 0);
    if (i) {   // the other with its train closed, trailing on the ground behind it
      tail.geometry = new THREE.ConeGeometry(.16, 1.3, 10); tail.geometry.rotateZ(Math.PI / 2); tail.geometry.scale(1, .35, 1);
      tail.material = new THREE.MeshStandardMaterial({ color: 0x2f5f34, roughness: .55, metalness: .15 }); tail.rotation.set(0, 0, -.12); tail.position.set(-.9, .4, 0);
    }
    grp.add(tail);
    [-.06, .06].forEach((o) => { const l = new THREE.Mesh(new THREE.CylinderGeometry(.015, .015, .45, 4), M.oak); l.position.set(0, .22, o); grp.add(l); });
  });
  for (let i = 0; i < 12; i++) { const l = cyl(.11, .11, 1.4, M.oak, Math.cos(SW + .45) * 50 + (i % 4) * .24, B_Y + .12 + Math.floor(i / 4) * .21, Math.sin(SW + .45) * 50, 7); l.rotation.x = Math.PI / 2; }


  // ----- the people of the court, about 1400, and their beasts -----
  // at the outer gate: two of Owain's men, with spears
  { const gx = Math.cos(SW) * 60.4, gz = Math.sin(SW) * 60.4, px = Math.cos(SW + Math.PI / 2), pz = Math.sin(SW + Math.PI / 2), face = Math.atan2(Math.cos(SW), Math.sin(SW));
    person(gx + px * 2.5, gz + pz * 2.5, face, { arms: "spear", tunic: DYE.madder, hose: DYE.black, cloak: DYE.green, beard: true, h: 1.03, y: B_Y });
    person(gx - px * 2.5, gz - pz * 2.5, face, { arms: "spear", tunic: DYE.green, hose: DYE.brown, cloak: DYE.madder, h: 1.0, y: B_Y }); }
  // in the hall: Owain in his chair at the high table, his wife Margaret at his right, the household along the tables,
  // the bard standing by the fire, a servant with a jug of mead, a hound asleep by the hearth
  bench(HALL.x0 + .5, hz - 1.35, 1.4, Math.PI / 2, MT + .3); bench(HALL.x0 + .5, hz + 1.35, 1.4, Math.PI / 2, MT + .3);
  person(HALL.x0 + .55, hz, Math.PI / 2, { sit: .5, y: MT + .3, tunic: DYE.woad, hose: DYE.black, cloak: DYE.madder, beard: true, hair: 0x3d2a1b });
  person(HALL.x0 + .5, hz - .9, Math.PI / 2, { sit: .47, y: MT + .3, woman: true, tunic: DYE.green, veil: DYE.linen });
  person(HALL.x0 + .5, hz - 1.75, Math.PI / 2, { sit: .47, y: MT + .3, tunic: DYE.plum, hose: DYE.black, cloak: DYE.woad });
  person(HALL.x0 + .5, hz + .95, Math.PI / 2, { sit: .47, y: MT + .3, tunic: DYE.rust, hose: DYE.brown, beard: true, hair: 0x8a7a68 });
  person(HALL.x0 + .5, hz + 1.8, Math.PI / 2, { sit: .47, y: MT + .3, woman: true, tunic: DYE.madder, veil: 0xd9cfb8 });
  const dress = [DYE.madder, DYE.woad, DYE.green, DYE.weld, DYE.rust, DYE.plum, DYE.fawn];
  [-1.2, -.3, .6, 1.5].forEach((x, i) => person(x, HALL.z1 - .52, Math.PI, { sit: .47, y: MT, tunic: dress[i], hose: DYE.black, woman: i === 2, veil: 0xd9cfb8, beard: i === 1 }));
  [-1.9, -.9].forEach((x, i) => person(x, HALL.z1 - 1.95, 0, { sit: .47, y: MT, tunic: dress[i + 4], hose: DYE.brown, cloak: i ? 0 : DYE.fawn }));
  [2.35, 3.35].forEach((x, i) => person(x, HALL.z0 + .52, 0, { sit: .47, y: MT, tunic: dress[(i + 2) % 7], hose: DYE.black, beard: !i, woman: !!i, veil: 0xd9cfb8 }));
  person(-.95, -4.3, -Math.PI / 2 + .25, { tunic: DYE.green, cloak: DYE.madder, beard: true, hair: 0x8a7a68, y: MT });   // the bard, Iolo Goch
  person(-1.2, -2.35, -Math.PI / 2 - .3, { arms: "hold", jug: true, tunic: DYE.fawn, hose: DYE.grey, y: MT });
  hound(1.25, -4.75, -2.3, 0x8f7454, true, MT);
  // the kitchen: the cook at the fire
  person(2.55, 6.9, Math.PI / 2, { arms: "work", tunic: DYE.brown, hose: DYE.grey, hood: DYE.fawn, y: MT });
  // on the motte, one of the guard at the gate
  { const gx = Math.cos(SW) * (M_R - 2.4), gz = Math.sin(SW) * (M_R - 2.4); person(gx + 1.6 * Math.cos(SW + 1.57), gz + 1.6 * Math.sin(SW + 1.57), Math.atan2(Math.cos(SW), Math.sin(SW)), { arms: "spear", tunic: DYE.woad, hose: DYE.black, cloak: DYE.fawn, y: MT }); }
  // the bailey: grooms with the horses by the stables, a woman at the well, the hounds, a man at the woodpile
  { const at = (a, r) => [Math.cos(a) * r, Math.sin(a) * r];
    const [h1x, h1z] = at(SW - .26, 49.5), [h2x, h2z] = at(SW - .34, 49.8), [h3x, h3z] = at(SW + .3, 49.5);
    horse(h1x, h1z, SW, 0x6b3d22, true); horse(h2x, h2z, SW + .2, 0x8f8a80); horse(h3x, h3z, SW + 3.3, 0x2b2420);
    const [gx, gz] = at(SW - .3, 47.6); person(gx, gz, SW + 1.4, { tunic: DYE.fawn, hose: DYE.brown, hood: DYE.green, y: B_Y });
    const [wx2, wz2] = at(SW - .1, 39.6); person(wx2, wz2, SW - 2.6, { woman: true, tunic: DYE.woad, veil: 0xd9cfb8, y: B_Y });
    const [kx, kz] = at(SW + .42, 50.6); person(kx, kz, SW + 2.6, { arms: "work", tunic: DYE.rust, hose: DYE.brown, y: B_Y });
    [[SW + .18, 46], [SW + .22, 47.5], [SW + .14, 47.2]].forEach(([a, r], i) => { const [x, z] = at(a, r); hound(x, z, R() * 6.3, [0xd8cdb8, 0x5a4a3c, 0xb08a60][i], i === 2, B_Y); }); }
  // geese by the fishpond, sheep on the far side of the river and their shepherd, black cattle in the meadow
  for (let i = 0; i < 7; i++) goose(POND.x - 30 + R() * 6, POND.z - 4 + R() * 8, R() * 6.3);
  for (let i = 0, k = 0; i < 40 && k < 400; k++) { const a = R() * 6.3, r = Math.sqrt(R()) * 26, x = -265 + Math.cos(a) * r * 1.3, z = 150 + Math.sin(a) * r; if (blocked(x, z)) continue; sheep(x, z, R() * 6.3, R()); i++; }
  person(-248, 128, -.9, { tunic: DYE.grey, hose: DYE.brown, cloak: DYE.fawn, hood: DYE.brown, free: true });
  for (let i = 0, k = 0; i < 9 && k < 200; k++) { const x = -120 + R() * 50, z = -210 + R() * 50; if (blocked(x, z)) continue; cow(x, z, R() * 6.3); i++; }

  // ----- the water: the moat, the fishpond and the river -----
  {
    const mg = new THREE.CircleGeometry(B_OUT + MOAT + 6, 64); mg.rotateX(-Math.PI / 2);
    const moat = new THREE.Mesh(mg, M.water); moat.position.y = WATER; moat.receiveShadow = true; scene.add(moat);
    const pg = new THREE.PlaneGeometry(POND.w + 2, POND.d + 2); pg.rotateX(-Math.PI / 2);
    const pond = new THREE.Mesh(pg, M.water); pond.position.set(POND.x, PONDW + valley(POND.x, POND.z), POND.z); pond.rotation.y = -POND.a; scene.add(pond);
    // the dam at the pond's lower (south) end
    const [dlx, dlz] = [POND.x + Math.sin(POND.a) * (POND.d / 2 + 2.5), POND.z + Math.cos(POND.a) * (POND.d / 2 + 2.5)];
    const dam = block(POND.w + 6, 1.6, 3, new THREE.MeshStandardMaterial({ color: 0x6a8040, roughness: 1 }), dlx, valley(dlx, dlz) + .2, dlz, -POND.a); dam.castShadow = false;
    // the river as a ribbon of water down its channel
    const P = [], I = [];
    for (let z = -560, k = 0; z <= 560; z += 8, k++) {
      const x = riverAt(z), y = shape(x, z) + .9;
      P.push(x - 4.2, y, z, x + 4.2, y, z);
      if (z > -560) { const a = (k - 1) * 2; I.push(a, a + 2, a + 1, a + 1, a + 2, a + 3); }
    }
    const rg = new THREE.BufferGeometry(); rg.setAttribute("position", new THREE.Float32BufferAttribute(P, 3)); rg.setIndex(I); rg.computeVertexNormals();
    scene.add(new THREE.Mesh(rg, M.water));
  }

  // ----- the mill on the Cynllaith, where Pont Sycharth mill later stood -----
  {
    // the mill stands on the river's edge and its wheel turns in the water
    const mz = -30, rx = riverAt(mz), mx = rx + 7.0, gy = ground(mx, mz), wy = shape(rx, mz) + .9;
    const fy = Math.min(ground(mx - 3, mz - 2.5), ground(mx + 3, mz - 2.5), ground(mx - 3, mz + 2.5), ground(mx + 3, mz + 2.5), wy) - .4, wh = gy + 2.8 - fy;
    wallLine(mx - 3, mz - 2.5, mx + 3, mz - 2.5, wh, .5, M.stone, [], fy); wallLine(mx - 3, mz + 2.5, mx + 3, mz + 2.5, wh, .5, M.stone, [[3, 1.2]], fy, gy + 2.1 - fy);
    wallLine(mx - 3, mz - 2.5, mx - 3, mz + 2.5, wh, .5, M.stone, [], fy); wallLine(mx + 3, mz - 2.5, mx + 3, mz + 2.5, wh, .5, M.stone, [], fy);
    roof(mx, mz, 6.5, 5.5, gy + 2.8, 2.4, M.slate, 0, .4, M.stone, .5);
    const wx = rx + 2.9, wyc = wy + 1.45;
    { const ax = cyl(.13, .13, (mx - 3) - wx + .3, M.oak, (wx + mx - 3) / 2, wyc, mz, 8); ax.rotation.z = Math.PI / 2; }
    const wheel = new THREE.Group(); wheel.position.set(wx, wyc, mz); scene.add(wheel);
    const rim = new THREE.Mesh(new THREE.TorusGeometry(1.9, .12, 6, 24), M.oak); rim.rotation.y = Math.PI / 2; wheel.add(rim);
    for (let i = 0; i < 12; i++) { const p = new THREE.Mesh(new THREE.BoxGeometry(.7, .1, .45), M.wood); const a = i / 12 * Math.PI * 2; p.position.set(0, Math.sin(a) * 1.9, Math.cos(a) * 1.9); p.rotation.x = -a; wheel.add(p); }
    for (let i = 0; i < 4; i++) { const sp = new THREE.Mesh(new THREE.BoxGeometry(.08, 3.8, .1), M.oak); sp.rotation.x = i * Math.PI / 4; wheel.add(sp); }
    anim.push((t) => { if (!K.reduce) wheel.rotation.x = -t * .6; });
  }

  // ----- tenants' houses down the valley: cruck-framed, thatched -----
  [[-70, 170, .3], [-40, 205, -.2], [30, -170, .1], [-95, -150, .5], [-60, -230, -.3], [10, 230, .2]].forEach(([x, z, a]) => {
    K.cottage(x, z, a, { w: 7, d: 4.5, h: 2.1, rh: 2.6, mat: M.lime, smoke: 1 });   // you can walk in: a hearth, a bed, a bench
  });

  // ----- the orchard, the vineyard, the deer park and its pale, the warren -----
  const T = [];
  for (let i = 0; i < 6; i++) for (let j = 0; j < 5; j++) T.push([-30 + i * 6 + R() * 1.5, -78 + j * 6 + R() * 1.5, 3.4 + R(), 1.8 + R() * .6]);   // the orchard, north of the motte
  // the vineyard: rows of staked vines on the slope to the north-east
  // each vine a stake with its leafy growth tied along a rail: crossed leaf cards, swaying in the wind like the trees
  {
    const vineM = M.leaves.clone(); vineM.color.set(0x9fbf6a); vineM.onBeforeCompile = M.leaves.onBeforeCompile;
    const q1 = new THREE.PlaneGeometry(1.5, .95); q1.translate(0, .62, 0); const q2 = new THREE.PlaneGeometry(.7, .8); q2.rotateY(Math.PI / 2); q2.translate(0, .6, 0);
    const vg = mergeGeometries([q1, q2]), spots = [];
    for (let r = 0; r < 9; r++) { const z = -75 + r * 3.2; for (let x = 70; x < 104; x += 1.6) spots.push([x + (R() - .5) * .2, z + (R() - .5) * .15]); }
    const vi = new THREE.InstancedMesh(vg, vineM, spots.length), m4 = new THREE.Matrix4(), qq = new THREE.Quaternion(), up = new THREE.Vector3(0, 1, 0);
    spots.forEach(([x, z], i) => { const sc = .85 + R() * .3; m4.compose(new THREE.Vector3(x, ground(x, z), z), qq.setFromAxisAngle(up, (R() - .5) * .25), new THREE.Vector3(sc, sc, 1)); vi.setMatrixAt(i, m4); bblock(.05, 1.25, .05, M.oak, x, ground(x, z) + .6, z); });
    vi.castShadow = vi.receiveShadow = true; scene.add(vi);
    for (let r = 0; r < 9; r++) { const z = -75 + r * 3.2, y = ground(87, z) + 1.0; bblock(34.5, .025, .025, M.oak, 86.8, y, z); }   // the rail along each row
  }
  // the woods of the deer park on the hill to the east, inside its pale
  for (let i = 0; i < (K.small ? 420 : 900); i++) {
    const x = 175 + R() * 330, z = -520 + R() * 1000;
    if (R() < .2 && Math.abs(z + 20) < 60 && x < 300) continue;   // a clearing where the deer graze
    T.push([x, z, 9 + R() * 7, 3.5 + R() * 2.5]);
  }
  // scattered trees along the river and the hedges
  for (let i = 0; i < 70; i++) { const z = -520 + R() * 1040, x = riverAt(z) + (R() < .5 ? -1 : 1) * (6 + R() * 8); T.push([x, z, 8 + R() * 6, 3 + R() * 2]); }
  for (let i = 0; i < 40; i++) { const x = -260 + R() * 200, z = R() < .5 ? -150 - R() * 300 : 150 + R() * 300; T.push([x, z, 7 + R() * 5, 3 + R() * 2]); }
  trees(T);
  // the park pale: a fence of cleft oak along the foot of the hill
  for (let z = -440; z < 440; z += 12) {
    const x = 162 + Math.sin(z * .01) * 8, x2 = 162 + Math.sin((z + 12) * .01) * 8;
    const y1 = ground(x, z), y2 = ground(x2, z + 12), L = Math.hypot(x2 - x, 12, y2 - y1);
    const p = block(.12, 1.8, L, M.logs, (x + x2) / 2, (y1 + y2) / 2 + .9, z + 6); p.rotation.set(-Math.atan2(y2 - y1, 12), Math.atan2(x2 - x, 12), 0, "YXZ");
  }
  // deer in the clearing: red deer, a stag among the hinds
  for (let i = 0; i < 7; i++) {
    const x = 195 + R() * 60, z = -50 + R() * 60, B = mtxF(x, ground(x, z), z, R() * 6.3, 0, 0, 1.15), c = new THREE.Color(0x7a5232), put = (g) => add(g, M.coat, B.clone(), true, c), graze = R() < .5;
    const bd = new THREE.CapsuleGeometry(.24, .7, 4, 10); bd.rotateX(Math.PI / 2); bd.translate(0, 1.0, 0); put(bd);
    put(limb([0, 1.08, .42], graze ? [0, .55, .8] : [0, 1.5, .62], .14, .09));
    put(ball(.1, 0, graze ? .45 : 1.55, graze ? .88 : .72, .85, .9, 1.4));
    for (const s2 of [-1, 1]) put(limb([s2 * .06, graze ? .55 : 1.63, graze ? .8 : .68], [s2 * .14, graze ? .62 : 1.72, graze ? .74 : .64], .03, .01, 4));
    if (i === 0) for (const s2 of [-1, 1]) { put(limb([s2 * .05, 1.66, .7], [s2 * .28, 2.15, .62], .025, .015, 5)); put(limb([s2 * .2, 1.98, .64], [s2 * .14, 2.2, .8], .018, .008, 4)); }
    for (const [lx, lz] of [[-.12, .4], [.12, .4], [-.12, -.38], [.12, -.38]]) put(limb([lx, .95, lz], [lx, .02, lz], .06, .03));
    put(limb([0, 1.08, -.48], [0, .95, -.58], .05, .02, 5));
  }
  // the warren: long low pillow mounds where the rabbits were kept
  const turf = new THREE.MeshStandardMaterial({ color: 0x3e5a24, roughness: 1 });   // grass as dark as the field round it
  for (let i = 0; i < 4; i++) { const x = 118 + i * 9, z = 40 + (i % 2) * 7, y = ground(x, z); const m = new THREE.Mesh(new THREE.SphereGeometry(1, 14, 8, 0, Math.PI * 2, 0, Math.PI / 2), turf); m.scale.set(2.6, .7, 8); m.position.set(x, y - .15, z); m.receiveShadow = true; scene.add(m); }

  // the palisade helper: a ring of upright logs round (cx, cz) at radius r, with gaps [angle, half angle]
  function palisade(cx, cz, r, y0, h, ...gaps) {
    const N = 36;
    for (let i = 0; i < N; i++) {
      const a1 = i / N * Math.PI * 2, a2 = (i + 1) / N * Math.PI * 2, am = (a1 + a2) / 2;
      if (gaps.some(([ga, gw]) => { let d = am - ga; while (d > Math.PI) d -= 2 * Math.PI; while (d < -Math.PI) d += 2 * Math.PI; return Math.abs(d) < gw; })) continue;
      logWall(cx + Math.cos(a1) * r, cz + Math.sin(a1) * r, cx + Math.cos(a2) * r, cz + Math.sin(a2) * r, h - .2, y0, [], 0);   // kept low enough to see over from the fire-step
    }
  }
}

// inside the house on the motte, or the kitchen beside it
const indoor = (x, z) => (Math.abs(x) < HALL.x1 + WING.w && z > WING.z0 && z < WING.z1) || (Math.abs(x - 1.6) < 2.8 && Math.abs(z - 6.9) < 1.9);
// tufts of grass on the banks and in the fields, not in the trodden yard, on the motte top, in the water or on the lane
const grass = (x, z) => { const r = Math.hypot(x, z); if (r < M_R + .5 || baileyEdge(x, z) > 1 || onBridge(x, z) !== null || laneDist(x, z) < 2.8) return false; const [px, pz] = pondLocal(x, z); if (Math.abs(px) < POND.w / 2 + 1 && Math.abs(pz) < POND.d / 2 + 1) return false; return shape(x, z) > WATER + .25 && Math.abs(x - riverAt(z)) > 5; };
// the moat, the fishpond and the river on the plan
function planExtra(c, P, k) {
  c.strokeStyle = "rgba(95,140,160,.9)"; c.lineWidth = MOAT * k * .8; c.beginPath(); const [a, b] = P(0, 0); c.arc(a, b, (M_FOOT + MOAT / 2) * k, 0, 7); c.stroke();
  c.save(); const [pa, pb] = P(POND.x, POND.z); c.translate(pa, pb); c.rotate(-POND.a); c.fillStyle = "rgba(95,140,160,.9)"; c.fillRect(-POND.w / 2 * k, -POND.d / 2 * k, POND.w * k, POND.d * k); c.restore();
  c.strokeStyle = "rgba(95,140,160,.9)"; c.lineWidth = 6 * k; c.beginPath(); for (let z = -200; z <= 200; z += 10) { const [x2, y2] = P(riverAt(z), z); z === -200 ? c.moveTo(x2, y2) : c.lineTo(x2, y2); } c.stroke();
}

export function start(host, D) {
  return run(host, D, {
    STOPS, START, land: LAND, mid: 700, sky: { name: "kloofendal_48d_partly_cloudy_puresky", az: 34.2 }, fine: 170, fineAt: [-12, 14], shape, floor, blocked, colour, build, bound: 460, seed: 1403, shadow: 70,
    indoor, grass, grassAt: { x: -10, z: 10, r: 120 }, plan: { x: -12, z: 12, r: 78 }, planExtra, sea: 0, harp: { x: -1, z: -3, r: 9 },
    people: true, birds: { kind: "rook", x: 0, z: 0, r: 260 }, flock: { x: -265, z: 150 }, kennel: { x: -32, z: 34 }, water: (x, z) => Math.abs(x - riverAt(z)),
    look: { fog: 0xc4ccc8, fogNear: 50, fogFar: 760, top: 0x8ea4b8, mid: 0xc4cfd3, low: 0xd9ddd6, sun: [-60, 70, 40], sunI: 2.0, hemi: .9, exposure: 1.0 },
  });
}
