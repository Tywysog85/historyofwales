// Retakes the still picture of every stop of the 3D court tours from the live 3D, so the pictures always match it.
// Usage: serve _site (python3 -m http.server 8765 -d _site), then
//   node tools/court_stills.js http://localhost:8765 [ids...]      (ids: aber aberffraw dinefwr dolwyddelan glyndyfrdwy sycharth llys)
// Writes src/static/court/<id>-<stop>.webp (Llys Rhosyr: src/static/llys-still-<stop>.webp) and records the 3D bundle's
// fingerprint in tools/court_stills.json; build.py stops if a court's 3D changes without its pictures being retaken.
// Pictures made in Blender instead: node tools/court_stills.js --stamp <ids> records them as matching.
// Posters (<id>-poster.webp) are aerial overview pictures and are kept.
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path'); const crypto = require('crypto');
const { execFileSync } = require('child_process');
const ROOT = path.join(__dirname, '..'); const ST = path.join(ROOT, 'src', 'static');
const ALL = ['aber', 'aberffraw', 'dinefwr', 'dolwyddelan', 'glyndyfrdwy', 'sycharth', 'llys'];
const bundle = (id) => path.join(ST, id === 'llys' ? 'llys3d.js' : `court-${id}.js`);
const fp = (f) => crypto.createHash('md5').update(fs.readFileSync(f)).digest('hex').slice(0, 10);
(async () => {
  const base = process.argv[2]; const ids = process.argv.length > 3 ? process.argv.slice(3) : ALL;
  const stampF = path.join(__dirname, 'court_stills.json');
  const stamp = fs.existsSync(stampF) ? JSON.parse(fs.readFileSync(stampF, 'utf8')) : {};
  if (base === '--stamp') { // pictures made another way (Blender): only record that they match the 3D as it is now
    for (const id of ids) stamp[id] = fp(bundle(id));
    fs.writeFileSync(stampF, JSON.stringify(stamp, null, 1) + '\n'); return;
  }
  const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  for (const id of ids) {
    const p = await b.newPage({ viewport: { width: 1280, height: 720 } });
    await p.route(/fonts\.(googleapis|gstatic)|goatcounter|gc\.zgo/, (r) => r.fulfill({ status: 200, contentType: 'text/css', body: '' }));
    p.on('pageerror', (e) => console.log(id, 'PAGEERR', e.message.slice(0, 300)));
    await p.goto(`${base}/en/${id === 'llys' ? 'llys-rhosyr' : 'courts/' + id}.html`, { waitUntil: 'load' });
    await p.click('#ll-go');
    await p.waitForFunction(() => { const c = document.getElementById('ll-stage').__court || window.LLYS3D; return c && (c.treesReady !== undefined ? c.treesReady : true); }, null, { timeout: 300000 });
    await p.evaluate(() => { const c = document.getElementById('ll-stage').__court || window.LLYS3D; if (c.soft) c.soft.keep = true; });
    await p.waitForTimeout(6000);
    const stops = await p.evaluate(() => LLYS.stops.map((s) => s.id));
    for (let i = 0; i < stops.length; i++) {
      await p.evaluate((i) => { const c = document.getElementById('ll-stage').__court || window.LLYS3D;
        if (c.panel) { c.panel(false); c.view(null); } c.goStop(i, true);
        document.querySelectorAll('.ll-ui,.ll-panel').forEach((e) => { e.style.visibility = 'hidden'; }); }, i);
      await p.waitForTimeout(6000);
      const png = path.join(ROOT, '_site', `_still.png`);
      await p.locator('#ll-stage').screenshot({ path: png, timeout: 180000 });
      const out = id === 'llys' ? path.join(ST, `llys-still-${stops[i]}.webp`) : path.join(ST, 'court', `${id}-${stops[i]}.webp`);
      execFileSync('python3', ['-c', 'import sys;from PIL import Image;im=Image.open(sys.argv[1]).convert("RGB");im=im.resize((int(sys.argv[3]),int(sys.argv[4])),Image.LANCZOS);im.save(sys.argv[2],"WEBP",quality=72,method=6)',
        png, out, id === 'llys' ? '1184' : '960', id === 'llys' ? '666' : '540']);
      console.log(id, stops[i]);
    }
    if (id === 'llys') { // Llys Rhosyr's pictures are fetched with ?v=JS_V: raise it so browsers fetch the new ones
      const lf = path.join(ROOT, 'src', 'llys.py');
      fs.writeFileSync(lf, fs.readFileSync(lf, 'utf8').replace(/JS_V = "(\d+)"/, (m, n) => `JS_V = "${+n + 1}"`));
    }
    stamp[id] = fp(bundle(id));
    fs.writeFileSync(stampF, JSON.stringify(stamp, null, 1) + '\n');
    await p.close();
  }
  await b.close();
})();
