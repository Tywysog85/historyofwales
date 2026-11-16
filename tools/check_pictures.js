/* Are the pictures sharp? (Ifan, 16 November 2026: "make sure pictures aren't blurry like this one is")

   node tools/check_pictures.js [site folder] [--every N] [--shard k/n] [--out report.json]

   Opens every built page (or every Nth with --every) at phone size and computer size, and for every picture on it works
   out how many of the picture's own pixels are drawn per screen pixel: the biggest copy the page offers (src or srcset),
   its real size read from the file, and the box the browser draws it in (taking object-fit cover/contain into account).
   Below 1 the picture is stretched, so it looks soft; below 0.7 it looks blurry. Prints the worst pictures and the
   pages they are on, and exits with 1 if any picture is drawn below 0.7 (the --limit can change that).
   The release check (tools/release_check.js) runs the same measure on its handful of pages before anything goes live.
   src/sharp.py is what keeps pictures sharp in the first place; see SKILLS.md, "Sharp pictures". */
const fs = require("fs"), path = require("path"), http = require("http");

/* the real size of a WebP, PNG, JPEG or GIF, from its first bytes */
const SIZES = new Map();
function imageSize(file) {
  if (SIZES.has(file)) return SIZES.get(file);
  let got = null;
  try {
    const fd = fs.openSync(file, "r"), b = Buffer.alloc(65536);
    const n = fs.readSync(fd, b, 0, b.length, 0); fs.closeSync(fd);
    if (b.toString("ascii", 0, 4) === "RIFF" && b.toString("ascii", 8, 12) === "WEBP") {
      const kind = b.toString("ascii", 12, 16);
      if (kind === "VP8 ") got = [b.readUInt16LE(26) & 0x3fff, b.readUInt16LE(28) & 0x3fff];
      else if (kind === "VP8L") { const v = b.readUInt32LE(21); got = [(v & 0x3fff) + 1, ((v >> 14) & 0x3fff) + 1]; }
      else if (kind === "VP8X") got = [1 + b.readUIntLE(24, 3), 1 + b.readUIntLE(27, 3)];
    } else if (b.readUInt32BE(0) === 0x89504e47) got = [b.readUInt32BE(16), b.readUInt32BE(20)];
    else if (b.toString("ascii", 0, 3) === "GIF") got = [b.readUInt16LE(6), b.readUInt16LE(8)];
    else if (b[0] === 0xff && b[1] === 0xd8) {
      let i = 2;
      while (i < n - 9) {
        if (b[i] !== 0xff) { i++; continue; }
        const m = b[i + 1], len = b.readUInt16BE(i + 2);
        if (m >= 0xc0 && m <= 0xcf && ![0xc4, 0xc8, 0xcc].includes(m)) { got = [b.readUInt16BE(i + 7), b.readUInt16BE(i + 5)]; break; }
        i += 2 + len;
      }
    }
  } catch (e) { got = null; }
  SIZES.set(file, got);
  return got;
}

/* in the page: every picture drawn at least 24 px, with its candidates and its box */
function collect() {
  const res = [];
  for (const im of document.querySelectorAll("img")) {
    const r = im.getBoundingClientRect();
    if (r.width < 24 || r.height < 24) continue;
    const cs = getComputedStyle(im);
    if (cs.visibility === "hidden" || cs.display === "none" || /blur/.test(cs.filter)) continue;  // a copy blurred on purpose (behind a framed page-top picture)
    const set = (im.getAttribute("srcset") || "").split(",").map((s) => s.trim().split(/\s+/)[0]).filter(Boolean);
    res.push({ c: [im.getAttribute("src") || "", ...set].filter((u) => u && !u.startsWith("data:")).map((u) => new URL(u, document.baseURI).pathname),
      w: r.width, h: r.height, fit: cs.objectFit, where: (im.className || "") + " in " + (im.parentElement ? im.parentElement.className : "") });
  }
  return res;
}

/* image pixels per screen pixel for one picture, or null when its file is not on the site */
function density(site, pic) {
  let best = null;
  for (const u of pic.c) {
    const s = imageSize(path.join(site, decodeURIComponent(u)));
    if (s && (!best || s[0] > best.s[0])) best = { u, s };
  }
  if (!best) return null;
  const [iw, ih] = best.s, kx = iw / pic.w, ky = ih / pic.h;
  const d = pic.fit === "contain" ? Math.max(kx, ky) : pic.fit === "none" || pic.fit === "scale-down" ? Math.max(1, Math.min(kx, ky)) : Math.min(kx, ky);
  return { file: best.u, iw, ih, d };
}

