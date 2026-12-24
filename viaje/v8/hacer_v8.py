"""v7 -> v8: botón Pausa, aviso de descanso por tarjetas, cuenta atrás «quedan / hechas» con barra y tiempo que falta."""
import re,sys
d=sys.path[0]+'/'
s=open(d+'../v7/index.html',encoding='utf8').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:70]); s=s.replace(a,b)
# --- estilos
r('''  .crono.alerta { background: #d66e00; color: #fff; } .crono.pausa { opacity: .65; }
  #cAsig { overflow: hidden; text-overflow: ellipsis; }''','''  .crono { align-items: center; padding: 5px 8px 5px 14px; line-height: 1.3; }
  .crono.alerta { background: #d66e00; color: #fff; } .crono.pausa .cR { opacity: .55; }
  .cL { flex: 1; min-width: 0; } .cL div, .cR div { overflow: hidden; text-overflow: ellipsis; }
  .cR { text-align: right; } .cR div:last-child, #cAsig { font-weight: 500; font-size: 12px; }
  .cL b { font-size: 17px; font-weight: 800; color: var(--accent); } .cL i { font-style: normal; color: var(--good); }
  .crono.alerta b, .crono.alerta i { color: #fff; }
  #btnPause { min-height: 40px; padding: 6px 12px; border-radius: 11px; background: var(--panel); color: var(--accent); border: 1px solid var(--line); font-size: 14px; font-weight: 650; }
  .prog { height: 4px; background: var(--line); } .prog i { display: block; height: 100%; width: 0; background: var(--good); transition: width .25s; }
  /* Pausa: tapa la tarjeta y para el reloj */
  #pause { position: fixed; inset: 0; background: #14201f; color: #e8efee; display: none; flex-direction: column; align-items: center; justify-content: center; text-align: center; padding: calc(var(--top) + 24px) 28px calc(var(--bottom) + 24px); z-index: 8; }
  #pause.on { display: flex; }
  #pause h2 { margin: 0; font-size: 20px; font-weight: 600; color: #9db0ad; }
  #pTime { font-size: 76px; font-weight: 800; line-height: 1.15; font-variant-numeric: tabular-nums; color: #4cc0ae; }
  #pause.fin #pTime { color: #f0a63a; }
  #pInfo { white-space: pre-line; color: #b9c8c5; margin: 6px 0 22px; }
  #pause button { width: 100%; max-width: 320px; }
  #pGo { background: #4cc0ae; color: #0d1716; } #pMore { background: #24322f; color: #e8efee; } #pOut { color: #9db0ad; }
  .row select { font: inherit; font-size: 16px; padding: 7px 10px; border-radius: 10px; border: 1px solid var(--line); background: var(--bg); color: var(--ink); }''')
# --- html
r('v7 · con nube','v8 · con pausa')
r('''  <div class="crono" id="crono"><span id="cAsig"></span><span id="cTime"></span></div>''','''  <div class="prog" aria-hidden="true"><i id="pBar"></i></div>
  <div class="crono" id="crono">
    <div class="cL"><div id="cLeft"></div><div id="cAsig"></div></div>
    <div class="cR"><div id="cTime"></div><div id="cTramo"></div></div>
    <button id="btnPause">⏸ Pausa</button>
  </div>''')
r('''<div id="noteBox"><div''','''<div id="pause">
  <h2 id="pTitle">Pausa</h2>
  <div id="pTime">5:00</div>
  <div id="pInfo"></div>
  <button class="btn" id="pGo">▶ Ya volví</button>
  <button class="btn" id="pMore">+5 min</button>
  <button class="btn btn-quiet" id="pOut">Salir a los mazos</button>
</div>
<div id="noteBox"><div''')
r('''      <label class="switch"><input type="checkbox" id="night"><span></span></label></div>
''','''      <label class="switch"><input type="checkbox" id="night"><span></span></label></div>
    <div class="row"><label for="cada">Avisarme para descansar</label>
      <select id="cada"><option value="100">cada 100</option><option value="150">cada 150</option><option value="250">cada 250</option><option value="0">nunca</option></select></div>
''')
r('''        <li>Al terminar: <i>Enviar''','''        <li><b>⏸ Pausa</b> tapa la tarjeta y para el reloj. Al llegar a las tarjetas seguidas que elijas, te propone un descanso de 12 minutos.</li>
        <li>Al terminar: <i>Enviar''')
