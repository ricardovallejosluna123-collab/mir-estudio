# v8 → v9 (27 dic 2026): botón «Sincronizar ahora», arreglo de «todo enviado» sin subir a la nube, reintento cada minuto.
import os
D=os.path.dirname(os.path.abspath(__file__));h=open(D+'/../v8/index.html',encoding='utf8').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(h.count(a),a[:90]);h=h.replace(a,b)
r('v8 · con pausa','v9 · sincronizar')
r('    <div class="decks" id="decks"></div>','    <button class="btn btn-secondary" id="btnSync" hidden>🔄 Sincronizar ahora</button>\n    <div class="decks" id="decks"></div>')
# lo que hay de verdad en la nube va aparte de «enviado por WhatsApp o como texto»
r('async function gh(conf, path, opt = {}) {\n  const ab = new AbortController(), to = setTimeout(() => ab.abort(), 25000);',
'''const notasTxt = (s) => JSON.stringify(s.notas || {});
const sinNube = (s) => Math.max(0, s.answers.length - (s.nube || 0));               // respuestas que NO están en la nube
const notasSin = (s) => notasTxt(s) !== (s.notasNube || "{}");
async function gh(conf, path, opt = {}, ms = 25000) {
  const ab = new AbortController(), to = setTimeout(() => ab.abort(), ms);''')
r('(S.nubeAt ? "Guardado en la nube: " + S.nubeAt : "Se guardará cuando haya internet"));\n}',
'''(sinNube(S) || notasSin(S) ? `${sinNube(S) || "Notas"} sin subir: se guardará solo` : S.nubeAt ? "Guardado en la nube: " + S.nubeAt : "Nada que subir todavía"));
  const b = $("btnSync"); b.hidden = !cloud || !S; b.disabled = cloudBusy || syncing; b.textContent = cloudBusy || syncing ? "🔄 Sincronizando…" : "🔄 Sincronizar ahora";
}''')
r('let cloud = null, cloudBusy = false,','let syncing = false, cloud = null, cloudBusy = false,')
r('async function cloudSync(deja = 0) {','async function cloudSync(deja = 0, forzar = false) {')
r('  if (total <= s.sent && !s.notasDirty) return cloudShow();\n  if (navigator.onLine === false)','  if (!forzar && total <= (s.nube || 0) && !notasSin(s)) return cloudShow();\n  if (!forzar && navigator.onLine === false)')
r('notas = JSON.stringify(s.notas || {});\n  let rechazado','notas = notasTxt(s);\n  let rechazado')
r('...(sha ? { sha } : {}) }) });','...(sha ? { sha } : {}) }) }, 90000);')
r('    s.sent = Math.max(s.sent, total); if (JSON.stringify(s.notas || {}) === notas) s.notasDirty = false;','    s.sent = Math.max(s.sent, total); s.nube = total; s.notasNube = notas; if (notasTxt(s) === notas) s.notasDirty = false;')
r('$("btnCloud").onclick = () =>','''// botón: sube TODO otra vez, aunque la app crea que ya está, y dice qué pasó
$("btnSync").onclick = async () => {
  if (syncing || !cloud || !S) return;
  syncing = true; cloudShow();
  let msg;
  try {
    for (let i = 0; cloudBusy && i < 200; i++) await new Promise((z) => setTimeout(z, 500));   // espera a la automática
    const hay = S.answers.length || Object.keys(S.notas || {}).length;
    if (hay) await cloudSync(0, true);
    if (hay && (sinNube(S) || notasSin(S) || cloudMsg)) msg = `❌ No se subió.\\n\\n${cloudMsg || "Vuelve a intentarlo."}\\n\\nTus ${S.answers.length} respuestas siguen guardadas en el iPhone. Prueba con otra red o usa el Plan B.`;
    else {
      await checkDeck(true);
      const otro = nuevo && nuevo.export_id !== S.exportId, listo = otro && ((nuevo.aplicadas || {})[S.exportId] || 0) >= S.answers.length;
      msg = (hay ? `✅ ${S.answers.length} respuestas guardadas en la nube (${S.nubeAt}).` : "Todavía no hay repasos que subir.")
        + (listo ? "\\n\\nHay un mazo nuevo que ya las tiene en cuenta: puedes tocar «Actualizar mazo»." : hay ? "\\n\\nAhora pulsa Sincronizar en el Anki del ordenador para recogerlas." : "");
    }
  } finally { syncing = false; if ($("home").classList.contains("on")) refreshHome(); else cloudShow(); }
  await tell(msg);
};
// reintento: mientras la app esté abierta y quede algo sin subir
setInterval(() => { if (!document.hidden && !syncing && cloud && S && (sinNube(S) > ($("study").classList.contains("on") ? 1 : 0) || notasSin(S))) cloudSync($("study").classList.contains("on") ? 1 : 0); }, 60000);
$("btnCloud").onclick = () =>''')
r('else if ($("home").classList.contains("on")) { cloudSync(); checkDeck(); } });','else { const h = $("home").classList.contains("on"); cloudSync(h ? 0 : 1); if (h) checkDeck(); } });')
r('      if (S.answers.length > S.sent || S.notasDirty) throw','      if (sinNube(S) || notasSin(S)) throw')
r('    if (S.answers.length - S.sent > 25) cloudSync(1);','    if ((cloud ? sinNube(S) : S.answers.length - S.sent) > 25) cloudSync(1);')
r('''  const pend = S.answers.length - S.sent;
  $("answeredInfo")''','''  const pend = S.answers.length - S.sent, falta = cloud ? sinNube(S) : pend;
  $("answeredInfo")''')
r('''(pend > 0 ? ` · <span class="pill">${pend} sin ${cloud ? "guardar" : "enviar al PC"}</span>` : (S.answers.length ? " · todo enviado ✓" : ""))''',
  '''(falta > 0 ? ` · <span class="pill">${falta} sin ${cloud ? "subir a la nube" : "enviar al PC"}</span>` : (S.answers.length ? (cloud ? " · todo en la nube ✓" : " · todo enviado ✓") : ""))''')
open(D+'/index.html','w',encoding='utf8').write(h)
s=open(D+'/../v8/sw.js',encoding='utf8').read();assert s.count('anki-viaje-v8')==1
open(D+'/sw.js','w',encoding='utf8').write(s.replace('anki-viaje-v8','anki-viaje-v9'))
