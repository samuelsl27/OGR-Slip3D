# SPDX-License-Identifier: AGPL-3.0-or-later
# Copyright (C) 2026 Samuel Sáez López
"""0.0.1 (spec 001, T9; RF-17, RF-23): what the shared repository checks about each
one, asked to it and not copied; and the documents link to the version of it that
is asked for."""
from __future__ import annotations

from pathlib import Path

import _pinned
import pytest
from _folders import commit_all, git, tree
from ogr3d_core.checks import history, licence, links, names, public, qt

ROOT = Path(__file__).resolve().parents[1]
#: Written in two parts, so that this file is not one that has them.
SOMEONE, CHARTS = "someone" + "@example.org", "PySide" + "6.QtCharts"


def _said(check, written: dict[str, str]) -> list[str]:
    with tree(written) as root:
        return check.problems(root)


class TestShared:
    def test_this_repository(self):
        found = [f"{check.__name__.rpartition('.')[2]}: {line}" for check in (licence, links, public, qt)
                 for line in check.problems(ROOT)]
        assert not found, "\n".join(found)

    def test_its_history(self):
        reason = history.missing(ROOT)
        if reason:
            pytest.skip(reason)
        found = history.problems(ROOT)
        assert not found, "\n".join(found)

    def test_nothing_was_left_without_being_looked_at(self):
        warned = public.warnings(ROOT) + ([] if history.missing(ROOT) else history.warnings(ROOT))
        if warned:
            pytest.skip("; ".join(warned))

    def test_each_one_finds_what_it_looks_for(self):
        for check, name, text, said in ((licence, "app/a.py", "x = 1\n", "app/a.py"),
                                        (links, "a.md", "[one](two.md)\n", "a.md:1: broken link: two.md"),
                                        (public, "a.md", f"to {SOMEONE}\n", "a.md:1: "),
                                        (public, "a.md", names.sample(), "a.md:1: forbidden name"),
                                        (qt, "app/a.py", f"import {CHARTS}\n", "app/a.py:1: QtCharts")):
            found = _said(check, {name: text})
            assert len(found) == 1 and said in found[0], (check.__name__, found)

    def test_what_was_deleted_is_found_in_the_history(self):
        with tree({"a.md": f"to {SOMEONE}\n"}) as root:
            commit_all(root)
            git(root, "rm", "-q", "a.md")
            git(root, "commit", "-q", "-m", "clean")
            found = history.problems(root)
        assert len(found) == 1 and "a.md:1" in found[0], found


class TestLinks:
    def test_this_repository(self):
        found = _pinned.links(ROOT)
        assert not found, "\n".join(found)

    def test_to_another_version(self):
        common = (ROOT / "common.txt").read_text(encoding="utf-8")
        tag = _pinned.tag(ROOT)
        for link, version in ((f"{_pinned.SHARED}/blob/main/AGENTS.md", "main"),
                              (f"{_pinned.SHARED}/tree/v9.9.9", "v9.9.9"),
                              (f"{_pinned.SHARED}/blob/refs/heads/main/AGENTS.md#one", "main"),
                              (f"{_pinned.SHARED.lower()}/releases/tag/{tag}0", f"{tag}0"),
                              (f"{_pinned.SHARED}/blob/{tag}/AGENTS.md", ""),
                              (f"{_pinned.SHARED}/releases/tag/{tag}", ""), (_pinned.SHARED, "")):
            with tree({"common.txt": common, "docs/a.md": f"\nsee [this]({link}), and more\n"}) as root:
                found = _pinned.links(root)
            wanted = [f"docs/a.md:2: it links to the shared repository in {version}, and {tag} is asked for"]
            assert found == (wanted if version else []), (link, found)

    def test_the_plans_and_what_is_closed_do_not_count(self):
        common = (ROOT / "common.txt").read_text(encoding="utf-8")
        old = f"[this]({_pinned.SHARED}/blob/main/AGENTS.md)\n"
        with tree({"common.txt": common, "spec/completed/001/spec.md": old, "spec/features/002/plan.md": old,
                   "spec/features/002/spec.md": old}) as root:
            found = _pinned.links(root)
        assert len(found) == 1 and found[0].startswith("spec/features/002/spec.md:1: "), found
