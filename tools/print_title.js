// Adds the Welsh title band to a finished print. Usage: node tools/print_title.js in.png out.jpg cinema 7054 4703 "Castell Harlech" "Harlech Castle · c. 1325" "historyofwales.cymru"
// node compose.js img.png out.jpg style W H "TITLE" "subtitle" ["small line"]
const {chromium}=require('playwright');const path=require('path');
const [img0,out,style,W,H,title,sub,small='']=process.argv.slice(2);
const img='file://'+path.resolve(img0);const F='file:///home/user/historyofwales/src/static/fonts/';
const css=`@font-face{font-family:G;src:url(${F}gloock-latin-ext-400-normal.woff2)}@font-face{font-family:G;src:url(${F}gloock-latin-400-normal.woff2)}
@font-face{font-family:Fi;font-weight:500;src:url(${F}figtree-latin-ext-500-normal.woff2)}@font-face{font-family:Fi;font-weight:500;src:url(${F}figtree-latin-500-normal.woff2)}
@font-face{font-family:Fi;font-weight:700;src:url(${F}figtree-latin-ext-700-normal.woff2)}@font-face{font-family:Fi;font-weight:700;src:url(${F}figtree-latin-700-normal.woff2)}
*{margin:0;box-sizing:border-box}html,body{width:${W}px;height:${H}px;overflow:hidden}`;
const u=(W/100); // 1% of width
const S={
travel:`body{background:#efe4cc;padding:${4*u}px;display:flex;flex-direction:column;gap:${2.4*u}px}
.pic{flex:1;background:url(${img}) center/cover;border:${0.5*u}px solid #20302b}
.t{font-family:G;color:#20302b;font-size:${15*u}px;line-height:.9;text-align:center;letter-spacing:${0.6*u}px}
.s{font-family:Fi;font-weight:700;color:#a8231f;font-size:${2.6*u}px;letter-spacing:${0.9*u}px;text-align:center;text-transform:uppercase}
.m{font-family:Fi;font-weight:500;color:#20302b;font-size:${1.7*u}px;letter-spacing:${0.5*u}px;text-align:center;text-transform:uppercase;padding-bottom:${0.6*u}px}`,
cinema:`body{background:url(${img}) center/cover}
.v{position:absolute;inset:0;background:radial-gradient(ellipse at 50% 45%,transparent 50%,rgba(10,8,4,.55) 100%),linear-gradient(0deg,rgba(12,10,6,.75) 0%,transparent 26%)}
.box{position:absolute;left:${5*u}px;bottom:${4.5*u}px;color:#f6ead2}
.t{font-family:G;font-size:${6.2*u}px;line-height:1}
.s{font-family:Fi;font-weight:500;font-size:${1.5*u}px;letter-spacing:${0.45*u}px;text-transform:uppercase;margin-top:${1.1*u}px;border-top:${0.12*u}px solid #e5ba79;padding-top:${1*u}px;color:#e5ba79}
.m{font-family:Fi;font-weight:500;font-size:${1.1*u}px;letter-spacing:${0.3*u}px;margin-top:${0.6*u}px;opacity:.85}`,
herald:`body{background:#13201c;padding:${3.2*u}px}
.fr{position:absolute;inset:${1.6*u}px;border:${0.18*u}px solid #d8b06a}
.pic{position:absolute;inset:${3.2*u}px ${3.2*u}px ${15*u}px;background:url(${img}) center/cover}
.band{position:absolute;left:0;right:0;bottom:${3.3*u}px;text-align:center;color:#f3e7cf}
.t{font-family:G;font-size:${5.4*u}px;line-height:1.05}
.s{font-family:Fi;font-weight:700;color:#d8b06a;font-size:${1.6*u}px;letter-spacing:${0.6*u}px;text-transform:uppercase;margin-top:${0.9*u}px}
.m{display:none}`};
const body={travel:`<div class=pic></div><div class=t>${title}</div><div class=s>${sub}</div><div class=m>${small}</div>`,
cinema:`<div class=v></div><div class=box><div class=t>${title}</div><div class=s>${sub}</div><div class=m>${small}</div></div>`,
herald:`<div class=fr></div><div class=pic></div><div class=band><div class=t>${title}</div><div class=s>${sub}</div></div>`}[style];
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:+W,height:+H}});
const hf=path.resolve(require('os').tmpdir(),'tmp-'+path.basename(out)+'.html');require('fs').writeFileSync(hf,`<!doctype html><meta charset=utf-8><style>${css}${S[style]}</style><body>${body}`);await p.goto('file://'+hf);
await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(800);
await p.screenshot({path:out,type:'jpeg',quality:93});await b.close();console.log('ok',out)})();
