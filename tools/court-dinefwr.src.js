/* Dinefwr: the chief seat of the kings of Deheubarth, on its crag above the Tywi, as it might have looked about 1250,
   when the castle of the Lord Rhys had been rebuilt in stone by his sons. Built on the shared court engine
   (tools/court3d.src.js); the words for each stop are in src/courts.py.
     npx esbuild court-dinefwr.src.js --bundle --minify --format=esm --target=es2020 --outfile=court-dinefwr.js
   What it rests on (see the page's "How we know"):
     - Coflein and Cadw (CM 001, SN 61152 21730): the castle on the crest at the west end of a ridge, with cliffs to the
       west and south falling to the Tywi; two enclosures side by side along the crag, with rock-cut ditches on the
       three open sides; the inner ward with a high curtain, the outer ward to the east in an upper and a lower terrace,
       the lower one closed by a bank and ditch;
     - the great round keep on the east side of the inner ward, about 12 m across, with a battered base and a
       roll-moulded string course, a door at first-floor level and a basement under a trapdoor, of the 1220s or 1230s
       (Rhys Gryg), of the same family as Bronllys, Skenfrith and Tretower;
     - the way in from the outer ward through a middle gate into a long, narrow, high-walled passage below the keep, to
       the inner gate on the south; the first Welsh gate beside the keep;
     - timber buildings against the curtain; stables, a smithy and a bakehouse in the outer ward;
     - the land: real heights round the castle (tools/bake_court.py), the Tywi on its flood plain below.
   The later buildings (the north tower, the hall block, the gatehouse of Edward's time) are left out, as they were
   not yet built. The hall and the other buildings in the wards, the people and the beasts are imagined. x is east and
   z is south, in metres, with the middle of the inner ward near 0, 0. */
import { run, landHeights, smooth } from "./court3d.src.js";
import { LAND } from "./court-dinefwr-land.js";

const B = landHeights(LAND);
const bumpC = (v, c, w) => { const k = Math.max(-1, Math.min(1, (v - c) / w)); return .5 * (1 + Math.cos(Math.PI * k)); };
const P = 2.5;   // the inner ward

// the crag: the castle's rock runs along a line from the west end of the inner ward to the bank at the east end
const SEG = [[-2, 1], [114, 3]], RAD = 22.5;
function sdRock(x, z) {
  const [x1, z1] = SEG[0], [x2, z2] = SEG[1], vx = x2 - x1, vz = z2 - z1, k = Math.max(0, Math.min(1, ((x - x1) * vx + (z - z1) * vz) / (vx * vx + vz * vz)));
  return Math.hypot(x - x1 - vx * k, z - z1 - vz * k) - RAD;
}
const zMid = (x) => 1 + 2 * (x + 2) / 116;
// the level of each part: the inner ward, the upper terrace and the lower terrace of the outer ward
const level = (x) => P - .8 * smooth(24, 36, x) - 1.8 * smooth(70, 80, x);
// how much a side is cliff: the south and the west, as far as the lower terrace
const cliffW = (x, z) => Math.max(smooth(zMid(x) + 2, zMid(x) + 10, z) * (1 - smooth(70, 96, x)), smooth(-4, -16, x));

// the keep: a round tower at the south-east angle of the inner ward
const KP = { x: 14.5, z: 10.5, r: 6.2, base: 7.4, top: 13, rin: 4.0 };
const KDA = Math.PI * 1.05, KD = [Math.cos(KDA), Math.sin(KDA)], KROOM = 4.72;   // the keep's door faces west into the ward; its room's floor above P
// the curtain of the inner ward, a loop from the keep round by the north and back to the keep
const CURT = [[KP.x, KP.z], [20, 2], [17, -12], [2, -17.5], [-15, -15], [-21, -3], [-17, 10], [1, 17], [KP.x, KP.z]];
const IG = { x: 5.05, z: 15.05 };   // the inner gate, in the curtain beside the keep
// the curtain's thickness and the height of its wall-walk; a point d along curtain run i, o in from its middle line
// towards the ward (whose middle is near -1, 0), and back
const CW = { T: 2.0, top: P + 7.2 };
function runFrame(i) {
  const [x1, z1] = CURT[i], [x2, z2] = CURT[i + 1], L = Math.hypot(x2 - x1, z2 - z1), ux = (x2 - x1) / L, uz = (z2 - z1) / L;
  const mx = (x1 + x2) / 2, mz = (z1 + z2) / 2; let nx = -uz, nz = ux;
  if (Math.hypot(mx + nx + 1, mz + nz) > Math.hypot(mx + 1, mz)) { nx = -nx; nz = -nz; }
  return { x1, z1, L, ux, uz, nx, nz };
}
const onRunD = (i, d, o) => { const f = runFrame(i); return [f.x1 + f.ux * d + f.nx * o, f.z1 + f.uz * d + f.nz * o]; };
const runAtD = (i, x, z) => { const f = runFrame(i), dx = x - f.x1, dz = z - f.z1; return [dx * f.ux + dz * f.uz, dx * f.nx + dz * f.nz, f.L]; };
// the timber stair up to the wall-walk, against the inside of the north-west curtain: from d0 (on the ground) to d1 (at
// the wall-walk), o0 to o1 in from the wall's middle line; a landing at the top, onto the wall
const DSTAIR = { run: 6, d0: 3.6, d1: 11.8, o0: CW.T / 2 + .05, o1: CW.T / 2 + 1.25, land: 1.3 };
// the passage: from the middle gate, over the cross ditch, along below the keep to the inner gate
const PW = [[24.5, 22.3], [.3, 20.3], [1, 17]], PE = [[20, 2], [24.5, 22.3]], MG = 16.3;   // the middle gate, along PE
const DX = 29.5;   // the rock-cut ditch between the wards
const BR = { x0: 24.6, x1: 34.6, z: 19, w: 1.3 };
const OG = { x: 117, z: 3 };   // the outer gate, on the bank
const HOUSES = [[-44, -74, .1], [-26, -82, -.2], [-8, -76, .3], [10, -84, .15], [-36, -100, .2], [-14, -104, -.1], [6, -108, .05], [470, 60, .4], [-140, 240, .2]];

// the Tywi, from Llandeilo bridge down past the castle's cliffs and away west across its meadows: [x, z]
const RIVER = [[-3200, 1050], [-2400, 900], [-2000, 700], [-1700, 380], [-1450, 60], [-1200, -180], [-900, -300], [-650, -230], [-450, -60], [-300, 180], [-120, 360], [100, 400], [350, 420], [550, 300], [750, 130], [1000, 40], [1300, -30], [1600, -130], [1900, -240], [2200, -400], [2450, -800], [2650, -1300], [3200, -1800]];
function riverAt(x) {
  for (let i = 0; i < RIVER.length - 1; i++) { const [x1, z1] = RIVER[i], [x2, z2] = RIVER[i + 1]; if (x >= x1 && x <= x2) return z1 + (z2 - z1) * (x - x1) / (x2 - x1); }
  return RIVER[x < 0 ? 0 : RIVER.length - 1][1];
}

function shape(x, z, b) {
  let h = b;
  const d = sdRock(x, z), L = level(x);
  if (d < 0) h = L + .12 * Math.sin(x * .4) * Math.sin(z * .5) * smooth(36, 44, x);   // the top of the crag, levelled
  else if (d < 160) {
    // falling away: in cliffs to the south and west, more gently on the north, where the ditches are
    const cl = cliffW(x, z), A = 3.5 + 15 * cl, s = .06 + .19 * cl;
    const prof = L - A * smooth(0, 9, d) - s * Math.max(0, d - 9);
    let w = 1; if (x > 114) w = 1 - smooth(116, 135, x);
    h = b + (Math.min(b, prof) - b) * w;
    h += .9 * Math.sin(x * .31 + z * .17) * Math.sin(z * .23 - x * .11) * cl * smooth(1, 4, d) * (1 - smooth(20, 40, d));   // crags in the cliff
  }
  // the rock-cut ditch between the inner and the outer ward
  h -= 4.6 * bumpC(x, DX, 3.9) * (1 - smooth(22, 32, Math.abs(z - 1)));
  // the ditch round the north of the inner ward
  if (x < 32 && x > -30 && z < 0) h -= 3.4 * bumpC(d, 4.5, 3.6) * smooth(-2, -10, z - zMid(x)) * (1 - smooth(-22, -32, x)) * (1 - smooth(26, 33, x));
  // the bank and ditch at the east end, with the causeway to the outer gate
  const wz = 1 - smooth(24, 32, Math.abs(z - OG.z));
  h += (1.4 * bumpC(x, OG.x, 2.6) - 3.2 * bumpC(x, OG.x + 6.5, 3.2) * smooth(2.4, 4.5, Math.abs(z - OG.z))) * wz;
  // the river in its bed
  const rd = Math.abs(z - riverAt(x));
  h -= 1.8 * (1 - smooth(4, 11, rd));
  return h;
}

