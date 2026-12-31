# SPDX-License-Identifier: AGPL-3.0-or-later
# Copyright (C) 2026 Samuel Sáez López
"""0.0.1 (spec 001, T13; RF-7): it is installed and starts where there is no Rust,
in a folder with spaces and accents, with the packages already compiled, and those of
the shared repository are taken from their folder and never from the internet."""
from __future__ import annotations

import atexit
import os
import shutil
import subprocess
import sys
import tempfile
import threading
from collections.abc import Iterator
from contextlib import contextmanager
from functools import cache
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from unittest import mock

import ogr_slip3d
from _engine import shared_folder
from _folders import LIBRARIES, files, run
from ogr3d_core import __version__ as shared
from ogr3d_gui import testing

ROOT = Path(__file__).resolve().parents[1]
OURS = ("ogr3d-core", "ogr3d-engine", "ogr3d-gui", "ogr-slip3d-engine", "ogr-slip3d")
#: Nothing in the path: there is no Rust.
BARE = {"PATH": str(ROOT / "spec")}


def _folder(name: str) -> Path:
    folder = Path(tempfile.mkdtemp(prefix="ogr_slip3d_"))
    atexit.register(shutil.rmtree, folder, ignore_errors=True)
    return folder / name


def _done(done: subprocess.CompletedProcess) -> None:
    assert done.returncode == 0, done.stdout + done.stderr


@cache
def _packages() -> Path:
    """The packages of the shared repository, made by it, and those of this one."""
    tool = shared_folder() / "tools" / "packages.py"
    made, copy = _folder("packages"), _folder("copy")
    _done(run(sys.executable, tool, made))
    for path in files(ROOT):  # what is written, to leave nothing made among it
        if path.is_relative_to(ROOT / "app") or path.is_relative_to(ROOT / "engine"):
            if path.suffix not in (".pyd", ".so", ".pdb"):
                to = copy / path.relative_to(ROOT)
                to.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(path, to)
    linked = ROOT / ".linked"
    where = (["--config", linked / "config.toml", "--target-dir", linked / "target"] if linked.is_dir()
             else ["--target-dir", ROOT / "engine" / "target"])
    _done(run(sys.executable, "-m", "maturin", "build", "--release", "--interpreter", sys.executable,
              "--manifest-path", copy / "engine" / "Cargo.toml", "--out", made, *where,
              env={"PYO3_PYTHON": sys.executable}))
    _done(run(sys.executable, "-m", "pip", "wheel", "--quiet", "--disable-pip-version-check", "--no-deps",
              "--wheel-dir", made, copy / "app"))
    return made


def _pip(python: Path, folder: Path, *what: str,
         store: str = "", only_the_folder: bool = True) -> subprocess.CompletedProcess:
    """Install only from ``folder``, as the instructions say. ``store`` is where pip
    would look, in place of the public one."""
    only = ["--no-index"] if only_the_folder else []
    where = {"PIP_INDEX_URL": store} if store else {}
    return run(sys.executable, "-m", "pip", "--python", python, "--disable-pip-version-check", "install",
               *only, "--no-deps", "--find-links", folder, *what, env={**BARE, **where})


def _empty(name: str) -> Path:
    """A Python with nothing."""
    folder = _folder(name)
    _done(run(sys.executable, "-m", "venv", "--without-pip", folder))
    return folder / ("Scripts/python.exe" if os.name == "nt" else "bin/python")


@cache
def _installed() -> tuple[Path, subprocess.CompletedProcess]:
    """Where it has been installed, and what pip said. The libraries, which come from
    the internet, are used from this Python, after what is installed."""
    python = _empty("Programas de año ñ")
    done = _pip(python, _packages(), *OURS)
    site = run(python, "-c", "import sysconfig; print(sysconfig.get_path('purelib'))").stdout.strip()
    Path(site, "libraries.pth").write_text(f"{LIBRARIES}\n", encoding="utf-8")
    return python, done


class TestInstalled:
    def test_without_rust_in_sight(self):
        assert shutil.which("cargo", path=BARE["PATH"]) is None
        _, done = _installed()
        _done(done)
        assert "Successfully installed" in done.stdout and "Building" not in done.stdout, done.stdout

    def test_it_uses_what_was_installed_and_the_two_engines_agree(self):
        python, _ = _installed()
        code = ("import ogr_slip3d, ogr3d_core, ogr3d_gui, ogr3d_engine as a, ogr_slip3d_engine as b; "
                "from ogr3d_core import engines; from ogr_slip3d.engines import OWN; "
                "print(ogr_slip3d.__version__, ogr3d_core.__version__, engines.linked()); "
                "print(engines.check(engines.SHARED).problem, engines.check(OWN).problem); "
                "print(a.probe_table([[1.0, 2.5], [3.0, -1.0]]) == b.probe_table([[1.0, 2.5], [3.0, -1.0]])); "
                "print(*(one.__file__ for one in (ogr_slip3d, ogr3d_core, ogr3d_gui, a, b)), sep='\\n')")
        done = run(python, "-c", code, env=BARE, cwd=python.parent)
        _done(done)
        versions, problems, same, *where = done.stdout.splitlines()
        assert versions == f"{ogr_slip3d.__version__} {shared} None" and problems == "None None" and same == "True"
        assert len(where) == 5 and all("Programas de año ñ" in one for one in where), where

    def test_the_program_opens(self):
        python, _ = _installed()
        program = python.with_name("ogr-slip3d.exe" if os.name == "nt" else "ogr-slip3d")
        with mock.patch.dict(os.environ, BARE):
            assert testing.seconds_to_open([str(program)]) > 0


@contextmanager
def _store() -> Iterator[tuple[str, list[str]]]:
    """A store of packages with nothing in it: its address, and what it is asked for."""
    asked = []

    class Store(BaseHTTPRequestHandler):
        def do_GET(self) -> None:  # noqa: N802 (the name that Python gives it)
            asked.append(self.path)
            self.send_error(404)

        def log_message(self, *_: object) -> None:
            pass

    with ThreadingHTTPServer(("127.0.0.1", 0), Store) as server:
        threading.Thread(target=server.serve_forever, daemon=True).start()
        try:
            yield f"http://127.0.0.1:{server.server_port}/simple", asked
        finally:
            server.shutdown()


class TestOnlyFromTheFolder:
    def test_what_is_not_in_the_folder_is_not_looked_for_in_the_store(self):
        python, empty = _empty("other"), _folder("nothing")
        empty.mkdir()
        with _store() as (address, asked):
            done = _pip(python, empty, "ogr3d-gui", store=address)
            assert done.returncode != 0 and "No matching distribution found for ogr3d-gui" in done.stderr, done
            assert asked == []
            # and without that part of the order, it would be
            _pip(python, empty, "ogr3d-gui", store=address, only_the_folder=False)
            assert asked == ["/simple/ogr3d-gui/"]
