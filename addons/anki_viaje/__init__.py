"""Anki Viaje: repasa en el iPhone sin internet y guarda el progreso en Anki.

Menú Herramientas:
  - Anki Viaje: exportar para iPhone…
  - Anki Viaje: importar repasos del iPhone…
"""

from __future__ import annotations

import datetime
import json
import os
import re
import sys
import threading
import time

from aqt import gui_hooks, mw
from aqt.operations import QueryOp
from aqt.qt import (
    QAction,
    QBuffer,
    QCheckBox,
    QByteArray,
    QColor,
    QComboBox,
    QDesktopServices,
    QDialog,
    QDialogButtonBox,
    QFileDialog,
    QFormLayout,
    QImage,
    QInputDialog,
    QLabel,
    QLineEdit,
    QPainter,
    QSpinBox,
    QStandardPaths,
    QTimer,
    Qt,
    QUrl,
    QVBoxLayout,
)
from aqt.utils import askUser, showInfo, showWarning, tooltip

from . import core, nube, pronostico

ADDON_DIR = os.path.dirname(__file__)


def _registry_path() -> str:
    profile = re.sub(r"[^\w-]", "_", mw.pm.name or "perfil")
    return os.path.join(ADDON_DIR, "user_files", f"exportaciones_{profile}.json")


def _set_progress(label: str, value: int, maximum: int) -> None:
    def upd():
        try:
            mw.progress.update(label=label, value=value, max=maximum)
        except Exception:  # noqa: BLE001
            pass

    mw.taskman.run_on_main(upd)


def _shrink(data: bytes, mime: str) -> tuple[bytes, str]:
    """Aligera la imagen para el iPhone (máx. 1600 px). Si no ahorra, va la original."""
    if len(data) < 120_000:
        return data, mime
    img = QImage.fromData(data)
    if img.isNull():
        return data, mime
    if max(img.width(), img.height()) > 1600:
        img = img.scaled(
            1600, 1600,
            Qt.AspectRatioMode.KeepAspectRatio,
            Qt.TransformationMode.SmoothTransformation,
        )
    flat = QImage(img.size(), QImage.Format.Format_RGB32)
    flat.fill(QColor("white"))  # el JPEG no admite transparencia
    painter = QPainter(flat)
    painter.drawImage(0, 0, img)
    painter.end()
    raw = QByteArray()
    buf = QBuffer(raw)
    buf.open(QBuffer.OpenModeFlag.WriteOnly)
    flat.save(buf, "JPG", 85)
    buf.close()
    out = bytes(raw.data())
    return (out, "image/jpeg") if 0 < len(out) < len(data) else (data, mime)


def _save_times(results: dict, answers: list, record: dict) -> str:
    """Pasa los tiempos del viaje al Temporizador y al Cronómetro MIR, si están instalados."""
    msg = []
    tmod = sys.modules.get("temporizador_mir")
    if tmod:
        try:
            lim, _, tope = tmod._cfg()
            data = tmod._load()
            if core.merge_temporizador(data, answers, lim, tope):
                tmod._save(data)
                msg.append("Temporizador")
        except Exception:  # noqa: BLE001
            pass
    cmod = sys.modules.get("cronometro_mir")
    if cmod:
        try:
            if core.merge_cronometro(cmod._load(), results, record):
                cmod._save()
                msg.append("Cronómetro")
        except Exception:  # noqa: BLE001
            pass
    return " y ".join(msg)


def _folder(kind) -> str:
    path = QStandardPaths.writableLocation(kind)
    return path if path and os.path.isdir(path) else os.path.expanduser("~")


# ---------------------------------------------------------------------------
# Exportar
# ---------------------------------------------------------------------------