# --- cronómetro
a=s.index('function cronoShow() {'); b=s.index('function cronoTick() {')
s=s[:a]+'''// una tarjeta solo se descuenta cuando ya no te vuelve a salir: si la fallas, sigue contando
const quedan = (f) => S.mainQ.filter(f).length + S.learnQ.filter((e) => f(e.cid)).length;
function cuenta(g = null) {
  const f = (cid) => g == null || asig(cid) === g, q = quedan(f), t = bundle.cards.filter((c) => f(c.cid)).length;
  return { q, h: t - q, t };
}
function faltan(q) {   // a tu ritmo en este mazo; con menos de 20 hechas, 15 s por tarjeta
  const h = cuenta().h, seg = Object.values(S.crono || {}).reduce((x, d) => x + d.total_s, 0);
  const m = Math.max(1, Math.round(q * (h >= 20 && seg > 0 ? Math.min(60, Math.max(5, seg / h)) : 15) / 60));
  return m < 60 ? `≈ ${m} min` : `≈ ${Math.floor(m / 60)} h ${p2(m % 60)} min`;
}
function cronoShow() {
  if (!S) return;
  const d = cDay(false), el = $("crono");
  el.className = "crono" + (C.alert ? " alerta" : C.idle ? " pausa" : "");
  $("cTime").textContent = `${C.alert ? "☕" : C.idle ? "⏸" : "⏱"} ${hms(d ? d.total_s : 0)}`;
  $("cTramo").textContent = `tramo ${hms(C.ses)}`;
  $("btnPause").hidden = !current;
  if (current) {
    const g = asig(current.cid), k = cuenta(g), t = cuenta();
    $("cLeft").innerHTML = `quedan <b>${k.q}</b> · <i>${k.h} hechas</i>`;
    $("cAsig").textContent = k.t === t.t ? g : `total ${t.q} · ${g}`;
    $("pBar").style.width = (100 * k.h / k.t) + "%";
  } else { $("cLeft").textContent = ""; $("cAsig").textContent = ""; }
}

/* ---------------- Pausa y aviso de descanso ---------------- */
const P_CORTA = 5, P_LARGA = 12, P_SIGO = 50, P_HUECO = 20 * 60000;   // minutos, minutos, tarjetas, 20 min sin tarjetas = ya descansaste
let P = null, parado = null;   // pausa en curso; ventana de aviso abierta
const mmss = (s) => `${Math.floor(s / 60)}:${p2(Math.floor(s % 60))}`;
function pausar(min) {
  if (P || !current) return;
  P = { from: Date.now(), until: Date.now() + min * 60000 };
  stopTimer(); $("pause").classList.add("on"); saveSession(); pausaShow();
}
function pausaShow() {
  if (!P) return;
  const left = Math.ceil((P.until - Date.now()) / 1000), fin = left <= 0;
  $("pause").classList.toggle("fin", fin);
  $("pTitle").textContent = fin ? "Se acabó la pausa" : "Pausa · reloj parado";
  $("pTime").textContent = fin ? "+" + mmss(-left) : mmss(left);
  const g = current && asig(current.cid), k = g && cuenta(g), t = cuenta();
  $("pInfo").textContent = (g && k.t !== t.t ? `${g}: quedan ${k.q}\\n` : "") + `En total quedan ${t.q} · ${faltan(t.q)}`;
}
function volver() {
  if (!P) return;
  const dt = Date.now() - P.from; P = null;
  $("pause").classList.remove("on");
  if (dt >= C_BREAK * 1000) { C.ses = 0; C.alert = false; C.sesI = null; S.corte = Date.now(); }
  if (current) { current.shownAt += dt; startTimer(); }
  C.last = Date.now(); cronoAct(); saveSession();
}
function racha() {   // tarjetas seguidas desde el último descanso; sale de las respuestas, así que al deshacer también baja
  let n = 0, prev = Date.now(), ini = prev;
  for (let i = S.answers.length - 1; i >= 0; i--) {
    const at = S.answers[i].at;
    if (at <= (S.corte || 0) || prev - at > P_HUECO) break;
    prev = ini = at; n++;
  }
  return { n, ini };
}
const cada = () => +$("cada").value;
async function proponer(texto) {
  if (parado != null || P || !current) return;
  parado = Date.now(); stopTimer();
  const si = await ask(texto, `Pausa de ${P_LARGA} min`, "Sigo un poco más");
  const dt = Date.now() - parado; parado = null;
  if (current) { current.shownAt += dt; startTimer(); }
  cronoAct();
  if (si) pausar(P_LARGA);
}
function revisarRacha() {
  if (!cada() || !current) return;
  const { n, ini } = racha();
  if (!S.aviso || S.aviso.ini !== ini) S.aviso = { ini, en: cada() };
  if (n < S.aviso.en) return;
  S.aviso.en = n + P_SIGO; cDay().avisos_descanso++; saveSession();
  proponer(`☕ Llevas ${n} tarjetas seguidas.\\n\\nDescansa ${P_LARGA} minutos: levántate, agua y ojos lejos de la pantalla. Si sigues, te aviso en ${P_SIGO} más.`);
}
$("btnPause").onclick = () => pausar(P_CORTA);
$("pGo").onclick = volver;
$("pMore").onclick = () => { P.until = Math.max(P.until, Date.now()) + 5 * 60000; pausaShow(); };
$("pOut").onclick = () => { volver(); go("home"); };
setInterval(pausaShow, 500);
'''+s[b:]
r('  if (noteAt != null) { C.last','  if (noteAt != null || P || parado != null) { C.last')
r('''    tell(`☕ Llevas ${hms(C.ses)} de repaso seguido.\\n\\nToca descanso. Si dura 10 minutos o más, empieza un tramo nuevo.`);''',
  '''    proponer(`☕ Llevas ${hms(C.ses)} de repaso seguido.\\n\\nToca descanso. Si dura 10 minutos o más, empieza un tramo nuevo.`);''')
