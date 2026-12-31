# SPDX-License-Identifier: AGPL-3.0-or-later
# Copyright (C) 2026 Samuel Sáez López
"""0.0.1 (spec 001, T10 and T11; RF-1, RF-3, RF-6, RF-8, RF-12): the shared window
with the name of this program and its two engines, in two languages, and with the
preferences of nobody else. If an engine is missing or stale, it opens and says so."""
from __future__ import annotations

import sys
import tempfile
from collections.abc import Iterator
from contextlib import contextmanager
from pathlib import Path
from unittest import mock

import ogr3d_engine
import ogr_slip3d
from _engine import engine
from ogr3d_core import __version__ as shared
from ogr3d_core.engines import linked
from ogr3d_gui import testing
from ogr_slip3d.engines import OWN
from ogr_slip3d.program import PROGRAM
from ogr_slip3d.spanish import ES
from ogr_ui import themes
from ogr_ui.i18n import current_language, package_translations
from ogr_ui.testing import texts
from ogr_ui.user_prefs import Preferences
from PySide6.QtCore import QTimer
from PySide6.QtGui import QAction
from PySide6.QtWidgets import QApplication, QDialog, QLabel, QMainWindow

PACKAGE = Path(ogr_slip3d.__file__).parent


def _choose(window: QMainWindow, text: str) -> None:
    """What a person does with that text of a menu."""
    next(one for one in window.findChildren(QAction) if one.text().replace("&", "") == text).trigger()


def _about(window: QMainWindow, text: str) -> dict[str, str]:
    """``{what: its version}`` in «About», with its title in ``""``."""
    seen = []

    def read() -> None:
        for dialog in QApplication.topLevelWidgets():
            if isinstance(dialog, QDialog) and dialog.isVisible():
                seen.extend(label.text() for label in dialog.findChildren(QLabel))
                dialog.close()

    QTimer.singleShot(0, read)
    _choose(window, text)
    return {"": seen[0], **{what.rstrip(":"): said for what, said in zip(seen[1::2], seen[2::2], strict=True)}}


def _notice(window: QMainWindow) -> list[str]:
    """What is seen in the window: only the notice of an engine writes there."""
    return [label.text() for label in window.findChildren(QLabel) if label.isVisible() and label.text()]


@contextmanager
def _without_engine() -> Iterator[None]:
    """Python does not find the engine of this program."""
    kept = sys.modules.pop(OWN.module, None)
    sys.modules[OWN.module] = None
    try:
        yield
    finally:
        del sys.modules[OWN.module]
        if kept is not None:
            sys.modules[OWN.module] = kept


class TestWindow:
    def test_its_name_and_its_version(self):
        assert engine()
        with testing.opened(PROGRAM) as window:
            assert window.isVisible() and window.windowTitle() == f"OGR Slip3D {ogr_slip3d.__version__}"
            assert _notice(window) == []

    def test_about_shows_the_two_engines_and_the_link(self):
        assert engine()
        with testing.opened(PROGRAM) as window:
            english = _about(window, "About OGR Slip3D...")
            _choose(window, "Español")
            spanish = _about(window, "Acerca de OGR Slip3D...")
        for said, one, two, word in ((english, "Shared engine", "Slip3D engine", "linked"),
                                     (spanish, "Motor común", "Motor de Slip3D", "enlazado")):
            assert said[""] == f"OGR Slip3D {ogr_slip3d.__version__}", said
            assert (said[one], said[two]) == (shared, ogr_slip3d.__version__), said
            folder = linked()
            assert said["OGR Core3D"].startswith(shared) and (word in said["OGR Core3D"]) == bool(folder), said
            assert folder is None or folder.as_posix() in said["OGR Core3D"], said

    def test_every_text_is_in_both_languages(self):
        assert not texts.counted(PACKAGE, skip=("spanish.py",)), texts.counted(PACKAGE, skip=("spanish.py",))
        asked = texts.wrapped_keys(PACKAGE, skip=("spanish.py",)) | {OWN.name}
        assert asked == ES.keys(), asked ^ ES.keys()
        assert not texts.identical_translations(ES) and not ES.keys() & package_translations("es").keys()


class TestPreferences:
    def test_it_keeps_its_own_and_nobody_elses(self):
        assert engine()
        with tempfile.TemporaryDirectory(prefix="ogr_slip3d_") as folder:
            settings = Path(folder)
            with mock.patch.dict("os.environ", OGR_SETTINGS_DIR=folder):
                others = Preferences("Another Program", "another-program")
                others.save_theme("light")
                others.save_language("en")
                del others
            before = {path.name: path.read_bytes() for path in settings.iterdir()}
            assert before
            with testing.opened(PROGRAM, settings) as window:
                assert (current_language(), themes.current_theme()) == ("en", "light")
                _choose(window, "Español")
                _choose(window, "Oscuro")
            with testing.opened(PROGRAM, settings):
                assert (current_language(), themes.current_theme()) == ("es", "dark")
            after = {path.name: path.read_bytes() for path in settings.iterdir()}
            assert after.keys() - before.keys() == {"ogr-slip3d.ini"}, after.keys()
            assert {name: after[name] for name in before} == before


class TestEngines:
    def test_without_its_engine_it_opens_and_says_so(self):
        with _without_engine(), testing.opened(PROGRAM) as window:
            assert window.isVisible()
            english = _notice(window)
            _choose(window, "Español")
            spanish = _notice(window)
            said = _about(window, "Acerca de OGR Slip3D...")["Motor de Slip3D"]
        for seen, name, none in ((english, "Slip3D engine. ", "Found: none"),
                                 (spanish, "Motor de Slip3D. ", "Encontrada: ninguna")):
            assert len(seen) == 1 and seen[0].startswith(name), seen
            assert ogr_slip3d.__version__ in seen[0] and none in seen[0], seen
        assert ogr_slip3d.__version__ in said and OWN.module in said, said

    def test_compiled_with_another_version_it_opens_and_says_both(self):
        pieces = [(name, "0.0.9" if name.startswith("ogr3d-") else its, code) for name, its, code in engine().pieces()]
        with mock.patch.object(engine(), "pieces", lambda: tuple(pieces)), testing.opened(PROGRAM) as window:
            assert window.isVisible()
            seen = _notice(window)
        assert len(seen) == 1 and seen[0].startswith("Slip3D engine. "), seen
        assert shared in seen[0] and "0.0.9" in seen[0] and "AGENTS.md" in seen[0], seen

    def test_the_shared_engine_is_looked_at_too(self):
        with mock.patch.object(ogr3d_engine, "version", lambda: "0.0.9"), testing.opened(PROGRAM) as window:
            seen = _notice(window)
        assert any(line.startswith("Shared engine. ") and "0.0.9" in line for line in seen), seen