class ExportDialog(QDialog):
    def __init__(self, boton: str = "Exportar…") -> None:
        super().__init__(mw)
        self.setWindowTitle("Anki Viaje · Exportar para iPhone")
        self.setMinimumWidth(460)
        lay = QVBoxLayout(self)
        intro = QLabel(
            "Crea un archivo con las tarjetas que te tocan para repasarlas en el "
            "iPhone sin internet. <b>Hasta que importes los repasos, no repases "
            "esas tarjetas en el PC.</b>"
        )
        intro.setWordWrap(True)
        lay.addWidget(intro)

        form = QFormLayout()
        self.deck = QComboBox()
        names = sorted(d.name for d in mw.col.decks.all_names_and_ids())
        self.deck.addItems(names)
        current = "MIR" if "MIR" in names else mw.col.decks.current()["name"]
        if current in names:
            self.deck.setCurrentText(current)
        form.addRow("Mazo (incluye subgrupos):", self.deck)

        self.days = QSpinBox()
        self.days.setRange(0, 7)
        # por la noche se exporta para mañana; de día, lo de hoy
        self.days.setValue(1 if datetime.datetime.now().hour >= 20 else 0)
        form.addRow("Incluir tarjetas que vencen hasta dentro de (días):", self.days)
        hint = QLabel(
            "<small>1 = hoy y mañana (si exportas la noche antes del viaje). "
            "0 = solo hoy (si exportas el mismo día).</small>"
        )
        hint.setWordWrap(True)
        form.addRow("", hint)

        self.new = QSpinBox()
        self.new.setRange(0, 999)
        form.addRow("Tarjetas nuevas a incluir:", self.new)
        hint2 = QLabel(
            "<small>Se reparten por asignatura con tus límites de Anki y salen "
            "una asignatura tras otra.</small>"
        )
        hint2.setWordWrap(True)
        form.addRow("", hint2)
        lay.addLayout(form)

        self.summary = QLabel()
        self.summary.setWordWrap(True)
        lay.addWidget(self.summary)

        bb = QDialogButtonBox(
            QDialogButtonBox.StandardButton.Ok | QDialogButtonBox.StandardButton.Cancel
        )
        bb.button(QDialogButtonBox.StandardButton.Ok).setText(boton)
        bb.accepted.connect(self.accept)
        bb.rejected.connect(self.reject)
        lay.addWidget(bb)

        self.deck.currentTextChanged.connect(self._deck_changed)
        self.days.valueChanged.connect(self._deck_changed)
        self.new.valueChanged.connect(self._refresh)
        self._deck_changed()

    def _deck_changed(self, *_args) -> None:
        self.quotas = core.new_quotas(mw.col, self.deck.currentText(), self.days.value())
        self.new.setValue(sum(self.quotas.values()))
        self._refresh()

    def _refresh(self) -> None:
        try:
            c = core.count_candidates(mw.col, self.deck.currentText(), self.days.value())
        except Exception as e:  # noqa: BLE001
            self.summary.setText(f"No pude contar las tarjetas: {e}")
            return
        new = min(self.new.value(), c["new_available"], sum(self.quotas.values()))
        total = c["review"] + c["learn"] + new
        self.summary.setText(
            f"Se exportarán <b>{total}</b> tarjetas: {c['review']} de repaso, "
            f"{c['learn']} en aprendizaje y {new} nuevas."
        )