// the way from the east along the ridge, from where the town would grow, and the track down to the meadows
const ROAD = [[2600, -320], [1800, -170], [1100, -90], [600, -40], [300, -8], [180, 2], [136, 3], [124, 3]];
const TRACKS = [[[136, 3], [158, 34], [168, 110], [150, 190], [96, 280], [0, 345], [-90, 318]], [[OG.x - 3, OG.z], [76, 2], [38, 12], [BR.x1 + .5, BR.z]], [[180, 2], [125, -40], [60, -66], [10, -92], [-40, -88]]];
function lineDist(Ln, x, z) {
  let best = 1e9;
  for (let i = 0; i < Ln.length - 1; i++) {
    const [x1, z1] = Ln[i], [x2, z2] = Ln[i + 1], vx = x2 - x1, vz = z2 - z1, k = Math.max(0, Math.min(1, ((x - x1) * vx + (z - z1) * vz) / (vx * vx + vz * vz)));
    best = Math.min(best, Math.hypot(x - x1 - vx * k, z - z1 - vz * k));
  }
  return best;
}
const laneDist = (x, z) => Math.min(lineDist(ROAD, x, z), ...TRACKS.map((Ln) => lineDist(Ln, x, z)));

// the hall, of timber on stone footings, along the north curtain; its dais at the west end
const HL = { x0: -12, x1: 4, z0: -13.25, z1: -5.75, foot: .5, h: 3.1 };
const DAIS = -9.6;

function onBridge(x, z, ground) {
  if (Math.abs(z - BR.z) > BR.w || x < BR.x0 || x > BR.x1) return null;
  const y1 = ground(BR.x1 + .4, BR.z);
  return P + (y1 - P) * (x - BR.x0) / (BR.x1 - BR.x0) + .12;
}
function floor(x, z, ground) {
  const b = onBridge(x, z, ground); if (b !== null) return b;
  // the keep (Ifan: "every building can be walked into"): up the timber stair on its west side to the landing, through
  // the door at first-floor level and into the round room inside; the wall-walk on its top all round
  const kx = x - KP.x, kz = z - KP.z, kr = Math.hypot(kx, kz), ka = kx * KD[0] + kz * KD[1], kl = -kx * KD[1] + kz * KD[0];
  if (Math.abs(kx + KP.r + 1.3) < .56 && kz > -6.6 && kz < -1.2) return P + .3 + Math.max(0, Math.min(15, (kz + 6.4) / .36)) * .28 + .04;   // the stair
  if (Math.abs(kx + KP.r + 1.1) < .8 && Math.abs(kz + .6) < .75) return P + KROOM;                                                    // the landing
  if (Math.abs(kl) < .65 && ka > KP.rin - .2 && ka < KP.r + .9) return P + KROOM;                                                      // the doorway
  if (kr < KP.rin) return P + KROOM;                                                                                                   // the room
  if (kr < KP.r - .3) return P + KP.top + .05;
  // the timber stair up to the wall-walk, its landing, and the wall-walk along the west and north-west curtain
  { const S3 = DSTAIR, [d, o] = runAtD(S3.run, x, z);
    if (o > S3.o0 - .06 && o < S3.o1 && d > S3.d0 && d < S3.d1 + S3.land) return P + (CW.top + .02 - P) * Math.min(1, (d - S3.d0) / (S3.d1 - S3.d0)); }
  for (const i of [5, 6]) { const [d, o, L] = runAtD(i, x, z); if (o > -.35 && o < CW.T / 2 + .03 && d > -.7 && d < L + .7) return CW.top + .02; }
  // the hall: its floor, and the dais at the west end
  if (x > HL.x0 && x < HL.x1 && z > HL.z0 && z < HL.z1) return x < DAIS ? P + .3 : P + .02;
  return ground(x, z);
}
function blocked(x, z) { return Math.abs(z - riverAt(x)) < 6; }
function colour(x, z, y, c) {
  const C = c.constructor, d = sdRock(x, z), cl = cliffW(x, z);
  if (d < -1) c.lerp(new C(x < 26 ? 0x857a62 : 0x80795a), x < 26 ? .55 : .3);   // the wards, worn by feet and hooves
  // bare rock in the cliffs and in the ditches
  if (d > -.5 && d < 30) c.lerp(new C(0x7c776b), .7 * cl * smooth(-.5, 2, d) * (1 - smooth(14, 30, d)));
  if (Math.abs(x - DX) < 3.6 && Math.abs(z - 1) < 26) c.lerp(new C(0x6e6a5c), .5);
  if (x < 30 && z < zMid(x) - 20 && d > 1.5 && d < 8) c.lerp(new C(0x6e6a5c), .4);
  const lane = laneDist(x, z); if (lane < 2.6) c.lerp(new C(0x8a7656), .7 * (1 - lane / 2.6));
  // the meadows of the Tywi, greener; the hay on the flood plain
  if (y < -50) c.lerp(new C(0x84a04c), .35);
  if (y > 60) c.lerp(new C(0x6e6a40), Math.min(.3, (y - 60) / 220));
}

// stops: where you stand [x, z] and where you look [x, y, z]
const TOPY = P + KP.top;
const STOPS = {
  arrive: [[176, -16], [30, P + 7, 4], 36],
  outergate: [[135, 3.2], [OG.x - 2, P - .5, OG.z], 56],
  outer: [[97, -5], [KP.x, P + 9, KP.z], 52],
  bridge: [[37.2, 19.2], [BR.x0 - 2, P + 2.6, 18.6]],
  passage: [[21.3, 18.9], [IG.x, P + 2.6, IG.z + .4]],
  ward: [[3.4, 9.5], [-6, P + 2.4, -8]],
  keep: [[1.5, 1.5], [KP.x, P + 8, KP.z], 58],
  hall: [[2.2, -9.4], [-11.5, P + 1.4, -9.5]],
  top: [[KP.x - 3.7, KP.z + 3.7], [-200, -62, 220], 62],
  river: [[-185, 262], [10, P + 4, 6], 34],
  park: [[135, -175], [12, P + 6, 4], 32],
  today: [[-62, -58], [5, P + 5, 0], 50],
};
const START = { x: 184, z: -16, yaw: Math.PI / 2 - .1 };

