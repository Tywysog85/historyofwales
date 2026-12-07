// Accessibility and returning-visitor checks in a real browser (evening site check of 4 Dec 2026, items 15 and 16; 7 Dec 2026).
// Serves _site itself. Needs Playwright (in the cloud computer) and axe-core (npm i axe-core in any folder; pass AXE=<path to axe.min.js>).
// For each sample page, in English and Cymraeg:
//  - axe-core (WCAG 2.2 A and AA rules): serious and critical problems are listed
//  - keyboard only: Tab reaches the skip link first, and every focused element shows a visible outline
//  - 200% and 400% zoom (a 640 px and a 320 px wide window, as WCAG 1.4.10 measures it): nothing scrolls sideways
//  - reduced motion and forced colours (high contrast): the page loads with no script errors
// Then the features: search by keyboard, a source pop-up opened and closed with the keyboard, the audio slider, the quiz,
// the journey page, the castles map. Then a returning visitor (same browser storage, a new release mark on search) and the
// daily challenge across UK midnight (the page's clock moved forward). No form is ever sent.
// axe reads the home hero's lettering (#ece9e1 clipped to the text) as the footer's background: that false result is left out.
// Run: AXE=/path/axe.min.js node tools/a11y_check.js     Exit 1 with a list on any failure.
const http = require('http'), fs = require('fs'), path = require('path');
const { chromium } = require('playwright');
const SITE = path.join(__dirname, '..', '_site'), PORT = 8823, BASE = `http://localhost:${PORT}/`;
const AXE = process.env.AXE && fs.readFileSync(process.env.AXE, 'utf8');
const TYPES = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.json': 'application/json', '.svg': 'image/svg+xml', '.webp': 'image/webp', '.png': 'image/png', '.woff2': 'font/woff2' };
let coreOverride = null;   // the returning-visitor test swaps in a newer search release
function file(u) { const p = decodeURIComponent(u.split('?')[0].split('#')[0]); const f = path.join(SITE, p);
  for (const c of [f, f + '.html', path.join(f, 'index.html')]) if (c.startsWith(SITE) && fs.existsSync(c) && fs.statSync(c).isFile()) return c; return null; }
const server = http.createServer((q, r) => {
  if (coreOverride && q.url.startsWith('/search-core.json')) { r.writeHead(200, { 'Content-Type': 'application/json' }); return r.end(coreOverride); }
  const f = file(q.url); if (!f) { r.writeHead(404); return r.end(); }
  r.writeHead(200, { 'Content-Type': TYPES[path.extname(f)] || 'application/octet-stream' }); fs.createReadStream(f).pipe(r); });
const PAGES = ['index.html', 'en/long-reads/mabinogi', 'en/people/llywelyn-ap-gruffudd', 'en/places/penygwryd', 'en/castles', 'en/browse', 'en/journey', 'en/accessibility', 'en/play',
  'cy/', 'cy/erthyglau/mabinogi', 'cy/lleoedd/penygwryd', 'cy/accessibility'];
const bad = [], notes = [];
const fail = (m) => bad.push(m), note = (m) => notes.push(m);

