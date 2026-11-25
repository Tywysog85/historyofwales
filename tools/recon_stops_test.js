// Check every stop button in one of Ifan's 3D reconstructions lands on the same view from anywhere (SKILLS.md,
// "Stop buttons in Ifan's 3D always land on the same view"). Usage:
//   cp -r src/static/recon/<id> /tmp/r && python3 -m http.server 8765 --directory /tmp &
//   (in /tmp/r/app.js add after "let A=null,C=!0,P=0,v=0;":  window.__h={t,n,get A(){return A}};  — names may differ)
//   node tools/recon_stops_test.js http://localhost:8765/r/index.html
// Every line must say SAME, at phone and computer sizes. tools/recon_test_copy.py <id> <dir> makes the test copy for you.
const {chromium}=require('playwright');
(async()=>{
const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
for(const vp of (process.env.VPS?JSON.parse(process.env.VPS):[{width:412,height:900},{width:640,height:360},{width:1366,height:768}])){
const p=await b.newPage({viewport:vp});
await p.goto(process.argv[2]);await p.click('#hw-go');
await p.waitForFunction(()=>document.querySelector('canvas')?.dataset.ready==='true'||(document.getElementById('loading')?.hidden&&!document.getElementById('hw-gate')),null,{timeout:240000});
const st=()=>p.evaluate(()=>{const{t,n}=window.__h;const f=v=>v.toArray().map(x=>+x.toFixed(1)).join(',');return f(t.position)+' | '+f(n.target)});
const ids=[...new Set(await p.$$eval('button[data-view]',bs=>bs.map(b=>b.dataset.view)))];  // Caerphilly's names have spaces (25 Nov 2026)
const go=async id=>{await p.evaluate(i=>document.querySelector(`button[data-view="${i}"]`).click(),id);await p.waitForFunction(()=>!window.__h.A,null,{timeout:300000});await p.waitForTimeout(200);};
const res={};
for(const to of ids){ res[to]=new Set();
  // FROMS=k: start from only k other stops (big models like Sycharth are slow on software 3D)
  const froms=ids.filter(x=>x!==to);for(const from of (process.env.FROMS?froms.sort(()=>Math.random()-.5).slice(0,+process.env.FROMS):froms)){ await go(from); await go(to); res[to].add(await st()); }
  // random wander then go
  await p.evaluate(()=>{const{t,n}=window.__h;n.target.set(20,50,10);t.position.set(150,90,160);n.update();});
  await go(to); res[to].add(await st());
  if(process.env.FROMS) console.log(to, res[to].size===1?'SAME':'DIFF', [...res[to]].join(' || '));
}
console.log(JSON.stringify(vp)); for(const k in res) console.log(k, res[k].size===1?'SAME':'DIFF', [...res[k]].join(' || '));
await p.close();}
await b.close();})();