// ---------- the buildings ----------
function build(K) {
  const { THREE, scene, M, R, block, bblock, cyl, wallLine, wallSeg, roof, trees, fire, smoke, posts, walls, ground, table, bench, person, horse, hound, sheep, cow, goose, framedBox, logWall, DYE, along } = K;
  // people going about: in the town under the castle, on the road from the east, and between the gates
  K.walker([[180, 2], [125, -40], [60, -66], [10, -92], [-40, -88]], { woman: true, tunic: K.DYE.weld, veil: K.DYE.linen }, .9);
  K.walker([[600, -40], [300, -8], [180, 2]], { tunic: K.DYE.brown, hose: K.DYE.grey, hood: K.DYE.fawn }, 1.1);
  K.walker([[OG.x - 3, OG.z], [76, 2], [38, 12], [BR.x1 + .5, BR.z]], { arms: "spear", tunic: K.DYE.madder, hose: K.DYE.black, cloak: K.DYE.woad }, .9);
  const G = (x, z) => ground(x, z);
  const lowest = (pts) => Math.min(...pts.map(([x, z]) => G(x, z)));
  // a round tower or a tapering drum, its stone at true size
  function drum(x, z, r1, r2, y0, h, mat, seg = 30) {
    const g = new THREE.CylinderGeometry(r2, r1, h, seg, 1, true), uv = g.attributes.uv, ts = (mat.userData && mat.userData.ts) || 2, c = 2 * Math.PI * (r1 + r2) / 2;
    for (let i = 0; i < uv.count; i++) uv.setXY(i, uv.getX(i) * c / ts, uv.getY(i) * h / ts);
    const m = new THREE.Mesh(g, mat); m.position.set(x, y0 + h / 2, z); m.castShadow = m.receiveShadow = true; scene.add(m); return m;
  }
  // a parapet with merlons along the outer edge of a wall from (x1, z1) to (x2, z2); side 1 or -1 is the outside
  function parapet(x1, z1, x2, z2, T, y, side) {
    const L = Math.hypot(x2 - x1, z2 - z1), ux = (x2 - x1) / L, uz = (z2 - z1) / L, nx = -uz * side, nz = ux * side, o = T / 2 - .27;
    const a = [x1 + nx * o, z1 + nz * o], b = [x2 + nx * o, z2 + nz * o];
    wallSeg(a[0], a[1], b[0], b[1], .95, .54, M.rubble, y);
    const ry = -Math.atan2(uz, ux);
    for (let d = .7; d < L - .5; d += 2.1) bblock(1.05, .8, .54, M.rubble, a[0] + ux * d, y + 1.35, a[1] + uz * d, ry);
  }
  const outSide = (x1, z1, x2, z2, cx, cz) => { const L = Math.hypot(x2 - x1, z2 - z1), nx = -(z2 - z1) / L, nz = (x2 - x1) / L, mx = (x1 + x2) / 2, mz = (z1 + z2) / 2; return (mx + nx - cx) ** 2 + (mz + nz - cz) ** 2 > (mx - cx) ** 2 + (mz - cz) ** 2 ? 1 : -1; };
  const footOf = (x1, z1, x2, z2, side, off) => { const L = Math.hypot(x2 - x1, z2 - z1), nx = -(z2 - z1) / L * side, nz = (x2 - x1) / L * side; return lowest([0, .25, .5, .75, 1].map((k) => [x1 + (x2 - x1) * k + nx * off, z1 + (z2 - z1) * k + nz * off])) - .8; };
  const shutter = (x, y, z, w, h, ry) => bblock(w, h, .14, M.darkwood, x, y, z, ry);

  // ----- the great round keep -----
  {
    const { x, z, r } = KP, base = lowest([[x + r + 1, z], [x, z + r + 1], [x + r * .7, z + r * .7], [x - r, z]]) - 1.5, yT = P + KP.top;
    drum(x, z, KP.base, r, base, P + 2.4 - base, M.rubble, 34);                    // the battered base, spreading onto the rock
    // the drum of the tower, with the doorway left open through it at first-floor level
    drum(x, z, r, r, P + 2.4, KROOM - 2.4, M.rubble, 34); drum(x, z, r, r, P + KROOM + 2.15, yT - P - KROOM - 2.15, M.rubble, 34);
    { const th = Math.PI / 2 - KDA, gap = .11, hh = 2.15, g = new THREE.CylinderGeometry(r, r, hh, 34, 1, true, th + gap, Math.PI * 2 - 2 * gap), uv = g.attributes.uv, c = 2 * Math.PI * r, ts = (M.rubble.userData && M.rubble.userData.ts) || 2;
      for (let i = 0; i < uv.count; i++) uv.setXY(i, uv.getX(i) * c / ts, uv.getY(i) * hh / ts);
      const m = new THREE.Mesh(g, M.rubble); m.position.set(x, P + KROOM + hh / 2, z); m.castShadow = m.receiveShadow = true; scene.add(m); }
    // the passage through the wall, and the round room inside: its floor and ceiling of boards, a brazier, a table and benches
    // the passage's lining ends inside the drum's curve, not standing out of it
    { const ry = -KDA, mid = (KP.rin - .05 + r - .07) / 2, L = r - .07 - KP.rin + .05, [mx, mz] = [x + KD[0] * mid, z + KD[1] * mid], nx = -KD[1], nz = KD[0], y = P + KROOM;
      bblock(L, .2, 1.4, M.boards, mx, y - .1, mz, ry);
      [-1, 1].forEach((k) => bblock(L, 2.15, .3, M.rubble, mx + nx * k * .8, y + 1.07, mz + nz * k * .8, ry));
      bblock(L, .3, 1.9, M.rubble, mx, y + 2.3, mz, ry);
      // the door, swung back flat against the room's wall beside the doorway, so the way out stays open and light
      { const ph = KDA + (.65 + .58) / KP.rin, rr = KP.rin - .06, px = x + Math.cos(ph) * rr, pz = z + Math.sin(ph) * rr;
        bblock(1.1, 2.0, .07, M.darkwood, px, y + 1.0, pz, -Math.atan2(Math.cos(ph), -Math.sin(ph)));
        [.35, 1.65].forEach((hy) => bblock(1.0, .06, .02, M.iron, px - Math.cos(ph) * .045, y + hy, pz - Math.sin(ph) * .045, -Math.atan2(Math.cos(ph), -Math.sin(ph)))); }
      // the room's wall: limewashed plaster over the rubble, as the insides of such towers were, facing inwards; its
      // doorway left open (the same gap as the drum's outside)
      { const th = Math.PI / 2 - KDA, gap = .65 / KP.rin, wg = new THREE.CylinderGeometry(KP.rin, KP.rin, 3.9, 40, 1, true, th + gap, Math.PI * 2 - 2 * gap), wuv = wg.attributes.uv;
        for (let i = 0; i < wuv.count; i++) wuv.setXY(i, wuv.getX(i) * 2 * Math.PI * KP.rin / 2.4, wuv.getY(i) * 3.9 / 2.4);
        const ix = wg.index.array; for (let i = 0; i < ix.length; i += 3) { const t = ix[i]; ix[i] = ix[i + 2]; ix[i + 2] = t; }
        const nn = wg.attributes.normal; for (let i = 0; i < nn.count; i++) nn.setXYZ(i, -nn.getX(i), -nn.getY(i), -nn.getZ(i));
        const wall = new THREE.Mesh(wg, M.lime); wall.position.set(x, y + 1.95, z); wall.receiveShadow = true; scene.add(wall);
        // a plain timber door frame on the room side
        [-1, 1].forEach((k) => bblock(.14, 2.1, .16, M.oak, x + KD[0] * (KP.rin + .02) + nx * k * .72, y + 1.05, z + KD[1] * (KP.rin + .02) + nz * k * .72, ry + Math.PI / 2));
        bblock(1.6, .16, .16, M.oak, x + KD[0] * (KP.rin + .02), y + 2.12, z + KD[1] * (KP.rin + .02), ry + Math.PI / 2); }
      [y + .01, y + 3.9].forEach((yy, i) => { const d = new THREE.Mesh(new THREE.CircleGeometry(KP.rin + .05, 30), M.boards); d.rotation.x = i ? Math.PI / 2 : -Math.PI / 2; d.position.set(x, yy, z); d.receiveShadow = true; scene.add(d); });
      bblock(.7, .5, .7, M.rubble, x + 1.2, y + .25, z, 0); K.FL.add(x + 1.2, y + .52, z, .4);
      table(x - 1, z + .2, 2.4, .9, Math.PI / 2, y); bench(x - 1.75, z + .2, 2.2, Math.PI / 2, y); bench(x - .25, z + .2, 2.2, Math.PI / 2, y);
      bblock(1.0, .5, .55, M.oak, x + .6, y + .25, z + 3.2, .3); }
    { const t = new THREE.Mesh(new THREE.TorusGeometry(r + .04, .14, 6, 48), M.rubble); t.rotation.x = Math.PI / 2; t.position.set(x, P + 2.5, z); t.castShadow = true; scene.add(t); }   // the roll-moulded string course
    const flatUV = (g, ts) => { const p = g.attributes.position, uv = g.attributes.uv; for (let i = 0; i < uv.count; i++) uv.setXY(i, p.getX(i) / ts, p.getY(i) / ts); return g; };
    { const top = new THREE.Mesh(flatUV(new THREE.CircleGeometry(r, 34), 2), M.boards); top.rotation.x = -Math.PI / 2; top.position.set(x, yT + .02, z); top.receiveShadow = true; scene.add(top); }
    // the parapet and its merlons, round the wall-walk
    drum(x, z, r, r, yT, .95, M.rubble, 34);
    { const inner = new THREE.Mesh(new THREE.CylinderGeometry(r - .55, r - .55, .95, 34, 1, true), M.rubble); inner.material.side = THREE.DoubleSide; inner.position.set(x, yT + .47, z); scene.add(inner);
      const cap = new THREE.Mesh(flatUV(new THREE.RingGeometry(r - .55, r, 34), 1.15), M.rubble); cap.rotation.x = -Math.PI / 2; cap.position.set(x, yT + .95, z); scene.add(cap); }
    for (let i = 0; i < 16; i++) { const a = (i + .5) / 16 * Math.PI * 2; bblock(1.05, .8, .55, M.rubble, x + Math.cos(a) * (r - .27), yT + 1.35, z + Math.sin(a) * (r - .27), -a + Math.PI / 2); }
    // a low conical roof over the middle, inside the wall-walk
    { const cn = new THREE.Mesh(new THREE.ConeGeometry(4.0, 2.6, 24, 1, true), M.slate); cn.position.set(x, yT + 1.3, z); cn.castShadow = true; scene.add(cn); }
    // you cannot walk through it, but you can stand on the wall-walk
    for (let i = 0; i < 24; i++) { const a0 = i / 24 * 6.283, a1 = (i + 1) / 24 * 6.283; if (i !== Math.floor(KDA / 6.283 * 24)) walls.push([x + Math.cos(a0) * (r + .3), z + Math.sin(a0) * (r + .3), x + Math.cos(a1) * (r + .3), z + Math.sin(a1) * (r + .3), .4, base, yT]);
      walls.push([x + Math.cos(a0) * (r - .35), z + Math.sin(a0) * (r - .35), x + Math.cos(a1) * (r - .35), z + Math.sin(a1) * (r - .35), .2, yT + .1, yT + 2]); }
    // loops lighting the floors, and the door at first-floor level on the west, facing into the ward
    [[.4, P + 6.2], [1.6, P + 8.8], [2.6, P + 6.2], [3.6, P + 9.6], [4.6, P + 7.4], [5.4, P + 9.6]].forEach(([a, y]) => shutter(x + Math.cos(a) * (r + .03), y, z + Math.sin(a) * (r + .03), .22, 1.0, -a + Math.PI / 2));

    // the timber stair up to it, from the north, against the tower
    { const sx = x - r - 1.3;
      for (let i = 0; i < 16; i++) bblock(1.1, .08, .34, M.oak, sx, P + .3 + i * .28, z - 6.4 + i * .36, 0);
      { const run = 15 * .36 + .5, rise = 15 * .28 + .3, L = Math.hypot(run, rise), rx = -Math.atan2(rise, run);   // the two strings the treads are housed in
        [-1, 1].forEach((sd) => bblock(.08, .3, L, M.oak, sx + sd * .58, P + .3 + 15 * .28 / 2 - .12, z - 6.4 + 15 * .36 / 2, 0, rx)); }
      [[-6.4, .4], [-3.6, 2.6], [-.6, 4.6], [.4, 4.6]].forEach(([dz, hh]) => { bblock(.18, hh, .18, M.oak, sx - .5, P + hh / 2, z + dz, 0); bblock(.18, hh, .18, M.oak, sx + .5, P + hh / 2, z + dz, 0); });
      // the landing runs right to the tower's face, level with the doorway's floor; joists under it into the wall
      bblock(2.15, .14, 1.5, M.boards, sx + .5, P + 4.65, z - .6, 0);
      [-.55, .55].forEach((dz2) => bblock(2.1, .16, .14, M.oak, sx + .5, P + 4.5, z - .6 + dz2, 0));
      }   // the stair and landing are walked on (floor() above)
    // the watch fire's brazier on the top, and a light within
    const L = new THREE.PointLight(0xffc27a, 1.4, 6, 1.6); L.position.set(x, P + 5.5, z); scene.add(L);
  }

  // ----- the curtain of the inner ward -----
  const CUR = CW;
  for (let i = 0; i < CURT.length - 1; i++) {
    let [x1, z1] = CURT[i], [x2, z2] = CURT[i + 1]; const L0 = Math.hypot(x2 - x1, z2 - z1), ux = (x2 - x1) / L0, uz = (z2 - z1) / L0;
    // the runs that meet the keep start inside its wall; the others run a little into the next, so the corners close
    if (i === 0) { x1 += ux * (KP.r - .8); z1 += uz * (KP.r - .8); } else { x1 -= ux * .6; z1 -= uz * .6; }
    if (i === CURT.length - 2) { x2 -= ux * (KP.r - .8); z2 -= uz * (KP.r - .8); } else { x2 += ux * .6; z2 += uz * .6; }
    const side = outSide(x1, z1, x2, z2, -1, 0), y0 = footOf(x1, z1, x2, z2, side, 1.8), L = Math.hypot(x2 - x1, z2 - z1);
    const gaps = [];
    if (i === CURT.length - 2) gaps.push([Math.hypot(IG.x - x1, IG.z - z1), 2.8]);   // the inner gate
    if (i === 4) gaps.push([L * .55, 1.0]);                                                // a postern on the cliff
    wallLine(x1, z1, x2, z2, CUR.top - y0, CUR.T, M.rubble, gaps, y0, gaps.length ? (i === 4 ? P + 2.0 - y0 : P + 3.6 - y0) : 0);
    parapet(x1, z1, x2, z2, CUR.T, CUR.top, side);
  }
  // the inner gate: jambs of dressed stone and two oak leaves standing open
  {
    const [x1, z1] = CURT[CURT.length - 2], ux = (KP.x - x1), uz = (KP.z - z1), L = Math.hypot(ux, uz), ry = -Math.atan2(uz, ux);
    const at = (d, o) => [IG.x + ux / L * d - uz / L * o, IG.z + uz / L * d + ux / L * o];
    [-1, 1].forEach((k) => { const [jx, jz] = at(k * 1.45, 0); bblock(.3, 3.65, 2.1, M.rubble, jx, P + 1.8, jz, ry);
      // the leaf, swung back flat against the inside of the wall beside the opening, filling the opening's height
      const [lx, lz] = at(k * (1.4 + .69), -CUR.T / 2 - .08), leaf = block(1.38, 3.5, .12, M.boards, lx, P + 1.8, lz, ry); leaf.castShadow = true;
      for (let j = 0; j < 3; j++) { const [ix, iz] = at(k * (1.4 + .69), -CUR.T / 2 - .15); bblock(1.3, .12, .04, M.iron, ix, P + .6 + j * 1.2, iz, ry); }
      const [hx, hz] = at(k * 1.42, -CUR.T / 2 - .1); bblock(.12, 3.5, .12, M.oak, hx, P + 1.8, hz, ry); });
    [-1, 1].forEach((k) => { const [x, z] = at(0, k * (CUR.T / 2 + .02)); bblock(3.5, .5, .1, M.rubble, x, P + 3.82, z, ry); });
    { const [x, z] = at(0, 0); bblock(2.9, .08, CUR.T + .02, M.oak, x, P + 3.57, z, ry); }
  }
  // a timber stair up to the wall-walk, against the inside of the west curtain
  // two strings from the ground to a landing at the top of the wall, treads between them, posts under them and a hand
  // rail on the open side; you can climb it and walk the wall-walk (floor() above)
  { const S3 = DSTAIR, rise = CW.top - P, run = S3.d1 - S3.d0, n = Math.round(rise / .24), ang = Math.atan2(rise, run);
    const pt = (d, o) => onRunD(S3.run, d, o), [ax, az] = pt(0, 0), [bx, bz] = pt(1, 0), ry = -Math.atan2(bz - az, bx - ax);
    const tilted = (w, h, dd, mat, d, o, y) => { const [x, z] = pt(d, o), m = block(w, h, dd, mat, x, y, z, ry); m.rotation.set(0, ry, 0); m.rotateZ(ang); return m; };
    const yAt = (d) => P + rise * Math.max(0, Math.min(1, (d - S3.d0) / run)), L = Math.hypot(run, rise);
    [S3.o0 + .05, S3.o1 - .05].forEach((o) => tilted(L + .25, .3, .09, M.oak, (S3.d0 + S3.d1) / 2, o, P + rise / 2 - .12));
    for (let k = 1; k <= n; k++) { const d = S3.d0 + run * k / (n + 1), [x, z] = pt(d - .04, (S3.o0 + S3.o1) / 2); bblock(.3, .06, S3.o1 - S3.o0 - .06, M.boards, x, yAt(d) - .03, z, ry); }
    { const [x, z] = pt(S3.d1 + S3.land / 2, (S3.o0 + S3.o1) / 2 - .03); block(S3.land, .12, S3.o1 - S3.o0 + .06, M.boards, x, CW.top - .04, z, ry);
      const [jx, jz] = pt(S3.d1 + S3.land / 2, S3.o1 - .08); bblock(S3.land, .22, .14, M.oak, jx, CW.top - .2, jz, ry); }
    [[S3.d1 + S3.land - .09, CW.top - .1], [S3.d1 + .05, CW.top - .1], [S3.d0 + run * .66, yAt(S3.d0 + run * .66) - .3], [S3.d0 + run * .33, yAt(S3.d0 + run * .33) - .3]].forEach(([d, top]) => {
      const [x, z] = pt(d, S3.o1 - .08); bblock(.16, top - P + .3, .16, M.oak, x, (top + P - .3) / 2, z, ry); posts.push([x, z, .12]); });
    for (let d = S3.d0 + .25; d < S3.d1 + S3.land; d += 1.6) { const y = yAt(Math.min(d, S3.d1)), [x, z] = pt(d, S3.o1 - .06); bblock(.07, .95, .07, M.oak, x, y + .47, z, ry); }
    tilted(L - .3, .07, .07, M.oak, (S3.d0 + S3.d1) / 2 + .1, S3.o1 - .06, P + rise / 2 + .95);
    { const [x, z] = pt(S3.d1 + S3.land / 2, S3.o1 - .06); bblock(S3.land + .1, .07, .07, M.oak, x, CW.top + .95, z, ry); } }

  // ----- the passage: from the middle gate, below the keep, to the inner gate -----
  {
    const top = P + 6.4;
    for (let i = 0; i < PW.length - 1; i++) {
      const [x1, z1] = PW[i], [x2, z2] = PW[i + 1], side = outSide(x1, z1, x2, z2, 10, 10), y0 = footOf(x1, z1, x2, z2, side, 1.5);
      wallLine(x1, z1, x2, z2, top - y0, 1.5, M.rubble, [], y0); parapet(x1, z1, x2, z2, 1.5, top, side);
    }
    const [x1, z1] = PE[0], [x2, z2] = PE[1], side = outSide(x1, z1, x2, z2, 10, 10), y0 = footOf(x1, z1, x2, z2, side, 1.5);
    wallLine(x1, z1, x2, z2, top + .6 - y0, 1.8, M.rubble, [[MG, 2.5]], y0, P + 3.3 - y0); parapet(x1, z1, x2, z2, 1.8, top + .6, side);
    // the middle gate: a gate tower over the way in, its leaves open, and the bridge over the ditch
    const L = Math.hypot(x2 - x1, z2 - z1), ux = (x2 - x1) / L, uz = (z2 - z1) / L, gx = x1 + ux * MG, gz = z1 + uz * MG, ry = -Math.atan2(uz, ux);
    [-1, 1].forEach((k) => { bblock(.5, 3.4, 2.4, M.rubble, gx + ux * k * 1.5, P + 1.7, gz + uz * k * 1.5, ry + Math.PI / 2);
      const leaf = block(.12, 3.0, 1.2, M.boards, gx + ux * k * .65 - uz * -1.2, P + 1.5, gz + uz * k * .65 + ux * -1.2, ry + Math.PI / 2 * 0 + k * .2); leaf.castShadow = true; });
    // the bridge: planks on trestles over the rock-cut ditch, from a stone sill set into the far lip to the gate's sill
    { const xa = BR.x0 - .15, xb = BR.x1 + .4, ya = onBridge(BR.x0 + .01, BR.z, G), yb = onBridge(BR.x1 - .01, BR.z, G) + (onBridge(BR.x1 - .01, BR.z, G) - ya) * .4 / (BR.x1 - BR.x0), Lb = xb - xa, ang = Math.atan2(yb - ya, Lb), yAt = (x) => ya + (yb - ya) * (x - xa) / Lb;
      const dk = block(Lb, .16, BR.w * 2, M.boards, (xa + xb) / 2, (ya + yb) / 2 - .08, BR.z, 0); dk.rotateZ(ang);
      // the stringers under the deck, and the sill stone at the far end, bedded in the ground
      [-1, 1].forEach((k) => { const sg = block(Lb, .24, .2, M.oak, (xa + xb) / 2, (ya + yb) / 2 - .28, BR.z + k * (BR.w - .25), 0); sg.rotateZ(ang); });
      { const gy = G(xb - .3, BR.z); block(1.1, yb - .4 - (gy - .5), BR.w * 2 + .4, M.rubble, xb - .45, (yb - .4 + gy - .5) / 2, BR.z, 0); }
      // trestles: a cross beam under the stringers, and two legs down to the ditch floor, every 2.5 m or so
      for (let x = xa + 2.4; x < xb - 1.5; x += 2.45) {
        const yd = yAt(x) - .4; block(.22, .22, BR.w * 2 + .3, M.oak, x, yd - .11, BR.z, 0);
        [-1, 1].forEach((k) => { const pz = BR.z + k * (BR.w - .05), gy = G(x, pz) - .4; if (yd - gy > .2) cyl(.13, .15, yd - gy, M.oak, x, (yd + gy) / 2, pz, 8); });
      }
      // hand rails: posts at both ends and between, a rail along their tops all the way, and a lower rail
      [-1, 1].forEach((k) => { const pz = BR.z + k * (BR.w - .08), n = Math.ceil(Lb / 1.8);
        for (let i = 0; i <= n; i++) { const x = xa + .12 + (Lb - .24) * i / n, y = yAt(x); bblock(.1, 1.12, .1, M.oak, x, y + .5, pz, 0); }
        [1.05, .55].forEach((hh) => { const rl = block(Lb - .1, .09, .08, M.oak, (xa + xb) / 2, (ya + yb) / 2 + hh, pz, 0); rl.rotateZ(ang); }); }); }
  }

  // ----- the hall: timber on stone footings, with its hearth in the middle and the dais at the west end -----
  {
    const H = HL, cx = (H.x0 + H.x1) / 2, cz = (H.z0 + H.z1) / 2, w = H.x1 - H.x0, d = H.z1 - H.z0, y0 = P + H.foot;
    const door = [[5, 1.6]];   // in the south wall, near the east end (measured from the east)
    // the footings: a low stone wall all round, broken at the door
    [[[H.x0, H.z0], [H.x1, H.z0], []], [[H.x1, H.z0], [H.x1, H.z1], []], [[H.x1, H.z1], [H.x0, H.z1], door], [[H.x0, H.z1], [H.x0, H.z0], []]].forEach(([[a, b], [c, e], g]) => {
      const yb = lowest([[a, b], [c, e]]) - .4; wallLine(a, b, c, e, y0 - yb, .5, M.rubble, g, yb); });
    framedBox(cx, cz, w - .2, d - .2, H.h, y0, 0, { gaps: [[], [], door.map(([c, ww]) => [c - .1, ww]), []], lintel: 2.2 - H.foot + .5, brace: true });
    roof(cx, cz, w, d, y0 + H.h, 4.4, M.thatch, 0, .7, M.daub, .3);
    // the floor: rushes, and the dais of boards
    { const f = new THREE.Mesh(new THREE.PlaneGeometry(w - .5, d - .5), M.floor); f.rotation.x = -Math.PI / 2; f.position.set(cx, P + .03, cz); f.receiveShadow = true; scene.add(f);
      block(DAIS - H.x0 - .25, .3, d - .5, M.boards, (H.x0 + DAIS) / 2 + .1, P + .15, cz, 0).receiveShadow = true; }
    // the hearth, and the smoke going out by a louvre in the roof
    { const hx = -2, hz = cz; block(1.9, .14, 1.6, M.rubble, hx, P + .07, hz, 0); fire(hx, P + .14, hz, .95, 22, 12, true); smoke(hx, y0 + H.h + 4.6, hz, 6);
      block(1.0, .7, 1.0, M.thatch, hx, y0 + H.h + 4.5, hz, 0); posts.push([hx, hz, 1.0]); }
    // the high table on the dais, across the hall, with its bench behind it; tables down the sides, clear of the hearth and the door
    { const yd = P + .3; table(-10.5, cz, 4.4, .85, Math.PI / 2, yd); bench(-11.3, cz, 4.0, Math.PI / 2, yd);
      [[-10.45, cz - 1.3], [-10.5, cz + .2], [-10.55, cz + 1.4]].forEach(([x, z]) => { const c = cyl(.05, .04, .15, M.gold, x, yd + .9, z, 8); c.castShadow = false; });
      table(-4.3, -11.85, 7.4, .8, 0, P); bench(-4.3, -11.15, 7.0, 0, P); bench(-4.3, -12.6, 7.0, 0, P);
      table(-6, -7.15, 5.0, .8, 0, P); bench(-6, -7.85, 4.6, 0, P); bench(-6, -6.45, 4.6, 0, P);
      [[-6.5, -11.8], [-3, -11.9], [-7.4, -7.1], [-4.8, -7.2]].forEach(([x, z]) => cyl(.12, .1, .12, M.wood, x, P + .86, z, 8)); }
    // a hanging behind the high table
    { const hm = new THREE.MeshStandardMaterial({ map: K.hanging("#9c1f1a", "#d4a531", "#e8d9a0", "roundel"), roughness: .95, side: THREE.DoubleSide });
      hm.map.repeat.set(1.8, .9); const m = new THREE.Mesh(new THREE.PlaneGeometry(4.2, 1.8), hm); m.position.set(H.x0 + .25, P + .3 + 2.0, cz); m.rotation.y = Math.PI / 2; scene.add(m); }
    { const L = new THREE.PointLight(0xffc27a, 2.4, 9, 1.6); L.position.set(-9, P + 2.5, cz); scene.add(L); }
  }

  // ----- lean-to sheds against the west curtain: the kitchen and its store -----
  function leanTo(x1, z1, x2, z2, depth, h, side, y) {
    const L = Math.hypot(x2 - x1, z2 - z1), ux = (x2 - x1) / L, uz = (z2 - z1) / L, nx = -uz * side, nz = ux * side, o0 = CUR.T / 2, o1 = o0 + depth;
    // posts up to the wall plate at the eaves; the plate along their tops; rafters from a timber laid against the wall
    // (on stone corbels) down over the plate; boards on the rafters and thatch on the boards, running into the wall face
    // and out past the plate: every piece rests on the one under it (Ifan saw the roof float over posts that missed it)
    const rise = 1.1, k = rise / depth, ry = -Math.atan2(uz, ux), psi = Math.atan2(nx, nz), th = Math.atan(k);
    const at = (d, o) => [x1 + ux * d + nx * o, z1 + uz * d + nz * o];
    const ypl = y + h, U = (o) => ypl + .2 + (o1 - o) * k;   // the underside of the rafters at o
    for (let d = 0; d <= L + .01; d += L / Math.max(1, Math.round(L / 3))) { const [px, pz] = at(d, o1); bblock(.22, h + .3, .22, M.oak, px, y + (h - .3) / 2, pz, 0); posts.push([px, pz, .15]); }
    { const [px, pz] = at(L / 2, o1); bblock(L + .3, .2, .22, M.oak, px, ypl + .1, pz, ry); }                      // the wall plate
    { const [px, pz] = at(L / 2, o0 + .1); bblock(L + .3, .2, .2, M.oak, px, U(o0 + .1) - .1, pz, ry);             // the wall timber, on corbels
      for (let d = .3; d < L; d += 2.2) { const [cx2, cz2] = at(d, o0 + .1); bblock(.3, .22, .3, M.rubble, cx2, U(o0 + .1) - .31, cz2, ry); } }
    const oa = o0, ob = o1 + .55, lenS = (ob - oa) / Math.cos(th), ymid = (o) => U(o);
    for (let d = .15; d <= L + .01; d += L / Math.max(1, Math.round(L / .9))) { const [rx, rz] = at(d, (oa + ob) / 2); bblock(.1, .14, lenS, M.oak, rx, ymid((oa + ob) / 2) + .07, rz, psi, th); }
    { const om = (oa + ob) / 2, [bx, bz] = at(L / 2, om); bblock(L + .3, .04, lenS, M.boards, bx, ymid(om) + .16, bz, psi, th);
      const tf = block(L + .5, .28, lenS + .1, M.thatch, bx, ymid(om) + .32, bz, 0); tf.rotation.set(th, psi, 0, "YXZ"); }
    return [nx, nz];
  }
  {
    const [a, b] = [CURT[5], CURT[6]], ux = b[0] - a[0], uz = b[1] - a[1];
    const p = (k) => [a[0] + ux * k, a[1] + uz * k];
    const side = -outSide(a[0], a[1], b[0], b[1], -1, 0);
    const [nx, nz] = leanTo(...p(.15), ...p(.8), 3.2, 2.4, side, P);
    // the kitchen fire and its pots, the woodpile, the casks
    const [fx, fz] = p(.45); fire(fx + nx * 2.4, P, fz + nz * 2.4, .6, 10, 8); smoke(fx + nx * 2.2, P + 3.2, fz + nz * 2.2, 4);
    for (let i = 0; i < 4; i++) { const [cx, cz] = p(.68 + i * .025); cyl(.3, .3, .8, M.wood, cx + nx * 2.3, P + .4, cz + nz * 2.3, 10); }
    for (let i = 0; i < 12; i++) { const [lx, lz] = p(.2 + (i % 4) * .03); const l = cyl(.1, .1, 1.3, M.oak, lx + nx * 1.6, P + .1 + Math.floor(i / 4) * .2, lz + nz * 1.6, 7); l.rotation.set(0, Math.atan2(ux, uz), Math.PI / 2); }
  }
  // the bakehouse oven in the north-east corner of the ward, and the well
  { const ox = 12.5, oz = -9; const oven = new THREE.Mesh(new THREE.SphereGeometry(1.3, 18, 10, 0, Math.PI * 2, 0, Math.PI / 2), M.rubble); oven.position.set(ox, P, oz); oven.castShadow = true; scene.add(oven); posts.push([ox, oz, 1.35]);
    block(.8, .7, .2, M.darkwood, ox - 1.3, P + .35, oz + .2, Math.PI / 2); smoke(ox, P + 1.4, oz, 3); }
  { const wx = -4, wz = 5, RO = 1.05, RI = .68, top = P + .78, foot = Math.min(G(wx - RO, wz), G(wx + RO, wz), G(wx, wz - RO), G(wx, wz + RO)) - .3;
    drum(wx, wz, RO, RO, foot, top - foot, M.rubble, 28); posts.push([wx, wz, 1.1]);
    { const g = new THREE.CylinderGeometry(RI, RI, 2.6, 24, 1, true), ix = g.index.array, nn = g.attributes.normal, uv = g.attributes.uv;   // the shaft, its stones facing in
      for (let i = 0; i < ix.length; i += 3) { const t = ix[i]; ix[i] = ix[i + 2]; ix[i + 2] = t; }
      for (let i = 0; i < nn.count; i++) nn.setXYZ(i, -nn.getX(i), -nn.getY(i), -nn.getZ(i));
      for (let i = 0; i < uv.count; i++) uv.setXY(i, uv.getX(i) * 2 * Math.PI * RI / 1.15, uv.getY(i) * 2.6 / 1.15);
      const m = new THREE.Mesh(g, M.rubble); m.position.set(wx, top - 1.3, wz); m.receiveShadow = true; scene.add(m); }
    { const g = new THREE.RingGeometry(RI - .02, RO + .06, 28, 1), p2 = g.attributes.position, uv = g.attributes.uv; for (let i = 0; i < uv.count; i++) uv.setXY(i, p2.getX(i) / 1.15, p2.getY(i) / 1.15);   // the coping
      const m = new THREE.Mesh(g, M.rubble); m.rotation.x = -Math.PI / 2; m.position.set(wx, top, wz); m.receiveShadow = true; scene.add(m);
      const lip = new THREE.Mesh(new THREE.TorusGeometry(RO + .02, .06, 5, 28), M.rubble); lip.rotation.x = Math.PI / 2; lip.position.set(wx, top - .04, wz); scene.add(lip); }
    { const w = new THREE.Mesh(new THREE.CircleGeometry(RI, 24), M.water); w.rotation.x = -Math.PI / 2; w.position.set(wx, top - 2.3, wz); scene.add(w);
      const dark = new THREE.Mesh(new THREE.CircleGeometry(RI, 24), new THREE.MeshBasicMaterial({ color: 0x0b0c0b })); dark.rotation.x = -Math.PI / 2; dark.position.set(wx, top - 2.32, wz); scene.add(dark); }
    // the posts stand on the ring, in the middle of its thickness, and carry the roof's ridge beam
    const pr = (RI + RO) / 2, yr = top + 1.75;
    [-1, 1].forEach((k) => { bblock(.16, yr - top + .05, .16, M.oak, wx + k * pr, (yr + top) / 2, wz, 0); bblock(.5, .12, .2, M.oak, wx + k * pr, top + .06, wz, 0); });
    bblock(2 * pr + .5, .14, .14, M.oak, wx, yr + .05, wz, 0);
    roof(wx, wz, 2 * pr + .3, 1.3, yr - .32, .5, M.boards, 0, .15);
    // the windlass between the posts, its handle, the rope down to the bucket on the coping
    { const wl = cyl(.1, .1, 2 * pr - .16, M.oak, wx, top + .95, wz, 10); wl.rotation.z = Math.PI / 2;
      bblock(.06, .4, .06, M.iron, wx + pr + .14, top + .8, wz, 0); bblock(.06, .06, .26, M.iron, wx + pr + .14, top + .62, wz + .1, 0);
      const bx = wx + .2, bz = wz + RI + .15; cyl(.17, .14, .3, M.wood, bx, top + .15, bz, 12); bblock(.02, .02, .34, M.iron, bx, top + .38, bz, 0);
      const rx = wx + .2, ry0 = top + .95, rope = new THREE.Mesh(new THREE.CylinderGeometry(.015, .015, 1, 5), M.oak); const a = new THREE.Vector3(rx, ry0 - .1, wz), b = new THREE.Vector3(bx, top + .4, bz), mid = a.clone().add(b).multiplyScalar(.5);
      rope.position.copy(mid); rope.scale.y = a.distanceTo(b); rope.quaternion.setFromUnitVectors(new THREE.Vector3(0, 1, 0), b.clone().sub(a).normalize()); scene.add(rope);
      for (let i = 0; i < 6; i++) { const t = new THREE.Mesh(new THREE.TorusGeometry(.115, .018, 4, 12), M.oak); t.rotation.y = Math.PI / 2; t.position.set(rx - .25 + i * .07, ry0, wz); scene.add(t); } } }

  // ----- the outer ward: walls on the upper terrace, a palisade on the bank round the lower; its buildings -----
  {
    const zN = (x) => zMid(x) - 21, zS = (x) => zMid(x) + 21;
    // stone walls round the upper terrace, from the ditch to the step down
    [[[35, zN(35)], [72, zN(72)], -1], [[35, zS(35)], [72, zS(72)], 1]].forEach(([[x1, z1], [x2, z2], s]) => {
      const side = outSide(x1, z1, x2, z2, 50, 0), y0 = footOf(x1, z1, x2, z2, side, 1.4), top = level(x1) + 4.2;
      wallLine(x1, z1, x2, z2, top - y0, 1.4, M.rubble, [], y0); parapet(x1, z1, x2, z2, 1.4, top, side); void s; });
    // the palisade on the bank round the lower terrace, with the gate on the causeway
    const Y = (x, z) => G(x, z);
    logWall(72, zN(72), OG.x - 1.5, zN(OG.x) + 3, 3.4, Y, [], 1);
    logWall(OG.x - 1.5, zN(OG.x) + 3, OG.x - 1.9, OG.z - 2.12, 3.4, Y, [], 1);
    logWall(OG.x - 1.9, OG.z + 2.12, OG.x - 1.5, zS(OG.x) - 3, 3.4, Y, [], 1);
    // the sides of the way through the gate tower: the palisade goes on between its posts, so there is no gap
    [-1, 1].forEach((k) => logWall(OG.x - 1.75, OG.z + k * 2.12, OG.x + 1.75, OG.z + k * 2.12, 3.1, Y, [], 0));
    logWall(OG.x - 1.5, zS(OG.x) - 3, 72, zS(72), 3.4, Y, [], -1);
    // the outer gate: a timber tower over the way in
    { const gy = G(OG.x, OG.z), y0 = gy + 3.4;
      [[-1.9, -1.9], [1.9, -1.9], [-1.9, 1.9], [1.9, 1.9]].forEach(([a, b]) => { const py = G(OG.x + a, OG.z + b) - .5; bblock(.34, y0 - .1 - py, .34, M.oak, OG.x + a, (y0 - .1 + py) / 2, OG.z + b, 0); posts.push([OG.x + a, OG.z + b, .2]); });
      // a tie beam across the front and back under the floor, and braces from the posts up to it
      [-1.9, 1.9].forEach((a) => { bblock(.3, .3, 4.1, M.oak, OG.x + a, y0 - .26, OG.z, 0); [-1, 1].forEach((k) => bblock(.14, 1.25, .14, M.oak, OG.x + a, y0 - .78, OG.z + k * 1.42, 0, k * .72)); });
      block(4.4, .22, 4.4, M.boards, OG.x, y0, OG.z, 0);
      framedBox(OG.x, OG.z, 4.2, 4.2, 2.2, y0 + .1, 0, { mid: false });
      roof(OG.x, OG.z, 4.2, 4.2, y0 + 2.3, 1.8, M.thatch, Math.PI / 2, .5, M.daub, .2);
      // the two leaves, hung on the inner posts and swung back flat against the palisade inside, as tall as the opening
      [-1, 1].forEach((k) => { const lz = OG.z + k * 2.85, ly = G(OG.x - 2.12, lz); const leaf = block(.12, y0 - .3 - ly, 1.45, M.boards, OG.x - 2.12, (y0 - .3 + ly) / 2, lz, 0); leaf.castShadow = true;
        [.25, .75].forEach((f) => bblock(.04, .12, 1.4, M.iron, OG.x - 2.2, ly + (y0 - .3 - ly) * f, lz, 0)); }); }
    // the buildings: a stable, a smithy, a bakehouse and a barn, of timber on low stone footings, thatched
    const shed = (cx, cz, w, d, h, door, o = {}) => {
      const y = lowest([[cx - w / 2, cz - d / 2], [cx + w / 2, cz - d / 2], [cx - w / 2, cz + d / 2], [cx + w / 2, cz + d / 2]]) + .02;
      block(w + .3, .55 + (G(cx, cz) - y) + .2, d + .3, M.rubble, cx, y - .1 + (.55 + (G(cx, cz) - y) + .2) / 2 - .1, cz, 0);
      framedBox(cx, cz, w, d, h, y + .45, 0, { gaps: door, lintel: 2.0, stud: .7 });
      roof(cx, cz, w, d, y + .45 + h, Math.min(3.4, d * .5), o.mat || M.thatch, 0, .6, M.daub, .3);
      return y + .45;
    };
    shed(88, -13.2, 15, 5.6, 2.6, [[], [], [[3.5, 2.2], [11, 2.2]], []]);             // the stable, its doors on the south
    shed(51, -13.8, 12, 6, 3.0, [[], [], [[6, 2.6]], []]);                             // the barn and store
    const ys = shed(104, 13.6, 6.5, 5, 2.5, [[[4.5, 2.0]], [], [], []]);               // the smithy, open to the north
    { fire(103, ys, 14.2, .6, 12, 9); smoke(103, ys + 5, 13.6, 4); block(.7, .6, .5, M.iron, 101.8, ys + .3, 12.2, 0); block(.4, .7, .4, M.darkwood, 101.8, ys + .35 - .65, 12.2, 0); }
    const yb = shed(86, 15, 7, 5, 2.4, [[[3.5, 1.6]], [], [], []]);                   // the bakehouse
    smoke(84.5, yb + 4.6, 15.4, 4);
    // a horse trough, hay, a cart
    block(2.4, .5, .6, M.oak, 92, G(92, -8.8) + .25, -8.8, 0);
    for (let i = 0; i < 3; i++) cyl(.7, .7, 1.1, M.thatch, 74 + i * 1.6, G(74 + i * 1.6, -14) + .55, -14, 12);
    { const cx = 62, cz = 9, ry = .3, grp = new THREE.Group(), WR = .62, ax = .15;
      const wy = Math.min(G(...along(cx, cz, ry, ax, -.86)), G(...along(cx, cz, ry, ax, .86))) + WR - .03;   // the axle's height: the lower wheel on the ground
      grp.position.set(cx, wy, cz); grp.rotation.y = ry; scene.add(grp);
      const put = (m, x, y, z) => { m.position.set(x, y, z); grp.add(m); return m; };
      // the axle, right through both hubs
      put(cyl(.06, .06, 1.95, M.oak, 0, 0, 0, 8), ax, 0, 0).rotation.x = Math.PI / 2;
      // each wheel: a felloe (the rim) of oak, a hub, and twelve spokes
      [-1, 1].forEach((k) => { const w = new THREE.Group(); put(w, ax, 0, k * .86);
        const rim = new THREE.Mesh(new THREE.TorusGeometry(WR - .05, .05, 6, 28), M.darkwood); rim.castShadow = true; w.add(rim);
        const hub = new THREE.Mesh(new THREE.CylinderGeometry(.11, .11, .26, 10), M.darkwood); hub.rotation.x = Math.PI / 2; hub.castShadow = true; w.add(hub);
        for (let i = 0; i < 12; i++) { const a = i / 12 * Math.PI * 2, sp = new THREE.Mesh(new THREE.BoxGeometry(.035, WR - .14, .045), M.oak); sp.position.set(Math.cos(a) * (WR / 2), Math.sin(a) * (WR / 2), 0); sp.rotation.z = a - Math.PI / 2; sp.castShadow = true; w.add(sp); } });
      // the bed: two side beams on the axle, cross bearers, boards, and low side rails on short stakes
      const tilt = Math.atan2(WR - .1, 2.6);   // at rest it tips forward onto its shafts
      const bed = new THREE.Group(); put(bed, ax, .1, 0); bed.rotation.z = tilt;
      const bp = (m, x, y, z) => { m.position.set(x, y, z); bed.add(m); return m; };
      [-1, 1].forEach((k) => { bp(block(2.6, .12, .12, M.oak, 0, 0, 0, 0), -.3, 0, k * .6); bp(block(3.1, .08, .08, M.oak, 0, 0, 0, 0), -1.5, -.02, k * .55); });   // side beams, and the shafts going on forward
      [-1.4, -.5, .4, .9].forEach((x) => bp(block(.1, .08, 1.3, M.oak, 0, 0, 0, 0), x, .1, 0));
      bp(block(2.5, .05, 1.36, M.boards, 0, 0, 0, 0), -.3, .165, 0);
      for (let i = 0; i < 6; i++) [-1, 1].forEach((k) => bp(block(.06, .45, .06, M.oak, 0, 0, 0, 0), -1.45 + i * .46, .4, k * .65));
      [-1, 1].forEach((k) => [.35, .6].forEach((hh) => bp(block(2.5, .06, .05, M.oak, 0, 0, 0, 0), -.3, hh, k * .66)));
      posts.push([cx, cz, 1.4]); }
  }

  // ----- the crags: bare rock breaking through in the cliffs and the ditches -----
  {
    const RK = [], nearStop = (x, z) => Object.values(STOPS).some(([[sx, sz]]) => Math.hypot(x - sx, z - sz) < 8);
    for (let i = 0; i < 900 && RK.length < (K.small ? 80 : 140); i++) {
      const x = -60 + R() * 150, z = -50 + R() * 110, d = sdRock(x, z), cl = cliffW(x, z);
      if (d < 1.5 || d > 26 || cl < .4 || nearStop(x, z) || laneDist(x, z) < 4) continue;
      RK.push([x, z, .6 + R() * R() * 2.8]);
    }
    for (let i = 0; i < 30; i++) { const x = DX + (R() - .5) * 5, z = -20 + R() * 44; if (Math.abs(z - BR.z) < 3) continue; RK.push([x, z, .5 + R() * 1.2]); }
    K.rocks(RK.map(([x, z, k]) => [x, z, k * .7]));
  }

  // ----- the Welsh town, perhaps on the flat ground north of the castle, and huts on the meadows -----
  HOUSES.forEach(([x, z, a]) => {
    K.cottage(x, z, a, { w: 6, d: 4, h: 1.95, rh: 2.2, mat: M.rubble, smoke: 1 });   // you can walk in: a hearth, a bed, a bench
  });

  // ----- the water: the Tywi -----
  {
    const Pp = [], I = [];
    for (let x = -3200, k = 0; x <= 3200; x += 8, k++) {
      const z = riverAt(x), y = Math.max(G(x, z - 7), G(x, z - 3.5), G(x, z), G(x, z + 3.5), G(x, z + 7), G(x - 6, z), G(x + 6, z)) + .9;
      Pp.push(x, y, z - 7, x, y, z + 7);
      if (k) { const a = (k - 1) * 2; I.push(a, a + 1, a + 2, a + 1, a + 3, a + 2); }
    }
    const rg = new THREE.BufferGeometry(); rg.setAttribute("position", new THREE.Float32BufferAttribute(Pp, 3)); rg.setIndex(I); rg.computeVertexNormals();
    const wm = new THREE.Mesh(rg, M.water); wm.material.polygonOffset = true; wm.material.polygonOffsetFactor = -2; scene.add(wm);
  }

  // ----- beyond the surveyed land: the hills going on -----
  {
    const half = LAND.size / 2, S3 = 12000, n = 80, g = new THREE.PlaneGeometry(S3, S3, n, n); g.rotateX(-Math.PI / 2);
    const p = g.attributes.position, col = [], c = new THREE.Color(), grass = new THREE.Color(0x6f8a45), moor = new THREE.Color(0x7a6a42);
    for (let i = 0; i < p.count; i++) {
      const x = p.getX(i), z = p.getZ(i);
      let y;
      if (Math.abs(x) < half - 1 && Math.abs(z) < half - 1) y = -400;
      else { const cx = Math.max(-half, Math.min(half, x)), cz = Math.max(-half, Math.min(half, z)), e = G(cx, cz), d = Math.hypot(x - cx, z - cz); y = e + d * .04 * smooth(0, 400, d) + 70 * Math.sin(x * .0013 + 1) * Math.sin(z * .0017 + .4) * smooth(0, 900, d); }
      p.setY(i, y);
      c.copy(grass).lerp(moor, Math.min(.6, Math.max(0, (y - 120) / 300)));
      col.push(c.r, c.g, c.b);
    }
    g.setAttribute("color", new THREE.Float32BufferAttribute(col, 3)); g.computeVertexNormals();
    scene.add(new THREE.Mesh(g, new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 1 })));
  }

  // ----- trees: woods on the steep sides of the crag, the old oaks of the park standing apart, alders by the river -----
  // no tree in the way of the castle from the stops that look at it from afar
  const SIGHT = ["arrive", "park", "today"].map((k) => { const [[sx, sz], [lx, , lz]] = STOPS[k]; return [[sx, sz], [lx, lz]]; });
  const TR = [], clear = (x, z) => Object.values(STOPS).every(([[sx, sz]]) => Math.hypot(x - sx, z - sz) > 18) && SIGHT.every((Ln) => lineDist(Ln, x, z) > 12);
  const offRock = (x, z) => sdRock(x, z) > 14 && !(Math.abs(z - zMid(x)) < 12 && x > 110 && x < 260) && HOUSES.every(([hx, hz]) => Math.hypot(x - hx, z - hz) > 10);
  // the hanging wood on the slopes below the cliffs
  for (let i = 0; i < (K.small ? 500 : 1000); i++) {
    const x = -400 + R() * 900, z = -150 + R() * 550, d = sdRock(x, z), y = G(x, z);
    if (d < 16 || y < -50 || laneDist(x, z) < 5 || !clear(x, z) || !offRock(x, z)) continue;
    if (cliffW(x, z) < .3 && R() < .85) continue;   // the north side is open park
    TR.push([x, z, 9 + R() * 8, 3 + R() * 2.4]);
  }
  // the park: great oaks standing apart, and woods further off
  for (let i = 0; i < (K.small ? 260 : 520); i++) {
    const x = -1600 + R() * 3600, z = -1600 + R() * 1500, y = G(x, z);
    if (!offRock(x, z) || laneDist(x, z) < 6 || !clear(x, z) || Math.abs(z - riverAt(x)) < 20) continue;
    const near = Math.hypot(x - 90, z + 150) < 260;
    if (Math.hypot(x - 90, z + 110) < 70 || Math.hypot(x - 110, z + 140) < 40) continue;
    if (near && R() < .7) continue;
    TR.push([x, z, (near ? 13 : 10) + R() * 7, (near ? 4.4 : 3.2) + R() * 2.6]); void y;
  }
  for (let i = 0; i < 1400; i++) { const x = -3000 + R() * 6000, z = -2800 + R() * 5600, y = G(x, z); if (y < -40 || Math.hypot(x, z) < 700 || laneDist(x, z) < 8) continue; if (R() < .55) TR.push([x, z, 10 + R() * 8, 3.4 + R() * 2.4]); }
  for (let i = 0; i < 260; i++) { const x = -2400 + R() * 4800, z = riverAt(x) + (R() < .5 ? -1 : 1) * (10 + R() * 12); if (!clear(x, z)) continue; TR.push([x, z, 7 + R() * 5, 2.6 + R() * 1.8]); }
  trees(TR);

  // ----- the people of the castle, about 1250, and their beasts -----
  // the watch at the gates and on the keep
  person(OG.x - 3.2, OG.z - 2.6, Math.PI / 2 + .3, { arms: "spear", tunic: DYE.madder, hose: DYE.black, cloak: DYE.woad, beard: true });
  person(OG.x - 3.2, OG.z + 2.4, Math.PI / 2 - .3, { arms: "spear", tunic: DYE.woad, hose: DYE.black, cloak: DYE.green });
  person(BR.x0 - 1.6, BR.z - 1.4, -Math.PI / 2 + .4, { arms: "spear", tunic: DYE.green, hose: DYE.brown, cloak: DYE.madder, beard: true });
  person(IG.x + 1.2, IG.z - 2.0, Math.PI * .8, { arms: "spear", tunic: DYE.rust, hose: DYE.black, cloak: DYE.woad });
  { const a = -.5; person(KP.x + Math.cos(a) * 4.8, KP.z + Math.sin(a) * 4.8, -a - Math.PI / 2, { arms: "spear", tunic: DYE.woad, hose: DYE.black, cloak: DYE.fawn, y: P + KP.top + .05 }); }
  // the hall: the lord at the high table with his wife and his chief men, the household down the sides, the bard by the dais
  { const yd = P + .3, cz = (HL.z0 + HL.z1) / 2;
    person(-11.3, cz - .2, Math.PI / 2, { sit: .47, y: yd, tunic: DYE.madder, hose: DYE.black, cloak: DYE.woad, beard: true, hair: 0x3d2a1b, arms: "table" });
    person(-11.3, cz + 1.1, Math.PI / 2, { sit: .47, y: yd, woman: true, tunic: DYE.green, veil: DYE.linen });
    person(-11.3, cz - 1.5, Math.PI / 2, { sit: .47, y: yd, tunic: DYE.plum, hose: DYE.black, beard: true });
    { const bx = -8.6, bz = cz + 1.9, ry = -Math.PI / 2 - .5, fx = Math.sin(ry), fz = Math.cos(ry);
      person(bx, bz, ry, { arms: "hold", tunic: DYE.weld, hose: DYE.brown, beard: true, hair: 0x9a9184 });
      const hx = bx + fx * .32, hz = bz + fz * .32;   // his harp: the pillar, the neck and the soundbox
      bblock(.05, .8, .05, M.oak, hx + Math.cos(ry) * .14, P + 1.0, hz - Math.sin(ry) * .14, ry, 0, .15);
      bblock(.05, .05, .42, M.oak, hx, P + 1.38, hz, ry + Math.PI / 2, 0, .3);
      bblock(.09, .74, .12, M.darkwood, hx - Math.cos(ry) * .12, P + .98, hz + Math.sin(ry) * .12, ry, 0, -.2); }
    [[-7, -11.15, 0], [-4.5, -11.15, 0], [-2, -12.6, Math.PI], [-6, -12.6, Math.PI], [-7.5, -7.85, Math.PI], [-4.4, -6.45, 0]].forEach(([x, z, ry], i) => person(x, z, ry, { sit: .47, tunic: [DYE.rust, DYE.woad, DYE.green, DYE.fawn, DYE.madder, DYE.brown][i], hose: DYE.black, beard: i % 2 === 0, arms: i % 3 ? "table" : "" }));
    person(.7, -12.3, -Math.PI / 2, { arms: "work", woman: true, tunic: DYE.weld, veil: DYE.linen });
    hound(-1, -10.8, 1.2, 0x6a5440, true); }
  // the ward: the cook at the kitchen, a woman at the well, a man at the oven, hounds and geese
  person(-16.5, 4.5, -Math.PI / 2 + .3, { arms: "work", tunic: DYE.brown, hose: DYE.grey, hood: DYE.fawn });
  person(-2.6, 5.4, -1.2, { arms: "work", woman: true, tunic: DYE.woad, veil: 0xd9cfb8 });
  person(11.0, -7.6, Math.PI * .7, { arms: "work", tunic: DYE.fawn, hose: DYE.brown, beard: true });
  hound(4, -2, 1, 0x8f7454, true); hound(6, -3.3, -2, 0xd8cdb8);
  for (let i = 0; i < 6; i++) goose(-12 + R() * 4, 3 + R() * 4, R() * 6.3);
  // the outer ward: grooms with the horses, the smith, the baker; a rider coming in
  horse(91, -7.2, Math.PI, 0x6b3d22, true); horse(85, -7.6, Math.PI + .1, 0x2b2420); horse(81, -8.4, Math.PI - .2, 0x9a8a78);
  person(88.5, -6, .4, { tunic: DYE.fawn, hose: DYE.brown, hood: DYE.green });
  person(101.5, 11.4, Math.PI * .9, { arms: "work", tunic: DYE.brown, hose: DYE.black, beard: true });
  person(84, 12, .2, { arms: "work", woman: true, tunic: DYE.rust, veil: DYE.linen });
  horse(146, 3.5, Math.PI / 2, 0xd8d0c4, true); person(143.5, 1.5, Math.PI / 2, { tunic: DYE.woad, hose: DYE.black, cloak: DYE.madder, free: true });
  hound(150, 6, Math.PI / 2, 0xd8cdb8);
  // the park: the white cattle of Dinefwr with their black ears and muzzles, and their herdsman; sheep on the hill
  for (let i = 0; i < 22; i++) { const a = R() * 6.3, r = Math.sqrt(R()) * 55; cow(88 + Math.cos(a) * r * 1.4, -108 + Math.sin(a) * r, R() * 6.3, 0xe6e1d6, 0x1a1816); }
  person(118, -124, -1.2, { tunic: DYE.fawn, hose: DYE.brown, cloak: DYE.green, hood: DYE.brown, free: true });
  for (let i = 0; i < 40; i++) { const a = R() * 6.3, r = Math.sqrt(R()) * 50; sheep(380 + Math.cos(a) * r * 1.5, -330 + Math.sin(a) * r, R() * 6.3, R()); }
  person(352, -300, -.8, { tunic: DYE.grey, hose: DYE.brown, cloak: DYE.fawn, hood: DYE.brown, free: true });
  hound(356, -296, -.6, 0x2b2420);
  // black cattle on the meadows by the river
  for (let i = 0; i < 12; i++) { const x = -260 + R() * 160, z = riverAt(x) - 40 - R() * 60; cow(x, z, R() * 6.3); }
}

