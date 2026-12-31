# SPDX-License-Identifier: AGPL-3.0-or-later
# Copyright (C) 2026 Samuel Sáez López
"""Open OGR Slip3D from this folder, without installing it:

    python app/open.py
"""
import runpy
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

if __name__ == "__main__":
    sys.path[:0] = [str(ROOT / folder) for folder in ("app", "engine")]
    runpy.run_module("ogr_slip3d", run_name="__main__")
