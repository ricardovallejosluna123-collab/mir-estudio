const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1500,height:1000},colorScheme:'light'});
await p.setContent('<!doctype html><html><head><meta charset="utf-8"></head><body>'+require('fs').readFileSync('calendario_mir.html','utf8')+'</body></html>',{waitUntil:'networkidle'});await p.waitForTimeout(1500);
await p.addStyleTag({content:`@page{size:A3 landscape;margin:10mm}
html{-webkit-print-color-adjust:exact;print-color-adjust:exact}
.month{break-before:page}.wk{break-inside:avoid}.day{min-height:0}
.band{max-width:none!important}.day{min-height:0!important}`});
await p.emulateMedia({media:'print',colorScheme:'light'});
await p.pdf({path:'/mnt/user-data/outputs/Calendario_MIR_dic2026-may2027.pdf',format:'A3',landscape:true,printBackground:true,scale:0.78,margin:{top:'10mm',bottom:'10mm',left:'10mm',right:'10mm'}});
await b.close();})();
