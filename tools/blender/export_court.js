const { chromium } = require('playwright'); const fs = require('fs');
(async () => {
  const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  const p = await b.newPage({ viewport: { width: 1280, height: 720 } });
  await p.route(/fonts\.(googleapis|gstatic)|goatcounter|gc\.zgo/, (r) => r.abort());
  p.on('console', (m) => { if (m.type() === 'error' || m.type() === 'warning') console.log(m.type(), m.text().slice(0, 200)); });
  p.on('pageerror', (e) => console.log('PAGEERR', e.message.slice(0, 400)));
  await p.goto(process.argv[2], { waitUntil: 'load' }); await p.click('#ll-go');
  await p.waitForFunction(() => { const c = document.getElementById('ll-stage').__court || window.LLYS3D; return c && (c.treesReady !== undefined ? c.treesReady : true); }, null, { timeout: 300000 });
  await p.waitForTimeout(5000);
  const n = +process.argv[4]; const cams = [];
  for (let i = 0; i < n; i++) {
    await p.evaluate((i) => { const c = document.getElementById('ll-stage').__court || window.LLYS3D; if (c.panel) { c.panel(false); c.view(null); } c.goStop(i, true); }, i);
    await p.waitForTimeout(2500);
    cams.push(await p.evaluate(() => { const cam = (document.getElementById('ll-stage').__court || window.LLYS3D).dbg.camera; cam.updateMatrixWorld(); return { p: cam.position.toArray(), q: cam.quaternion.toArray(), fov: cam.fov, aspect: cam.aspect }; }));
  }
  fs.writeFileSync(process.argv[3] + '.cams.json', JSON.stringify(cams));
  const r = await p.evaluate(async () => { const c = document.getElementById('ll-stage').__court || window.LLYS3D; const sc = c.dbg.scene;
    sc.updateMatrixWorld(true); const x = await window.__glb(sc); const u = new Uint8Array(x.bytes); let s = ''; for (let i = 0; i < u.length; i += 32768) s += String.fromCharCode.apply(null, u.subarray(i, i + 32768)); return { b64: btoa(s), skipped: x.skipped }; });
  fs.writeFileSync(process.argv[3] + '.glb', Buffer.from(r.b64, 'base64'));
  console.log('skipped', r.skipped.length, JSON.stringify(r.skipped.slice(0, 30)));
  await b.close();
})();