def on_export() -> None:
    if not mw.col:
        return
    dlg = ExportDialog()
    if not dlg.exec():
        return
    deck = dlg.deck.currentText()
    days = dlg.days.value()
    new = dlg.new.value()

    safe = re.sub(r"[^\w-]+", "_", deck.split("::")[-1]).strip("_") or "mazo"
    default = os.path.join(
        _folder(QStandardPaths.StandardLocation.DesktopLocation),
        f"mazo_{safe}_{datetime.date.today().isoformat()}.json",
    )
    path, _ = QFileDialog.getSaveFileName(
        mw, "Guardar archivo para el iPhone", default, "Mazo Anki Viaje (*.json)"
    )
    if not path:
        return
    if not path.lower().endswith(".json"):
        path += ".json"

    def op(col):
        bundle, record = core.export_deck(
            col,
            deck,
            days,
            new,
            progress=lambda i, n: _set_progress(f"Preparando tarjetas {i}/{n}…", i, n),
            shrink=_shrink,
        )
        _set_progress("Guardando archivo…", 0, 0)
        with open(path, "w", encoding="utf-8") as f:
            json.dump(bundle, f, ensure_ascii=False, separators=(",", ":"))
        return bundle["export_id"], record, os.path.getsize(path)

    def done(res) -> None:
        export_id, record, size = res
        reg = core.load_registry(_registry_path())
        reg["exports"][export_id] = record
        core.save_registry(_registry_path(), reg)
        conf = nube.leer(NUBE)
        if conf.get("key"):  # si no hay internet, se podrá importar en este equipo
            datos = core.registro_para_nube(record)
            mw.taskman.run_in_background(
                lambda: nube.subir_registro(conf, export_id, datos), lambda f: f.exception(), uses_collection=False
            )
        mb = size / (1024 * 1024)
        falta = record.get("missing_media") or []
        aviso = (
            f"<br><br>⚠️ {len(falta)} imagen(es) no están en la carpeta de Anki: "
            + ", ".join(falta[:5]) if falta else ""
        )
        aviso += (
            "<br><br>⚠️ El archivo es grande. WhatsApp lo envía bien como documento, "
            "pero tardará un poco." if mb > 60 else ""
        )
        showInfo(
            f"<b>Listo: {record['count']} tarjetas</b> ({mb:.1f} MB).<br><br>"
            "Ahora:<br>"
            "1) Envía este archivo por WhatsApp a ti mismo (como documento).<br>"
            "2) En el iPhone: ábrelo en WhatsApp → Compartir → <i>Guardar en Archivos</i>.<br>"
            "3) En la app Anki Viaje: <i>Cargar mazo</i>.<br><br>"
            "No repases estas tarjetas en el PC hasta importar los repasos."
            f"{aviso}",
            textFormat="rich",
            title="Anki Viaje",
        )
        QDesktopServices.openUrl(QUrl.fromLocalFile(os.path.dirname(path)))

    def failed(e: Exception) -> None:
        showWarning(str(e), title="Anki Viaje")

    QueryOp(parent=mw, op=op, success=done).failure(failed).with_progress(
        "Exportando para el iPhone…"
    ).run_in_background()


# ---------------------------------------------------------------------------
# Importar
# ---------------------------------------------------------------------------


def on_import() -> None:
    if not mw.col:
        return
    path, _ = QFileDialog.getOpenFileName(
        mw,
        "Elige el archivo de repasos que enviaste desde el iPhone",
        _folder(QStandardPaths.StandardLocation.DownloadLocation),
        "Repasos Anki Viaje (*.json);;Todos los archivos (*)",
    )
    if not path:
        return
    try:
        results = core.read_results(path)
    except core.ViajeError as e:
        showWarning(str(e), title="Anki Viaje")
        return
    _import_results(results)


def on_import_text() -> None:
    if not mw.col:
        return
    text, ok = QInputDialog.getMultiLineText(
        mw,
        "Anki Viaje · Pegar repasos",
        "Pega aquí el texto de repasos que copiaste en el iPhone\n"
        "(el mensaje de WhatsApp que empieza por {\"format\":\"anki-viaje-repasos\"…):",
    )
    if not ok or not text.strip():
        return
    try:
        results = core.parse_results(text)
    except core.ViajeError as e:
        showWarning(str(e), title="Anki Viaje")
        return
    _import_results(results)


