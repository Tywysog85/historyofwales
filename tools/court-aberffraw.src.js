/* Aberffraw: the chief court of the kings of Gwynedd on Ynys Môn, as it might have looked about 1230, when Llywelyn ab
   Iorwerth took the title Prince of Aberffraw and Lord of Snowdon. Built on the shared court engine
   (tools/court3d.src.js); the words for each stop are in src/courts.py.
     npx esbuild court-aberffraw.src.js --bundle --minify --format=esm --target=es2020 --outfile=court-aberffraw.js
   What it rests on (see the page's "How we know"):
     - Coflein 401126 and the Gatehouse record (SH 35450 68920): excavations in 1973-74, 1979 and 1987-88 found part of
       a rectilinear enclosure with at least one rounded corner, its ditch recut at least once and traced for 70 m
       running north-north-east to south-south-west; a radiocarbon date of about AD 27-387; the probable site of the
       llys, partly taken down in 1317; the traditional site, 650 m west-south-west, gave only remains of the 1700s;
     - St Beuno's church in the south-west of the village, its nave and chancel of the 1100s, and the Romanesque arch
       with the heads of rams and bulls in its west wall;
     - the land: real heights round the village (tools/bake_court.py), the Ffraw running past it to the bay, the dunes
       of Tywyn Aberffraw, and Eryri and Llŷn across the water (drawn as a far skyline, at their true bearings and
       a little higher than the eye would measure them).
   No building of the court has been found. Its hall, chamber and service buildings are drawn after Llys Rhosyr, the
   court of the same princes on Môn that has been dug; their places in the enclosure, the size of the enclosure, the
   village houses, the people and the beasts are imagined. x is east and z is south, in metres, with the excavated
   ditch at 0, 0. Positions in the court are given along the enclosure (s, to the north-north-east) and across it
   (t, to the east-south-east), and turned into x, z by W(s, t). */
import { run, landHeights, smooth } from "./court3d.src.js";
import { LAND } from "./court-aberffraw-land.js";

const B = landHeights(LAND);
const bumpC = (v, c, w) => { const k = Math.max(-1, Math.min(1, (v - c) / w)); return .5 * (1 + Math.cos(Math.PI * k)); };
const SEA = -12.3;   // the land at the excavated ditch is 13.3 m above the datum; the sea at a middling tide, 1 m above it

// the enclosure, its long sides running north-north-east like the excavated ditch
const CX = -25, CZ = 5, UA = .342, UB = -.94, RY = 1.222;
const W = (s, t) => [CX + s * UA - t * UB, CZ + s * UB + t * UA];
const loc = (x, z) => [(x - CX) * UA + (z - CZ) * UB, -(x - CX) * UB + (z - CZ) * UA];
const EN = { hs: 36, ht: 28, r: 9 };
function sdEnc(s, t) { const qx = Math.abs(s) - EN.hs + EN.r, qz = Math.abs(t) - EN.ht + EN.r; return Math.hypot(Math.max(qx, 0), Math.max(qz, 0)) + Math.min(Math.max(qx, qz), 0) - EN.r; }
const L0 = B(...W(0, 0));   // the yard, levelled a little
const GATE_S = 0;           // the gate in the west side

// the Ffraw, from the north past the village to the bay: [x, z]
const RIVER = [[190, -2100], [200, -1200], [205, -600], [205, -150], [208, 120], [215, 330], [238, 650], [190, 900], [40, 1040], [-260, 1130], [-560, 1280], [-860, 1450], [-1200, 1640], [-1700, 1900]];
function lineDist(Ln, x, z) {
  let best = 1e9;
  for (let i = 0; i < Ln.length - 1; i++) {
    const [x1, z1] = Ln[i], [x2, z2] = Ln[i + 1], vx = x2 - x1, vz = z2 - z1, k = Math.max(0, Math.min(1, ((x - x1) * vx + (z - z1) * vz) / (vx * vx + vz * vz)));
    best = Math.min(best, Math.hypot(x - x1 - vx * k, z - z1 - vz * k));
  }
  return best;
}
const riverD = (x, z) => lineDist(RIVER, x, z);
const FORD = [207, 42];
// the church of St Beuno
const CH = { x: -150, z: 128 };

function shape(x, z, b) {
  let h = b;
  const [s, t] = loc(x, z), d = sdEnc(s, t);
  if (d < 14) {
    // the yard, levelled; the bank inside the ditch; the ditch, recut, with a causeway to the gate
    if (d < 0) h = b * .35 + L0 * .65 * (1 - smooth(-3, 0, d)) + b * .65 * smooth(-3, 0, d);
    h += .9 * bumpC(d, -1.6, 2.2);
    const cw = Math.abs(s - GATE_S) < 3.2 && t < 0 ? 0 : 1;
    h -= 2.1 * bumpC(d, 4.6, 3.2) * cw;
  }
  // the river in its bed, and the shore: the bed of the bay under the sea
  const rd = riverD(x, z);
  h -= 1.6 * (1 - smooth(5, 14, rd));
  if (b < SEA + .5) h -= 1.5;
  return h;
}

const ROADS = [
  [[-56, -6], [-82, 18], [-104, 46], [-124, 84], [-134, 110]],                        // the street from the court gate to the church
  [[FORD[0] + 30, FORD[1] - 6], [FORD[0], FORD[1]], [140, 58], [60, 70], [0, 72], [-48, 56], [-82, 18]],   // from the ford round the court to the street
  [[-82, 18], [-120, -40], [-160, -160], [-220, -420], [-300, -900]],                 // north towards Llangadwaladr and the island
  [[-124, 84], [-210, 70], [-400, 40], [-800, 10]],                                    // west along the coast
];
const laneDist = (x, z) => Math.min(...ROADS.map((Ln) => lineDist(Ln, x, z)));

