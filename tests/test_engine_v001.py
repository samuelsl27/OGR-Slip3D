# SPDX-License-Identifier: AGPL-3.0-or-later
# Copyright (C) 2026 Samuel Sáez López
"""0.0.1 (spec 001, T2; RF-2, RF-5): the engine of this repository does the
operation of proof, and says what it was compiled from."""
from __future__ import annotations

import re
from importlib.util import find_spec

import numpy as np
import ogr_slip3d
from _engine import engine
from ogr3d_core import __version__ as shared


class TestEngine:
    def test_the_exact_sum(self):
        """1 + 2 + ... + n is n (n + 1) / 2: exact, because no sum goes over 2^53."""
        for n in (1, 2, 1000, 1_000_000):
            table = np.column_stack([np.arange(1.0, n + 1), np.full(n, -0.5)])
            assert engine().probe_table(table) == (n, (n * (n + 1) / 2, -n / 2)), n

    def test_what_it_was_compiled_from(self):
        ours, *others = sorted(engine().pieces())
        assert ours[:2] == ("ogr-slip3d-engine", engine().version())
        assert engine().version().replace("-dev.", ".dev") == ogr_slip3d.__version__
        assert [name for name, _, _ in others] == ["ogr3d-base", "ogr3d-door", "ogr3d-terrain"]
        for name, version, stamp in others:
            assert version.replace("-dev.", ".dev") == shared, name
            assert re.fullmatch("[0-9a-f]{16}", stamp), name

    def test_it_is_not_the_shared_engine(self):
        own, other = (find_spec(f"{name}._native").origin for name in ("ogr_slip3d_engine", "ogr3d_engine"))
        assert engine() and own != other