def _import_results(results: dict, auto: bool = False, al_terminar=None, al_fallar=None) -> None:
    reg_path = _registry_path()
    reg = core.load_registry(reg_path)
    record = reg["exports"].get(results.get("export_id"))
    if not record:
        showWarning(
            "Este archivo de repasos no corresponde a ninguna exportación hecha "
            "desde este perfil de Anki (o es de hace más de 30 días).",
            title="Anki Viaje",
        )
        return
    pending = core.pending_answers(results, record)
    notas = core.pending_notas(results, record)
    if not pending and not notas:
        if al_terminar:
            al_terminar()
        if not auto:
            showInfo("Estos repasos ya estaban importados. No hay nada nuevo.", title="Anki Viaje")
        return
    n_cards = len({a["cid"] for a in pending})
    if not auto and not askUser(
        f"Se aplicarán {len(pending)} respuestas ({n_cards} tarjetas) del mazo "
        f"«{record['deck']}»"
        + (f" y {len(notas)} notas de auditoría" if notas else "")
        + ".\n\nAntes se hará una copia de seguridad automática. "
        "¿Continuar?",
        title="Anki Viaje",
    ):
        return

    def op(col):
        _set_progress("Haciendo copia de seguridad…", 0, 0)
        col.create_backup(
            backup_folder=mw.pm.backupFolder(), force=True, wait_for_completion=True
        )
        try:
            res = core.apply_results(
                col,
                results,
                record,
                progress=lambda i, n: _set_progress(f"Aplicando repasos {i}/{n}…", i, n),
            )
            res["notas"] = core.apply_notas(col, results, record)
            return res
        finally:
            # guardar siempre el avance, incluso si algo falla a mitad
            core.save_registry(reg_path, reg)

    def done(s: dict) -> None:
        tiempos = _save_times(results, pending, record)
        if tiempos:
            core.save_registry(reg_path, reg)
        try:
            mw.reset()
        except Exception:  # noqa: BLE001
            mw.moveToState("deckBrowser")
        r = s["by_rating"]
        msg = (
            f"<b>✔ {s['applied']} repasos aplicados</b><br>"
            f"Otra vez {r[1]} · Difícil {r[2]} · Bien {r[3]} · Fácil {r[4]}<br><br>"
        )
        if s["notas"]:
            msg += f"📝 {s['notas']} notas guardadas para la auditoría.<br><br>"
        if tiempos:
            msg += f"⏱ Tiempos del viaje sumados a: {tiempos}.<br><br>"
        if s["conflict_cards"]:
            msg += (
                f"⚠️ {s['conflict_cards']} tarjeta(s) omitida(s) porque también las "
                "repasaste (o suspendiste) en el PC mientras estaban en el iPhone. "
                "Se conserva el repaso del PC.<br><br>"
            )
        if s["missing_cards"]:
            msg += f"{s['missing_cards']} tarjeta(s) ya no existen en Anki y se omitieron.<br><br>"
        if auto:
            msg = "<b>☁️ Repasos del iPhone recogidos de la nube</b><br><br>" + msg
        msg += "Ahora pulsa <b>Sincronizar</b> para subirlo a AnkiWeb."
        showInfo(msg, textFormat="rich", title="Anki Viaje")
        if al_terminar:
            al_terminar()

    def failed(e: Exception) -> None:
        if al_fallar:
            al_fallar()
        showWarning(
            f"Hubo un error al importar: {e}\n\nLo aplicado hasta ese punto quedó "
            "guardado; puedes volver a importar el mismo archivo y continuará donde "
            "se quedó. Si algo se ve mal, restaura la copia de seguridad "
            "(Archivo > Cambiar perfil > Abrir copia de seguridad).",
            title="Anki Viaje",
        )
        try:
            mw.reset()
        except Exception:  # noqa: BLE001
            pass

    QueryOp(parent=mw, op=op, success=done).failure(failed).with_progress(
        "Importando repasos del iPhone…"
    ).run_in_background()


# ---------------------------------------------------------------------------
# Nube: recoger solo los repasos que el iPhone subió al repositorio privado
# ---------------------------------------------------------------------------

NUBE = os.path.join(ADDON_DIR, "user_files", "nube.json")
_nube_ocupada = False


def on_nube_config() -> None:
    conf = nube.leer(NUBE)
    d = QDialog(mw)
    d.setWindowTitle("Anki Viaje · Guardado automático")
    v = QVBoxLayout(d)
    info = QLabel(
        "Anki recogerá solo los repasos que el iPhone suba a tu repositorio <b>privado</b>.<br>"
        "La clave se guarda solo en este PC."
    )
    info.setTextFormat(Qt.TextFormat.RichText)
    v.addWidget(info)
    auto = QCheckBox("Mandar también el mazo al iPhone, solo, al abrir Anki o sincronizar")
    auto.setChecked(conf.get("auto", True))
    form = QFormLayout()
    repo, key = QLineEdit(conf.get("repo", "")), QLineEdit()
    repo.setPlaceholderText("usuario/anki-repasos")
    key.setEchoMode(QLineEdit.EchoMode.Password)
    key.setPlaceholderText("(guardada) pega otra para cambiarla" if conf.get("key") else "github_pat_…")
    form.addRow("Repositorio:", repo)
    form.addRow("Clave de GitHub:", key)
    v.addLayout(form)
    v.addWidget(auto)
    bb = QDialogButtonBox(QDialogButtonBox.StandardButton.Save | QDialogButtonBox.StandardButton.Cancel)
    quitar = bb.addButton("Desactivar", QDialogButtonBox.ButtonRole.DestructiveRole)
    v.addWidget(bb)

    def guardar() -> None:
        try:
            nuevo = {
                **conf,
                "repo": nube.limpiar_repo(repo.text()),
                "key": key.text().strip() or conf.get("key", ""),
                "auto": auto.isChecked(),
            }
            if not nuevo["key"]:
                raise nube.NubeError("Falta la clave de GitHub.")
            nube.probar(nuevo)
        except nube.NubeError as e:
            showWarning(str(e), parent=d, title="Anki Viaje")
            return
        nube.guardar(NUBE, nuevo)
        d.accept()
        tooltip("Guardado automático activado")
        revisar_nube(manual=True)

    def desactivar() -> None:
        nube.guardar(NUBE, {})
        d.accept()
        tooltip("Guardado automático desactivado")

    bb.accepted.connect(guardar)
    bb.rejected.connect(d.reject)
    quitar.clicked.connect(desactivar)
    d.exec()


