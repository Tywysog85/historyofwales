// Regression tests for Ifan's items 20-22, 28, 38, 39 and 42-44 (23 Dec 2026), run on the scripts in src/, no build needed:
// damaged or mismatched search data, search counting, photos offline, the forum's moderation page, the quiz answer key,
// an old saved ride, the word of the day at midnight and a second finger on a Then and Now picture.
// Run: node tools/site_faults_test.js   (exit 1 and a list on any failure; needs Playwright and Node 22, both in the cloud computer)
const http = require('http'), fs = require('fs'), os = require('os'), path = require('path');
const { chromium } = require('playwright');
const ROOT = path.join(__dirname, '..'), st = (f) => fs.readFileSync(path.join(ROOT, 'src', 'static', f), 'utf8');
const bad = [];
function is(what, got, want) { const ok = JSON.stringify(got) === JSON.stringify(want); console.log((ok ? '  ✓ ' : '  ✗ ') + what); if (!ok) bad.push(`${what}: got ${JSON.stringify(got)}, wanted ${JSON.stringify(want)}`); }
const J = JSON.stringify, row = (t) => ['page', t, t + ' cy', t.toLowerCase() + '.html', ['', ''], 'x', 0, 0];
const PNG = Buffer.from('iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNk+M9QDwADhgGAWjR9awAAAABJRU5ErkJggg==', 'base64');
const PH = 8812, PORT = 8811, BASE = `http://localhost:${PORT}/`;
let core = '', text = '', hits = {}, photoType = 'image/png';
const site = http.createServer((q, r) => {
  const u = q.url.split('?')[0]; hits[u] = (hits[u] || 0) + 1;
  const send = (t, b) => { r.writeHead(200, { 'content-type': t }); r.end(b); };
  if (u === '/search.js') return send('text/javascript;charset=utf-8', st('search.js'));
  if (u === '/sw.js') return send('text/javascript;charset=utf-8', st('sw.js').replace('https://historyofwales-photos.pages.dev', `http://127.0.0.1:${PH}`));
  if (u === '/search-core.json') return send('application/json', core);
  if (u === '/search-text.json') return send('application/json', text);
  if (u === '/photos-page') return send('text/html', `<img id=a src="http://127.0.0.1:${PH}/photos/a.png"><img id=o src="http://127.0.0.1:${PH}/other/a.png">`);
  if (u === '/' || u === '/cy/' || u === '/away') return send('text/html;charset=utf-8', '<!doctype html><meta charset=utf-8><html lang=en><body><button data-search>s</button><script>window.sent=JSON.parse(sessionStorage.sent||"[]");window.goatcounter={count:function(x){sent.push(x.path);sessionStorage.sent=JSON.stringify(sent)}}</script><script src="/search.js"></script>');
  r.writeHead(404); r.end();
});
const photos = http.createServer((q, r) => { r.writeHead(200, { 'content-type': photoType, 'access-control-allow-origin': '*', 'cache-control': 'max-age=2592000' }); r.end(PNG); });

