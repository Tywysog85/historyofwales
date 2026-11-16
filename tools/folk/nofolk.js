/* No people or animals (Ifan, 16 November 2026: "Remove the people and animals from all the 3D places").
   Stands in for folk() from folk3d.js with the same shape, so the scenes need no change: every person, walker and
   animal they ask for is simply not made, and nothing of tools/folk is loaded. To bring them back, import folk from
   ./folk/folk3d.js again in court3d.src.js and llys3d.src.js and call it where nofolk() is called. */
export function nofolk() {
  const none = { obj: null, play() {}, cur: null };
  return { none: true, person: () => none, animal() {}, props: {}, update() {}, WALK_SPEED: 1, ready: Promise.resolve([true, true]) };
}
