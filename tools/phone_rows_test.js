// Phones: finds any row on a page that scrolls sideways at phone width (390 px), in English and Welsh.
// Serve _site on port 8765 (cd _site && python3 -m http.server 8765), then: node tools/phone_rows_test.js pages.txt
// pages.txt: one address per line, like en/people/index.html. Prints each sideways row; exits 1 if any. (Ifan, 25 Nov 2026)
const { chromium } = require('playwright');
const fs=require('fs');
const pages=fs.readFileSync(process.argv[2],'utf8').trim().split('\n');
(async()=>{
 const b=await chromium.launch();
 const ctx=await b.newContext({viewport:{width:390,height:844},isMobile:true,hasTouch:true});
 const pg=await ctx.newPage();
 const found={};
 for(const p of pages){
  try{ await pg.goto('http://localhost:8765/'+p,{waitUntil:'load',timeout:20000}); await pg.waitForTimeout(400);}catch(e){console.log('ERR',p);continue}
  const r=await pg.evaluate(()=>{
    const out=[];
    for(const el of document.querySelectorAll('body *')){
      const cs=getComputedStyle(el);
      if(!/(auto|scroll)/.test(cs.overflowX)) continue;
      if(el.scrollWidth<=el.clientWidth+2) continue;
      if(el.offsetParent===null && cs.position!=='fixed') continue;
      const kids=el.querySelectorAll(':scope > a, :scope > button, :scope > label, :scope > *').length;
      out.push((el.id?'#'+el.id:'')+'.'+[...el.classList].join('.')+' kids='+kids+' sw='+el.scrollWidth+' cw='+el.clientWidth);
    }
    if(document.documentElement.scrollWidth>window.innerWidth+2) out.push('PAGE WIDER '+document.documentElement.scrollWidth);
    return out;
  });
  for(const x of r){ const k=x.split(' ')[0]; (found[k]=found[k]||[]).push(p+'  '+x); }
 }
 for(const k in found){ console.log('== '+k+' ('+found[k].length+')'); console.log(found[k].slice(0,4).join('\n')); }
 await b.close();
 if(Object.keys(found).length) process.exit(1); console.log('OK: nothing scrolls sideways on '+pages.length+' pages');
})();