async function search(b) {
  console.log('Search (20, 21)');
  const open = async (o) => { const p = await (await b.newContext(o || { serviceWorkers: 'block' })).newPage(); await p.goto(BASE); return p; };
  text = J({ v: 'a', b: [['d', 'd']] });
  for (const [n, c] of [['{}', '{}'], ['null', 'null'], ['no rows', '{"v":"a","r":[]}'], ['only damaged rows', '{"v":"a","r":[null,[1,2]]}'], ['cut short', '{"v":"a","r":[["pa']]) {
    core = c; const p = await open(); await p.keyboard.press('/');
    await p.waitForSelector('.sx-retry', { timeout: 5000 }).catch(() => {});
    is(`damaged titles (${n}) end in Try again`, await p.$$eval('.sx-retry', (x) => x.length), 1);
    if (n === '{}') { core = J({ v: 'a', r: [row('Castles')] }); await p.click('.sx-retry'); await p.keyboard.press('Tab'); await p.fill('.sx-panel input', 'castles'); await p.waitForTimeout(400); is('Try again then works', await p.$$eval('.sx-list a[role=option]', (x) => x.length), 1); }
    await p.context().close();
  }
  core = J({ v: 'a', r: [null, row('Castles'), ['page', 5], row('Saints')] }); text = J({ v: 'a', b: [['', ''], ['about forts', ''], ['', ''], ['about holywells', '']] });
  let p = await open();
  is('one damaged row is left out, and descriptions stay with their own pages', await p.evaluate(() => HCsearch.find('holywells').then((x) => x.map((y) => y.t))), ['Saints']);
  await p.context().close();

  core = J({ v: 'a', r: [row('Castles')] }); text = J({ v: 'OLD', b: [['x', 'x']] });
  p = await open({}); const reg = () => p.evaluate(async () => { await navigator.serviceWorker.register('/sw.js'); await navigator.serviceWorker.ready; await new Promise((r) => setTimeout(r, 500)); });
  await reg(); await p.reload();
  const get = (o) => p.evaluate((o) => fetch('/search-text.json?v=a', o).then((r) => r.json()).then((j) => j.v), o || {});
  await get(); await p.waitForTimeout(300); text = J({ v: 'a', b: [['d', 'd']] });
  is('descriptions of another release are not kept', await get({ cache: 'no-store' }), 'a'); await p.waitForTimeout(300);
  hits = {}; is('the right ones are', [await get(), hits['/search-text.json'] || 0], ['a', 0]);
  // a wrong copy left behind by the older worker
  await p.evaluate(() => caches.open('history-of-wales-files-1').then((c) => c.put('/search-text.json?v=a', new Response('{"v":"OLD","b":[]}', { headers: { 'content-type': 'application/json' } }))));
  is('a wrong copy kept earlier is not used', await get({ cache: 'reload' }), 'a');
  await p.evaluate(() => fetch('/search-core.json').then((r) => r.text())); await p.waitForTimeout(300); core = '{}';
  await p.evaluate(() => fetch('/search-core.json').then((r) => r.text())); await p.waitForTimeout(300);
  is('damaged titles never replace the good copy', await p.evaluate(() => caches.match('/search-core.json').then((r) => r.json()).then((j) => j.v)), 'a');
  await p.goto(BASE); is('and search still works from it', await p.evaluate(() => HCsearch.find('castles').then((x) => x.length)), 1);
  await p.context().close();

  console.log('Descriptions that fail, then work (225)');
  core = J({ v: 'a', r: [row('Castles')] }); text = '{}'; p = await open(); await p.keyboard.press('/'); await p.fill('.sx-panel input', 'castles');
  await p.waitForSelector('.sx-text', { timeout: 9000 }); text = J({ v: 'a', b: [['d', 'd']] }); await p.click('.sx-text'); await p.waitForTimeout(600);
  is('the notice goes and the keyboard is back in the box', [await p.$$eval('.sx-text', (x) => x.length), await p.evaluate(() => document.activeElement.tagName)], [0, 'INPUT']);
  await p.context().close();

  console.log('Counting searches');
  const sent = () => p.evaluate(() => JSON.parse(sessionStorage.sent || '[]'));
  p = await open(); await p.keyboard.press('/'); await p.click('.sx-list [data-q]'); const chip = await sent(); await p.waitForTimeout(1800);
  is('a suggested search counts at once, and only once', [chip.length, (await sent()).length], [1, 1]); await p.context().close();
  p = await open(); await p.keyboard.press('/'); await p.fill('.sx-panel input', 'castles'); await p.goto(BASE + 'away');
  is('leaving early still counts', await sent(), ['search: castles']); await p.context().close();
  p = await open(); await p.keyboard.press('/'); await p.fill('.sx-panel input', 'castles'); await p.waitForTimeout(1800); await p.goto(BASE + 'away');
  is('leaving later does not count twice', await sent(), ['search: castles']);
  await p.keyboard.press('/'); await p.fill('.sx-panel input', 'a@b.cy'); await p.goto(BASE);
  is('the filter is as it was (an email address is not kept)', await sent(), ['search: castles']); await p.context().close();
}

