# SPDX-License-Identifier: AGPL-3.0-or-later
# Copyright (C) 2026 Samuel Sáez López
"""0.0.1 (spec 001, T15): inside the engine there are no more libraries of others than
those that OGR Core3D names, because THIRD_PARTY.md sends to its list. If the engine
needs one more, it has to be named here."""
from __future__ import annotations

import re
from pathlib import Path

from _engine import shared_folder
from _folders import run

ROOT = Path(__file__).resolve().parents[1]
#: For which it is compiled: in others there would be more.
SYSTEMS = ("x86_64-pc-windows-msvc", "x86_64-unknown-linux-gnu", "aarch64-apple-darwin")


def _inside() -> set[str]:
    """What is inside the engine and is not of OGR, as Rust says it."""
    linked = ROOT / ".linked" / "config.toml"
    done = run("cargo", "tree", *(["--config", linked] if linked.is_file() else []),
               *(part for one in SYSTEMS for part in ("--target", one)),
               "--edges", "normal,no-proc-macro", "--prefix", "none", "--no-dedupe", cwd=ROOT / "engine")
    assert done.returncode == 0, done.stderr
    names = set(re.findall(r"^(\S+) v", done.stdout, re.MULTILINE))
    return {name for name in names if not name.startswith(("ogr3d-", "ogr-slip3d-"))}


def _not_named(notices: str) -> list[str]:
    table = notices.partition("## Inside what is compiled\n")[2].partition("\n## ")[0]
    inside = _inside()
    assert len(inside) > 5, inside
    return sorted(inside - set(re.findall(r"^\| \[([\w-]+)\]\(", table, re.MULTILINE)))


class TestThirdParty:
    def test_all_are_in_the_list_of_the_shared_repository(self):
        assert _not_named((shared_folder() / "THIRD_PARTY.md").read_text(encoding="utf-8")) == []

    def test_one_that_is_not(self):
        notices = (shared_folder() / "THIRD_PARTY.md").read_text(encoding="utf-8")
        assert _not_named(notices.replace("| [ndarray](", "| [another](")) == ["ndarray"]
