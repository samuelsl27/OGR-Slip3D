# SPDX-License-Identifier: AGPL-3.0-or-later
# Copyright (C) 2026 Samuel Sáez López
"""0.0.1 (spec 001, T14 and T15; RF-20): GitHub prepares, compiles and tests this
repository with the same orders that AGENTS.md gives to a person. Whether it works
there can only be seen there."""
from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORK = (ROOT / ".github" / "workflows" / "tests.yml").read_text(encoding="utf-8")
GUIDE = (ROOT / "AGENTS.md").read_text(encoding="utf-8")


def _others(guide: str, work: str) -> list[str]:
    """The orders of ``work`` that ``guide`` does not give, in its order. Which Python
    gives them is written in another way in each place."""
    told = re.findall(r"^\.venv\S+python (.+)$", guide, re.MULTILINE)
    given = re.findall(r"^ +run: python (.+)$", work, re.MULTILINE)
    assert len(given) >= 4, given
    return [order for order in given if order not in told]


class TestGitHub:
    def test_the_orders_are_those_of_the_guide(self):
        assert not _others(GUIDE, WORK), _others(GUIDE, WORK)

    def test_an_order_that_changes_in_one_place(self):
        assert _others(GUIDE.replace('"./app[test]"', "./app"), WORK) == [
            '-m pip install --only-deps "./app[test]" "./engine[test]"']
        assert _others(GUIDE, WORK.replace("tests/_runner.py", "tests/_runner.py -k one")) == ["tests/_runner.py -k one"]

    def test_it_can_only_read_and_has_no_secrets(self):
        """Whoever proposes a change from outside runs their code there."""
        assert re.findall(r"^ *permissions:\n((?: +\S.*\n)+)", WORK, re.MULTILINE) == ["  contents: read\n"]
        assert "secrets." not in WORK and "pull_request_target" not in WORK
