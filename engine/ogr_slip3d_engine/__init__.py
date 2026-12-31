# SPDX-License-Identifier: AGPL-3.0-or-later
# Copyright (C) 2026 Samuel Sáez López
"""The engine of OGR Slip3D, compiled from Rust.

It has pieces of the shared repository inside, compiled with it, and is another
engine than ``ogr3d_engine``. What a caller gives wrong is a ``ValueError`` that
says what and where, counting from 1.
"""
from __future__ import annotations

from collections.abc import Sequence
from typing import TYPE_CHECKING

import ogr_slip3d_engine._native as _native  # not "from .": without it, Python would not say what is missing

if TYPE_CHECKING:
    import numpy

__all__ = ["pieces", "probe_table", "version"]


def version() -> str:
    """The version of the engine, as Rust writes it."""
    return _native.version()


def pieces() -> tuple[tuple[str, str, str], ...]:
    """The name, the version and the stamp of each piece it was compiled from. Those
    of the shared repository say with which version of it."""
    return tuple(_native.pieces())


def probe_table(table: numpy.ndarray | Sequence[Sequence[float]]) -> tuple[int, tuple[float, ...]]:
    """How many rows ``table`` has, and the sum of each of its columns, without units:
    the same as ``ogr3d_engine.probe_table``, bit by bit, and with the same errors. It
    is here to see the two engines together, until there is a real operation."""
    rows, sums = _native.probe_table(table)
    return rows, tuple(sums)
