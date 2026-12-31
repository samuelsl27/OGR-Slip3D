# SPDX-License-Identifier: AGPL-3.0-or-later
# Copyright (C) 2026 Samuel Sáez López
"""Open OGR Slip3D: ``python -m ogr_slip3d``, or the program ``ogr-slip3d`` that is
installed with it."""
from __future__ import annotations

import sys

#: Both languages: which one is chosen is only known with what is missing.
_MISSING = """OGR Slip3D cannot start: a part of it is missing or cannot be loaded.
Install the program again.

OGR Slip3D no puede arrancar: le falta una parte, o no se puede cargar.
Vuelve a instalar el programa.

{error}"""


def main() -> int:
    """Open the window and wait until it is closed. What it gives is for ``sys.exit``."""
    try:
        from ogr3d_gui.app import run

        from .program import PROGRAM
    except ImportError as error:
        _say(_MISSING.format(error=error))
        return 1
    return run(PROGRAM)


def _say(text: str) -> None:
    """Without a window of its own: that comes with what is missing. After a double
    click there is no console either, and Windows shows it."""
    if sys.stderr is not None:
        print(text, file=sys.stderr)
    if sys.platform == "win32":
        import ctypes

        ctypes.windll.user32.MessageBoxW(None, text, "OGR Slip3D", 0x10)  # MB_ICONERROR


if __name__ == "__main__":
    sys.exit(main())
