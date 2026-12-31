# SPDX-License-Identifier: AGPL-3.0-or-later
# Copyright (C) 2026 Samuel Sáez López
"""0.0.1 (spec 001, T11; edge cases): without the shared repository there is no
window to open. Windows says so in a notice of its own, because after a double click
there is no console, and Linux in the console. It ends with an error in both."""
from __future__ import annotations

import sys
from pathlib import Path

from _folders import run

ROOT = Path(__file__).resolve().parents[1]
#: The notice of Windows is written, and not shown: it would wait for somebody.
START = f"""
import runpy, sys
sys.path[:0] = {[str(ROOT / folder) for folder in ("app", "engine")]!r}
sys.modules[%r] = None
if sys.platform == "win32":
    import ctypes
    def shown(owner, text, title, kind):
        print("NOTICE", title, kind, text)
    ctypes.windll.user32.MessageBoxW = shown
if %r:
    sys.stderr = None
runpy.run_module("ogr_slip3d", run_name="__main__")
"""


class TestMissing:
    def test_it_is_said_and_it_ends_with_an_error(self):
        for missing in ("ogr3d_gui", "ogr3d_core", "PySide6"):
            done = run(sys.executable, "-c", START % (missing, False))
            assert done.returncode == 1, (missing, done.stdout + done.stderr)
            places = [done.stderr] + ([done.stdout] if sys.platform == "win32" else [])
            for said in places:
                assert "cannot start" in said and "no puede arrancar" in said and missing in said, (missing, said)
                assert "Traceback" not in said, said
            if sys.platform == "win32":
                assert done.stdout.startswith("NOTICE OGR Slip3D 16 "), done.stdout

    def test_without_a_console(self):
        done = run(sys.executable, "-c", START % ("ogr3d_gui", True))
        assert done.returncode == 1 and (sys.platform != "win32" or "cannot start" in done.stdout), done