async function offline(b) {
  console.log('Photos offline (22)');
  const c = await b.newContext(), p = await c.newPage(); await p.goto(BASE);
  await p.evaluate(async () => { await navigator.serviceWorker.register('/sw.js'); await navigator.serviceWorker.ready; await new Promise((r) => setTimeout(r, 500)); });
  await p.goto(BASE + 'photos-page'); await p.waitForTimeout(600);
  photoType = 'text/html'; await p.evaluate((u) => new Promise((r) => { const i = new Image(); i.onload = i.onerror = r; i.src = u; }), `http://127.0.0.1:${PH}/photos/not-a-picture.png`); await p.waitForTimeout(300); photoType = 'image/png';
  is('only pictures from the photos folder are kept', await p.evaluate(() => caches.open('history-of-wales-photos-1').then((c) => c.keys()).then((k) => k.map((x) => new URL(x.url).pathname))), ['/photos/a.png']);
  for (const s of [site, photos]) { s.closeAllConnections(); await new Promise((r) => s.close(r)); }
  const cdp = await c.newCDPSession(p); await cdp.send('Network.clearBrowserCache'); await p.reload(); await p.waitForTimeout(500);
  is('a page read before shows its photo offline', await p.evaluate(() => document.getElementById('a').naturalWidth > 0), true); await c.close();
}