// inside the hall
const indoor = (x, z) => (x > HL.x0 + .3 && x < HL.x1 - .3 && z > HL.z0 + .3 && z < HL.z1 - .3) || Math.hypot(x - KP.x, z - KP.z) < KP.rin;
// tufts of grass everywhere but the wards, the lanes and the river
const grass = (x, z) => { if (sdRock(x, z) < 0) return false; if (laneDist(x, z) < 2.8 || Math.abs(z - riverAt(x)) < 9) return false; return true; };
function planExtra(c, P2, k) {
  // the rock-cut ditches
  c.strokeStyle = "rgba(110,100,80,.8)"; c.lineWidth = 5 * k;
  c.beginPath(); { const [a, b] = P2(DX, -22), [e, f] = P2(DX, 24); c.moveTo(a, b); c.lineTo(e, f); } c.stroke();
  c.beginPath(); { const [a, b] = P2(OG.x + 6.5, -20), [e, f] = P2(OG.x + 6.5, 26); c.moveTo(a, b); c.lineTo(e, f); } c.stroke();
}

export function start(host, D) {
  return run(host, D, {
    STOPS, START, land: LAND, fine: 260, fineAt: [50, 2], mid: 1600, cliffs: true, sky: { name: "kloofendal_48d_partly_cloudy_puresky", az: 34.2 }, shape, floor, blocked, colour, build, bound: 900, seed: 1250, shadow: 90, far: 9000,
    indoor, grass, grassAt: { x: 50, z: 0, r: 170 }, plan: { x: 48, z: 3, r: 80 }, planExtra, harp: { x: -9, z: -9.5, r: 7 },
    people: true, birds: { kind: "rook", x: 40, z: -60, r: 420 }, flock: { x: 380, z: -330 }, kennel: { x: 4, z: -2 }, water: (x, z) => Math.abs(z - riverAt(x)),
    look: { fog: 0xc8d0d2, fogNear: 300, fogFar: 9000, top: 0x7f9fbd, mid: 0xc1ccd4, low: 0xd6dde0, sun: [-35, 58, 40], sunI: 2.1, hemi: .9, exposure: 1.0 },
  });
}