const VIEWS = [["phone", { viewport: { width: 390, height: 844 }, isMobile: true, hasTouch: true }], ["computer", { viewport: { width: 1440, height: 900 } }]];

/* measure some pages; returns [{page, view, file, d, w, h, where}] */
async function measure(browser, origin, site, pages, onEach) {
  const out = [];
  for (const [view, opts] of VIEWS) {
    const ctx = await browser.newContext({ ...opts, reducedMotion: "reduce" });
    await ctx.route("**/*", (r) => (["media", "font"].includes(r.request().resourceType()) || /3d\.js|dragon/.test(r.request().url()) ? r.abort() : r.continue()));
    const p = await ctx.newPage();
    for (const pg of pages) {
      try {
        await p.goto(origin + pg, { waitUntil: "domcontentloaded", timeout: 30000 });
        await p.waitForTimeout(120);
        for (const pic of await p.evaluate(collect)) {
          const d = density(site, pic);
          if (d) out.push({ page: pg, view, ...d, w: Math.round(pic.w), h: Math.round(pic.h), where: pic.where.trim() });
        }
      } catch (e) { out.push({ page: pg, view, error: e.message.split("\n")[0] }); }
      if (onEach) onEach();
    }
    await ctx.close();
  }
  return out;
}

module.exports = { imageSize, measure };

if (require.main === module) {
  const args = process.argv.slice(2);
  const opt = (k, d) => { const i = args.indexOf(k); return i >= 0 ? args.splice(i, 2)[1] : d; };
  const every = +opt("--every", 1), outFile = opt("--out", ""), limit = +opt("--limit", 0.7);
  const [shard, shards] = opt("--shard", "1/1").split("/").map(Number);  // --shard 2/4: the second quarter of the pages, to run several at once
  const SITE = path.resolve(args[0] || "_site");
  const { chromium } = require("playwright");
  const pages = [];
  (function walk(dir) {
    for (const f of fs.readdirSync(dir)) {
      const full = path.join(dir, f);
      if (fs.statSync(full).isDirectory()) { if (f !== "cy") walk(full); }
      else if (f.endsWith(".html") && !/^google/.test(f)) pages.push("/" + path.relative(SITE, full).split(path.sep).join("/"));
    }
  })(SITE);
  const chosen = pages.sort().filter((_, i) => i % every === 0).filter((_, i) => i % shards === shard - 1);
  const srv = http.createServer((q, r) => {
    const f = path.join(SITE, decodeURIComponent(q.url.split("?")[0]));
    fs.readFile(fs.existsSync(f) && fs.statSync(f).isDirectory() ? path.join(f, "index.html") : f, (e, b) => {
      if (e) { r.writeHead(404); return r.end(); }
      r.writeHead(200, { "content-type": { ".html": "text/html", ".css": "text/css", ".js": "text/javascript", ".webp": "image/webp", ".svg": "image/svg+xml", ".jpg": "image/jpeg", ".png": "image/png" }[path.extname(f)] || "application/octet-stream" });
      r.end(b);
    });
  }).listen(0, "127.0.0.1", async () => {
    const browser = await chromium.launch();
    let n = 0;
    const rows = await measure(browser, `http://127.0.0.1:${srv.address().port}`, SITE, chosen, () => { if (++n % 200 === 0) console.log(`  ${n} / ${chosen.length * 2}`); });
    await browser.close(); srv.close();
    const pics = rows.filter((r) => r.d !== undefined);
    const soft = pics.filter((r) => r.d < 1), blurry = pics.filter((r) => r.d < limit);
    console.log(`${chosen.length} pages, ${pics.length} pictures drawn: ${soft.length} a little stretched (below 1), ${blurry.length} blurry (below ${limit})`);
    const byFile = new Map();
    for (const r of blurry) if (!byFile.has(r.file) || byFile.get(r.file).d > r.d) byFile.set(r.file, r);
    for (const r of [...byFile.values()].sort((a, b) => a.d - b.d).slice(0, 60))
      console.log(`  ${r.d.toFixed(2)}  ${r.file} (${r.iw}×${r.ih}) drawn ${r.w}×${r.h} on ${r.view}: ${r.page}  [${r.where}]`);
    if (outFile) fs.writeFileSync(outFile, JSON.stringify(rows));
    process.exit(blurry.length ? 1 : 0);
  });
}