async function pages(b) {
  const page = async (body, files, o) => { const c = await b.newContext(), p = await c.newPage(); p.errs = []; p.on('pageerror', (e) => p.errs.push(e.message));
    if (o && o.clock) await p.clock.install({ time: new Date(o.clock) });
    await p.route('http://t.test/', (r) => r.fulfill({ contentType: 'text/html;charset=utf-8', body: '<!doctype html><html lang=en><body>' + body })); await p.goto('http://t.test/');
    if (o && o.before) await p.evaluate(o.before); for (const f of files) await p.addScriptTag({ content: f }); return p; };
  console.log('Ride with Glyndŵr (42)');
  const n = (c, d) => `{d:['${d}','x'],p:['Place ${d}','x'],t:[['x'],['x']],y:1400,xy:[1,1],c:${c}}`, go = `[{t:['on','x'],to:'two'}]`;
  const R = `window.RIDE={start:'start',nodes:{start:${n(go, 's')},two:${n(go, 'two')},three:${n(go, 'three')},end:${n('[]', 'e')}},roles:{bard:['Bard','Bardd','b']},ranks:[[0,'r','r']],max:{bard:9},ends:{bard:['e','e']}}`;
  const ride = async (s, raw) => { const p = await page('<div id=rd-story></div><ol id=rd-log></ol><i id=rd-bar></i>', [], {}); await p.evaluate((s) => localStorage.setItem('hc-ride', s), raw || J(s));
    await p.addScriptTag({ content: R }); await p.addScriptTag({ content: st('ride.js') }); await p.click('#rd-story button'); if (s && s.path) await p.click('.rd-choices button'); const r = [p.errs, await p.evaluate(() => JSON.parse(localStorage.getItem('hc-ride')))]; await p.context().close(); return r; };
  let [e, s] = await ride({ role: 'bard', at: 'three', renown: 4, path: ['start', 'gone', 'two', 'three'], say: null });
  is('a removed scene on the road is dropped, the ride goes on', [e, s && s.path, s && s.renown], [[], ['start', 'two', 'three', 'two'], 4]);
  [e, s] = await ride({ role: 'bard', at: 'gone', renown: 4, path: ['start', 'two', 'gone'], say: null });
  is('a ride left at a removed scene goes on from the last one there is', [e, s && s.path, s && s.renown], [[], ['start', 'two', 'two'], 4]);
  for (const raw of ['{"at":"two","role":"bard"}', '5', '{', 'null', '{"at":"toString","path":7}']) { [e] = await ride(null, raw); is('saved ride ' + raw + ' does not stop the game', e, []); }

  console.log('Word of the day (43)');
  const words = '[' + ['un', 'dau', 'tri', 'pedwar'].map((w) => `['${w}','${w}','say','means','e','e','x','x']`).join(',') + ']';
  const src = fs.readFileSync(path.join(ROOT, 'src', 'welsh.js'), 'utf8');
  const wotd = (html) => page(html + '<button id=else>e</button>', [`window.CYW={WORDS:${words},W:${words},DAYS:{},ORDER:[0,1,2,3],SOUND:{},SOUNDS:{}};window.CYW_WORDS=CYW.W;`, src], { clock: '2026-12-22T23:58:00' });
  let p = await wotd('<div data-wotd></div>');
  if (p.errs.length) is('the word card draws in the test', p.errs, []);
  else {
    const w = () => p.$eval('.wotd-w', (x) => x.textContent), a = await w();
    await p.focus('#else'); await p.clock.runFor(180e3);
    is('the home page changes its word at midnight and leaves the keyboard alone', [(await w()) !== a, await p.evaluate(() => document.activeElement.id)], [true, 'else']); await p.context().close();
    p = await wotd('<div data-wotd></div><ul data-wotd-week></ul>'); await p.click('[data-wotd-go="1"]'); const b4 = await w(); await p.clock.runFor(180e3);
    is('a word the reader stepped back to stays', await w(), b4);
  }
  await p.context().close();

  console.log('Daily challenge streaks (39)');
  const src39 = st('play.js'), fn = src39.slice(src39.indexOf('  function dayBefore('), src39.indexOf('    var pool = P.EV')).split('  if (kind === "daily")')[0];
  const streak = (s, ...days) => { new Function('s', 'days', fn + 'days.forEach(function (x) { dayDone(s, x[0], x[1]); });')(s, days); return [s.last, s.streak, s.best, s.played, s.wins]; };
  const was = () => ({ last: '2026-12-22', streak: 9, best: 9, played: 20, wins: 18 });
  is('the next day adds one', streak(was(), ['2026-12-23', true]), ['2026-12-23', 10, 10, 21, 19]);
  is('a day already counted is not counted again', streak(was(), ['2026-12-22', true], ['2026-12-21', true]), ['2026-12-22', 9, 9, 20, 18]);
  is('yesterday finished in an old tab after today joins the run', streak({ last: '2026-12-20', streak: 4, best: 6, played: 9, wins: 9 }, ['2026-12-22', true], ['2026-12-21', false]), ['2026-12-22', 6, 6, 11, 10]);
  is('a missed day starts again, and the best stays', streak(was(), ['2026-12-25', true]), ['2026-12-25', 1, 9, 21, 19]);
  is('a first ever game', streak({ last: '', streak: 0, best: 0, played: 0, wins: 0 }, ['2026-12-31', true], ['2027-01-01', true]), ['2027-01-01', 2, 2, 2, 2]);

  console.log('Then and Now (44)');
  p = await page('<div class="thn"><div class="thn-stage" style="width:400px;height:200px"></div><input type=range class="thn-range" min=0 max=100></div>', [st('thennow.js')]);
  is('a second finger never moves the divider, and one finger works again after', await p.evaluate(() => {
    const s = document.querySelector('.thn-stage'), L = s.getBoundingClientRect().left, pos = () => Math.round(parseFloat(s.style.getPropertyValue('--pos')));
    const f = (t, id, x, y = 50, k = 'touch') => s.dispatchEvent(new PointerEvent(t, { pointerId: id, pointerType: k, clientX: L + x, clientY: y, bubbles: true })), out = [];
    f('pointerdown', 1, 200); f('pointermove', 1, 220); out.push(pos()); f('pointerdown', 2, 40); f('pointermove', 2, 40); f('pointermove', 1, 300); f('pointerup', 2, 40); f('pointermove', 1, 320); f('pointerup', 1, 320); out.push(pos());
    f('pointerdown', 3, 100); f('pointermove', 3, 120); f('pointerup', 3, 120); out.push(pos()); f('pointerdown', 4, 200); f('pointermove', 4, 200, 90); f('pointerup', 4, 200, 90); out.push(pos());
    f('pointerdown', 5, 200); f('pointerup', 5, 200); out.push(pos()); f('pointerdown', 9, 300, 50, 'mouse'); f('pointermove', 9, 360, 50, 'mouse'); f('pointerup', 9, 360, 50, 'mouse'); f('pointermove', 9, 10, 50, 'mouse'); out.push(pos()); return out;
  }), [55, 55, 30, 30, 50, 90]); await p.context().close();
}

