# SPDX-License-Identifier: AGPL-3.0-or-later
# Copyright (C) 2026 Samuel Sáez López
"""Folders for the tests: the files of this repository, small ones that are thrown
away, and running something in them."""
from __future__ import annotations

import os
import subprocess
import tempfile
from collections.abc import Iterator
from contextlib import contextmanager
from pathlib import Path

import numpy

#: Where the libraries of this Python are.
LIBRARIES = Path(numpy.__file__).resolve().parents[1]
#: Folders with nothing that somebody has written.
_SKIPPED = {".git", ".venv", ".linked", "target", "build", "dist", "__pycache__"}


def files(root: Path, *endings: str) -> list[Path]:
    """The files in ``root``: all of them, or those with one of those endings."""
    found = []
    for folder, folders, names in os.walk(root):
        folders[:] = [name for name in folders if name not in _SKIPPED and not name.endswith(".egg-info")]
        found += [Path(folder, name) for name in names if not endings or name.endswith(endings)]
    return sorted(found)


@contextmanager
def tree(written: dict[str, str]) -> Iterator[Path]:
    """A folder with those files, ``{path: text}``, deleted at the end."""
    with tempfile.TemporaryDirectory(prefix="ogr_slip3d_") as folder:
        for name, text in written.items():
            path = Path(folder, name)
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8", newline="\n")
        yield Path(folder).resolve()


def run(*order: object, env: dict[str, str] | None = None, **how: object) -> subprocess.CompletedProcess:
    """Run it as a person would: without the settings of this run."""
    ours = {name: value for name, value in os.environ.items() if not name.startswith(("PYTHON", "OGR"))}
    return subprocess.run([str(part) for part in order], capture_output=True, encoding="utf-8", errors="replace",
                          stdin=subprocess.DEVNULL, env={**ours, "PYTHONUTF8": "1", **(env or {})}, **how)


def git(root: Path, *order: str) -> str:
    """Run git in ``root``, with a made-up author and none of the settings of the user."""
    nobody = {f"GIT_{role}_{what}": value for role in ("AUTHOR", "COMMITTER")
              for what, value in (("NAME", "Nobody"), ("EMAIL", "nobody@users.noreply.github.com"))}
    done = run("git", "-C", root, *order, env={"GIT_CONFIG_GLOBAL": os.devnull, "GIT_CONFIG_NOSYSTEM": "1", **nobody})
    assert done.returncode == 0, done.stderr
    return done.stdout


def commit_all(root: Path) -> None:
    """Make ``root`` a repository with everything in it."""
    git(root, "init", "-q", "--template=")
    git(root, "add", "-A")
    git(root, "commit", "-q", "-m", "first")
