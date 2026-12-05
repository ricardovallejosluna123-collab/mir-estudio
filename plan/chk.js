const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();
for(const f of process.argv.slice(2)){
 const p=await b.newPage({viewport:{width:1300,height:900}});
 const errs=[];p.on('pageerror',e=>errs.push(String(e)));p.on('console',m=>{if(m.type()==='error')errs.push(m.text())});
 await p.goto('file://'+process.cwd()+'/'+f);await p.waitForTimeout(1500);
 const n=await p.evaluate(()=>({weeks:document.querySelectorAll('#weeks > *').length,days:document.querySelectorAll('.day, .dh').length,tasks:document.querySelectorAll('[id^="dc-"]').length}));
 console.log(f,JSON.stringify(n),errs.slice(0,5));
}
await b.close();})();