// buildings of the court, in s, t: drawn after Llys Rhosyr
const HALL = { s0: 11, s1: 30, t0: -15, t1: -4.5, T: 1.0, h: 3.4 };
const YST = { s0: 13, s1: 26, t0: 4.5, t1: 12.5, T: .9, h: 3.0 };
function floor(x, z, ground) {
  const [s, t] = loc(x, z);
  if (s > HALL.s0 && s < HALL.s1 && t > HALL.t0 && t < HALL.t1) return s > HALL.s1 - 4.5 ? L0 + .3 : L0 + .03;
  if (s > YST.s0 && s < YST.s1 && t > YST.t0 && t < YST.t1) return L0 + .05;
  return ground(x, z);
}
function blocked(x, z) {
  if (B(x, z) < SEA + .3) return true;   // the sea
  const rd = riverD(x, z); if (rd > 5) return false;
  return Math.hypot(x - FORD[0], z - FORD[1]) > 6;   // the river, but for the ford
}
function colour(x, z, y, c) {
  const C = c.constructor, [s, t] = loc(x, z), d = sdEnc(s, t), a = y - SEA;
  if (d < -2.5) c.lerp(new C(0x857a62), .4);                         // the yard
  if (d > 2 && d < 7.5 && !(Math.abs(s) < 3.2 && t < 0)) c.lerp(new C(0x6e6a54), .45);   // the ditch
  const lane = laneDist(x, z); if (lane < 2.8) c.lerp(new C(0x8f7b58), .72 * (1 - lane / 2.8));
  // the open fields of the township: strips, ploughed and green by turns
  if (z < 40 && x < -80 && x > -900 && z > -900 && a > 12) { const k = Math.floor((x * .94 + z * .34) / 9); if (k % 3 === 0) c.lerp(new C(0x8a7a52), .35); else if (k % 3 === 1) c.lerp(new C(0x93a24e), .2); }
  // the marsh by the river, the dunes and the shore
  if (a < 6 && riverD(x, z) < 160) c.lerp(new C(0x7c8f56), .3);
  if (z > 650 && a < 14 && riverD(x, z) > 20) c.lerp(new C(0xb8ad84), Math.min(.55, (14 - a) / 14 + .2));
  if (a < 2.2) c.lerp(new C(0xcdbf94), .85);
}

// stops: where you stand [x, z] and where you look [x, y, z]
const G0 = (x, z) => B(x, z);
const STOPS = {
  arrive: [[224, 40], [-20, L0 + 6, 0], 32],
  gate: [W(GATE_S, -45), [W(GATE_S, -28)[0], L0 + 2.4, W(GATE_S, -28)[1]], 52],
  ditch: [W(-22, 38.5), [W(28, 33)[0], L0 - .5, W(28, 33)[1]]],
  court: [W(-16, 14), [W(18, -6)[0], L0 + 3, W(18, -6)[1]], 56],
  hall: [W(13.6, -9.7), [W(29, -9.7)[0], L0 + 1.5, W(29, -9.7)[1]]],
  ystafell: [W(15.6, 8.4), [W(24.5, 9.6)[0], L0 + 1.2, W(24.5, 9.6)[1]]],
  church: [[-176, 130], [CH.x, G0(CH.x, CH.z) + 2.6, CH.z], 54],
  village: [[-108, 56], [W(0, -24)[0], L0 + 3, W(0, -24)[1]], 50],
  meadow: [[150, 150], [-25, L0 + 3, 5], 36],
  shore: [[-1100, 1520], [-3000, SEA + 160, 11400], 40],
  eryri: [[96, 30], [9712, SEA + 330, 5164], 26],
  today: [[-40, -140], [-40, L0 + 2, 30], 52],
};
const START = { x: 236, z: 40, yaw: Math.PI / 2 };

