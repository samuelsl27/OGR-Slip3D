# SPDX-License-Identifier: AGPL-3.0-or-later
# Copyright (C) 2026 Samuel Sáez López
"""What OGR Slip3D says of itself to the shared window."""
from __future__ import annotations

from ogr3d_gui.app import Program

from . import __version__
from .engines import OWN
from .spanish import ES

PROGRAM = Program("OGR Slip3D", __version__, (OWN,), ES, "OGR Slip3D")
