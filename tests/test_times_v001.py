# SPDX-License-Identifier: AGPL-3.0-or-later
# Copyright (C) 2026 Samuel Sáez López
"""0.0.1 (spec 001, T12): how long the program takes to open, with its two engines
loaded, in the computer of reference. It runs alone, after the rest, and not in
GitHub, whose machines are others."""
from __future__ import annotations

import os
import statistics
import sys
from functools import cache
from pathlib import Path

import pytest
from _engine import engine, wrong
from ogr3d_core.engines import SHARED
from ogr3d_gui import testing
from ogr_slip3d.engines import OWN

ROOT = Path(__file__).resolve().parents[1]
#: The runner gives these tests a turn of their own, with nothing else running.
SERIAL_LANE = True
#: Seconds.
LIMIT = 2.0


@cache
def _times() -> list[float]:
    """All but the first, which finds nothing in memory."""
    taken = [testing.seconds_to_open([sys.executable, str(ROOT / "app" / "open.py")]) for _ in range(6)]
    print(f"      to open: {', '.join(f'{one:.2f}' for one in taken)} s")
    return taken[1:]


def _within(limit: float) -> bool:
    return statistics.median(_times()) <= limit


class TestTime:
    def test_to_open(self):
        if os.environ.get("GITHUB_ACTIONS"):
            pytest.skip("the times are measured in the computer of reference, and not in GitHub")
        # with one that does not load it would be another time
        assert engine() and not wrong(SHARED) and not wrong(OWN), (wrong(SHARED), wrong(OWN))
        assert _within(LIMIT), _times()
        assert not _within(0.01)  # it can fail
