# SPDX-License-Identifier: AGPL-3.0-or-later
# Copyright (C) 2026 Samuel Sáez López
"""0.0.1 (spec 001, T7; RF-13, RF-14): it is said if the shared repository has gone
on without this one, and if that cannot be known. Nothing fails because of it."""
from __future__ import annotations

from pathlib import Path

import _behind
import _pinned
from _folders import commit_all, git, tree

ROOT = Path(__file__).resolve().parents[1]


class TestBehind:
    def test_this_repository(self):
        said = _behind.note(_pinned.tag(ROOT), *_behind.tags(_pinned.SHARED))
        if said:
            print(f"      NOTE: {said}")

    def test_with_four_it_is_said_and_with_three_it_is_not(self):
        with tree({"a.txt": ""}) as root:
            commit_all(root)
            # by number, and not by letter; those that are not of a version do not count
            for name in ("v0.9.0", "v0.10.0", "v0.10.1", "v1.0.0", "v1.0.0-dev", "latest", "v0.8.0"):
                git(root, "tag", name)
            assert _behind.note("v0.9.0", *_behind.tags(str(root))) == ""
            git(root, "tag", "v1.1.0")
            said = _behind.note("v0.9.0", *_behind.tags(str(root)))
        assert said == "v0.9.0 is 4 tags behind the last one of the shared repository, v1.1.0"

    def test_a_tag_that_there_is_not(self):
        assert _behind.note("v0.1.0", []) == "the shared repository has no tag v0.1.0"

    def test_without_an_answer(self):
        with tree({"a.txt": ""}) as root:
            for address, seconds, why in ((str(root), 5, "does not appear to be a git repository"),
                                          ("https://example.invalid/a", 5, ""),
                                          ("https://example.invalid/a", 0.001, "it has not answered in 0.001 seconds")):
                found, reason = _behind.tags(address, seconds)
                assert found == [] and reason and why in reason, reason
                assert _behind.note("v0.1.0", found, reason).endswith(f"is not known: {reason}")
