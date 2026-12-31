# SPDX-License-Identifier: AGPL-3.0-or-later
# Copyright (C) 2026 Samuel Sáez López
"""0.0.1 (spec 001, T6; RF-6, RF-22): the engines are those of the code that there
is. One compiled with another version of the shared repository, and one compiled
from other code with the same number, are told apart. With the real engine, which
is made to answer something else; ``test_link`` does it with one that is stale."""
from __future__ import annotations

from unittest import mock

from _engine import ROOT, engine, wrong
from ogr3d_core import __version__ as shared
from ogr3d_core import engines as common
from ogr_slip3d.engines import OWN


def _answering(piece: str, version: str | None = None, stamp: str | None = None) -> str:
    """What is said of the engine if one of its pieces were another."""
    pieces = [(name, version or its, stamp or code) if name == piece else (name, its, code)
              for name, its, code in engine().pieces()]
    assert pieces != list(engine().pieces())
    with mock.patch.object(engine(), "pieces", lambda: tuple(pieces)):
        return wrong(OWN)


class TestCurrent:
    def test_these_ones(self):
        assert engine()
        found = [said for said in map(wrong, (common.SHARED, OWN)) if said]
        assert not found, "\n".join(found)

    def test_with_another_version_of_the_shared_code(self):
        said = _answering("ogr3d-terrain", version="0.0.9-dev.0")
        assert "compiled with another version of the shared code" in said, said
        assert f"expected {shared}, found 0.0.9.dev0 (ogr3d-terrain)" in said and "compile it again" in said, said

    def test_from_other_code_with_the_same_number(self):
        for piece in ("ogr3d-base", "ogr3d-door", "ogr3d-terrain", "ogr-slip3d-engine"):
            said = _answering(piece, stamp="0" * 16)
            assert "its code has changed since it was compiled" in said, said
            assert f"({piece})" in said and "compile it again" in said, said

    def test_of_another_version_of_the_program(self):
        assert engine()
        said = wrong(OWN._replace(version="0.0.2"))
        assert "it is of another version: expected 0.0.2, found" in said, said

    def test_the_folder_where_it_is_compiled(self):
        assert engine() and common.check(OWN).folder == ROOT / "engine"