r('if (current && noteAt == null) { current.shownAt += gap;','if (current && noteAt == null && !P && parado == null) { current.shownAt += gap;')
r('    cronoAct();\n  }\n});','    if (P) pausaShow(); else cronoAct();\n  }\n});')
r('''    showNext();
    if (S.answers.length - S.sent > 25)''','''    showNext();
    revisarRacha();
    if (S.answers.length - S.sent > 25)''')
r('if (!current || !current.answerShown || answering) return;','if (!current || !current.answerShown || answering || P || parado != null) return;')
r('if (!$("study").classList.contains("on") || noteAt != null','if (!$("study").classList.contains("on") || P || noteAt != null')
r('''$("night").onchange = () => {''','''$("cada").onchange = () => { try { localStorage.setItem("cada", $("cada").value); } catch (e) {} if (S) { S.aviso = null; saveSession(); } };
$("night").onchange = () => {''')
r('''  try { $("night").checked = localStorage.getItem("night") === "1"; } catch (e) {}
''','''  $("cada").value = "250";
  try { $("night").checked = localStorage.getItem("night") === "1"; if (/^(0|100|150|250)$/.test(localStorage.getItem("cada"))) $("cada").value = localStorage.getItem("cada"); } catch (e) {}
''')
r('$("btnStudy").textContent = left ? "Estudiar todo seguido" : "Mazo terminado";','$("btnStudy").textContent = left ? `Estudiar todo seguido · ${faltan(left)}` : "Mazo terminado";')
open(d+'index.html','w',encoding='utf8').write(s)
w=open(d+'../v7/sw.js',encoding='utf8').read();assert w.count('anki-viaje-v7')==1
open(d+'sw.js','w',encoding='utf8').write(w.replace('anki-viaje-v7','anki-viaje-v8'))
