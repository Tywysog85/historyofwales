/* The release check: run it on a freshly built _site before it goes live (site audit, November 2026).

   node tools/release_check.js [site folder] [shots folder]
   (defaults: _site and release-shots). Needs Playwright with Chromium (npm i playwright@1 && npx playwright install chromium).

   It serves the folder the way GitHub Pages does (an address without ".html" finds the .html file, a folder finds its
   index.html, anything else gets 404.html), then checks:
     1. the stylesheet: braces balance, Chromium reads it to the very last rule, and key rules really apply
     2. links: every link between pages leads to a page, and none still uses an old address (person-x.html and the rest;
        Ifan chose no forwarding pages, so an old address inside the site would be a dead end); every sitemap address exists
     3. English and Welsh: the CY and EN buttons swap language on the home page and on a person page
     4. search: the search button opens it, a search finds results, Escape closes it
     5. no script errors on a handful of representative pages
     6. pictures: desktop and phone screenshots of those pages, saved in the shots folder to look over
     7. sharp pictures: no picture on those pages (and a few with small pictures) is drawn much bigger than it really is
   It prints what it found and exits with 1 if anything failed. .github/workflows/release-check.yml runs it on every
   change; see SKILLS.md, "The release check". */
const fs = require("fs"), path = require("path"), http = require("http");
const { chromium } = require("playwright");
const CP = require("./check_pictures.js");

const SITE = path.resolve(process.argv[2] || "_site");
const SHOTS = path.resolve(process.argv[3] || "release-shots");
const problems = [], notes = [];
const fail = (m) => { problems.push(m); console.log("  ✗ " + m); };
const ok = (m) => { notes.push(m); console.log("  ✓ " + m); };