def revisar_nube(manual: bool = False, despues=None) -> None:
    """Busca repasos nuevos; si los hay, los aplica (con copia de seguridad).

    `despues` solo se llama si todo fue bien: así el mazo nuevo nunca sale sin
    los repasos que el iPhone ya había guardado.
    """
    global _nube_ocupada
    conf = nube.leer(NUBE)
    if not mw.col or _nube_ocupada:
        return
    if not conf.get("key"):
        if manual:
            on_nube_config()
        return
    _nube_ocupada = True
    aviso_final = []

    def fin() -> None:
        global _nube_ocupada
        _nube_ocupada = False

    def listo(fut) -> None:
        try:
            nuevos = fut.result()
        except Exception as e:  # noqa: BLE001
            fin()
            if manual:
                showWarning(str(e), title="Anki Viaje")
            elif not isinstance(e, nube.NubeError) or "conexión" not in str(e):
                tooltip(f"Anki Viaje (nube): {e}", period=6000)
            return
        if not nuevos:
            fin()
            if despues:
                despues()
            elif manual:
                tooltip("No hay repasos nuevos del iPhone en la nube")
            return
        aviso_final.append(True)  # hubo algo que mirar
        siguiente(list(nuevos))

    def siguiente(cola: list) -> None:
        if not cola or not mw.col:
            fin()
            if despues and mw.col:
                despues()
            elif manual and aviso_final and aviso_final[-1] is True:
                tooltip("Tu Anki ya tiene todos los repasos del iPhone")
            return
        eid, sha, texto, compartido = cola.pop(0)

        def visto() -> None:
            c = nube.leer(NUBE)
            c.setdefault("vistos", {})[eid] = sha
            c.get("avisados", {}).pop(eid, None)
            nube.guardar(NUBE, c)
            siguiente(cola)

        def aplicado() -> None:
            aviso_final.append(False)
            _marcar_hechas(eid, len(core.ya_en_anki(mw.col, results["answers"])))
            visto()

        def aviso(txt: str) -> None:
            """Una sola vez por cada cambio; al pedirlo a mano, siempre."""
            aviso_final.append(False)
            c = nube.leer(NUBE)
            if manual or c.get("avisados", {}).get(eid) != sha:
                c.setdefault("avisados", {})[eid] = sha
                nube.guardar(NUBE, c)
                showWarning(txt, title="Anki Viaje")

        try:
            results = core.parse_results(texto)
            if results.get("export_id") != eid:
                raise core.ViajeError("El archivo de la nube no corresponde a su mazo.")
        except core.ViajeError as e:
            fin()
            showWarning(str(e), title="Anki Viaje")
            return
        respuestas = results["answers"]
        tiene = core.ya_en_anki(mw.col, respuestas)
        faltan = len(respuestas) - len(tiene)
        reg_path = _registry_path()
        reg = core.load_registry(reg_path)
        record = reg["exports"].get(eid)

        if faltan and int((compartido or {}).get("hechas", 0)) > len(tiene):
            # otro equipo ya las aplicó y aquí aún no han llegado
            aviso(
                f"Otro de tus equipos ya recogió los repasos del iPhone, pero a este Anki le "
                f"faltan {faltan}.\n\nPulsa Sincronizar en el otro equipo y después en este. "
                "Hasta entonces, no repases MIR aquí."
            )
            fin()
            return
        if not record:
            record = core.registro_de_nube(compartido)
            if record:
                reg["exports"][eid] = record
                core.save_registry(reg_path, reg)
        if not record:
            if not faltan:
                visto()  # los recogió otro equipo y ya están sincronizados
                return
            ultimo = datetime.datetime.fromtimestamp(max(a["at"] for a in respuestas) / 1000)
            aviso(
                f"En la nube hay {faltan} repaso(s) del iPhone (último: {ultimo:%d/%m %H:%M}) de un "
                f"mazo que este Anki no reconoce ({eid}), así que NO están guardados aquí.\n\n"
                "Siguen a salvo en la nube y en el iPhone. Abre Anki en el equipo que mandó ese "
                "mazo, sincroniza los dos y vuelve a probar. Mientras, no repases MIR aquí."
            )
            siguiente(cola)
            return
        core.notas_ya_en_anki(mw.col, results, record)
        if not core.pending_notas(results, record) and core.dar_por_hechas(results, record, tiene):
            core.save_registry(reg_path, reg)
            visto()
            return
        _import_results(results, auto=True, al_terminar=aplicado, al_fallar=fin)

    def buscar() -> list:
        for e, n in list(conf.get("por_marcar", {}).items()):
            nube.subir_registro(conf, e, {}, n)  # quedó pendiente por falta de internet
            marcadas.append(e)
        return nube.novedades(conf)

    marcadas: list = []

    def tras_buscar(fut) -> None:
        if marcadas:
            c = nube.leer(NUBE)
            for e in marcadas:
                c.get("por_marcar", {}).pop(e, None)
            nube.guardar(NUBE, c)
        listo(fut)

    mw.taskman.run_in_background(buscar, tras_buscar)


