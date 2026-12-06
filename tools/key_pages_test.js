// Test the site's key pages in a real browser before merging (Ifan, 27 Nov 2026: "make sure these problems don't happen again").
// It serves _site itself (clean addresses like /en/people/ work) and, at phone width (375 px):
//  - People: typing "Glyndŵr" leaves only a few people; a nonsense word leaves none
//  - Search button opens the search box; timeline search "1282" finds an event; the quiz has buttons; the map opens on Kingdoms
//  - every page checked does not scroll sideways (no picture or row wider than the screen)
//  - timeline deep links land on the event; every 3D viewer's buttons and notes heading fit at 320/360/390 px, English
//    and Welsh, on their own and in the place page's box (audit, 6 Dec 2026)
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
  // Deep links (audit, 6 Dec 2026): some targets are made by script, so open them in the running page
  for (const lang of ['en', 'cy']) {
    await go(lang + '/timeline');
    const ev = await p.$eval('[id^="ev-"]', e => e.id).catch(() => null);
    if (!ev) bad.push(lang + '/timeline: no events to link to'); else {
      const last = await p.$$eval('[id^="ev-"]', l => l[Math.floor(l.length * 0.7)].id);
      await go(lang + '/timeline#' + last); await p.waitForTimeout(800);
      const r = await p.$eval('#' + last, e => { const b = e.getBoundingClientRect(); return b.bottom > 0 && b.top < innerHeight; }).catch(() => false);
      if (!r) bad.push(`${lang}/timeline#${last}: the link does not land on the event`);
    }
  }
  // 3D viewers at narrow phone widths (audit, 6 Dec 2026): every top button and the notes heading fully on screen,
  // English and Welsh, on their own (recon/<id>/) and in the place page's box. Nothing big loads on their own (the tap screen is lifted by script).
  const fits = async (fr) => fr.evaluate(() => {
    const W = innerWidth, out = [];
    document.querySelectorAll('.header-actions button').forEach(x => { const b = x.getBoundingClientRect();
      if (x.offsetParent && (b.left < -1 || b.right > W + 1)) out.push(`'${x.textContent.trim()}' button runs off (${Math.round(b.right)} of ${W}px)`); });
    const d = document.querySelector('dialog'); if (d) { if (!d.open) d.showModal();
      const h = d.querySelector('h2'), db = d.getBoundingClientRect();
      if (db.left < -1 || db.right > W + 1) out.push('notes box runs off');
      if (h && (h.scrollWidth > h.clientWidth + 1 || h.getBoundingClientRect().right > db.right + 1)) out.push(`notes heading '${h.textContent.trim()}' cut off`);
      d.close(); }
    return out; });
  const RD = path.join(SITE, 'recon'), ids = fs.existsSync(RD) ? fs.readdirSync(RD).filter(d => fs.existsSync(path.join(RD, d, 'index.html'))) : [];
  for (const w of [320, 360, 390]) {
    const c3 = await b.newContext({ viewport: { width: w, height: 700 } }), q3 = await c3.newPage();
    await q3.route(/\.(txt|glb|bin)(\?|$)/, r => r.abort());   // never the model itself: only the page around it is checked
    for (const id of ids) for (const cy of ['', '?cy']) {
      await q3.goto(`${BASE}recon/${id}/index.html${cy}`, { waitUntil: 'load' }).catch(() => {});
      await q3.evaluate(() => { const g = document.getElementById('hw-gate'); g && g.remove(); });
      (await fits(q3)).forEach(x => bad.push(`3D ${id}${cy} at ${w}px: ${x}`));
    }
    for (const u of ['en/places/pentreifan.html', 'cy/lleoedd/pentreifan.html', 'en/places/strataflorida.html', 'cy/lleoedd/strataflorida.html']) {
      if (!file('/' + u)) { bad.push(u + ': missing'); continue; }
      await q3.goto(BASE + u, { waitUntil: 'load' }); const go3 = await q3.$('.rc-go button');
      if (!go3) { bad.push(u + ': no 3D box'); continue; }
      await go3.click(); await q3.waitForSelector('.rc-stage iframe'); const fr = await (await q3.$('.rc-stage iframe')).contentFrame();
      await fr.waitForLoadState('load').catch(() => {}); await q3.waitForTimeout(300);
      (await fits(fr)).forEach(x => bad.push(`3D box on ${u} at ${w}px: ${x}`));
    }
    await c3.close();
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
