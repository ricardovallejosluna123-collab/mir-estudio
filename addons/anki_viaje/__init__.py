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

from aqt import mw
from aqt.operations import QueryOp
from aqt.qt import (
    QAction,
    QComboBox,
    QDesktopServices,
    QDialog,
    QDialogButtonBox,
    QFileDialog,
    QFormLayout,
    QInputDialog,
    QLabel,
    QSpinBox,
    QStandardPaths,
    QUrl,
    QVBoxLayout,
)
from aqt.utils import askUser, showInfo, showWarning

from . import core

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


def _folder(kind) -> str:
    path = QStandardPaths.writableLocation(kind)
    return path if path and os.path.isdir(path) else os.path.expanduser("~")


# ---------------------------------------------------------------------------
# Exportar
# ---------------------------------------------------------------------------


class ExportDialog(QDialog):
    def __init__(self) -> None:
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
        current = mw.col.decks.current()["name"]
        if current in names:
            self.deck.setCurrentText(current)
        form.addRow("Mazo (incluye subgrupos):", self.deck)

        self.days = QSpinBox()
        self.days.setRange(0, 7)
        self.days.setValue(1)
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
        lay.addLayout(form)

        self.summary = QLabel()
        self.summary.setWordWrap(True)
        lay.addWidget(self.summary)

        bb = QDialogButtonBox(
            QDialogButtonBox.StandardButton.Ok | QDialogButtonBox.StandardButton.Cancel
        )
        bb.button(QDialogButtonBox.StandardButton.Ok).setText("Exportar…")
        bb.accepted.connect(self.accept)
        bb.rejected.connect(self.reject)
        lay.addWidget(bb)

        self.deck.currentTextChanged.connect(self._deck_changed)
        self.days.valueChanged.connect(self._refresh)
        self.new.valueChanged.connect(self._refresh)
        self._deck_changed()

    def _deck_changed(self) -> None:
        self.new.setValue(core.default_new_limit(mw.col, self.deck.currentText()))
        self._refresh()

    def _refresh(self) -> None:
        try:
            c = core.count_candidates(mw.col, self.deck.currentText(), self.days.value())
        except Exception as e:  # noqa: BLE001
            self.summary.setText(f"No pude contar las tarjetas: {e}")
            return
        new = min(self.new.value(), c["new_available"])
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
        mb = size / (1024 * 1024)
        aviso = (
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


def _import_results(results: dict) -> None:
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
    if not pending:
        showInfo("Estos repasos ya estaban importados. No hay nada nuevo.", title="Anki Viaje")
        return
    n_cards = len({a["cid"] for a in pending})
    if not askUser(
        f"Se aplicarán {len(pending)} respuestas ({n_cards} tarjetas) del mazo "
        f"«{record['deck']}».\n\nAntes se hará una copia de seguridad automática. "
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
            return core.apply_results(
                col,
                results,
                record,
                progress=lambda i, n: _set_progress(f"Aplicando repasos {i}/{n}…", i, n),
            )
        finally:
            # guardar siempre el avance, incluso si algo falla a mitad
            core.save_registry(reg_path, reg)

    def done(s: dict) -> None:
        try:
            mw.reset()
        except Exception:  # noqa: BLE001
            mw.moveToState("deckBrowser")
        r = s["by_rating"]
        msg = (
            f"<b>✔ {s['applied']} repasos aplicados</b><br>"
            f"Otra vez {r[1]} · Difícil {r[2]} · Bien {r[3]} · Fácil {r[4]}<br><br>"
        )
        if s["conflict_cards"]:
            msg += (
                f"⚠️ {s['conflict_cards']} tarjeta(s) omitida(s) porque también las "
                "repasaste (o suspendiste) en el PC mientras estaban en el iPhone. "
                "Se conserva el repaso del PC.<br><br>"
            )
        if s["missing_cards"]:
            msg += f"{s['missing_cards']} tarjeta(s) ya no existen en Anki y se omitieron.<br><br>"
        msg += "Ahora pulsa <b>Sincronizar</b> para subirlo a AnkiWeb."
        showInfo(msg, textFormat="rich", title="Anki Viaje")

    def failed(e: Exception) -> None:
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


_setup_menu()
