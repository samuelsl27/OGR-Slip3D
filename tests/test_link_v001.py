# SPDX-License-Identifier: AGPL-3.0-or-later
# Copyright (C) 2026 Samuel Sáez López
"""0.0.1 (spec 001, T5 and T6; RF-6, RF-11, RF-12, RF-22): this repository linked
with the folder of the shared one, and released, seen from here.

With a copy of each one, so that the shared code can be changed after the engine
has been compiled. The packages of the tag are made up: it may not exist yet, and
if anything looked for it, the test would fail."""
from __future__ import annotations

import io
import os
import shutil
import sys
import tempfile
import zipfile
from pathlib import Path

from _engine import shared_folder
from _folders import LIBRARIES, commit_all, git, run
from ogr3d_core import __version__ as version

ROOT = Path(__file__).resolve().parents[1]
PACKAGES = ("ogr3d_core", "ogr3d_engine", "ogr3d_gui")
#: The tests of a copy use the libraries of this Python, after its own.
RUN = """import runpy, sys
sys.path.append({libraries!r})
sys.argv = ["_runner.py", *{names!r}]
runpy.run_path("tests/_runner.py", run_name="__main__")
"""


def _copy(repository: Path, to: Path, *compiled: Path) -> Path:
    """What git keeps, or would keep, of ``repository``, and what is ``compiled``."""
    names = git(repository, "ls-files", "-z", "--cached", "--others", "--exclude-standard").split("\0")
    for path in (*(repository / name for name in names if name), *compiled):
        if path.is_file():
            target = to / path.relative_to(repository)
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(path, target)
    return to


def _tagged(folder: Path) -> str:
    """Packages like those of a tag, already made, and the common.txt that asks for them."""
    lines = []
    for name in PACKAGES:
        held, info = io.BytesIO(), f"{name}-9.0.0.dist-info"
        with zipfile.ZipFile(held, "w") as wheel:
            wheel.writestr(f"{name}/__init__.py", "")
            wheel.writestr(f"{info}/METADATA", f"Metadata-Version: 2.1\nName: {name}\nVersion: 9.0.0\n")
            wheel.writestr(f"{info}/WHEEL", "Wheel-Version: 1.0\nRoot-Is-Purelib: true\nTag: py3-none-any\n")
            wheel.writestr(f"{info}/RECORD", "")
        path = folder / f"{name}-9.0.0-py3-none-any.whl"
        path.write_bytes(held.getvalue())
        lines.append(f"{name.replace('_', '-')} @ {path.as_uri()}\n")
    return "".join(lines)


def _seen(root: Path) -> set:
    """Everything in the folder of the program, and the packages in its Python. What
    Python keeps of the code that has run is not of the link."""
    inside = {path for path in root.rglob("*") if not {".git", ".venv"} & set(path.relative_to(root).parts)}
    inside |= set((root / ".venv").rglob("*ogr3d*"))
    return {path for path in inside if "__pycache__" not in path.parts}


class TestLinked:
    def test_linked_stale_and_released(self):
        real = shared_folder()
        with tempfile.TemporaryDirectory(prefix="ogr_slip3d_") as folder:
            here = Path(folder).resolve()
            shared = _copy(real, here / "OGR-Core3D", *(real / "engine/python/ogr3d_engine").glob("_native.*"))
            program = _copy(ROOT, here / "OGR-Slip3D")
            (program / "common.txt").write_text(_tagged(here), encoding="utf-8")
            commit_all(program)
            run(sys.executable, "-m", "venv", "--without-pip", program / ".venv")
            python = program / ".venv" / ("Scripts/python.exe" if os.name == "nt" else "bin/python")
            done = run(sys.executable, "-m", "pip", "--python", python, "install", "--no-index", "--no-deps",
                        "-r", program / "common.txt")
            assert done.returncode == 0, done.stdout + done.stderr
            before = _seen(program)

            def link(*more: str) -> None:
                # less careful compiling, to finish sooner
                quick = {"CARGO_PROFILE_RELEASE_OPT_LEVEL": "0", "CARGO_PROFILE_RELEASE_LTO": "off"}
                done = run(sys.executable, shared / "tools" / "link.py", program, *more, env=quick)
                assert done.returncode == 0, done.stdout + done.stderr

            def tests(*names: str) -> str:
                done = run(python, "-c", RUN.format(libraries=str(LIBRARIES), names=names), cwd=program,
                           env={"TEMP": folder, "TMP": folder, "TMPDIR": folder})
                return done.stdout + done.stderr

            link()
            assert git(program, "status", "--porcelain") == ""
            said = tests("packages", "current")
            assert "Failed: 0" in said and "the shared repository is linked" in said, said

            # the shared code changes, and its number does not
            code = shared / "engine" / "terrain" / "src" / "lib.rs"
            text = code.read_text(encoding="utf-8")
            code.write_text(text + "// changed\n", encoding="utf-8", newline="\n")
            said = tests("-k", "these_ones", "current")
            assert "Slip3D engine: its code has changed since it was compiled" in said, said
            assert "(ogr3d-terrain). What to do: compile it again" in said, said
            code.write_text(text, encoding="utf-8", newline="\n")

            # the shared repository goes on to another version
            code = shared / "core" / "ogr3d_core" / "__init__.py"
            text = code.read_text(encoding="utf-8")
            assert version in text
            code.write_text(text.replace(version, "8.0.0"), encoding="utf-8", newline="\n")
            said = tests("-k", "these_ones", "current")
            assert "Slip3D engine: it was compiled with another version of the shared code" in said, said
            assert f"expected 8.0.0, found {version} (ogr3d-base). What to do: compile it again" in said, said

            link("--undo")
            assert _seen(program) == before, _seen(program) ^ before
            assert git(program, "status", "--porcelain") == ""