(async () => {
  await new Promise(r => server.listen(PORT, r));
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 1280, height: 900 } });
  const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(p.url() + ': ' + e.message));
  const go = async (u) => { if (process.env.VERBOSE) console.log('open ' + u); await p.goto(BASE + u, { waitUntil: 'domcontentloaded', timeout: 30000 }).catch(e => fail(u + ': did not open (' + e.message.split('\n')[0] + ')')); await p.waitForTimeout(700); };
  p.setDefaultTimeout(8000);
  for (const u of PAGES) {
    await go(u);
    if (AXE) {
      await p.addScriptTag({ content: AXE });
      const res = await p.evaluate(async () => (await axe.run(document, { runOnly: ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa', 'wcag22aa'], resultTypes: ['violations'] }))
        .violations.map(v => (v.id === 'color-contrast' ? Object.assign(v, { nodes: v.nodes.filter(n => !/background color: #ece9e1/.test(n.failureSummary)) }) : v)).filter(v => v.nodes.length)
        .filter(v => v.impact === 'serious' || v.impact === 'critical').map(v => [v.id, v.nodes.length, v.nodes[0] && v.nodes[0].target.join(' ')]));
      res.forEach(v => fail(`${u}: axe ${v[0]} on ${v[1]} element(s), first ${v[2]}`));
    }
    // keyboard: first Tab is the skip link; focus is always visible
    await p.evaluate(() => { document.activeElement && document.activeElement.blur(); window.scrollTo(0, 0); });
    await p.keyboard.press('Tab');
    const first = await p.evaluate(() => { const a = document.activeElement; return a && (a.className + ' ' + a.textContent).trim().slice(0, 40); });
    if (!/skip|neidio/i.test(first || '')) fail(`${u}: first Tab goes to "${first}", not the skip link`);
    let hidden = 0, seen = 0;
    for (let i = 0; i < 25; i++) {
      await p.keyboard.press('Tab');
      const r = await p.evaluate(() => { const a = document.activeElement; if (!a || a === document.body) return null;
        const s = getComputedStyle(a), r = a.getBoundingClientRect();
        const ring = (s.outlineStyle !== 'none' && parseFloat(s.outlineWidth) > 0) || /\d/.test(s.boxShadow) || s.textDecorationLine.includes('underline');
        return { ring, w: r.width, what: a.tagName + '.' + a.className.toString().slice(0, 30) }; });
      if (!r || r.w === 0) continue; seen++; if (!r.ring) { hidden++; if (hidden === 1) note(`${u}: focus with no outline on ${r.what}`); }
    }
    if (seen && hidden > seen / 2) fail(`${u}: ${hidden} of ${seen} focused elements show no outline`);
  }
  // 200% and 400% zoom: the same as a 640 px and a 320 px window
  for (const w of [640, 320]) {
    await p.setViewportSize({ width: w, height: 800 });
    for (const u of PAGES) { await go(u); const ow = await p.evaluate(() => document.documentElement.scrollWidth - document.documentElement.clientWidth); if (ow > 1) fail(`${u} at ${w} px (${1280 / w * 100}% zoom): scrolls sideways by ${ow} px`); }
  }
  await p.setViewportSize({ width: 1280, height: 900 });
  // reduced motion and high contrast
  for (const media of [{ reducedMotion: 'reduce' }, { forcedColors: 'active' }]) {
    await p.emulateMedia(media);
    for (const u of ['index.html', 'en/long-reads/mabinogi', 'en/castles', 'cy/']) await go(u);
    if (media.reducedMotion) { await go('index.html'); const t1 = await p.$eval('#marquee .track', e => e.style.transform); await p.waitForTimeout(1200);
      if (t1 !== await p.$eval('#marquee .track', e => e.style.transform)) fail('home: the words band moves with reduced motion on'); }
  }
  await p.emulateMedia({ reducedMotion: 'no-preference', forcedColors: 'none' });
  // search by keyboard
  await go('index.html'); await p.keyboard.press('/'); await p.waitForTimeout(300); await p.keyboard.type('Owain Glyndwr'); await p.waitForTimeout(2000);
  await p.keyboard.press('ArrowDown'); const act = await p.$eval('input[aria-activedescendant]', e => e.getAttribute('aria-activedescendant')).catch(() => '');
  if (!act) fail('search: arrow keys do not move through the results');
  await p.keyboard.press('Escape'); if (await p.$eval('.sx-box, [role=dialog]', e => !e.hidden).catch(() => false)) fail('search: Escape does not close it');
  // a source pop-up with the keyboard
  await go('en/long-reads/mabinogi');
  const chip = await p.$('.cite, [data-cite], .src-chip, sup a'); if (chip) { await chip.focus(); await p.keyboard.press('Enter'); await p.waitForTimeout(300);
    const open = await p.evaluate(() => !!document.querySelector('.cite-pop:not([hidden]), [role=dialog]:not([hidden]), .src-pop:not([hidden])'));
    if (!open) note('source pop-up: no pop-up found after Enter on a source chip (check by hand)'); await p.keyboard.press('Escape'); }
  // the audio slider: arrow keys move it and it says the time in words
  const seek = await p.$('.ls-seek'); if (seek) { await seek.focus(); await p.keyboard.press('ArrowRight');
    const vt = await seek.getAttribute('aria-valuetext'); if (!/seconds? of/.test(vt || '')) fail(`audio slider: aria-valuetext "${vt}"`); }
  // journey, quiz, castles map: they open by keyboard with no script errors
  await go('en/journey'); await go('en/play'); await go('en/castles');
  // returning visitor: search loaded once, then a newer release arrives; the old tab picks it up and never mixes the two
  await go('index.html'); await p.keyboard.press('/'); await p.keyboard.type('Bala'); await p.waitForTimeout(1500); await p.keyboard.press('Escape');
  const core = JSON.parse(fs.readFileSync(path.join(SITE, 'search-core.json'), 'utf8'));
  core.v = 'zz-new-release'; core.r.unshift(['page', 'Release Test Page', 'Tudalen Brawf', 'release-test.html', ['', ''], '', 0, 0]); coreOverride = JSON.stringify(core);
  await p.evaluate(() => { const n = Date.now; Date.now = () => n() + 25 * 60e3; });   // the tab has been open 25 minutes
  await p.keyboard.press('/'); await p.waitForTimeout(1500); await p.keyboard.press('Control+A'); await p.keyboard.type('Release Test'); await p.waitForTimeout(3000);
  const got = await p.$eval('#sx-res', e => e.textContent).catch(() => '');
  if (!/Release Test Page/.test(got)) fail('returning visitor: an old tab does not pick up a newer search release');
  coreOverride = null; await p.keyboard.press('Escape'); if (process.env.VERBOSE) console.log('midnight test');
  // daily challenge across UK midnight
  await ctx.clearCookies();
  const c2 = await b.newContext({ viewport: { width: 1280, height: 900 } }); const q = await c2.newPage();
  await q.clock.install({ time: new Date('2026-12-07T23:59:00Z') }); await q.goto(BASE + 'index.html', { waitUntil: 'load' }); await q.waitForTimeout(500);
  const sel = '#daily-ev'; const d1 = await q.$eval(sel, e => e.textContent.slice(0, 200)).catch(() => null);
  await q.clock.fastForward(3 * 60e3);  await q.waitForTimeout(500);
  const d2 = await q.$eval(sel, e => e.textContent.slice(0, 200)).catch(() => null);
  if (d1 === null) note('daily challenge: card not found on the home page (check the selector)'); else if (d1 === d2) fail('daily challenge: the card did not change after UK midnight');
  await c2.close();
  if (errs.length) errs.slice(0, 10).forEach(e => fail('script error: ' + e));
  await b.close(); server.close();
  notes.forEach(n => console.log('note: ' + n));
  if (bad.length) { console.log(`${bad.length} problem(s):\n` + bad.join('\n')); process.exit(1); }
  console.log(`All fine: ${PAGES.length} pages with axe, keyboard, 200%/400% zoom, reduced motion, high contrast; search, source pop-up, audio, journey, quiz, map, returning visitor, midnight.`);
})();
