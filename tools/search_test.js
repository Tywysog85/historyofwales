// Search regression test (second 30 Nov 2026 review, items 3 and 5): the pages people come for are found first, a word
// found only inside other words ("shop" in "bishops") does not crowd the list, and Welsh search still works.
// Run after a build: node tools/search_test.js   (exit 1 and a list on any failure; needs Playwright, already in the cloud computer)
const http = require('http'), fs = require('fs'), path = require('path');
const { chromium } = require('playwright');
const SITE = path.join(__dirname, '..', '_site'), PORT = 8798, BASE = `http://localhost:${PORT}/`;
const TYPES = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.json': 'application/json', '.svg': 'image/svg+xml' };
function file(u) {
  const f = path.join(SITE, decodeURIComponent(u.split('?')[0].split('#')[0]));
  for (const c of [f, f + '.html', path.join(f, 'index.html')]) if (c.startsWith(SITE) && fs.existsSync(c) && fs.statSync(c).isFile()) return c;
  return null;
}
const server = http.createServer((q, r) => { const f = file(q.url); if (!f) { r.writeHead(404); return r.end(); }
  r.writeHead(200, { 'Content-Type': TYPES[path.extname(f)] || 'application/octet-stream' }); fs.createReadStream(f).pipe(r); });
// [page to search from, what is typed, address the first result must hold, words no top-5 result may have]
const CASES = [
  ['en/about', 'Museums', /museums/, null], ['en/about', 'Forum', /forum/, null], ['en/about', 'Shop', /shop/, /bishop|hopcyn/i],
  ['en/about', 'Royal Palaces', /royal-palaces/, null], ['en/about', 'museum', /museum/, null],
  ['cy/about', 'Amgueddfeydd', /amgueddfeydd|museums/, null], ['cy/about', 'Fforwm', /fforwm|forum/, null], ['cy/about', 'Siop', /siop|shop/, null],
  ['cy/about', 'Llysoedd Brenhinol', /llysoedd-brenhinol|royal-palaces/, null],
  ['cy/about', 'Fangor', /bangor/i, null],
  ['en/about', 'Poems XC–CIV (Caniadau XC–CIV)', /seren-foreu-caniadau-90-104/, null], ['cy/about', 'Caniadau XC–CIV (Poems XC–CIV)', /seren-foreu-caniadau-90-104/, null], ['en/about', 'Llewellyn the Great', /llywelyn-fawr|llywelyn-the-great/, null],
  ['en/about', 'Caernarvon', /caernarfon/, null],
  // family-tree spellings and names not typed in full (site searches, 23 Dec 2026)
  ['en/about', 'gwellian verch', /(people|pobl)\/gwenllian$/, null],
  ['cy/about', 'gwellian verch', /(people|pobl)\/gwenllian$/, null],
  ['en/about', 'Nest vch Rhys', /nest/, null],
  ['cy/about', 'Nest vch Rhys', /nest/, null],
  ['en/about', 'gwenhwa', /gwenhwyfar/, null],
  ['cy/about', 'gwenhwa', /gwenhwyfar/, null],
  ['en/about', 'edy', /ednyfed-fychan/, null],
  ['cy/about', 'edy', /ednyfed-fychan/, null],
  ['en/about', 'Llywelyn ab Gruffudd', /llywelyn-ap-gruffudd$/, null],
  ['cy/about', 'Llywelyn ab Gruffudd', /llywelyn-ap-gruffudd$/, null],
  ['en/about', 'Llywelyn ap Iorwerth', /llywelyn-fawr/, null],
  ['cy/about', 'Llywelyn ap Iorwerth', /llywelyn-fawr/, null],
  ['en/about', 'tryweri', /tryweryn/, null],
  ['cy/about', 'tryweri', /tryweryn/, null],
];
(async () => {
  await new Promise(r => server.listen(PORT, r));
  const b = await chromium.launch(), bad = [];
  const p = await (await b.newContext({ viewport: { width: 1280, height: 900 } })).newPage();
  for (const [from, q, want, never] of CASES) {
    await p.goto(BASE + from, { waitUntil: 'load' }); await p.waitForTimeout(500);
    await p.keyboard.press('/'); await p.waitForTimeout(300);
    await p.keyboard.type(q); await p.waitForTimeout(1200);
    const res = await p.$$eval('.sx-list a[role=option]', l => l.slice(0, 5).map(a => [a.getAttribute('href'), a.textContent.slice(0, 80)]));
    const line = `${from} "${q}": ${res.map(r => r[0]).join(', ')}`;
    if (!res.length || !want.test(res[0][0])) bad.push(line + '  (first should match ' + want + ')');
    else if (never && res.some(r => never.test(r[1]))) bad.push(line + '  (has ' + never + ')');
    else console.log('  ✓ ' + line);
  }
  await b.close(); server.close();
  if (bad.length) { console.log('FAILED:\n  ' + bad.join('\n  ')); process.exit(1); }
  console.log('Search test passed');
})();
