// Test the site's key pages in a real browser before merging (Ifan, 27 Nov 2026: "make sure these problems don't happen again").
// It serves _site itself (clean addresses like /en/people/ work) and, at phone width (375 px):
//  - People: typing "Glyndŵr" leaves only a few people; a nonsense word leaves none
//  - Search button opens the search box; timeline search "1282" finds an event; the quiz has buttons; the map opens on Kingdoms
//  - every page checked does not scroll sideways (no picture or row wider than the screen)
// Run: node tools/key_pages_test.js                 key pages + overflow on a sample of each kind of page
//      node tools/key_pages_test.js --all           overflow on every page (about 25 min)
//      node tools/key_pages_test.js en/people/x.html cy/...   overflow on the pages you changed as well
// Exit 1 (and a list) on any failure. Needs Playwright (already in the cloud computer).
const http = require('http'), fs = require('fs'), path = require('path');
const { chromium } = require('playwright');
const SITE = path.join(__dirname, '..', '_site'), PORT = 8799, BASE = `http://localhost:${PORT}/`;
const TYPES = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.json': 'application/json', '.svg': 'image/svg+xml', '.webp': 'image/webp', '.png': 'image/png', '.jpg': 'image/jpeg', '.woff2': 'font/woff2' };
function file(u) {
  let p = decodeURIComponent(u.split('?')[0].split('#')[0]);
  const f = path.join(SITE, p);
  for (const c of [f, f + '.html', path.join(f, 'index.html')]) if (c.startsWith(SITE) && fs.existsSync(c) && fs.statSync(c).isFile()) return c;
  return null;
}
const server = http.createServer((q, r) => { const f = file(q.url); if (!f) { r.writeHead(404); return r.end(); }
  r.writeHead(200, { 'Content-Type': TYPES[path.extname(f)] || 'application/octet-stream' }); fs.createReadStream(f).pipe(r); });

const args = process.argv.slice(2), ALL = args.includes('--all'), extra = args.filter(a => !a.startsWith('--'));
function pages() {
  const out = [];
  (function walk(d) { for (const n of fs.readdirSync(d)) { const p = path.join(d, n); if (fs.statSync(p).isDirectory()) walk(p); else if (n.endsWith('.html')) out.push(path.relative(SITE, p).split(path.sep).join('/')); } })(SITE);
  return out.filter(p => !/^google|404\.html$/.test(p));
}
function sample(all) {   // a few of each kind: the first part of the address (en/people, cy/pobl ...)
  const by = {}; for (const p of all) { const k = p.split('/').slice(0, 2).join('/'); (by[k] = by[k] || []).push(p); }
  return [].concat(...Object.values(by).map(l => l.filter((_, i) => i % Math.max(1, Math.floor(l.length / 4)) === 0).slice(0, 4)));
}

(async () => {
  await new Promise(r => server.listen(PORT, r));
  const b = await chromium.launch(), bad = [];
  const ctx = await b.newContext({ viewport: { width: 375, height: 812 } }), p = await ctx.newPage();
  const errs = []; p.on('pageerror', e => errs.push(p.url() + ': ' + e.message));
  const go = async (u) => { await p.goto(BASE + u, { waitUntil: 'load' }); await p.waitForTimeout(900); };
  const visible = (sel) => p.$$eval(sel, l => l.filter(a => a.offsetParent).length);
  for (const lang of ['en', 'cy']) {
    const ppl = lang === 'en' ? 'en/people/' : 'cy/pobl/';
    await go(ppl);
    const box = await p.$('main input[type=search]');
    if (!box) bad.push(ppl + ': no search box'); else {
      const all = await visible('#people-grid a');
      await box.fill('Glyndŵr'); await p.waitForTimeout(700); const some = await visible('#people-grid a');
      await box.fill('zzqxwv'); await p.waitForTimeout(700); const none = await visible('#people-grid a');
      if (!(some > 0 && some < all && some <= 30 && none < some)) bad.push(`${ppl}: the filter does not filter (${all} → ${some} → ${none})`);
    }
    await go(lang + '/timeline');
    const q = await p.$('#tl-q');
    if (!q) bad.push(lang + '/timeline: no search box'); else { await q.fill('1282'); await q.press('Enter'); await p.waitForTimeout(900);
      if (!/#ev-\d+/.test(p.url())) bad.push(lang + '/timeline: searching 1282 found nothing'); }
    await p.click('.tabbar [data-search]', { timeout: 4000 }).catch(() => bad.push(lang + '/timeline: no Search button'));
    await p.waitForTimeout(500);
    if (!(await p.evaluate(() => !!document.querySelector('dialog[open], [role=dialog]:not([hidden])')))) bad.push(lang + '/timeline: Search does not open');
    await go(lang + '/quiz');
    if ((await visible('main button')) < 3) bad.push(lang + '/quiz: the quiz has no buttons');
    await go((lang === 'en' ? 'en/places/' : 'cy/lleoedd/') + '#kingdoms');
    if (!(await p.evaluate(() => [...document.querySelectorAll('button[aria-pressed="true"]')].some(x => /Kingdoms|Teyrnasoedd/.test(x.textContent))))) bad.push(lang + ': the map does not open on Kingdoms');
  }
  // pages that once ran off a phone: always checked (long source names, the longest place name, wide pictures)
  const ALWAYS = ['cy/pobl/hugh-owen-thomas.html', 'en/people/ernest-jones.html', 'cy/pobl/jimmy-wilde.html', 'en/people/mary-dillwyn.html',
    'en/towns/llanfairpwllgwyngyll.html', 'cy/trefi/llanfairpwllgwyngyll.html', 'en/places/llanfairpwll.html', 'en/events/the-welsh-not.html',
    'en/events/cwmbran.html', 'cy/brwydrau/slaughter-in-gwent.html'].filter(u => fs.existsSync(path.join(SITE, u)));
  const list = ALL ? pages() : [...new Set(sample(pages()).concat(ALWAYS, extra))];
  let n = 0;
  for (const u of list) {
    await p.goto(BASE + u, { waitUntil: 'domcontentloaded' }).catch(() => {});
    const over = await p.evaluate(() => document.documentElement.scrollWidth - innerWidth).catch(() => 0);
    if (over > 2) bad.push(`${u}: scrolls sideways on a phone by ${over}px`);
    if (++n % 500 === 0) console.log(n + ' pages');
  }
  await b.close(); server.close();
  bad.push(...errs.slice(0, 10).map(e => 'script error: ' + e));
  console.log(`Checked the key pages and ${list.length} pages at phone width: ${bad.length ? bad.length + ' problem(s)' : 'all fine'}`);
  bad.forEach(x => console.log('  ' + x));
  process.exit(bad.length ? 1 : 0);
})();
