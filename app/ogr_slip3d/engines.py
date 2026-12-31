# SPDX-License-Identifier: AGPL-3.0-or-later
# Copyright (C) 2026 Samuel Sáez López
"""The engine of OGR Slip3D. The window looks at it, and at that of the shared
repository, when it opens."""
from __future__ import annotations

from ogr3d_core.engines import Engine

from . import __version__

#: Its own, which has the same version as the program.
OWN = Engine("Slip3D engine", "ogr_slip3d_engine", __version__)
