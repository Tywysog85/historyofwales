// Browser checks from the outside audit of 14 Dec 2026 (evening), kept to run again before merges that touch these parts:
//  I1  the places map: open Pontnewydd from a direct link, choose Carregwastad Point (keyboard, mouse and touch), switch to
//      Cymraeg: Carreg Wastad is still chosen, and back to English: the card and the address agree
//  I3  Plan a Day Out: "Remove" and "Show me another" on the first stop (Manorbier, Yr Ysgwrn, Cymer) really take it out,
//      the count of stops and the spoken note match, "1 stop" is singular; a Monday in December plans no place shut that day
//  M5  Cardiff's first dock steps back to 30 April 1839 and on to 4 November 1839, in English and Cymraeg
// The date is fixed to Monday 14 December 2026 so the winter and weekday rules give the same answer every run.
// Run after a build: node tools/audit_flows_test.js   (exit 1 and a list on any failure)
const http = require('http'), fs = require('fs'), path = require('path');
const { chromium, devices } = require('playwright');
const SITE = path.join(__dirname, '..', '_site'), PORT = 8798, BASE = `http://localhost:${PORT}/`;
const TYPES = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.json': 'application/json', '.svg': 'image/svg+xml', '.webp': 'image/webp' };
function file(u) {
  const p = decodeURIComponent(u.split('?')[0].split('#')[0]), f = path.join(SITE, p);
  for (const c of [f, f + '.html', path.join(f, 'index.html')]) if (c.startsWith(SITE) && fs.existsSync(c) && fs.statSync(c).isFile()) return c;
  return null;
}
const server = http.createServer((q, r) => { const f = file(q.url); if (!f) { r.writeHead(404); return r.end(); }
  r.writeHead(200, { 'Content-Type': TYPES[path.extname(f)] || 'application/octet-stream' }); fs.createReadStream(f).pipe(r); });
const FIXED = `(() => { const T = new Date('2026-12-14T09:00:00').getTime(), D = Date;
  function F(...a) { return a.length ? new D(...a) : new D(T); } F.now = () => T; F.UTC = D.UTC; F.parse = D.parse; F.prototype = D.prototype; Date = F; })();`;
const bad = [], ok = m => console.log('ok  ' + m), fail = m => { bad.push(m); console.log('BAD ' + m); };

