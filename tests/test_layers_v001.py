# SPDX-License-Identifier: AGPL-3.0-or-later
# Copyright (C) 2026 Samuel Sáez López
"""0.0.1 (spec 001, T8; RF-15, RF-16): the program uses no other program of the
suite, and of the shared repository only what is in its list, which travels with it."""
from __future__ import annotations

from pathlib import Path

import _layers
from _folders import tree
from ogr3d_core import promised

ROOT = Path(__file__).resolve().parents[1]
PYTHON = {"ogr3d_core.engines.check": "", "ogr3d_core.engines.Engine": "", "ogr3d_core.__version__": "",
          "ogr3d_core.checks.links.problems": "", "ogr3d_engine.version": ""}
RUST = {"ogr3d_base::Error": "", "ogr3d_terrain::Probe::rows": ""}
SHARED = 'git = "https://github.com/samuelsl27/OGR-Core3D"'


def _others(name: str, text: str) -> list[str]:
    with tree({name: text}) as root:
        return _layers.others(root)


def _not_promised(name: str, text: str) -> list[str]:
    with tree({name: text}) as root:
        return _layers.not_promised(root, PYTHON, RUST)


class TestOtherPrograms:
    def test_this_repository(self):
        found = _layers.others(ROOT)
        assert not found, "\n".join(found)

    def test_in_python_however_it_is_asked_for(self):
        for line, said in (("import ogr_slip2d", "it uses ogr_slip2d"),
                           ("import numpy, ogr_fem2d.api as api", "it uses ogr_fem2d.api"),
                           ("from ogr_fem3d_engine import pieces", "it uses ogr_fem3d_engine"),
                           ("def f(): import ogr_cli", "it uses ogr_cli"),
                           ("import_module('ogr_slip2d.lem')", "it uses ogr_slip2d.lem"),
                           ("import ogr_core", "it uses ogr_core")):
            assert _others("app/a.py", f"# one\n{line}\n") == [f"app/a.py:2: {said}"], line

    def test_what_can_be_used(self):
        good = ("from ogr_ui.i18n import tr\nimport ogr3d_gui, ogr_slip3d.engines, organs\nfrom . import x\n"
                "name = 'ogr_slip3d_'\n")
        assert _others("app/a.py", good) == []
        assert _others("tests/a.py", "from ogr_core.testing import runner\n") == []
        assert _others("tests/a.py", "import ogr_slip2d\n") == ["tests/a.py:1: it uses ogr_slip2d"]

    def test_in_what_is_installed(self):
        address = "@ git+https://github.com/samuelsl27"
        for line in ("ogr-slip2d", "OGR.Slip2D>=1", f"other {address}/OGR-FEM2D@refs/tags/v1.0.0", "ogr-core==0.2.39",
                     f"ogr-gui {address}/OGR-GUI@refs/tags/v0.2.11"):
            text = f'[project]\ndependencies = ["numpy", "ogr3d-core==1.0.0", "{line}"]\n'
            assert _others("app/pyproject.toml", text) == [f"app/pyproject.toml: it asks for {line}"], line
        # nor for the tests: it comes with the shared repository
        line = f"ogr-core {address}/OGR-Core@refs/tags/v0.2.39"
        for extra in ("test", "more"):
            text = f'[project.optional-dependencies]\n{extra} = ["numpy", "{line}"]\n'
            assert _others("app/pyproject.toml", text) == [f"app/pyproject.toml: it asks for {line}"], extra

    def test_in_rust(self):
        tables = ("dependencies", "build-dependencies", "target.'cfg(windows)'.dependencies", "workspace.dependencies")
        for line, why in (('ogr-fem2d-engine = "1"', "ogr-fem2d-engine, which is of another program"),
                          ('x = { package = "ogr-fem3d-mesh" }', "ogr-fem3d-mesh, which is of another program"),
                          ('one = { git = "https://github.com/samuelsl27/OGR-FEM2D" }', "one, which is of https://"),
                          ('one = { path = "../../OGR-FEM3D/engine" }', "one, which is outside this repository")):
            for table in tables:
                found = _others("engine/Cargo.toml", f"[{table}]\nnumpy = '1'\n{line}\n")
                assert len(found) == 1 and found[0].startswith(f"engine/Cargo.toml: it asks for {why}"), (line, found)
        good = (f'[dependencies]\nogr3d-base = {{ {SHARED}, tag = "v1" }}\n'
                'ogr-slip3d-equilibrium = { path = "equilibrium" }\n')
        assert _others("engine/Cargo.toml", good) == []


class TestPromised:
    def test_this_repository(self):
        found = _layers.not_promised(ROOT, *promised.load())
        assert not found, "\n".join(found)

    def test_what_is_promised(self):
        for text in ("import ogr3d_core\nprint(ogr3d_core.__version__, ogr3d_core.__file__)",
                     "from ogr3d_core import engines as e, __version__\ne.check(e.Engine('a', 'b', 'c')).found.upper()",
                     "from ogr3d_core.checks import links\nlinks.problems(1)",
                     "import ogr3d_core.engines\nogr3d_core.engines.check",
                     "import ogr3d_engine as one\ngetattr(one, 'version')", "x = 'ogr3d_core.engines.check'"):
            assert _not_promised("app/a.py", text) == [], text

    def test_what_is_not_in_python(self):
        engines = "from ogr3d_core import engines\n"
        for text, said in (
                ("from ogr3d_core import versions", "1: ogr3d_core.versions"),
                ("from ogr3d_core.checks.files import repository_files", "1: ogr3d_core.checks.files"),
                ("import ogr3d_core.stamp", "1: ogr3d_core.stamp"),
                ("from ogr3d_core.engines import *", "1: ogr3d_core.engines.*"),
                (engines + "\nengines.stamp.of(1)", "3: ogr3d_core.engines.stamp"),
                ("import ogr3d_engine as one\none._native.version()", "2: ogr3d_engine._native"),
                ("import ogr3d_core.engines\nogr3d_core.engines._PIECES", "2: ogr3d_core.engines._PIECES"),
                (engines + "getattr(engines, '_stamps')", "2: ogr3d_core.engines._stamps"),
                ("import_module('ogr3d_core.stamp')", "1: ogr3d_core.stamp"),
                ("patch('ogr3d_core.engines._rust')", "1: ogr3d_core.engines._rust")):
            assert _not_promised("app/a.py", text + "\n") == [f"app/a.py:{said} is not promised"], text

    def test_what_is_not_in_rust(self):
        for name, count in (("ogr3d-terrain", 0), ("ogr3d-cli", 1), ("ogr3d-promised", 1)):
            found = _not_promised("engine/Cargo.toml", f'[dependencies]\n{name} = {{ {SHARED}, tag = "v1" }}\n')
            assert found == [f"engine/Cargo.toml: {name} is not promised"] * count