// ---------- the buildings ----------
function build(K) {
  const { THREE, scene, M, R, block, bblock, cyl, wallLine, wallSeg, roof, trees, fire, smoke, posts, walls, ground, table, bench, person, horse, hound, sheep, cow, goose, framedBox, DYE } = K;
  // people going about: down the street to the church, from the ford round the court, and in the yard
  K.walker([[-56, -6], [-82, 18], [-104, 46], [-124, 84], [-134, 106]], { woman: true, tunic: K.DYE.weld, veil: K.DYE.linen }, .9);
  K.walker([[FORD[0] - 4, FORD[1] + 2], [140, 58], [60, 70], [0, 72], [-48, 56]], { tunic: K.DYE.brown, hose: K.DYE.grey, hood: K.DYE.fawn }, 1.0);
  K.walker([W(2, 16), W(8, 4), W(15.2, -3)], { tunic: K.DYE.rust, hose: K.DYE.brown }, .9);
  const G = (x, z) => ground(x, z);
  const lowest = (pts) => Math.min(...pts.map(([x, z]) => G(x, z)));
  function sWall(s1, t1, s2, t2, T, mat, layers) {
    const [x1, z1] = W(s1, t1), [x2, z2] = W(s2, t2);
    layers.forEach(([y0, y1, gaps, lintel]) => wallLine(x1, z1, x2, z2, y1 - y0, T, mat, gaps || [], y0, lintel || 0));
  }
  const at = (s, t) => W(s, t);

  // ----- the wall of the court, on the bank inside the ditch, with its gate on the west -----
  {
    const pts = [], hs = EN.hs - 2.2, ht = EN.ht - 2.2, r = EN.r - 2.2;
    const corner = (cs, ct, a0) => { for (let k = 0; k <= 4; k++) { const a = a0 + k / 4 * Math.PI / 2; pts.push([cs + Math.cos(a) * r, ct + Math.sin(a) * r]); } };
    corner(hs - r, ht - r, 0); corner(-hs + r, ht - r, Math.PI / 2); corner(-hs + r, -ht + r, Math.PI); corner(hs - r, -ht + r, Math.PI * 1.5);
    pts.push(pts[0]);
    for (let i = 0; i < pts.length - 1; i++) {
      const [s1, t1] = pts[i], [s2, t2] = pts[i + 1], [x1, z1] = W(s1, t1), [x2, z2] = W(s2, t2), L = Math.hypot(x2 - x1, z2 - z1); if (L < .1) continue;
      const y0 = lowest([[x1, z1], [x2, z2]]) - .5, top = y0 + .5 + 2.6;
      const gaps = []; if (t1 < -ht + .1 && t2 < -ht + .1 && Math.min(s1, s2) < GATE_S && Math.max(s1, s2) > GATE_S) gaps.push([Math.abs(GATE_S - s1), 3.2]);
      const ux = (x2 - x1) / L, uz = (z2 - z1) / L;
      wallLine(x1 - ux * .25, z1 - uz * .25, x2 + ux * .25, z2 + uz * .25, top - y0, 1.1, M.rubble, gaps.map(([d, w]) => [d + .25, w]), y0);
      // a coping of slabs
      if (!gaps.length) bblock(L + .3, .14, 1.25, M.rubble, (x1 + x2) / 2, top + .07, (z1 + z2) / 2, -Math.atan2(uz, ux));
    }
    // the gate: two posts of stone, a lintel, and the oak leaves standing open
    const ry = RY;
    [-1, 1].forEach((k) => { const [jx, jz] = at(GATE_S + k * 1.75, -ht); bblock(.5, 3.4, 1.4, M.rubble, jx, L0 + 1.7, jz, ry);
      // each leaf hung on the inside corner of its post, swung right back into the yard
      const [lx, lz] = at(GATE_S + k * 1.43, -ht + .7 + .76), leaf = block(1.5, 2.6, .12, M.boards, lx, L0 + 1.35, lz, ry + Math.PI / 2); leaf.castShadow = true;
      const [sx, sz] = at(GATE_S + k * 1.345, -ht + .7 + .72); [.5, 2.2].forEach((hy) => block(1.4, .12, .05, M.darkwood, sx, L0 + hy, sz, ry + Math.PI / 2));   // iron straps
    });
    { const [lx, lz] = at(GATE_S, -ht); block(4.3, .5, 1.4, M.oak, lx, L0 + 3.15, lz, ry); roof(lx, lz, 4.6, 1.8, L0 + 3.4, .9, M.thatch, ry, .3, M.oak, .2); }
  }

  // ----- the hall: stone walls, aisle posts, the hearth in the middle, the dais at the north end -----
  {
    const H = HALL, y0 = L0, wy = y0 + H.h, base = lowest([at(H.s0, H.t0), at(H.s1, H.t0), at(H.s0, H.t1), at(H.s1, H.t1)]) - .4;
    const sw = H.t0 + H.T / 2, se = H.t1 - H.T / 2, sn = H.s1 - H.T / 2, ss = H.s0 + H.T / 2, len = H.s1 - H.s0;
    // the long walls: the west wall onto the ward wall, the east wall onto the yard with the two doors
    sWall(H.s0, sw, H.s1, sw, H.T, M.rubble, [[base, y0 + 1.2], [y0 + 1.2, wy, [[5, .6], [10, .6], [15, .6]], 2.3]]);
    sWall(H.s0, se, H.s1, se, H.T, M.rubble, [[base, y0, []], [y0, wy, [[4.2, 1.5], [12.5, .6], [16.2, .6]], 2.3]]);
    sWall(sn, H.t0 + H.T, sn, H.t1 - H.T, H.T, M.rubble, [[base, wy + 2.6]]);
    sWall(ss, H.t0 + H.T, ss, H.t1 - H.T, H.T, M.rubble, [[base, wy + 2.6]]);
    { const [cx, cz] = at((H.s0 + H.s1) / 2, (H.t0 + H.t1) / 2); roof(cx, cz, len, H.t1 - H.t0, wy, 4.4, M.slate, RY, .55, M.rubble, H.T); }
    // the gables are cut to the roof by stepped stones
    // the floor of rushes, the dais of boards at the north end
    { const [cx, cz] = at((H.s0 + H.s1) / 2, (H.t0 + H.t1) / 2); const f = new THREE.Mesh(new THREE.PlaneGeometry(len - 2 * H.T - .1, H.t1 - H.t0 - 2 * H.T - .1), M.floor); f.rotation.set(-Math.PI / 2, 0, RY); f.position.set(cx, y0 + .02, cz); f.receiveShadow = true; scene.add(f);
      const [dx, dz] = at(H.s1 - H.T - 1.75, (H.t0 + H.t1) / 2); block(3.5, .3, H.t1 - H.t0 - 2 * H.T, M.boards, dx, y0 + .15, dz, RY).receiveShadow = true; }
    // two rows of aisle posts carrying the roof, and the tie-beams across
    for (let s = H.s0 + 3.4; s < H.s1 - 2; s += 3.8) { [-1, 1].forEach((k) => { const [px, pz] = at(s, (H.t0 + H.t1) / 2 + k * 2.6); bblock(.32, H.h + 1.2, .32, M.oak, px, y0 + (H.h + 1.2) / 2, pz, RY); posts.push([px, pz, .2]); });
      const [bx, bz] = at(s, (H.t0 + H.t1) / 2); bblock(.3, .32, H.t1 - H.t0 - 1.2, M.oak, bx, wy + .2, bz, RY); }
    // the hearth, with the smoke going out by a louvre in the ridge
    { const [hx, hz] = at(18.6, (H.t0 + H.t1) / 2); block(2.2, .14, 1.6, M.rubble, hx, y0 + .07, hz, RY); fire(hx, y0 + .14, hz, 1.0, 24, 12, true); smoke(hx, wy + 4.8, hz, 6); posts.push([hx, hz, 1.1]);
      block(1.0, .7, 1.0, M.slate, hx, wy + 4.6, hz, RY); }
    // the prince's table on the dais, across the hall; tables down the sides, clear of the hearth and the doors
    { const yd = y0 + .3; const [tx, tz] = at(H.s1 - 2.6, (H.t0 + H.t1) / 2); table(tx, tz, 4.6, .85, RY + Math.PI / 2, yd); const [bx, bz] = at(H.s1 - 1.85, (H.t0 + H.t1) / 2); bench(bx, bz, 4.2, RY + Math.PI / 2, yd);
      [-1.5, 0, 1.4].forEach((o) => { const [x, z] = at(H.s1 - 2.65, (H.t0 + H.t1) / 2 + o); const c = cyl(.05, .04, .15, M.gold, x, yd + .9, z, 8); c.castShadow = false; });
      [[-12.6, 1], [-6.6, -1]].forEach(([t, k]) => { const [x, z] = at(17.8, t); table(x, z, 6.6, .8, RY, y0); const [b1x, b1z] = at(17.8, t - .7 * k); bench(b1x, b1z, 6.2, RY, y0); const [b2x, b2z] = at(17.8, t + .7 * k); bench(b2x, b2z, 6.2, RY, y0); }); }
    // a hanging behind the prince's seat
    { const tm = (H.t0 + H.t1) / 2, [x, z] = at(sn - H.T / 2 - .03, tm), [x2, z2] = at(sn - H.T / 2 - 1.03, tm); K.armsHanging(x, y0 + .3 + 2.2, z, Math.atan2(x2 - x, z2 - z), 3.2, 2.2, "gwynedd", "#2f5a34"); }   // facing down the hall   // the arms of Gwynedd
    { const Lt = new THREE.PointLight(0xffc27a, 2.4, 10, 1.6); const [x, z] = at(H.s1 - 3, (H.t0 + H.t1) / 2); Lt.position.set(x, y0 + 2.6, z); scene.add(Lt); }
  }

  // ----- the ystafell, the prince's chamber: stone, with a fire, a bed and a chest -----
  {
    const Y = YST, y0 = L0, wy = y0 + Y.h, base = lowest([at(Y.s0, Y.t0), at(Y.s1, Y.t0), at(Y.s0, Y.t1), at(Y.s1, Y.t1)]) - .4;
    const tw = Y.t0 + Y.T / 2, te = Y.t1 - Y.T / 2, sn = Y.s1 - Y.T / 2, ss = Y.s0 + Y.T / 2, len = Y.s1 - Y.s0;
    sWall(Y.s0, tw, Y.s1, tw, Y.T, M.rubble, [[base, y0], [y0, wy, [[3.2, 1.3], [8.5, .6]], 2.2]]);
    sWall(Y.s0, te, Y.s1, te, Y.T, M.rubble, [[base, y0 + 1.1], [y0 + 1.1, wy, [[4.5, .6], [9.5, .6]], 2.2]]);
    sWall(sn, Y.t0 + Y.T, sn, Y.t1 - Y.T, Y.T, M.rubble, [[base, wy + 2.4]]);
    sWall(ss, Y.t0 + Y.T, ss, Y.t1 - Y.T, Y.T, M.rubble, [[base, wy + 2.4]]);
    { const [cx, cz] = at((Y.s0 + Y.s1) / 2, (Y.t0 + Y.t1) / 2); roof(cx, cz, len, Y.t1 - Y.t0, wy, 3.6, M.slate, RY, .5, M.rubble, Y.T);
      const f = new THREE.Mesh(new THREE.PlaneGeometry(len - 2 * Y.T - .1, Y.t1 - Y.t0 - 2 * Y.T - .1), M.boards); f.rotation.set(-Math.PI / 2, 0, RY); f.position.set(cx, y0 + .04, cz); f.receiveShadow = true; scene.add(f); }
    // a fireplace in the north gable, the bed, the chest and a stool; a hanging on the wall
    { const [hx, hz] = at(sn - Y.T / 2 - .4, (Y.t0 + Y.t1) / 2); block(.8, 1.2, 2.0, M.rubble, hx, wy - .2, hz, RY); block(1.1, .1, 2.0, M.rubble, hx, y0 + .06, hz, RY); fire(hx, y0 + .11, hz, .5, 8, 7);
      for (const sd of [-1, 1]) { const [jx, jz] = at(sn - Y.T / 2 - .25, (Y.t0 + Y.t1) / 2 + sd * .9), jh = wy - .8 - y0; block(.5, jh, .22, M.rubble, jx, y0 + jh / 2, jz, RY); }   // the hearthstone and the jambs of the fireplace
      const [cx, cz] = at(Y.s1 - .3, (Y.t0 + Y.t1) / 2); block(1.0, 2.2, 1.1, M.rubble, cx, wy + 3.4, cz, RY); smoke(cx, wy + 4.6, cz, 3); }
    { const [x, z] = at(16, 10.6); block(2.0, .45, 1.5, M.oak, x, y0 + .23, z, RY); block(1.9, .2, 1.4, M.red, x, y0 + .55, z, RY); block(.25, 1.2, 1.5, M.oak, ...at(15, 10.6), RY);
      const [kx, kz] = at(21.5, 11.4); block(1.1, .6, .6, M.darkwood, kx, y0 + .3, kz, RY); }
    { const [x, z] = at(19.5, te - Y.T / 2 - .03); K.armsHanging(x, y0 + 1.95, z, RY + Math.PI, 2.2, 1.9, "gwynedd", "#7a1a14"); }
    { const Lt = new THREE.PointLight(0xffc27a, 1.8, 8, 1.6); const [x, z] = at(20, 8.5); Lt.position.set(x, y0 + 2.2, z); scene.add(Lt); }
  }

  // ----- the timber buildings: kitchen, stable, store, brewhouse, latrine -----
  const shed = (s, t, w, d, h, gaps, o = {}) => {
    const [cx, cz] = at(s, t), ry = RY + (o.turn || 0);
    const cs = [[-w / 2, -d / 2], [w / 2, -d / 2], [-w / 2, d / 2], [w / 2, d / 2]].map(([a, b]) => [cx + a * Math.cos(ry) + b * Math.sin(ry), cz - a * Math.sin(ry) + b * Math.cos(ry)]);
    const y = lowest(cs) + .02, top = G(cx, cz);
    block(w + .3, top - y + .55, d + .3, M.rubble, cx, (y + top + .55) / 2 - .2, cz, ry);
    framedBox(cx, cz, w, d, h, top + .35, ry, { gaps, lintel: 2.0, stud: .7 });
    roof(cx, cz, w, d, top + .35 + h, Math.min(3.2, d * .55), M.thatch, ry, .6, M.daub, .3);
    return top + .35;
  };
  { const yk = shed(2, 21, 9, 6, 2.6, [[[4.5, 1.5]], [], [], []]); const [fx, fz] = at(2, 21.8); fire(fx, yk, fz, .7, 10, 8); smoke(fx, yk + 5.4, fz, 5);
    for (let i = 0; i < 3; i++) { const [x, z] = at(-2.6 + i * .9, 17.2); cyl(.3, .3, .8, M.wood, x, G(x, z) + .4, z, 10); } }
  shed(-22, -19.5, 14, 5.5, 2.6, [[], [], [[3.5, 2.2], [10.5, 2.2]], []]);                 // the stable, its doors onto the yard
  shed(-24, 16, 8, 5.5, 2.5, [[[4, 1.6]], [], [], []]);                                   // the store
  { const yb = shed(-10, 20.5, 7, 5, 2.5, [[[3.5, 1.6]], [], [], []]); const [x, z] = at(-10, 21); smoke(x, yb + 4.6, z, 3); }   // the brewhouse
  shed(30.5, 19, 3, 2.6, 2.1, [[[1.5, .9]], [], [], []]);                                 // the latrine, in the corner by the wall
  // the well, a mounting block, a cart
  { const [wx, wz] = at(-4, 2); K.well(wx, wz, G, RY); }
  { const [cx, cz] = at(-6, -22); K.cart(cx, cz, RY + Math.PI / 2, G); }

  // ----- the church of St Beuno: a nave and a chancel of the 1100s, the round-headed west door, a bellcote -----
  {
    const g = lowest([[CH.x - 6, CH.z - 4], [CH.x + 14, CH.z - 4], [CH.x - 6, CH.z + 4], [CH.x + 14, CH.z + 4]]) - .3, y0 = G(CH.x, CH.z), T = .9;
    // the nave, about 9 by 5 m inside; the chancel to the east, a little narrower
    const N = { x0: CH.x - 5.4, x1: CH.x + 5.4, z0: CH.z - 3.35, z1: CH.z + 3.35 }, Cn = { x0: N.x1 - .2, x1: N.x1 + 8.3, z0: CH.z - 3.1, z1: CH.z + 3.1 };
    wallLine(N.x0, N.z0 + T / 2, N.x1, N.z0 + T / 2, y0 + 4.2 - g, T, M.lime, [], g);
    wallLine(N.x0, N.z1 - T / 2, N.x1, N.z1 - T / 2, y0 + 4.2 - g, T, M.lime, [[3.4, 1.2]], g, y0 + 2.2 - g);
    wallLine(N.x0 + T / 2, N.z0 + T, N.x0 + T / 2, N.z1 - T, y0 + 4.2 - g, T, M.lime, [[3.35 - T, 1.56]], g, y0 + 3.4 - g);
    wallLine(Cn.x0, Cn.z0 + T / 2, Cn.x1, Cn.z0 + T / 2, y0 + 3.6 - g, T, M.lime, [], g);
    wallLine(Cn.x0, Cn.z1 - T / 2, Cn.x1, Cn.z1 - T / 2, y0 + 3.6 - g, T, M.lime, [[4, .5]], g, y0 + 2.6 - g);
    wallLine(Cn.x1 - T / 2, Cn.z0 + T, Cn.x1 - T / 2, Cn.z1 - T, y0 + 6.2 - g, T, M.lime, [[3.1 - T, .6]], g, y0 + 3.6 - g);
    // the gables: the west gable carries the bellcote, the chancel arch wall stands between nave and chancel
    const gable = (x, z0, z1, ey, rh) => { const sh = new THREE.Shape(); sh.moveTo(z0, 0); sh.lineTo(z1, 0); sh.lineTo((z0 + z1) / 2, rh); sh.lineTo(z0, 0); const geo = new THREE.ExtrudeGeometry(sh, { depth: T, bevelEnabled: false }); const m = new THREE.Mesh(geo, M.lime); m.rotation.y = Math.PI / 2; m.position.set(x + T / 2, ey, 0); m.castShadow = true; scene.add(m); return m; };
    void gable;
    roof((N.x0 + N.x1) / 2, CH.z, N.x1 - N.x0, N.z1 - N.z0, y0 + 4.2, 3.6, M.slate, 0, .4, M.lime, T);
    roof((Cn.x0 + Cn.x1) / 2 + .4, CH.z, Cn.x1 - Cn.x0 - .8, Cn.z1 - Cn.z0, y0 + 3.6, 3.2, M.slate, 0, .4, M.lime, T);
    { const bx = N.x0 + T / 2; block(T, 1.8, 1.4, M.lime, bx, y0 + 4.2 + 3.6 + .6, CH.z, 0); const bell = new THREE.Mesh(new THREE.CylinderGeometry(.15, .3, .45, 10), M.iron); bell.position.set(bx, y0 + 4.2 + 3.6 + .5, CH.z); scene.add(bell); }
    // the west door: a round arch of dressed stone, its rings of chevrons and the heads of beasts
    // (Ifan: the door did not fill the arch, and balls stood round it) the opening now rises into the round head, the stone
    // filling the corners above the springing; voussoirs of dressed stone with a hood over them; the two oak leaves, round-
    // headed to fit, stand open into the nave
    { const ax = N.x0 - .05, RA = .78, sp = y0 + 2.6;
      const ar = new THREE.Mesh(new THREE.TorusGeometry(RA + .17, .17, 8, 24, Math.PI), M.stone); ar.rotation.y = Math.PI / 2; ar.position.set(ax, sp, CH.z); ar.castShadow = true; scene.add(ar);
      for (let i = 0; i < 13; i++) { const a = (i + .5) / 13 * Math.PI, r = RA + .2; bblock(.2 + (i % 2) * .05, .34, .17, M.stone, ax - .02 - (i % 2) * .03, sp + Math.sin(a) * r, CH.z + Math.cos(a) * r, 0, Math.PI / 2 - a); }   // the voussoirs, alternately set forward
      const hood = new THREE.Mesh(new THREE.TorusGeometry(RA + .42, .06, 6, 28, Math.PI), M.stone); hood.rotation.y = Math.PI / 2; hood.position.set(ax - .06, sp, CH.z); scene.add(hood);
      [-1, 1].forEach((k) => { bblock(.3, 2.6, .3, M.stone, ax, y0 + 1.3, CH.z + k * (RA + .15), 0); bblock(.36, .14, .36, M.stone, ax, sp - .07, CH.z + k * (RA + .15), 0); });   // the jambs and their imposts
      { const shp = new THREE.Shape(); shp.moveTo(-RA, 0); shp.lineTo(-RA, .8); shp.lineTo(RA, .8); shp.lineTo(RA, 0); shp.absarc(0, 0, RA, 0, Math.PI, false);   // the stone over the round head, inside the wall
        const geo = new THREE.ExtrudeGeometry(shp, { depth: T, bevelEnabled: false }); const m = new THREE.Mesh(geo, M.lime); m.rotation.y = Math.PI / 2; m.position.set(N.x0, sp, CH.z); m.castShadow = m.receiveShadow = true; scene.add(m); }
      K.doorLeaves(N.x0 + T, y0, CH.z, 0, 1, 1, 0, 2 * RA, 2.6, true, .9); }
    // inside (Ifan: grass on the floor, bare): a floor of stone flags, a stone bench round the nave walls, the font by the
    // west door, a step up into the chancel, the stone altar at its east end with its linen and two candles
    { const fl = (x0, x1, z0, z1, top) => { const b = block(x1 - x0, top - g, z1 - z0, M.stone, (x0 + x1) / 2, (top + g) / 2, (z0 + z1) / 2, 0); b.castShadow = false; b.receiveShadow = true; };
      fl(N.x0 + T - .02, N.x1, N.z0 + T - .02, N.z1 - T + .02, y0 + .03); fl(Cn.x0, Cn.x1 - T + .02, Cn.z0 + T - .02, Cn.z1 - T + .02, y0 + .2);
      [N.z0 + T + .2, N.z1 - T - .2].forEach((z) => bblock(N.x1 - N.x0 - 2 * T - 2.2, .42, .4, M.stone, (N.x0 + N.x1) / 2 + .7, y0 + .24, z, 0));
      { const fx = N.x0 + T + 1.3, fz = CH.z - 1.7; cyl(.25, .3, .55, M.stone, fx, y0 + .3, fz, 12); cyl(.42, .3, .38, M.stone, fx, y0 + .76, fz, 16); const wat = new THREE.Mesh(new THREE.CircleGeometry(.34, 16), M.water); wat.rotation.x = -Math.PI / 2; wat.position.set(fx, y0 + .93, fz); scene.add(wat); posts.push([fx, fz, .5]); }
      const alx = Cn.x1 - T - .6; block(.8, 1.0, 1.7, M.stone, alx, y0 + .7, CH.z, 0); posts.push([alx, CH.z - .5, .6], [alx, CH.z + .5, .6]);
      bblock(.84, .02, 1.5, M.lime, alx, y0 + 1.21, CH.z, 0); [-1, 1].forEach((k) => { cyl(.05, .07, .3, M.gold, alx + .1, y0 + 1.37, CH.z + k * .55, 8); cyl(.025, .025, .22, M.lime, alx + .1, y0 + 1.63, CH.z + k * .55, 6); });
      { const L = new THREE.PointLight(0xffd29a, 1.2, 7, 1.6); L.position.set(alx - .8, y0 + 2.2, CH.z); scene.add(L); } }
    // the churchyard wall, round, and the stones of the graves
    const rr = 24; for (let i = 0; i < 28; i++) { const a0 = i / 28 * 6.283, a1 = (i + 1) / 28 * 6.283; if (i === 13 || i === 0) continue; const x1 = CH.x + 2 + Math.cos(a0) * rr, z1 = CH.z + Math.sin(a0) * rr, x2 = CH.x + 2 + Math.cos(a1) * rr, z2 = CH.z + Math.sin(a1) * rr; const g1 = G(x1, z1), g2 = G(x2, z2), lo = Math.min(g1, g2) - .5; wallSeg(x1, z1, x2, z2, (g1 + g2) / 2 + 1.2 - lo, .7, M.rubble, lo); }   // sunk into the ground, so no gap shows under it on a slope
    for (let i = 0; i < 26; i++) { const a = R() * 6.283, r = 9 + R() * 12, x = CH.x + 2 + Math.cos(a) * r, z = CH.z + Math.sin(a) * r; if (Math.abs(z - CH.z) < 2.5 && x < CH.x) continue; bblock(.5, .7 + R() * .3, .12, M.stone, x, G(x, z) + .3, z, R() * .3); }
  }

  // ----- the village: the houses of the court's people along the street and the lanes -----
  const HOUSES = [];
  { const putAlong = (Ln, every, off) => { for (let i = 0; i < Ln.length - 1; i++) { const [x1, z1] = Ln[i], [x2, z2] = Ln[i + 1], L = Math.hypot(x2 - x1, z2 - z1), ux = (x2 - x1) / L, uz = (z2 - z1) / L;
      for (let d = every / 2; d < L; d += every) [-1, 1].forEach((k) => { if (R() < .2) return; const x = x1 + ux * d - uz * off * k, z = z1 + uz * d + ux * off * k; HOUSES.push([x, z, -Math.atan2(uz, ux)]); }); } };
    putAlong(ROADS[0], 17, 10); putAlong([[-82, 18], [-120, -40], [-150, -120]], 19, 10); putAlong([[-124, 84], [-210, 70], [-300, 55]], 20, 10); putAlong([[140, 58], [60, 70]], 22, 11);
  }
  const EYE = [STOPS.eryri[0], [STOPS.eryri[0][0] + 360, STOPS.eryri[0][1] + 190]];
  const clearOf = (x, z) => { const [s, t] = loc(x, z); return sdEnc(s, t) > 12 && lineDist(EYE, x, z) > 14 && Math.hypot(x - CH.x - 2, z - CH.z) > 30 && Object.values(STOPS).every(([[sx, sz]]) => Math.hypot(x - sx, z - sz) > 9); };
  HOUSES.filter(([x, z]) => clearOf(x, z)).forEach(([x, z, a]) => {
    K.cottage(x, z, a, { w: 7 + R() * 3, d: 4.4, h: 1.95, rh: 2.4, mat: M.lime, smoke: .5 });   // you can walk in: a hearth, a bed, a bench
  });

  // ----- the water: the sea in the bay, and the Ffraw -----
  {
    const sg = new THREE.PlaneGeometry(40000, 40000); sg.rotateX(-Math.PI / 2);
    const seaM = M.water.clone(); seaM.color.set(0x55747e); seaM.transparent = false;
    const sea = new THREE.Mesh(sg, seaM); sea.position.y = SEA; sea.receiveShadow = true; scene.add(sea);
    const RS = [];
    const wy = (x, z, ux, uz, wdt) => Math.max(SEA + .05, Math.max(G(x - uz * wdt, z + ux * wdt), G(x, z), G(x + uz * wdt, z - ux * wdt)) + .5);
    for (let i = 0; i < RIVER.length - 1; i++) {
      const [x1, z1] = RIVER[i], [x2, z2] = RIVER[i + 1], L = Math.hypot(x2 - x1, z2 - z1), ux = (x2 - x1) / L, uz = (z2 - z1) / L, n = Math.ceil(L / 8);
      for (let j = 0; j < n; j++) {
        const x = x1 + ux * L * j / n, z = z1 + uz * L * j / n, wdt = 3.5 + 18 * smooth(500, 1300, z);
        RS.push([x, z, ux, uz, wdt, wy(x, z, ux, uz, wdt)]);
      }
    }
    K.river(RS, G, { x: FORD[0], z: FORD[1], near: 500 });
    // stepping stones at the ford: rough flat-topped boulders bedded in the river bed, their tops just out of the water,
    // only where the water is (Ifan: they floated, and two stood on the bank)
    { const yW = wy(FORD[0], FORD[1], 0, 1, 3.5), sg = new THREE.DodecahedronGeometry(1, 1);
      for (let i = 0; i < 9; i++) { const x = FORD[0] - 4 + i * .85 + (R() - .5) * .15, z = FORD[1] + (R() - .5) * .4, gb = G(x, z); if (gb > yW - .12) continue;
        const r = .4 + R() * .08, h = yW + .2 - gb + .15, st = new THREE.Mesh(sg, M.stone); st.scale.set(r, h / 2, r * .9); st.position.set(x, gb - .15 + h / 2, z); st.rotation.y = R() * 6; st.castShadow = st.receiveShadow = true; scene.add(st); } }
  }

  // ----- beyond the surveyed land: the island going on to the north and east, the sea to the south and west -----
  {
    const half = LAND.size / 2, S3 = 16000, n = 90, g = new THREE.PlaneGeometry(S3, S3, n, n); g.rotateX(-Math.PI / 2);
    const p = g.attributes.position, col = [], c = new THREE.Color(), grass = new THREE.Color(0x6f8a45), sand = new THREE.Color(0xb8ad84);
    for (let i = 0; i < p.count; i++) {
      const x = p.getX(i), z = p.getZ(i);
      let y;
      if (Math.abs(x) < half - 1 && Math.abs(z) < half - 1) y = SEA - 30;
      else { const cx = Math.max(-half, Math.min(half, x)), cz = Math.max(-half, Math.min(half, z)), e = G(cx, cz), d = Math.hypot(x - cx, z - cz), seaward = smooth(-500, 1500, z - x * .8);
        y = e + 25 * Math.sin(x * .0011 + 1) * Math.sin(z * .0013 + .4) * smooth(0, 900, d) * (1 - seaward) - seaward * d * .05; if (e < SEA + 1.5) y = Math.min(y, SEA - 2); }
      p.setY(i, y);
      c.copy(grass).lerp(sand, y < SEA + 3 ? .7 : 0);
      col.push(c.r, c.g, c.b);
    }
    g.setAttribute("color", new THREE.Float32BufferAttribute(col, 3)); g.computeVertexNormals();
    scene.add(new THREE.Mesh(g, new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 1 })));
  }
  // ----- Eryri and Llŷn across the water: a skyline at their true bearings, as high as the eye sees them -----
  {
    const RR = 11000, KH = 1.5, PK = [[96, 1.2], [102, 1.65], [109, 1.7], [113, 1.5], [118, 2.1], [123, 1.75], [129, 1.35], [134, 1.3], [140, .9], [146, .6],
      [162, .45], [168, .8], [172, 1.0], [176, 1.35], [181, .9], [189, .6], [197, .7], [205, .9], [213, .5], [222, .35]].map(([b, h]) => [b, h * KH]);   // a little higher than the eye would measure them, as they seem
    const prof = (b) => { let v = (b > 92 && b < 150) || (b > 158 && b < 228) ? .18 : -1; PK.forEach(([pb, h]) => { v = Math.max(v, h * Math.exp(-(((b - pb) / 4.2) ** 2)) + .03 * Math.sin(b * 2.3) + .02 * Math.sin(b * 5.1)); }); return v; };
    const Pp = [], Cc = [], I = [], near = new THREE.Color(0x7d8ca0), top = new THREE.Color(0x6f7f95);
    let k = 0;
    for (let b = 90; b <= 230; b += .5) {
      const v = prof(b); const a = b * Math.PI / 180, x = Math.sin(a) * RR, z = -Math.cos(a) * RR, hh = v > 0 ? Math.tan(v * Math.PI / 180) * RR : -30;
      Pp.push(x, SEA - 20, z, x, SEA + hh, z); Cc.push(near.r, near.g, near.b, top.r, top.g, top.b);
      if (k) { const q = (k - 1) * 2; I.push(q, q + 2, q + 1, q + 1, q + 2, q + 3); } k++;
    }
    const mg = new THREE.BufferGeometry(); mg.setAttribute("position", new THREE.Float32BufferAttribute(Pp, 3)); mg.setAttribute("color", new THREE.Float32BufferAttribute(Cc, 3)); mg.setIndex(I);
    const mm = new THREE.Mesh(mg, new THREE.MeshBasicMaterial({ vertexColors: true, fog: false, side: THREE.DoubleSide })); mm.renderOrder = -.5; scene.add(mm);
  }

  // ----- trees: few on the windy island; some by the houses, in the hollows and along the river -----
  const SIGHT = ["arrive", "meadow", "today", "village", "church", "eryri"].map((k) => { const [[sx, sz], [lx, , lz]] = STOPS[k]; const L = Math.hypot(lx - sx, lz - sz), f = Math.min(1, 400 / L); return [[sx, sz], [sx + (lx - sx) * f, sz + (lz - sz) * f]]; });
  const TR = [], clear = (x, z) => SIGHT.every((Ln) => lineDist(Ln, x, z) > 10) && Object.values(STOPS).every(([[sx, sz]]) => Math.hypot(x - sx, z - sz) > 14);
  const ok = (x, z) => { const [s, t] = loc(x, z); return sdEnc(s, t) > 10 && laneDist(x, z) > 5 && riverD(x, z) > 8 && G(x, z) > SEA + 4 && Math.hypot(x - CH.x - 2, z - CH.z) > 26; };
  HOUSES.forEach(([x, z]) => { for (let i = 0; i < 2; i++) { const tx = x + (R() - .5) * 26, tz = z + (R() - .5) * 26; if (R() < .55 && ok(tx, tz) && clear(tx, tz) && HOUSES.every(([hx, hz]) => Math.hypot(tx - hx, tz - hz) > 6)) TR.push([tx, tz, 6 + R() * 4, 2.4 + R() * 1.6]); } });
  for (let i = 0; i < 260; i++) { const x = -1600 + R() * 3200, z = -1600 + R() * 2400; if (!ok(x, z) || !clear(x, z)) continue; if (z > 600) continue; TR.push([x, z, 5 + R() * 4, 2.2 + R() * 1.6]); }
  for (let i = 0; i < 180; i++) { const [x1, z1] = RIVER[1 + Math.floor(R() * 5)], [x2, z2] = RIVER[2 + Math.floor(R() * 4)], k = R(), x = x1 + (x2 - x1) * k + (R() - .5) * 40, z = z1 + (z2 - z1) * k; if (riverD(x, z) < 8 || !clear(x, z) || z > 500 || G(x, z) < SEA + 3) continue; TR.push([x, z, 6 + R() * 3, 2.2 + R() * 1.2]); }
  trees(TR);

  // ----- the people of the court about 1230, and their beasts -----
  const P = (s, t, ry, o) => { const [x, z] = at(s, t); person(x, z, ry, o); };
  // at the gate, two of the household troop
  P(GATE_S - 2.2, -30.5, RY + Math.PI, { arms: "spear", tunic: DYE.madder, hose: DYE.black, cloak: DYE.woad, beard: true });
  P(GATE_S + 2.2, -30.5, RY + Math.PI, { arms: "spear", tunic: DYE.woad, hose: DYE.black, cloak: DYE.green });
  // the hall: the prince at his table with the lady and his chief men, the bard by the dais, the household down the sides
  { const H = HALL, yd = L0 + .3, mt = (H.t0 + H.t1) / 2, face = RY - Math.PI / 2;
    P(H.s1 - 1.85, mt - .2, face, { sit: .47, y: yd, tunic: DYE.madder, hose: DYE.black, cloak: DYE.woad, beard: true, hair: 0x3d2a1b, arms: "table" });
    P(H.s1 - 1.85, mt + 1.2, face, { sit: .47, y: yd, woman: true, tunic: DYE.green, veil: DYE.linen });
    P(H.s1 - 1.85, mt - 1.6, face, { sit: .47, y: yd, tunic: DYE.plum, hose: DYE.black, beard: true });
    { const [bx, bz] = at(H.s1 - 5.2, mt + 2.4), ry = face + Math.PI + .6, fx = Math.sin(ry), fz = Math.cos(ry);
      person(bx, bz, ry, { arms: "hold", tunic: DYE.weld, hose: DYE.brown, beard: true, hair: 0x9a9184 });
      const hx = bx + fx * .32, hz = bz + fz * .32;
      bblock(.05, .8, .05, M.oak, hx + Math.cos(ry) * .14, L0 + 1.0, hz - Math.sin(ry) * .14, ry, 0, .15); bblock(.05, .05, .42, M.oak, hx, L0 + 1.38, hz, ry + Math.PI / 2, 0, .3); bblock(.09, .74, .12, M.darkwood, hx - Math.cos(ry) * .12, L0 + .98, hz + Math.sin(ry) * .12, ry, 0, -.2); }
    [[15, -13.3, -12.6], [19.5, -13.3, -12.6], [21.5, -11.9, -12.6], [16.2, -7.3, -6.6], [20.4, -5.9, -6.6], [14.6, -5.9, -6.6]].forEach(([s, t, tt], i) => P(s, t, RY + (t < tt ? 0 : Math.PI), { sit: .47, y: L0, tunic: [DYE.rust, DYE.woad, DYE.green, DYE.fawn, DYE.madder, DYE.brown][i], hose: DYE.black, beard: i % 2 === 0, arms: i % 3 ? "table" : "" }));
    P(13.4, -12.2, RY + Math.PI / 2, { arms: "work", woman: true, tunic: DYE.weld, veil: DYE.linen });
    const [hx, hz] = at(23.5, -8.2); hound(hx, hz, RY, 0x6a5440, true, L0); }
  // the chamber: a woman at the fire
  P(23.8, 7.6, RY - Math.PI / 2 + .4, { woman: true, arms: "work", tunic: DYE.woad, veil: DYE.linen, y: L0 + .05 });
  // the yard: the cook, a woman at the well, grooms with horses, hounds and geese
  P(1.5, 16.5, RY + .2, { arms: "work", tunic: DYE.brown, hose: DYE.grey, hood: DYE.fawn });
  P(-2.4, 2.6, RY + 1.6, { arms: "work", woman: true, tunic: DYE.rust, veil: 0xd9cfb8 });
  { const [x, z] = at(-18, -14.5); horse(x, z, RY + Math.PI / 2, 0x6b3d22, true); const [x2, z2] = at(-24, -14.8); horse(x2, z2, RY + Math.PI / 2 + .2, 0x2b2420); P(-21, -12.8, RY - .4, { tunic: DYE.fawn, hose: DYE.brown, hood: DYE.green }); }
  { const [x, z] = at(4, -4); hound(x, z, RY + 1, 0x8f7454, true); const [x2, z2] = at(5.4, -2.6); hound(x2, z2, RY - 2, 0xd8cdb8); }
  for (let i = 0; i < 6; i++) { const [x, z] = at(3 + R() * 5, 5 + R() * 5); goose(x, z, R() * 6.3); }
  // the village and the fields: people on the street, a ploughman's team, cattle on the marsh, sheep on the common
  person(-92, 34, -2.3, { tunic: DYE.grey, hose: DYE.brown, hood: DYE.fawn, free: true });
  person(-112, 66, .8, { woman: true, tunic: DYE.weld, veil: DYE.linen, free: true });
  person(-128, 104, 2.6, { tunic: DYE.brown, hose: DYE.black, cloak: DYE.woad, free: true });
  for (let i = 0; i < 16; i++) { const z = 120 + R() * 220, x = 120 + R() * 60; if (riverD(x, z) < 12) continue; cow(x, z, R() * 6.3); }
  person(150, 230, -1, { tunic: DYE.fawn, hose: DYE.brown, cloak: DYE.green, hood: DYE.brown, free: true });
  for (let i = 0; i < 45; i++) { const a = R() * 6.3, r = Math.sqrt(R()) * 60; sheep(-420 + Math.cos(a) * r * 1.5, -380 + Math.sin(a) * r, R() * 6.3, R()); }
  person(-390, -350, -.8, { tunic: DYE.grey, hose: DYE.brown, cloak: DYE.fawn, hood: DYE.brown, free: true }); hound(-394, -346, -.6, 0x2b2420);
  // at the ford: a rider coming to the court
  horse(FORD[0] - 16, FORD[1] + 4, Math.PI / 2, 0xd8d0c4, true); person(FORD[0] - 15.5, FORD[1] + 2, Math.PI / 2, { tunic: DYE.woad, hose: DYE.black, cloak: DYE.madder, free: true });
  // boats drawn up at the river mouth
  [[-420, 1205, .4], [-404, 1200, .2]].forEach(([x, z, a]) => { const y = Math.max(SEA, G(x, z)); const bt = new THREE.Mesh(new THREE.SphereGeometry(1, 12, 6, 0, Math.PI * 2, Math.PI / 2, Math.PI / 2), M.darkwood); bt.scale.set(3.2, .8, 1.1); bt.position.set(x, y + .7, z); bt.rotation.y = a; scene.add(bt); });
}

