// Print-size picture (about 7050 x 4700) from one of Ifan's 3D models, for Redbubble.
// Serve src/static/recon (or a folder holding <id>/index.html) on port 8765, then:
//   node tools/print_render.js <id> out.png [tour stop number, 0 = opening view]
// Never changes the model: it only loads the page and saves one frame.
const {chromium}=require('playwright');
const [id,out,stop='0']=process.argv.slice(2);
(async()=>{
 const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
 const p=await b.newPage({viewport:{width:900,height:600},deviceScaleFactor:1});
 p.on('pageerror',e=>console.log('ERR',e.message));
 await p.addInitScript(()=>{
   const g=HTMLCanvasElement.prototype.getContext;
   HTMLCanvasElement.prototype.getContext=function(t,o){if(/webgl/.test(t))o=Object.assign({},o,{preserveDrawingBuffer:true});return g.call(this,t,o)};
   window.__q=[];window.__hold=false;const raf=window.requestAnimationFrame.bind(window);
   window.requestAnimationFrame=cb=>{if(window.__hold){window.__q.push(cb);return 0}return raf(cb)};
   window.__step=()=>{const q=window.__q;window.__q=[];const t=performance.now();q.forEach(c=>c(t));};
 });
 await p.goto(`http://localhost:8765/${id}/index.html`);
 if(await p.$('#hw-go')) await p.click('#hw-go');
 await p.waitForFunction(()=>{const l=document.getElementById('loading');return !l||l.hidden||getComputedStyle(l).display=='none'},null,{timeout:1200000,polling:2000});
 await p.addStyleTag({content:'header,footer,#map-panel,#hw-gate,#loading,dialog{display:none!important}'});
 const names=await p.$$eval('#tour button',bs=>bs.map(b=>b.textContent.trim()));
 console.log(id,JSON.stringify(names));
 if(+stop>0) await p.evaluate(i=>document.querySelectorAll('#tour button')[i-1].click(),+stop);
 await p.waitForTimeout(8000);
 await p.evaluate(()=>{window.__hold=true});
 await p.setViewportSize({width:7680,height:5120});
 await p.waitForTimeout(1500);
 for(let k=0;k<3;k++){await p.evaluate(()=>window.__step());}
 const r=await p.evaluate(()=>{const c=document.getElementById('scene');return [c.width,c.height,c.toDataURL('image/png')]});
 console.log('size',r[0],r[1]);
 require('fs').writeFileSync(out,Buffer.from(r[2].split(',')[1],'base64'));
 console.log('saved',out);
 await b.close();
})();
