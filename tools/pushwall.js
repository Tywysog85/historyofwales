/* Walking into a wall (Ifan: "I can't go into this entrance"). A wall is a box: its centre line from (x1, z1) to (x2, z2)
   and ht either side. The old test treated it as a sausage with round ends, which bulged ht into every doorway: a stone
   wall 0.9 m thick took 0.45 m off each side of a door, and with the walker's own width a 1.2 m door was shut. Square ends
   keep the door as wide as it is drawn.
   pushWall(x, z, x1, z1, x2, z2, ht, r) -> [x, z] moved out to r from the box, or null if already clear */
export function pushWall(x, z, x1, z1, x2, z2, ht, r) {
  const vx = x2 - x1, vz = z2 - z1, L = Math.hypot(vx, vz) || 1e-6, ux = vx / L, uz = vz / L;
  const rx = x - x1, rz = z - z1, a = rx * ux + rz * uz, b = -rx * uz + rz * ux;
  const ca = Math.max(0, Math.min(L, a)), cb = Math.max(-ht, Math.min(ht, b)), da = a - ca, db = b - cb, d = Math.hypot(da, db);
  let a2, b2;
  if (d < 1e-6) { a2 = a; b2 = (b >= 0 ? 1 : -1) * (ht + r); }   // inside the wall: out across it
  else if (d >= r) return null;
  else { a2 = ca + da * r / d; b2 = cb + db * r / d; }
  return [x1 + ux * a2 - uz * b2, z1 + uz * a2 + ux * b2];
}