def _marcar_hechas(eid: str, n: int) -> None:
    """Avisa a los otros equipos de cuántas respuestas de ese mazo ya están aplicadas."""
    c = nube.leer(NUBE)
    if not c.get("key") or not n:
        return
    c.setdefault("por_marcar", {})[eid] = n
    nube.guardar(NUBE, c)

    def fin(fut) -> None:
        try:
            fut.result()
        except Exception:  # noqa: BLE001
            return  # se reintenta en la próxima revisión
        d = nube.leer(NUBE)
        if d.get("por_marcar", {}).get(eid) == n:
            d["por_marcar"].pop(eid)
            nube.guardar(NUBE, d)

    mw.taskman.run_in_background(lambda: nube.subir_registro(c, eid, {}, n), fin, uses_collection=False)


def _mandar_mazo(deck: str, days: int, new: int, auto: bool = False) -> None:
    """Prepara el mazo y lo deja en la nube para el botón «Actualizar» del iPhone."""
    global _nube_ocupada
    if _nube_ocupada or not mw.col:
        return
    _nube_ocupada = True
    conf = nube.leer(NUBE)
    marca = int(time.time() * 1000)
    reg_path = _registry_path()

    def op(col):
        bundle, record = core.export_deck(
            col, deck, days, new,
            progress=lambda i, n: _set_progress(f"Preparando el mazo del iPhone {i}/{n}…", i, n),
            shrink=_shrink,
        )
        return bundle, record

    def fallo(e: Exception) -> None:
        global _nube_ocupada
        _nube_ocupada = False
        if auto:
            if not isinstance(e, core.ViajeError):
                tooltip(f"Anki Viaje: el mazo no se mandó al iPhone. {e}", period=6000)
        else:
            showWarning(str(e), title="Anki Viaje")

    def subir(res) -> None:
        bundle, record = res
        reg = core.load_registry(reg_path)
        reg["exports"][bundle["export_id"]] = record
        core.save_registry(reg_path, reg)
        info = {
            "export_id": bundle["export_id"],
            "created": bundle["created"],
            "deck": deck,
            "n": record["count"],
            # cuántas respuestas de cada mazo anterior ya están dentro de este
            "aplicadas": {k: v.get("applied", 0) for k, v in reg["exports"].items()},
        }
        texto = json.dumps(bundle, ensure_ascii=False, separators=(",", ":"))
        info["mb"] = round(len(texto.encode("utf-8")) / 1048576, 1)
        tooltip(f"Mandando el mazo al iPhone ({info['mb']} MB)… puedes seguir usando Anki", period=5000)

        def listo(fut) -> None:
            global _nube_ocupada
            try:
                fut.result()
            except Exception as e:  # noqa: BLE001
                fallo(e)
                return
            _nube_ocupada = False
            c = nube.leer(NUBE)
            c["enviado"] = {"at": marca, "dia": mw.col.sched.today if mw.col else 0}
            nube.guardar(NUBE, c)
            txt = f"☁️ Mazo listo para el iPhone: {record['count']} tarjetas"
            if auto:
                tooltip(txt, period=5000)
            else:
                showInfo(txt + ".\n\nEn el iPhone abre Anki Viaje con internet y toca «Actualizar mazo».", title="Anki Viaje")

        def mandar() -> None:
            # primero el registro: ningún mazo sale sin que los otros equipos puedan recogerlo
            nube.subir_registro(conf, bundle["export_id"], core.registro_para_nube(record))
            nube.subir_mazo(conf, texto, info)

        mw.taskman.run_in_background(mandar, listo, uses_collection=False)

    QueryOp(parent=mw, op=op, success=subir).failure(fallo).with_progress(
        "Preparando el mazo del iPhone…"
    ).run_in_background()


