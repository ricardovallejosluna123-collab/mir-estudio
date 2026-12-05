const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();
for(const [w,n] of [[1400,'wide'],[390,'phone']]){const p=await b.newPage({viewport:{width:w,height:900}});
const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.goto('file://'+process.cwd()+'/calendario_mir.html');await p.waitForTimeout(800);
await p.screenshot({path:n+'.png',fullPage:false});
if(n==='wide'){const el=await p.$('.month');await el.screenshot({path:'jan.png'});}
console.log(n,errs, await p.evaluate(()=>document.documentElement.scrollWidth));}
await b.close();})();
