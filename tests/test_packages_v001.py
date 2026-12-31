# SPDX-License-Identifier: AGPL-3.0-or-later
# Copyright (C) 2026 Samuel Sáez López
"""0.0.1 (spec 001, T1; RF-11, RF-19): the packages are those of this folder, and
say the same version as the engine."""
from __future__ import annotations

import sys
import tomllib
from importlib.util import find_spec
from pathlib import Path

import ogr_slip3d

ROOT = Path(__file__).resolve().parents[1]


class TestPackages:
    def test_the_python_of_the_suite(self):
        assert sys.version_info[:2] == (3, 14)

    def test_they_are_those_of_this_folder(self):
        for name, folder in (("ogr_slip3d", "app"), ("ogr_slip3d_engine", "engine")):
            assert Path(find_spec(name).origin).is_relative_to(ROOT / folder), name

    def test_one_version(self):
        written = tomllib.loads((ROOT / "engine" / "Cargo.toml").read_text(encoding="utf-8"))["package"]["version"]
        assert written.replace("-dev.", ".dev") == ogr_slip3d.__version__
        project = tomllib.loads((ROOT / "app" / "pyproject.toml").read_text(encoding="utf-8"))["project"]
        assert f"ogr-slip3d-engine=={ogr_slip3d.__version__}" in project["dependencies"]
