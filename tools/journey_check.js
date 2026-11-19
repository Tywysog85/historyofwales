// Reader-journey checks from the outside review (19 Nov 2026). Serve _site on a port, then: node tools/journey_check.js [base]
const { chromium } = require('playwright');
const BASE = process.argv[2] || 'http://localhost:8765';
let bad = 0; const ok = (c, m) => { console.log((c ? 'ok   ' : 'FAIL ') + m); if (!c) bad++; };
(async () => {
  const b = await chromium.launch();
  const errs = [];
  // Cloudflare serves /en/x from en/x.html; a plain local server needs the .html, so try that when the bare address is missing
  const page = async (vp) => { const p = await b.newPage({ viewport: vp || { width: 390, height: 844 } }); p.on('pageerror', e => errs.push(e.message));
    const g = p.goto.bind(p); p.goto = async (u, o) => { const r = await g(u, o); if (r && r.status() === 404 && !/\/(\?|$)/.test(u)) return g(u.replace(/(\?|$)/, '.html$1'), o); return r; }; return p; };

  // 1. a filter survives the language switch
  let p = await page();
  await p.goto(BASE + '/en/long-reads/');
  await p.click('.chip[data-f]:has-text("Under 10")');
  const q1 = new URL(p.url()).search;
  await p.click('#lang-cy');
  await p.waitForLoadState('load'); await p.waitForTimeout(300);
  ok(q1 && new URL(p.url()).search === q1 && /\/cy\//.test(p.url()), 'long reads filter kept on CY: ' + p.url());
  ok(await p.evaluate(() => [...document.querySelectorAll('.chip[data-f][aria-pressed="true"]')].filter(c => c.dataset.v).length === 1), 'the Welsh page shows the filter chosen');

  // 2. a planned day survives the switch
  await p.goto(BASE + '/en/visit/?from=Bala&len=day');
  await p.waitForTimeout(800);
  await p.click('#lang-cy'); await p.waitForLoadState('load'); await p.waitForTimeout(800);
  ok(/from=Bala/.test(p.url()), 'day out kept on CY: ' + p.url());
  ok(await p.evaluate(() => !!document.querySelector('#vp-out li, #vp-out .vp-stop, #vp-out ol')), 'day out drawn on CY page');

  // 3. menu keeps Tab inside, Escape returns focus
  await p.goto(BASE + '/');
  await p.click('.tabbar [data-menu]');
  let outside = 0;
  for (let i = 0; i < 80; i++) { await p.keyboard.press('Tab'); if (await p.evaluate(() => { const a = document.activeElement, m = document.getElementById('menu'); return !(m.contains(a) || a.id === 'menu-btn' || a.matches('.tabbar [data-menu]')); })) outside++; }
  ok(outside === 0, 'menu Tab trap (' + outside + ' escapes)');
  await p.keyboard.press('Escape');
  ok(await p.evaluate(() => document.activeElement.matches('.tabbar [data-menu]')), 'focus back on the Menu button');

  // 4. header at 320 px
  const p320 = await page({ width: 320, height: 640 });
  for (const u of ['/', '/en/people/', '/cy/']) { await p320.goto(BASE + u); ok(await p320.evaluate(() => document.documentElement.scrollWidth <= 320), 'no overflow at 320px on ' + u); }

  // 5. teacher pack print: no pale lede, no heading shadow
  const pp = await page({ width: 1000, height: 900 });
  await pp.goto(BASE + '/en/teachers/britons');
  await pp.emulateMedia({ media: 'print' });
  const pr = await pp.evaluate(() => { const l = getComputedStyle(document.querySelector('.era-hero .lede')), h = getComputedStyle(document.querySelector('.era-hero h1')); return [l.color, h.textShadow, h.color]; });
  ok(pr[0] === 'rgb(34, 34, 34)' && pr[1] === 'none', 'teacher pack print: lede ' + pr[0] + ', h1 shadow ' + pr[1] + ' (' + pp.url() + ')');

  // 6. correction email names the real address
  await p.goto(BASE + '/en/visit/');
  const vurl = await p.evaluate(() => { const a = [...document.querySelectorAll('a.pi-report')][0]; return a ? a.getAttribute('href') : ''; });
  ok(vurl && !/\.html/.test(decodeURIComponent(vurl)), 'mistake email has no old .html address');
  await p.goto(BASE + '/en/visit/?from=Bala');
  await p.evaluate(() => { const a = document.querySelector('a.pi-report'); a.addEventListener('click', e => e.preventDefault()); a.click(); });
  const after = await p.evaluate(() => decodeURIComponent(document.querySelector('a.pi-report').getAttribute('href')));
  ok(/Page: \S*\/en\/visit\/\?from=Bala/.test(after), 'mistake email uses the address being read');

  // 7. Where in Wales? by keyboard
  await p.goto(BASE + '/en/map-game');
  await p.focus('#g-map'); await p.keyboard.press('ArrowLeft'); await p.keyboard.press('Shift+ArrowUp'); await p.keyboard.press('Enter');
  await p.waitForTimeout(200);
  ok(await p.evaluate(() => /km|Spot on|Yn union/.test(document.querySelector('[role=status].sr-only') ? document.querySelector('[role=status].sr-only').textContent : '')), 'map game guessed by keyboard and result announced');

  // 8. People name search
  await p.goto(BASE + '/en/people/');
  await p.fill('#people-q', 'llywelyn'); await p.waitForTimeout(200);
  const n = await p.evaluate(() => document.querySelectorAll('#people-grid .plaque').length);
  ok(n > 0 && n < 40 && /q=llywelyn/.test(p.url()), 'people search: ' + n + ' found, address ' + p.url());

  // 9. timeline age picker on phones
  await p.goto(BASE + '/en/timeline');
  const y = await p.evaluate(() => document.getElementById('events').getBoundingClientRect().top + scrollY);
  ok(await p.isVisible('#tl-pick') && !(await p.isVisible('#tl-filter')), 'timeline ages folded behind Choose an age; events start at ' + Math.round(y) + 'px');
  await p.click('#tl-pick'); await p.click('#tl-filter .chip[data-v]:nth-child(3)');
  ok(!(await p.isVisible('#tl-filter')) && (await p.textContent('#tl-pick-now')) !== 'All', 'age chosen: ' + await p.textContent('#tl-pick-now'));

  ok(errs.length === 0, 'no script errors' + (errs.length ? ': ' + errs.slice(0, 3).join(' | ') : ''));
  await b.close();
  process.exit(bad ? 1 : 0);
})();
