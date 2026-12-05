const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();
const p=await b.newPage({viewport:{width:1300,height:900}});
await p.goto('file://'+process.cwd()+'/plan.html');await p.waitForTimeout(1500);
const t=await p.evaluate(()=>{const d=[...document.querySelectorAll('.dh')].find(x=>x.textContent.includes('Lun16')||x.textContent.includes('Lun')&&x.textContent.includes('16')&&x.textContent.includes('nov'));return d?d.parentElement.innerText.slice(0,900):'no'});
console.log(t);await b.close();})();
