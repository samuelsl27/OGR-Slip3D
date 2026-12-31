# SPDX-License-Identifier: AGPL-3.0-or-later
# Copyright (C) 2026 Samuel Sáez López
"""0.0.1 (spec 001, T4; RF-9, RF-10): the shared repository is asked for by a tag,
the same one in Rust and in Python. A branch, a commit or a folder is told."""
from __future__ import annotations

from pathlib import Path

import _pinned
from _folders import tree

ROOT = Path(__file__).resolve().parents[1]
RUST, COMMON, PROGRAM = "engine/Cargo.toml", "common.txt", "app/pyproject.toml"
TAG = '{ git = "https://github.com/samuelsl27/OGR-Core3D", tag = "v3.0.0" }'
COMMIT = "0123456789012345678901234567890123456789"
GOOD = {
    RUST: (f"[dependencies]\nogr3d-base = {TAG}\nogr3d-terrain = {TAG}\npyo3 = '1'\n"
           f"[build-dependencies]\nogr3d-base = {TAG}\n"),
    COMMON: "# why\n" + "".join(f"{name} @ git+{_pinned.SHARED}@refs/tags/v3.0.0#subdirectory={folder}\n"
                                for name, folder in _pinned.PACKAGES.items()),
    PROGRAM: '[project]\ndependencies = ["numpy>=2", "ogr3d-core==3.0.0", "ogr3d-engine==3.0.0", "ogr3d-gui==3.0.0"]\n',
}


def _found(files: dict) -> list[str]:
    with tree({**GOOD, **files}) as root:
        return _pinned.wrong(root)


def _changed(file: str, old: str, new: str) -> str:
    """The only thing that is found with that change, once, in a good one."""
    assert old in GOOD[file], old
    found = _found({file: GOOD[file].replace(old, new, 1)})
    assert len(found) == 1, found
    return found[0]


class TestPinned:
    def test_this_repository(self):
        found = _pinned.wrong(ROOT)
        assert not found, "\n".join(found)

    def test_a_good_one(self):
        assert _found({}) == []

    def test_another_tag_in_one_of_the_files(self):
        for file, old, new, where in ((RUST, "v3.0.0", "v3.0.1", "ogr3d-base"),
                                      (COMMON, "v3.0.0", "v3.0.1", "ogr3d-core"),
                                      (PROGRAM, "gui==3.0.0", "gui==3.0.1", "ogr3d-gui")):
            said = _changed(file, old, new)
            assert said.endswith(f"more than one version: v3.0.1 in {file}: {where}; v3.0.0 in the others"), said

    def test_a_branch_a_commit_or_a_folder(self):
        for file, old, new, what in (
                (RUST, 'tag = "v3.0.0"', 'branch = "main"', "a branch, and not for a tag: main"),
                (RUST, 'tag = "v3.0.0"', f'rev = "{COMMIT}"', f"a commit, and not for a tag: {COMMIT}"),
                (RUST, TAG, '{ path = "../../shared/engine/base" }', "a folder, and not for a tag: ../../shared"),
                (COMMON, "refs/tags/v3.0.0", "main", "main, which can be a branch"),
                (COMMON, "refs/tags/v3.0.0", "refs/heads/v3.0.0", "refs/heads/v3.0.0, which can be a branch"),
                (COMMON, "refs/tags/v3.0.0", COMMIT, f"a commit, and not for a tag: {COMMIT}"),
                (COMMON, f"git+{_pinned.SHARED}@refs/tags/v3.0.0#subdirectory=core", "../shared/core",
                 "../shared/core, and not")):
            said = _changed(file, old, new)
            assert said.startswith(f"{file}: ogr3d-") and f"asks for {what}" in said, said

    def test_what_is_neither_one_thing_nor_the_other(self):
        for file, old, new, what in (
                (RUST, ', tag = "v3.0.0"', "", "there is none"), (RUST, "v3.0.0", "latest", "latest"),
                (RUST, TAG, '"3.0.0"', "does not come from"), (RUST, "samuelsl27", "somebody", "does not come from"),
                (COMMON, "samuelsl27", "somebody", "somebody"), (COMMON, "=core", "=gui", "its folder"),
                (COMMON, "v3.0.0", "latest", "refs/tags/latest"),
                (PROGRAM, "core==3.0.0", "core>=3.0.0", ">=3.0.0"), (PROGRAM, "core==3.0.0", "core", "any version"),
                (PROGRAM, "core==3.0.0", "core==3.0.*", "3.0.*"), (PROGRAM, '"ogr3d-core==3.0.0", ', "", "0 times")):
            said = _changed(file, old, new)
            assert said.startswith(f"{file}: ogr3d-") and what in said, said

    def test_one_more_and_one_less(self):
        less = "".join(line for line in GOOD[COMMON].splitlines(keepends=True) if "ogr3d-gui" not in line)
        assert _found({COMMON: less}) == ["common.txt: ogr3d-gui has to be there once, and is there 0 times"]
        assert _found({COMMON: GOOD[COMMON] + "ogr3d-more @ git+x\n"}) == [
            "common.txt: ogr3d-more is not a package of the shared repository"]

    def test_a_piece_with_another_name_or_changed_apart(self):
        named = GOOD[RUST] + f"[target.'cfg(windows)'.dependencies]\nother = {{ package = 'ogr3d-base', path = 'x' }}\n"
        assert _found({RUST: named}) == ["engine/Cargo.toml: other asks for a folder, and not for a tag: x"]
        patch = f"[patch.'{_pinned.SHARED}']\nogr3d-base = {{ path = 'x' }}\n"
        for file, text in ((RUST, GOOD[RUST] + patch), ("engine/.cargo/config.toml", patch),
                           (".cargo/config.toml", patch)):
            assert _found({file: text}) == [f"{file}: ogr3d-base is changed for another one with [patch]"]

    def test_the_versions_that_rust_keeps(self):
        lock = '[[package]]\nname = "ogr3d-base"\nversion = "3.0.0"\n'
        kept = f'source = "git+{_pinned.SHARED}?tag=v3.0.0#{COMMIT}"\n'
        assert _found({"engine/Cargo.lock": lock + kept}) == []
        assert _found({"engine/Cargo.lock": lock}) == ["engine/Cargo.lock: ogr3d-base is not that of a tag: a folder"]
        assert "more than one version" in _found({"engine/Cargo.lock": lock + kept.replace("v3.0.0", "v2.0.0")})[0]