def on_mandar() -> None:
    if not mw.col:
        return
    if not nube.leer(NUBE).get("key"):
        on_nube_config()
        return
    if _nube_ocupada:
        tooltip("Anki Viaje ya está trabajando con la nube. Espera un momento.")
        return

    def elegir() -> None:
        dlg = ExportDialog("Mandar al iPhone")
        if dlg.exec():
            _mandar_mazo(dlg.deck.currentText(), dlg.days.value(), dlg.new.value())

    revisar_nube(manual=True, despues=elegir)


def _mandar_auto() -> None:
    """Solo si hay repasos nuevos desde el último envío o empezó otro día de Anki."""
    conf = nube.leer(NUBE)
    if not conf.get("key") or not conf.get("auto", True) or not mw.col.decks.by_name("MIR"):
        return
    env = conf.get("enviado") or {}
    ultimo = mw.col.db.scalar("select max(id) from revlog") or 0
    if env.get("dia") == mw.col.sched.today and ultimo <= env.get("at", 0):
        return
    if mw.state not in ("deckBrowser", "overview") or mw.progress.busy():
        return
    _mandar_mazo("MIR", 0, sum(core.new_quotas(mw.col, "MIR", 0).values()), auto=True)


def _nube_al_abrir() -> None:
    # tras la sincronización de arranque; si no la hay, a los 10 segundos
    QTimer.singleShot(10000, lambda: _nube_auto())


def _nube_auto(*_a) -> None:
    # nunca en mitad de un repaso ni con otra tarea en marcha
    if mw.col and mw.state in ("deckBrowser", "overview") and not mw.progress.busy():
        revisar_nube(despues=_mandar_auto)


gui_hooks.profile_did_open.append(_nube_al_abrir)
gui_hooks.sync_did_finish.append(lambda: QTimer.singleShot(1500, _nube_auto))


# ---------------------------------------------------------------------------
# Widget «Mi día MIR»: deja en la nube cuántas tarjetas tocan hoy y mañana
# ---------------------------------------------------------------------------

_widget_ocupado = False
_widget_reloj = None


def _widget_datos():
    """(clave de la nube, cuenta) si cambió desde el último envío; si no, None."""
    conf = nube.leer(NUBE)
    if not mw.col or not conf.get("key"):
        return None
    datos = pronostico.contar(mw.col)
    if not datos or datos == conf.get("widget"):
        return None
    return conf, datos


def _widget_guardar(datos: dict) -> None:
    c = nube.leer(NUBE)
    if c.get("key"):
        c["widget"] = datos
        nube.guardar(NUBE, c)


def _widget_enviar(datos: dict) -> dict:
    # la hora va aparte: no cuenta como cambio
    return {**datos, "hecho": datetime.datetime.now().astimezone().isoformat(timespec="seconds")}