// inside the hall or the chamber
const indoor = (x, z) => { const [s, t] = loc(x, z); return (s > HALL.s0 + 1 && s < HALL.s1 - 1 && t > HALL.t0 + 1 && t < HALL.t1 - 1) || (s > YST.s0 + .9 && s < YST.s1 - .9 && t > YST.t0 + .9 && t < YST.t1 - .9) || (x > CH.x - 4.6 && x < CH.x + 13.4 && Math.abs(z - CH.z) < 2.6); };
const grass = (x, z) => { const [s, t] = loc(x, z), d = sdEnc(s, t); if (d < -2.5 || (d > 2 && d < 7.5)) return false; if (x > CH.x - 6 && x < CH.x + 14.5 && Math.abs(z - CH.z) < 4) return false; if (laneDist(x, z) < 3 || riverD(x, z) < 8 || B(x, z) < SEA + 2) return false; return true; };
function planExtra(c, P2, k) {
  c.strokeStyle = "rgba(95,122,128,.9)"; c.lineWidth = 6 * k;
  c.beginPath(); RIVER.forEach(([x, z], i) => { const [a, b] = P2(x, z); i ? c.lineTo(a, b) : c.moveTo(a, b); }); c.stroke();
}

export function start(host, D) {
  return run(host, D, {
    STOPS, START, land: LAND, mid: 1600, sky: { name: "kloofendal_48d_partly_cloudy_puresky", az: 34.2 }, fine: 300, fineAt: [-30, 20], fineMore: [[160, -150, 120]], shape, floor, blocked, colour, build, bound: 1500, seed: 1230, shadow: 80, far: 16000,
    indoor, grass, grassAt: { x: -20, z: 20, r: 220 }, plan: { x: -40, z: 50, r: 150 }, planExtra, harp: { x: W(25, -9.7)[0], z: W(25, -9.7)[1], r: 8 }, sea: .5,
    people: true, birds: { kind: "gull", x: -100, z: 300, r: 500 }, flock: { x: -420, z: -380 }, kennel: { x: W(4, -4)[0], z: W(4, -4)[1] }, water: (x, z) => riverD(x, z),
    look: { fog: 0xc9d3d8, fogNear: 400, fogFar: 14000, top: 0x7aa0c4, mid: 0xc0cdd6, low: 0xd8e0e4, sun: [-30, 55, 45], sunI: 2.15, hemi: .95, exposure: 1.0 },
  });
}
