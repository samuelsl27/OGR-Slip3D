# SPDX-License-Identifier: AGPL-3.0-or-later
# Copyright (C) 2026 Samuel Sáez López
"""The engine of this repository and the folder of the shared one, for the tests that
need them. Without them they say that they were not done."""
from __future__ import annotations

import atexit
import shutil
import tempfile
from functools import cache
from pathlib import Path

import _pinned
import pytest
from _folders import git
from ogr3d_core import engines

ROOT = Path(__file__).resolve().parents[1]


def engine():
    """The engine as Python sees it."""
    if not list((ROOT / "engine" / "ogr_slip3d_engine").glob("_native.*")):
        pytest.skip("the engine is not compiled: AGENTS.md says how")
    import ogr_slip3d_engine

    return ogr_slip3d_engine


def wrong(one: engines.Engine) -> str:
    """What is wrong with an engine, with the versions, and what to do; empty if it
    is the one expected."""
    said = engines.check(one)
    if said.problem is None:
        return ""
    versions = f"expected {said.expected}, found {said.found or 'none'}"
    if said.expected == said.found:
        versions = f"version {said.found}"
    detail = f" ({said.detail})" if said.detail else ""
    to_do = ("compile it again: AGENTS.md says how" if said.folder
             else "install it again, with the versions of common.txt")
    return f"{one.name}: {said.problem.value}: {versions}{detail}. What to do: {to_do}"


@cache
def shared_folder() -> Path:
    """The folder of the shared repository: the one linked, or else a copy of the tag
    that is asked for, out of the one beside this, which may have gone on since."""
    folder, wanted = engines.linked(), _pinned.tag(ROOT)
    beside = ROOT.parent / "OGR-Core3D"
    if folder is None and not (beside / ".git").exists():
        pytest.skip("the folder of the shared repository is not beside this one")
    if shutil.which("cargo") is None:
        pytest.skip("there is no Rust in this computer, or it is not in the path")
    if folder is not None:
        return folder
    if not git(beside, "tag", "--list", wanted):
        pytest.skip(f"the folder of the shared repository has no tag {wanted}: git fetch --tags brings it")
    held = tempfile.TemporaryDirectory(prefix="ogr_slip3d_")
    atexit.register(held.cleanup)
    copy = Path(held.name).resolve() / "OGR-Core3D"
    git(beside, "-c", "advice.detachedHead=false", "clone", "-q", "--branch", wanted, beside, copy)
    return copy
