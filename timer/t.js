
(function(){
 if(!document.getElementById('mir-timer-css')){
  var st=document.createElement('style');st.id='mir-timer-css';
  st.textContent='#mir-timer{position:fixed;top:8px;right:10px;z-index:99999;padding:6px 12px;border-radius:10px;'+
   'font-family:system-ui,sans-serif;text-align:center;background:rgba(0,0,0,.6);color:#fff;pointer-events:none;min-width:70px}'+
   '#mir-t-num{font-size:30px;font-weight:700;line-height:1.1}#mir-t-lab{font-size:11px;font-weight:600}'+
   '#mir-t-info{font-size:11px;opacity:.85;white-space:nowrap}'+
   '#mir-timer.ok #mir-t-num{color:#7ddc7d}#mir-timer.warn #mir-t-num{color:#ffd54a}#mir-timer.over #mir-t-num{color:#ff6b6b}'+
   '#mir-timer.nueva.over #mir-t-num{color:#ffa94d}';
  document.head.appendChild(st);
 }
 window.mirTimerStart=function(limit,warn,info,nueva){
  window.mirLimit=limit;window.mirWarn=warn;window.mirStart=Date.now();window.mirNueva=nueva;
  var b=document.getElementById('mir-timer');
  if(!b){b=document.createElement('div');b.id='mir-timer';document.body.appendChild(b);}
  b.innerHTML='<div id="mir-t-num"></div><div id="mir-t-lab"></div><div id="mir-t-info"></div>';
  document.getElementById('mir-t-lab').textContent=nueva?'NUEVA · sin prisa':'';
  document.getElementById('mir-t-info').textContent=info;
  if(window.mirT)clearInterval(window.mirT);
  window.mirTick();window.mirT=setInterval(window.mirTick,250);
 };
 window.mirTick=function(){
  var left=window.mirLimit-Math.floor((Date.now()-window.mirStart)/1000);
  var n=document.getElementById('mir-t-num'),b=document.getElementById('mir-timer');
  if(!n||!b)return;
  n.textContent=left>=0?String(left):'+'+(-left);
  b.className=(left>window.mirWarn?'ok':left>0?'warn':'over')+(window.mirNueva?' nueva':'');
 };
})();
window.mirTimerStart(25,10,"Hoy 132 · media 23,4 s · repasos 21,0 s · >25 s: 18 %",false);