async function worker(b) {
  const { DatabaseSync } = require('node:sqlite'), dir = fs.mkdtempSync(path.join(os.tmpdir(), 'hw-worker-'));
  fs.writeFileSync(path.join(dir, 'cw.mjs'), 'export class DurableObject { constructor(ctx, env) { this.ctx = ctx; this.env = env; } }');
  const wk = (() => { const d = new Date(); d.setUTCDate(d.getUTCDate() - ((d.getUTCDay() + 6) % 7)); return d.toISOString().slice(0, 10); })();
  const old = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0], now = [1, 0, 0, 0, 0, 0, 0, 0, 0, 0];
  fs.writeFileSync(path.join(dir, 'gen.mjs'), 'export default ' + J({ keys: { [wk]: now }, vers: { [wk]: { old1: old, new2: now } }, hidden: [] }));
  for (const f of ['forum', 'index']) fs.writeFileSync(path.join(dir, f + '.mjs'), fs.readFileSync(path.join(ROOT, 'worker', 'src', f + '.js'), 'utf8').replace('"cloudflare:workers"', '"./cw.mjs"').replace('"./gen.json"', '"./gen.mjs"').replace('"./forum.js"', '"./forum.mjs"'));
  const mod = await import(path.join(dir, 'index.mjs'));
  const made = {}, ns = (K) => ({ idFromName: (n) => n, get: (n) => made[K.name + n] || (made[K.name + n] = new K({ storage: { sql: (() => { const db = new DatabaseSync(':memory:'); return { exec: (s, ...a) => { const rows = db.prepare(s).all(...a); return { toArray: () => rows, one: () => rows[0], [Symbol.iterator]: () => rows[Symbol.iterator]() }; } }; })(), getAlarm: async () => 1, setAlarm: async () => {} }, blockConcurrencyWhile: (f) => f() }, {})) });
  const wt = fs.readFileSync(path.join(ROOT, 'worker', 'wrangler.toml'), 'utf8'), env = { FORUM_KEY: 'k' };
  for (const m of wt.matchAll(/name\s*=\s*"(\w+)"\s*,\s*class_name\s*=\s*"(\w+)"/g)) env[m[1]] = ns(mod[m[2]]);
  if (!env.FORUM) for (const m of wt.matchAll(/name = "([A-Z]\w+)"\s*\nclass_name = "(\w+)"/g)) env[m[1]] = ns(mod[m[2]]);
  const call = (u, body) => mod.default.fetch(new Request('https://w.test' + u, body ? { method: 'POST', headers: { 'content-type': 'application/json', Origin: 'https://historyofwales.cymru' }, body: J(body) } : {}), env, {});
  console.log('Quiz answer keys (38)');
  let n = 0; const score = async (v) => { const r = await call('/score', { week: wk, v, pid: 'player000' + ++n, nick: 'Dafydd', ans: old, secs: 60 }), j = await r.json(); return [r.status, j.error || j.you.score]; };
  is('an old version is marked with its own key', await score('old1'), [200, 10]); is('the new version with the new key', await score('new2'), [200, 9]);
  is('no version: the newest key', await score(undefined), [200, 9]); is('a version the leaderboard has not got yet', await score('zzz'), [409, 'version']); is('nor a made-up one', await score('constructor'), [409, 'version']);
  console.log('Forum moderation (28)');
  const f = env.FORUM.get('forum');
  is('an empty forum counts nothing', await (await call('/forum/count')).json(), { wait: 0, ok: 0, gone: 0, newest: null });
  for (let i = 1; i <= 95; i++) { f.recent.clear(); f.add({ topic: 0, cat: 'ask', title: 'Topic ' + i, name: 'Sian', body: i === 3 ? 'My 100% sure <b>coracle</b> story' : 'Message ' + i, lang: 'en' }, 'c'); f.act(i, 'ok'); }
  const admin = (q) => call('/forum/admin?key=k' + q).then((r) => r.text()), idsOf = (h) => [...h.matchAll(/<article id="m(\d+)"/g)].map((m) => +m[1]);
  let h = await admin(''), seen = idsOf(h), next; const first = h;
  while ((next = /href="(\?[^"]*before=[^"]*)#live">Older/.exec(h))) { h = await (await call('/forum/admin' + next[1].replace(/&amp;/g, '&'))).text(); seen = seen.concat(idsOf(h)); }
  is('every message can be reached, once each', [seen.length, new Set(seen).size], [95, 95]);
  is('finding by words', [idsOf(await admin('&q=coracle')), idsOf(await admin('&q=100%25')), idsOf(await admin('&q=zebra'))], [[3], [3], []]);
  is('what was typed is never page code', (await admin('&q=%22%3E%3Cscript%3Ex')).includes('"><script>x'), false);
  is('a wrong key still sees nothing', (await call('/forum/admin?key=no')).status, 404);
  const act = (id, a) => call('/forum/admin', { key: 'k', id, act: a }).then((r) => r.json());
  is('taking one off', [await act(5, 'gone'), idsOf(await admin('&q=Topic 5')).includes(5)], [{ ok: true }, false]);
  f.recent.clear(); const sent = await (await call('/forum/post', { cat: 'ask', title: 'A new one', name: 'Sian', body: 'Waiting to be read', lang: 'en' })).json();
  const c = await (await call('/forum/count')).json();
  is('a sent message is counted as waiting, numbers only', [sent, c.wait, c.ok, c.gone, c.newest > 0, Object.keys(c).length], [{ ok: true, waiting: true }, 1, 94, 1, true, 4]);
  is('a message that is not there is never called done', [await act(9999, 'gone'), await act('x', 'gone'), await act(6, 'zap')], [{ error: 'missing' }, { error: 'missing' }, { error: 'bad' }]);
  const p = await b.newPage(); await p.route('**/forum/admin*', (r) => r.request().method() === 'POST' ? r.abort() : r.fulfill({ contentType: 'text/html', body: first })); await p.goto('https://w.test/forum/admin?key=k');
  await p.click('#m95 .no'); await p.waitForSelector('.err');
  is('a dropped connection says so, and the button works again', [await p.$eval('#m95 .no', (x) => x.disabled), (await p.$eval('.err', (x) => x.textContent)).startsWith('That did not go through')], [false, true]);
  if (process.env.SHOT) { await p.setViewportSize({ width: 390, height: 1100 }); await p.screenshot({ path: process.env.SHOT }); }
  await p.close(); fs.rmSync(dir, { recursive: true });
}

(async () => {
  await new Promise((r) => site.listen(PORT, r)); await new Promise((r) => photos.listen(PH, r));
  const b = await chromium.launch();
  for (const f of [search, offline, pages, worker]) try { await f(b); } catch (e) { console.log('  ✗ ' + f.name + ': ' + e.stack.slice(0, 900)); bad.push(f.name + ' stopped: ' + e.message.slice(0, 200)); }
  await b.close();
  if (bad.length) { console.log('FAILED:\n  ' + bad.join('\n  ')); process.exit(1); }
  console.log('Site faults test passed'); process.exit(0);
})();
