# SPDX-License-Identifier: AGPL-3.0-or-later
# Copyright (C) 2026 Samuel Sáez López
"""The tests of OGR Slip3D, with the runner of the suite
(``ogr_core.testing.runner``) and what the shared repository offers for it.

    python tests/_runner.py              # everything
    python tests/_runner.py engine       # the files whose name contains it
    python tests/_runner.py -k both      # the tests whose name contains it
    python tests/_runner.py --jobs 4     # in four processes

The engine has to be compiled before, and again when its code changes, or that of
the shared repository while it is linked. A test says so.

Each run ends saying whether it is good to publish, and why not. With the shared
repository linked it never is.
"""
from __future__ import annotations

import re
import sys
import tomllib
from importlib import metadata
from pathlib import Path

_TESTS = Path(__file__).resolve().parent
_ROOT = _TESTS.parent
# This tree first, before an installed copy can answer for it.
sys.path[:0] = [str(_ROOT / folder) for folder in ("app", "engine")]

from ogr3d_core import engines  # noqa: E402
from ogr3d_core.checks import verdict  # noqa: E402
from ogr3d_gui import testing  # noqa: E402

#: The packages this repository contains, and the one it takes its runner from.
OWN = ("ogr_slip3d", "ogr_slip3d_engine")
SHARED = ("ogr_core",)
#: The name this repository's durations are kept under on the machine.
LABEL = "ogr-slip3d"


def pinned() -> dict:
    """``{"ogr_core": version}``, from the tag that the shared repository asks for.
    Linked, its package does not say what it needs, and the file it is made from does."""
    shared = engines.linked()
    if shared:
        data = tomllib.loads((shared / "core" / "pyproject.toml").read_text(encoding="utf-8"))
        asked = data["project"]["dependencies"]
    else:
        asked = metadata.requires("ogr3d-core") or []
    for wanted in asked:
        found = re.fullmatch(r"ogr-core @ git\+https://\S+@refs/tags/v(\d+\.\d+\.\d+)", wanted)
        if found:
            return {"ogr_core": found.group(1)}
    return {}


if __name__ == "__main__":
    if not pinned():
        print("The shared repository does not ask for ogr-core by a tag: there is nothing to "
              "check the one that is installed against.")
        sys.exit(2)
    sys.exit(verdict.cli(_TESTS, own=OWN, shared=SHARED, pinned=pinned(), label=LABEL, **testing.config()))
