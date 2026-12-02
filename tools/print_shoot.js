// Lower camera angle before a print: loads a model page (served on :8765), clicks a tour stop, drags/zooms like a visitor, saves 7054x4703 if big=1.
// node shoot.js id out stop "ops;ops|ops" big(0/1)
// ops: d:dx,dy (drag)  w:n (wheel deltaY)  r:dx,dy (right-drag pan)  each variant separated by |
const {chromium}=require('playwright');
const [id,out,stop,variants,big]=process.argv.slice(2);
(async()=>{
 const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
 const p=await b.newPage({viewport:{width:900,height:600}});
 await p.addInitScript(()=>{
   const g=HTMLCanvasElement.prototype.getContext;
   HTMLCanvasElement.prototype.getContext=function(t,o){if(/webgl/.test(t))o=Object.assign({},o,{preserveDrawingBuffer:true});return g.call(this,t,o)};
   window.__q=[];window.__hold=false;const raf=window.requestAnimationFrame.bind(window);
   window.requestAnimationFrame=cb=>{if(window.__hold){window.__q.push(cb);return 0}return raf(cb)};
   window.__step=()=>{const q=window.__q;window.__q=[];const t=performance.now();q.forEach(c=>c(t));};
 });
 await p.goto(`http://localhost:8765/${id}/index.html`);
 if(await p.$('#hw-go')) await p.click('#hw-go');
 await p.waitForFunction(()=>{const l=document.getElementById('loading');return !l||l.hidden||getComputedStyle(l).display=='none'},null,{timeout:1800000,polling:2000});
 await p.addStyleTag({content:'header,footer,#map-panel,#hw-gate,#loading,dialog,.hint{display:none!important}'});
 let vi=0;
 for(const v of variants.split('|')){
  if(+stop>0) await p.evaluate(i=>document.querySelectorAll('#tour button')[i-1].click(),+stop);
  await p.waitForTimeout(12000);
  for(const op of v.split(';').filter(Boolean)){
    const [k,a]=op.split(':');const [x,y]=a.split(',').map(Number);
    if(k==='w'){await p.mouse.move(450,300);for(let i=0;i<Math.abs(x);i++){await p.mouse.wheel(0,Math.sign(x)*100);await p.waitForTimeout(250);}}
    else{const btn=k==='r'?'right':'left';await p.mouse.move(450,300);await p.mouse.down({button:btn});
      for(let i=1;i<=12;i++){await p.mouse.move(450+x*i/12,300+y*i/12);await p.waitForTimeout(120);}await p.mouse.up({button:btn});}
    await p.waitForTimeout(1500);
  }
  await p.waitForTimeout(6000);
  await p.evaluate(()=>{window.__hold=true});
  if(big==='1'){await p.setViewportSize({width:7680,height:5120});await p.waitForTimeout(1500);}
  for(let k=0;k<3;k++){await p.evaluate(()=>window.__step());}
  const d=await p.evaluate(b=>document.getElementById('scene').toDataURL(b?'image/png':'image/jpeg',0.85),big==='1');
  const f=`${out}-${vi}.${big==='1'?'png':'jpg'}`;require('fs').writeFileSync(f,Buffer.from(d.split(',')[1],'base64'));console.log('saved',f);
  if(big==='1'){await p.setViewportSize({width:900,height:600});await p.waitForTimeout(1500);}
  await p.evaluate(()=>{window.__hold=false;window.__step()});vi++;
 }
 await b.close();
})();
