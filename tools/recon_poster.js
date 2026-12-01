// Retake the front picture (poster) of Ifan's 3D models from a test copy: node tools/recon_poster.js <id>...
// Serve test copies (tools/recon_test_copy.py) on localhost:8765 first; saves /tmp/claude-0/posters/<id>.png (1200x800).
const {chromium}=require('playwright');
(async()=>{
const ids=process.argv.slice(2);
const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
for(const id of ids){
 const p=await b.newPage({viewport:{width:1200,height:800}});
 p.on('pageerror',e=>console.log(id,'PAGEERROR',e.message));
 const t0=Date.now();
 try{
 await p.goto(`http://localhost:8765/${id}/index.html`); await p.click('#hw-go');
 await p.waitForFunction(()=>document.querySelector('canvas')?.dataset.ready==='true'||(document.getElementById('loading')?.hidden&&!document.getElementById('hw-gate')),null,{timeout:1800000});
 await p.evaluate(()=>{const b=document.querySelector('button[data-view]'); b&&b.click();});
 await p.waitForTimeout(10000);
 await p.evaluate(()=>{const c=document.querySelector('canvas'); const keep=new Set(); for(let n=c;n;n=n.parentElement) keep.add(n);
   for(const el of document.body.querySelectorAll('*')) if(!keep.has(el) && !el.contains(c)) el.style.visibility='hidden';});
 await p.waitForTimeout(1500);
 await p.screenshot({path:`/tmp/claude-0/posters/${id}.png`,timeout:900000});
 console.log(id,'done',Math.round((Date.now()-t0)/1000),'s');
 }catch(e){console.log(id,'FAIL',e.message.slice(0,200));}
 await p.close();
}
await b.close();})();