/* ---------- the server: GitHub Pages rules ---------- */
function fileFor(urlPath) {
  let p = decodeURIComponent(urlPath.split("?")[0].split("#")[0]);
  if (!p.startsWith("/")) p = "/" + p;
  const full = path.join(SITE, p);
  if (!full.startsWith(SITE)) return null;
  const tries = p.endsWith("/") ? [path.join(full, "index.html")] : [full, full + ".html", path.join(full, "index.html")];
  for (const t of tries) { try { if (fs.statSync(t).isFile()) return t; } catch (e) { /* next */ } }
  return null;
}
const TYPES = { ".html": "text/html; charset=utf-8", ".css": "text/css", ".js": "text/javascript", ".json": "application/json", ".svg": "image/svg+xml",
  ".webp": "image/webp", ".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".woff2": "font/woff2", ".glb": "model/gltf-binary", ".xml": "application/xml", ".webmanifest": "application/manifest+json" };
function serve() {
  return new Promise((res) => {
    const srv = http.createServer((req, rs) => {
      const f = fileFor(req.url);
      if (!f) { rs.writeHead(404, { "content-type": TYPES[".html"] }); return fs.createReadStream(path.join(SITE, "404.html")).pipe(rs); }
      rs.writeHead(200, { "content-type": TYPES[path.extname(f).toLowerCase()] || "application/octet-stream" });
      fs.createReadStream(f).pipe(rs);
    });
    srv.listen(0, "127.0.0.1", () => res(srv));
  });
}

/* ---------- 1. the stylesheet, as text ---------- */
function cssText() {
  const css = fs.readFileSync(path.join(SITE, "site.css"), "utf8");
  // drop comments and strings, then count braces
  const bare = css.replace(/\/\*[\s\S]*?\*\//g, "").replace(/"(?:\\.|[^"\\])*"|'(?:\\.|[^'\\])*'/g, '""');
  let depth = 0, low = 0;
  for (const ch of bare) { if (ch === "{") depth++; else if (ch === "}") { depth--; low = Math.min(low, depth); } }
  if (depth !== 0 || low < 0) fail(`site.css: braces do not balance (${depth > 0 ? depth + " left open" : "a } with no {"})`);
  else ok("site.css: braces balance");
  // the selector of the last top-level rule, to look for in what Chromium read
  const m = bare.trim().match(/([^{}]+)\{[^{}]*\}\s*$/);
  return m ? m[1].trim().replace(/\s+/g, " ") : null;
}

/* ---------- 2. links ---------- */
const OLD = /(^|\/)(person|place|event|era|story|legend|trail|town|village|kings|mabinogi|court|pack)-[a-z0-9-]+\.html$/;
function allHtml(dir, out) {
  for (const n of fs.readdirSync(dir, { withFileTypes: true })) {
    const p = path.join(dir, n.name);
    if (n.isDirectory()) allHtml(p, out); else if (n.name.endsWith(".html")) out.push(p);
  }
  return out;
}
function checkLinks() {
  const files = allHtml(SITE, []), seen = new Map(), dead = [], old = [], noCards = !fs.existsSync(path.join(SITE, "cards"));
  const HREF = /<a\b[^>]*?\shref="([^"]*)"/gi, SKIPTAG = /<(script|style|template)\b[\s\S]*?<\/\1\s*>/gi;
  for (const f of files) {
    const html = fs.readFileSync(f, "utf8").replace(SKIPTAG, "");
    const baseM = html.match(/<base href="([^"]*)"/i), here = "/" + path.relative(SITE, f).split(path.sep).join("/");
    const base = baseM ? baseM[1] : here;
    let m;
    HREF.lastIndex = 0;
    while ((m = HREF.exec(html))) {
      let h = m[1].replace(/&amp;/g, "&");
      if (!h || /^(#|mailto:|tel:|javascript:|data:|https?:|\/\/)/i.test(h)) continue;
      const u = new URL(h, "http://x" + (base.startsWith("/") ? base : "/" + base));
      const p = u.pathname;
      if (noCards && p.startsWith("/cards/")) continue;  // share pictures: not made by a build with CARDS=0
      if (OLD.test(p)) old.push(`${here} → ${h}`);
      if (!seen.has(p)) seen.set(p, !!fileFor(p));
      if (!seen.get(p)) dead.push(`${here} → ${h}`);
    }
  }
  if (dead.length) fail(`${dead.length} link(s) lead nowhere, e.g. ${dead.slice(0, 5).join("; ")}`);
  else ok(`links: every link between ${files.length} pages leads to a page`);
  if (old.length) fail(`${old.length} link(s) still use an old address, e.g. ${old.slice(0, 5).join("; ")}`);
  else ok("links: none uses an old address (person-x.html and the rest)");
  const sm = [], locs = [];
  for (const n of fs.readdirSync(SITE).filter((x) => /^sitemap.*\.xml$/.test(x)))
    for (const mm of fs.readFileSync(path.join(SITE, n), "utf8").matchAll(/<loc>([^<]+)<\/loc>/g)) locs.push(mm[1]);
  // the site's own address (the shortest page address, the home page): a build without SITE_URL uses the github.io one
  const home = locs.filter((l) => l.endsWith("/")).sort((a, b) => a.length - b.length)[0] || "";
  for (const l of locs) {
    if (/\.xml$/.test(l) || !l.startsWith(home)) continue;
    if (!fileFor("/" + l.slice(home.length))) sm.push(l);
  }
  if (sm.length) fail(`${sm.length} sitemap address(es) have no page, e.g. ${sm.slice(0, 5).join("; ")}`);
  else ok("sitemap: every address has a page");
}

/* ---------- 3–6. in the browser ---------- */
const PAGES = [
  ["home", "/"], ["home-cy", "/cy/"], ["timeline", "/en/timeline"], ["map", "/en/places/"],
  ["person", "/en/people/owain-glyndwr"], ["person-cy", "/cy/pobl/owain-glyndwr"], ["long-read", "/en/long-reads/welsh-not"], ["teachers", "/en/teachers"],
];
async function browser(origin, lastSel) {
  const b = await chromium.launch();
  try {
    /* the stylesheet as Chromium reads it, and a few rules that must apply */
    {
      const p = await b.newPage({ viewport: { width: 1280, height: 900 } });
      await p.goto(origin + "/", { waitUntil: "load" });
      const r = await p.evaluate(() => {
        const sh = [...document.styleSheets].find((s) => s.href && /site\.css/.test(s.href));
        if (!sh) return { none: true };
        const rules = [...sh.cssRules], last = rules[rules.length - 1];
        const cs = (s, k) => { const e = document.querySelector(s); return e ? getComputedStyle(e)[k] : null; };
        return { n: rules.length, last: last && (last.selectorText || last.cssText.split("{")[0]).trim(),
          body: cs("body", "backgroundColor"), nav: cs(".nav", "position"), card: cs(".begin-card", "display"), foot: cs("footer, .site-foot", "borderTopStyle") };
      });
      if (r.none) fail("site.css is not on the home page");
      else {
        const norm = (s) => (s || "").replace(/\s+/g, " ").replace(/\s*([>+~,])\s*/g, "$1").replace(/"/g, "'").trim();
        if (lastSel && norm(r.last) !== norm(lastSel) && !norm(r.last).includes(norm(lastSel).split(",")[0])) fail(`site.css: Chromium stops early (its last rule is "${r.last}", the file ends with "${lastSel}")`);
        else ok(`site.css: Chromium reads all of it (${r.n} rules)`);
        const want = { body: "rgb(14, 17, 24)", nav: "sticky", card: "grid" };
        const bad = Object.keys(want).filter((k) => r[k] !== want[k]);
        if (bad.length) fail("site.css: rules not applied: " + bad.map((k) => `${k} is ${r[k]}, not ${want[k]}`).join("; "));
        else ok("site.css: the page background, top bar and cards are styled");
      }
      await p.close();
    }
    /* English and Welsh */
    for (const [from, to] of [["/", "/cy/"], ["/en/people/owain-glyndwr", "/cy/pobl/owain-glyndwr"]]) {
      const p = await b.newPage({ viewport: { width: 1280, height: 900 } });
      await p.goto(origin + from, { waitUntil: "domcontentloaded" });
      await Promise.all([p.waitForNavigation({ waitUntil: "domcontentloaded" }), p.click("#lang-cy")]);
      const cy = await p.evaluate(() => [location.pathname, document.documentElement.lang]);
      await Promise.all([p.waitForNavigation({ waitUntil: "domcontentloaded" }), p.click("#lang-en")]);
      const en = await p.evaluate(() => [location.pathname, document.documentElement.lang]);
      if (cy[0] !== to || !/^cy/.test(cy[1]) || en[0] !== from || !/^en/.test(en[1])) fail(`language buttons on ${from}: CY went to ${cy.join(" ")}, EN came back to ${en.join(" ")}`);
      else ok(`language buttons: ${from} ⇄ ${to}`);
      await p.close();
    }
    /* search opens, finds and closes, on a computer and on a phone */
    for (const [label, vp] of [["computer", { width: 1280, height: 900 }], ["phone", { width: 390, height: 844 }]]) {
      const p = await b.newPage({ viewport: vp });
      try {
        /* a plain page: the home page's 3D dragon keeps a test machine with no graphics card busy, which made this
           check time out now and then on a computer-sized window (16 Nov 2026) */
        await p.goto(origin + "/en/people/owain-glyndwr", { waitUntil: "load" });
        await p.click(".search-btn");
        await p.waitForSelector(".sx:not([hidden]) input", { timeout: 10000 });
        await p.fill(".sx input", "Glyndŵr");
        await p.waitForFunction(() => document.querySelectorAll(".sx-list a").length > 0, null, { timeout: 8000 });
        const n = await p.$$eval(".sx-list a", (a) => a.length);
        await p.keyboard.press("Escape");
        /* a busy test machine can be slow to close it: wait longer, and press Escape once more if needed */
        try { await p.waitForSelector(".sx", { state: "hidden", timeout: 8000 }); }
        catch (e2) { await p.keyboard.press("Escape"); await p.waitForSelector(".sx", { state: "hidden", timeout: 8000 }); }
        ok(`search (${label}): opens, finds ${n} results for Glyndŵr, closes with Escape`);
      } catch (e) { fail(`search (${label}): ${e.message.split("\n")[0]}`); }
      await p.close();
    }
    /* script errors and screenshots */
    fs.mkdirSync(SHOTS, { recursive: true });
    for (const [name, url] of PAGES) {
      for (const [dev, opts] of [["desktop", { viewport: { width: 1440, height: 900 } }], ["phone", { viewport: { width: 390, height: 844 }, isMobile: true, hasTouch: true, deviceScaleFactor: 2 }]]) {
        const ctx = await b.newContext(opts), p = await ctx.newPage(), errs = [];
        p.on("pageerror", (e) => errs.push(e.message.split("\n")[0]));
        const res = await p.goto(origin + url, { waitUntil: "load" });
        await p.waitForTimeout(1500);
        if (!res || res.status() !== 200) fail(`${url} (${dev}): answered ${res ? res.status() : "nothing"}`);
        if (errs.length) fail(`${url} (${dev}): script error: ${errs[0]}`);
        const wide = await p.evaluate(() => document.documentElement.scrollWidth - innerWidth);
        if (wide > 2) fail(`${url} (${dev}): the page is ${wide}px wider than the screen`);
        await p.screenshot({ path: path.join(SHOTS, `${name}-${dev}.png`) });
        await ctx.close();
      }
    }
    ok(`pages: ${PAGES.length} pages open on a computer and a phone; screenshots in ${path.relative(process.cwd(), SHOTS) || SHOTS}`);
    /* 7. sharp pictures: no picture on these pages drawn bigger than about 1.4 times its real size (tools/check_pictures.js) */
    {
      const PICS = [...PAGES.map((x) => x[1]), "/en/people/jade-jones", "/en/people/cynddelw", "/en/events/the-circulating-schools", "/en/ages/medieval", "/en/long-reads/druids"];
      const rows = (await CP.measure(b, origin, SITE, PICS)).filter((r) => r.d !== undefined);
      const bad = rows.filter((r) => r.d < 0.7);
      if (bad.length) bad.slice(0, 8).forEach((r) => fail(`blurry picture: ${r.file} (${r.iw}×${r.ih}) drawn ${r.w}×${r.h} on ${r.view}, ${r.page}`));
      else ok(`pictures: all ${rows.length} pictures on ${PICS.length} pages are drawn no bigger than they really are (within 1.4 times)`);
    }
    /* the address of a page that is not there gets the 404 page */
    const p = await b.newPage();
    const r404 = await p.goto(origin + "/person-owain-glyndwr.html");
    if (!r404 || r404.status() !== 404 || !(await p.$("a[href]"))) fail("an unknown address does not get the 404 page with links");
    else ok("an unknown address gets the 404 page, with links onward");
  } finally { await b.close(); }
}

(async () => {
  if (!fs.existsSync(path.join(SITE, "index.html"))) { console.log(`No site in ${SITE}: build it first (python3 build.py)`); process.exit(1); }
  console.log("Release check of " + SITE);
  const lastSel = cssText();
  checkLinks();
  const srv = await serve();
  try { await browser(`http://127.0.0.1:${srv.address().port}`, lastSel); }
  catch (e) { fail("the browser checks stopped: " + e.message.split("\n")[0]); }
  srv.close();
  console.log(problems.length ? `\n${problems.length} problem(s). Fix them before this goes live.` : `\nAll ${notes.length} checks passed.`);
  process.exit(problems.length ? 1 : 0);
})();
