# SPDX-License-Identifier: AGPL-3.0-or-later
# Copyright (C) 2026 Samuel Sáez López
"""How far behind the last tag of the shared repository is the one asked for."""
from __future__ import annotations

import os
import re
import subprocess
import tempfile

#: With more than these, it is said.
MANY = 3


def tags(address: str, seconds: float = 5) -> tuple[list[str], str]:
    """The versions with a tag in the repository of ``address``, or why it is not
    known. It asks for nothing to anybody, and does not wait longer than that."""
    quiet = {**os.environ, "GIT_TERMINAL_PROMPT": "0", "GCM_INTERACTIVE": "never", "LC_ALL": "C"}
    # files, and not pipes: a git that is stopped can leave another one that holds them
    with tempfile.TemporaryFile() as said, tempfile.TemporaryFile() as wrong:
        try:
            asked = subprocess.Popen(["git", "ls-remote", "--tags", "--refs", address], stdin=subprocess.DEVNULL,
                                     stdout=said, stderr=wrong, env=quiet)
        except OSError:
            return [], "there is no git in this computer"
        try:
            code = asked.wait(seconds)
        except subprocess.TimeoutExpired:
            asked.kill()
            asked.wait()
            return [], f"it has not answered in {seconds:g} seconds"
        said.seek(0)
        wrong.seek(0)
        if code:
            return [], " ".join(wrong.read().decode("utf-8", "replace").split()) or f"git gave {code}"
        return re.findall(r"\trefs/tags/(v\d+\.\d+\.\d+)$", said.read().decode("utf-8"), re.MULTILINE), ""


def note(asked: str, there_are: list[str], why_not: str = "") -> str:
    """What has to be said of asking for the tag ``asked``, or nothing."""
    if why_not:
        return f"the last tag of the shared repository is not known: {why_not}"
    if asked not in there_are:
        return f"the shared repository has no tag {asked}"
    newer = [tag for tag in there_are if _numbers(tag) > _numbers(asked)]
    if len(newer) <= MANY:
        return ""
    return f"{asked} is {len(newer)} tags behind the last one of the shared repository, {max(newer, key=_numbers)}"


def _numbers(tag: str) -> tuple[int, ...]:
    return tuple(int(part) for part in tag[1:].split("."))