async function mapTest(b, how) {
  const ctx = await b.newContext(how === 'touch' ? devices['Pixel 5'] : { viewport: { width: 1366, height: 900 } }), p = await ctx.newPage();
  await p.goto(BASE + 'en/places/#lle-pontnewydd'); await p.waitForSelector('#place-card h3');
  const pin = p.locator('#pins .pin[data-pid="fishguard"]');
  if (how === 'keyboard') { await pin.focus(); await p.keyboard.press('Enter'); }
  else await p.evaluate(() => document.querySelector('#pins .pin[data-pid="fishguard"]').dispatchEvent(new MouseEvent('click', { bubbles: true })));
  await p.waitForTimeout(200);
  const h1 = await p.locator('#place-card h3').textContent(), hash1 = await p.evaluate(() => location.hash);
  if (hash1 !== '#lle-fishguard') fail(`map ${how}: address ${hash1} after choosing ${h1}`); else ok(`map ${how}: address follows the pin`);
  await p.click('#lang-cy'); await p.waitForURL(/\/cy\/lleoedd\//); await p.waitForTimeout(400);
  const h2 = await p.locator('#place-card h3').textContent();
  if (!/Carreg Wastad/.test(h2)) fail(`map ${how}: Cymraeg opened ${h2}`); else ok(`map ${how}: Cymraeg keeps ${h2}`);
  await p.click('#lang-en'); await p.waitForURL(/\/en\/places\//); await p.waitForTimeout(400);
  const h3 = await p.locator('#place-card h3').textContent(), hash3 = await p.evaluate(() => location.hash);
  if (hash3 !== '#lle-fishguard' || !/Carregwastad/.test(h3)) fail(`map ${how}: back in English ${h3} ${hash3}`); else ok(`map ${how}: back in English, card and address agree`);
  await ctx.close();
}

async function planTest(b, lang, id, ctl) {
  const ctx = await b.newContext({ viewport: { width: 390, height: 844 } }); await ctx.addInitScript(FIXED); const p = await ctx.newPage();
  await p.goto(BASE + (lang === 'cy' ? 'cy/ymweld/' : 'en/visit/') + '?from=s:' + id); await p.waitForSelector('.vp-stop');
  const before = await p.$$eval('.vp-stop', l => l.map(x => x.dataset.id));
  const btn = p.locator(`.vp-stop[data-id="${before[0]}"] button[data-${ctl}]`); await btn.click(); await p.waitForTimeout(300);
  const after = await p.$$eval('.vp-stop', l => l.map(x => x.dataset.id)), said = await p.locator('#vp-say').textContent();
  const sum = await p.locator('.vp-sum b').textContent();
  const tag = `plan ${lang} ${id} ${ctl}`;
  if (after.includes(before[0])) { if (!/No alternative|Nid oes arhosfan/.test(said)) fail(`${tag}: still there and said "${said}"`); else ok(`${tag}: no other stop, said so`); }
  else ok(`${tag}: ${before[0]} gone`);
  if (/ by | removed\. Next stop: | yn lle /.test(said) && said.split(before[0]).length > 2) fail(`${tag}: said "${said}"`);
  const nm = await p.evaluate(id => { const s = (window.VPD.s.find(r => r[0] === id) || []); return [s[1], s[2]]; }, before[0]);
  if (nm[0] && (said.includes(nm[0] + ' replaced by ' + nm[0]) || said.includes(nm[0] + ' removed. Next stop: ' + nm[0]) || (nm[1] && said.includes('yn lle ' + nm[1]) && said.includes('Rhoddwyd ' + nm[1])))) fail(`${tag}: "${said}"`);
  const n = after.length;
  if (!new RegExp('^' + n + (lang === 'cy' ? ' arhosfan' : n === 1 ? ' stop$' : ' stops$')).test(sum.trim())) fail(`${tag}: count "${sum}" for ${n}`);
  await ctx.close();
}

async function oneStop(b) {
  const ctx = await b.newContext({ viewport: { width: 1366, height: 900 } }); await ctx.addInitScript(FIXED); const p = await ctx.newPage();
  await p.goto(BASE + 'en/visit/?from=s%3Acymer&p=cymer&nf=1'); await p.waitForSelector('.vp-sum b');
  const sum = (await p.locator('.vp-sum b').textContent()).trim();
  sum === '1 stop' ? ok('one stop is "1 stop"') : fail(`one stop shows "${sum}"`);
  await ctx.close();
}

async function mondayTest(b) {
  const SHUT = { 'c-denbigh-castle': 1, 'swansea-museum': 1, 'national-museum-cardiff': 1, 'x-wool': 1, 'tenby-museum': 1, 'rhondda-heritage-park': 1,
                 'aberdulais-tin-works': 1, 'penrhyn': 1, 'plas-newydd-anglesey': 1, 'x-llanerchaeron': 1, 'rhuddlan': 1 };
  const ctx = await b.newContext({ viewport: { width: 1366, height: 900 } }); await ctx.addInitScript(FIXED); const p = await ctx.newPage();
  for (const q of ['Denbigh', 'Aberdulais&k=4', 'Bangor&k=5', 'Aberaeron', 'Newcastle%20Emlyn&k=4', 'Cardiff&k=5', 'Tenby&k=5', 'Pontypridd&k=4']) {
    await p.goto(BASE + 'en/visit/?from=' + q); await p.waitForSelector('#vp-out .vp-stop, #vp-out .vp-err');
    const ids = await p.$$eval('.vp-stop', l => l.map(x => x.dataset.id)), hit = ids.filter(i => SHUT[i]);
    hit.length ? fail(`Monday from ${q}: plans ${hit.join(', ')}`) : ok(`Monday from ${q}: nothing shut (${ids.length} stops)`);
  }
  await ctx.close();
}

async function stepsTest(b) {
  const ctx = await b.newContext(), p = await ctx.newPage();
  for (const [u, e, l] of [['en/events/cardiffs-first-dock', '30 April 1839', '4 November 1839'], ['cy/digwyddiadau/cardiffs-first-dock', '30 Ebrill 1839', '4 Tachwedd 1839']]) {
    await p.goto(BASE + u);
    const prev = await p.locator('.ev-step.is-prev small').textContent(), next = await p.locator('.ev-step.is-next small').textContent();
    prev.includes(e) && next.includes(l) ? ok(`${u}: ${prev} / ${next}`) : fail(`${u}: ${prev} / ${next}`);
  }
  await ctx.close();
}

(async () => {
  await new Promise(r => server.listen(PORT, r));
  const b = await chromium.launch();
  try {
    for (const how of ['keyboard', 'mouse', 'touch']) await mapTest(b, how);
    for (const lang of ['en', 'cy']) for (const id of ['x-manorbier', 'yrysgwrn', 'cymer']) for (const ctl of ['drop', 'swap']) await planTest(b, lang, id, ctl);
    await oneStop(b); await mondayTest(b); await stepsTest(b);
  } catch (e) { fail('error: ' + e.message); }
  await b.close(); server.close();
  if (bad.length) { console.log('\n' + bad.length + ' problem(s)'); process.exit(1); }
  console.log('\nall audit flows pass');
})();