def mandar_widget(*_a, manual: bool = False) -> None:
    """En segundo plano y en silencio; nunca en mitad de una sincronización."""
    global _widget_ocupado
    if _widget_ocupado or not mw.col or mw.progress.busy():
        return
    try:
        listo = _widget_datos()
    except Exception as e:  # noqa: BLE001
        if manual:
            showWarning(f"No pude contar las tarjetas: {e}", title="Anki Viaje")
        return
    if not listo:
        if manual:
            if nube.leer(NUBE).get("key"):
                tooltip("El widget ya tiene la cuenta al día")
            else:
                on_nube_config()
        return
    conf, datos = listo
    _widget_ocupado = True

    def fin(fut) -> None:
        global _widget_ocupado
        _widget_ocupado = False
        try:
            subido = fut.result()
        except Exception as e:  # noqa: BLE001
            if manual:
                showWarning(str(e), title="Anki Viaje")
            return  # se reintenta solo a los pocos minutos
        _widget_guardar(datos)
        if manual:
            m = datos["dias"][1]
            tooltip(
                f"☁️ Widget: mañana {m['repasos']} repasos y {m['nuevas']} nuevas" if subido
                else "Otro equipo ya mandó una cuenta más nueva: sincroniza este Anki",
                period=5000,
            )

    mw.taskman.run_in_background(
        lambda: nube.subir_pronostico(conf, _widget_enviar(datos)), fin, uses_collection=False
    )


def _widget_al_cerrar() -> None:
    """Última cuenta al cerrar Anki. Espera 8 s como mucho: sin internet se cierra igual."""
    try:
        listo = _widget_datos()
        if not listo:
            return
        conf, datos = listo
        hecho = []

        def subir() -> None:
            try:
                nube.subir_pronostico(conf, _widget_enviar(datos), espera=8)
                hecho.append(1)
            except Exception:  # noqa: BLE001
                pass

        h = threading.Thread(target=subir, daemon=True)
        h.start()
        h.join(8)
        if hecho:
            _widget_guardar(datos)
    except Exception:  # noqa: BLE001
        pass


def _widget_al_abrir() -> None:
    global _widget_reloj
    if _widget_reloj is None:
        _widget_reloj = QTimer(mw)
        _widget_reloj.timeout.connect(mandar_widget)
        _widget_reloj.start(5 * 60 * 1000)
    QTimer.singleShot(25000, mandar_widget)


gui_hooks.profile_did_open.append(_widget_al_abrir)
gui_hooks.sync_did_finish.append(lambda: QTimer.singleShot(8000, mandar_widget))
gui_hooks.profile_will_close.append(_widget_al_cerrar)


# ---------------------------------------------------------------------------
# Menú
# ---------------------------------------------------------------------------


def _setup_menu() -> None:
    a1 = QAction("Anki Viaje: exportar para iPhone…", mw)
    a1.triggered.connect(on_export)
    a2 = QAction("Anki Viaje: importar repasos del iPhone…", mw)
    a2.triggered.connect(on_import)
    a3 = QAction("Anki Viaje: pegar repasos copiados como texto…", mw)
    a3.triggered.connect(on_import_text)
    mw.form.menuTools.addSeparator()
    mw.form.menuTools.addAction(a1)
    mw.form.menuTools.addAction(a2)
    mw.form.menuTools.addAction(a3)
    a4 = QAction("Anki Viaje: 🔄 recoger repasos del iPhone ahora", mw)
    a4.triggered.connect(lambda: revisar_nube(manual=True))
    a5 = QAction("Anki Viaje: configurar la nube…", mw)
    a5.triggered.connect(on_nube_config)
    mw.form.menuTools.addAction(a4)
    a6 = QAction("Anki Viaje: mandar el mazo al iPhone por la nube…", mw)
    a6.triggered.connect(on_mandar)
    mw.form.menuTools.addAction(a6)
    a7 = QAction("Anki Viaje: mandar la cuenta al widget ahora", mw)
    a7.triggered.connect(lambda: mandar_widget(manual=True))
    mw.form.menuTools.addAction(a7)
    mw.form.menuTools.addAction(a5)


_setup_menu()
