// Checks from the outside site review of 4 December 2026, so its problems cannot come back. Serves _site itself.
//  1. the home page's daily card shows the same event as the Daily Challenge, in the UK, in California and in New Zealand
//     (the challenge goes by the UK date, so all three see the same puzzle at the same moment)
//  2. search finds the same pages for Glyndŵr, Glyndŵr? and "Glyndŵr"; only results are options inside the listbox
//  3. Copy link on a person page shows the link to copy by hand when copying is refused
//  4. a missing /cy/ address gets the Welsh page-not-found page, Welsh in the HTML itself
// Run after a build: node tools/review_checks_test.js   (exit 1 with a list on any failure)
const http = require('http'), fs = require('fs'), path = require('path');
const { chromium } = require('playwright');
const SITE = path.join(__dirname, '..', '_site'), PORT = 8798, BASE = `http://localhost:${PORT}`;
const TYPES = { '.html': 'text/html; charset=utf-8', '.js': 'text/javascript', '.css': 'text/css', '.json': 'application/json', '.svg': 'image/svg+xml', '.webp': 'image/webp', '.png': 'image/png', '.jpg': 'image/jpeg', '.woff2': 'font/woff2' };
function file(u) {
  const p = decodeURIComponent(u.split('?')[0].split('#')[0]), f = path.join(SITE, p);
  for (const c of [f, f + '.html', path.join(f, 'index.html')]) if (c.startsWith(SITE) && fs.existsSync(c) && fs.statSync(c).isFile()) return c;
  return null;
}
const server = http.createServer((q, r) => {
  let f = file(q.url), code = 200;
  if (!f) { code = 404; f = path.join(SITE, q.url.startsWith('/cy/') && fs.existsSync(path.join(SITE, 'cy/404.html')) ? 'cy/404.html' : '404.html'); }   // as Cloudflare: the nearest 404.html
  r.writeHead(code, { 'Content-Type': TYPES[path.extname(f)] || 'application/octet-stream' }); fs.createReadStream(f).pipe(r);
});

(async () => {
  await new Promise(r => server.listen(PORT, r));
  const b = await chromium.launch(), bad = [];
  // 1. the daily challenge in three time zones, at 23:30 UK time (already tomorrow in New Zealand, still afternoon in California)
  const seen = {};
  for (const tz of ['Europe/London', 'America/Los_Angeles', 'Pacific/Auckland']) {
    const ctx = await b.newContext({ timezoneId: tz, viewport: { width: 1280, height: 900 } }), p = await ctx.newPage();
    await p.clock.setFixedTime(new Date('2026-12-04T23:30:00Z'));
    await p.goto(BASE + '/en/daily', { waitUntil: 'load' }); await p.waitForTimeout(600);
    const game = await p.$eval('#g-root h2', e => e.textContent.trim()).catch(() => '');
    await p.goto(BASE + '/', { waitUntil: 'load' }); await p.waitForTimeout(1200);
    const home = await p.$eval('#daily-ev', e => (e.childNodes[0] ? e.textContent.replace(e.querySelector('small') ? e.querySelector('small').textContent : '', '') : '').trim()).catch(() => '');
    if (!game || !home) bad.push(`daily (${tz}): could not read the game (${game}) or the home card (${home})`);
    else if (game !== home) bad.push(`daily (${tz}): home card "${home}" is not the game's "${game}"`);
    seen[tz] = game;
    await ctx.close();
  }
  if (new Set(Object.values(seen)).size > 1) bad.push('daily: different time zones got different challenges at the same moment: ' + JSON.stringify(seen));
  // 2 and 3: search and Copy link, at phone width
  const ctx = await b.newContext({ viewport: { width: 375, height: 812 } }), p = await ctx.newPage();
  const errs = []; p.on('pageerror', e => errs.push(p.url() + ': ' + e.message));
  await p.goto(BASE + '/en/people/michael-sheen', { waitUntil: 'load' }); await p.waitForTimeout(500);
  const res = {};
  for (const q of ['Glyndŵr', 'Glyndŵr?', '"Glyndŵr"']) {
    await p.keyboard.press('Escape');
    await p.click('[data-search]');
    await p.fill('.sx input', q);
    await p.waitForFunction(() => document.querySelectorAll('#sx-res a[role=option]').length > 0, null, { timeout: 10000 }).catch(() => {});
    res[q] = await p.$$eval('#sx-res a[role=option]', l => l.slice(0, 8).map(a => a.getAttribute('href')).join(' '));
    const strays = await p.$$eval('[role=listbox] button, [role=listbox] [role=group]', l => l.length);
    if (strays) bad.push(`search "${q}": buttons or groups inside the listbox`);
  }
  if (!res['Glyndŵr']) bad.push('search: no results for Glyndŵr');
  if (res['Glyndŵr?'] !== res['Glyndŵr'] || res['"Glyndŵr"'] !== res['Glyndŵr']) bad.push('search: punctuation changes the results: ' + JSON.stringify(res));
  await p.keyboard.press('Escape');
  const copyBtn = await p.$('[data-copy]');
  if (copyBtn) {
    await p.evaluate(() => { Object.defineProperty(navigator, 'clipboard', { value: { writeText: () => Promise.reject(new Error('denied')) }, configurable: true }); });
    await copyBtn.click(); await p.waitForTimeout(300);
    const shown = await p.$eval('.copy-fallback input', i => i.value).catch(() => '');
    if (!/michael-sheen/.test(shown)) bad.push('Copy link: refused copy shows no link to copy by hand');
  }
  // 4. Welsh page-not-found
  const r = await p.goto(BASE + '/cy/dim-tudalen-fel-hon', { waitUntil: 'load' });
  const raw = fs.readFileSync(path.join(SITE, 'cy/404.html'), 'utf8').slice(0, 300);
  if (!/<html lang="cy"/.test(raw)) bad.push('cy/404.html: not lang="cy" in the HTML itself');
  if (r.status() !== 404) bad.push('missing /cy/ address: status ' + r.status());
  if (!/Heb ddod o hyd/.test(await p.title())) bad.push('missing /cy/ address: title not Welsh: ' + await p.title());
  bad.push(...errs.map(e => 'script error: ' + e));
  await b.close(); server.close();
  if (bad.length) { console.log('FAILED:\n - ' + bad.join('\n - ')); process.exit(1); }
  console.log('Review checks passed: daily challenge in 3 time zones, search punctuation and listbox, Copy link fallback, Welsh 404.');
})();
