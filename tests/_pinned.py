# SPDX-License-Identifier: AGPL-3.0-or-later
# Copyright (C) 2026 Samuel Sáez López
"""How this repository asks for the shared one: by a tag, the same one in the three
files where it is written, and in the versions that Rust keeps once it has them."""
from __future__ import annotations

import re
import tomllib
from collections.abc import Iterator
from pathlib import Path

from _folders import files

SHARED = "https://github.com/samuelsl27/OGR-Core3D"
#: Its packages of Python, and the folder where each one is.
PACKAGES = {"ogr3d-core": "core", "ogr3d-engine": "engine/python", "ogr3d-gui": "gui"}
_TAG = r"v\d+\.\d+\.\d+"


def wrong(root: Path) -> list[str]:
    """What is wrong in the files of ``root``, and where."""
    tags: dict[str, list[str]] = {}
    found = []
    for where, tag, why in (*_rust(root), *_common(root), *_program(root)):
        if why:
            found.append(f"{where} {why}")
        else:
            tags.setdefault(tag, []).append(where)
    if len(tags) > 1:
        # the place that was forgotten, or that was changed alone, is among the few
        *few, most = sorted(tags, key=lambda tag: len(tags[tag]))
        found.append("the shared repository is asked for in more than one version: "
                     + "; ".join(f"{tag} in {', '.join(tags[tag])}" for tag in few) + f"; {most} in the others")
    return found


def tag(root: Path) -> str:
    """The tag that the packages of Python are asked for by."""
    return next((tag for _, tag, why in _common(root) if not why), "")


#: A link to something of the shared repository in one of its versions.
_LINK = re.compile(re.escape(SHARED.removeprefix("https://")) + r"/(?:blob|tree|raw|blame|commits|releases/tag)/"
                   r"(?:refs/(?:tags|heads)/)?([^\s/#?)\]>\"']+)", re.IGNORECASE)


def links(root: Path) -> list[str]:
    """The links of the documents to another version of the shared repository. The
    specifications that are closed and the plans say what there was, and do not count."""
    wanted, found = tag(root), []
    for path in files(root, ".md"):
        name = path.relative_to(root).as_posix()
        if name.startswith("spec/completed/") or path.name == "plan.md":
            continue
        for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            found += [f"{name}:{number}: it links to the shared repository in {version}, and {wanted} is asked for"
                      for version in _LINK.findall(line) if version != wanted]
    return found


#: Where it is, the tag, and what is wrong if there is no tag.
_Asked = Iterator[tuple[str, str, str]]


def _read(path: Path) -> dict:
    return tomllib.loads(path.read_text(encoding="utf-8"))


def _rust(root: Path) -> _Asked:
    engine = root / "engine"
    settings = [folder / ".cargo" / "config.toml" for folder in (root, engine)]
    manifests = [path for path in engine.rglob("Cargo.toml") if "target" not in path.relative_to(root).parts]
    for path in (*manifests, *(path for path in settings if path.is_file())):
        data, file = _read(path), path.relative_to(root).as_posix()
        for table in (data, data.get("workspace", {}), *data.get("target", {}).values()):
            for kind in ("dependencies", "dev-dependencies", "build-dependencies"):
                for name, how in table.get(kind, {}).items():
                    how = how if isinstance(how, dict) else {}
                    if how.get("package", name).startswith("ogr3d-") and "workspace" not in how:
                        yield f"{file}: {name}", how.get("tag", ""), _why(how)
        for table in data.get("patch", {}).values():
            for name in table:
                if name.startswith("ogr3d-"):
                    yield f"{file}: {name}", "", "is changed for another one with [patch]"
    if (engine / "Cargo.lock").is_file():
        for piece in _read(engine / "Cargo.lock")["package"]:
            if piece["name"].startswith("ogr3d-"):
                kept = re.fullmatch(rf"git\+{re.escape(SHARED)}\?tag=({_TAG})#[0-9a-f]{{40}}", piece.get("source", ""))
                yield (f"engine/Cargo.lock: {piece['name']}", kept.group(1) if kept else "",
                       "" if kept else f"is not that of a tag: {piece.get('source', 'a folder')}")


def _why(how: dict) -> str:
    """What is wrong with the way a piece is asked for in Rust."""
    for key, what in (("path", "a folder"), ("branch", "a branch"), ("rev", "a commit")):
        if key in how:
            return f"asks for {what}, and not for a tag: {how[key]}"
    if how.get("git") != SHARED:
        return f"does not come from {SHARED}"
    if not re.fullmatch(_TAG, how.get("tag", "")):
        return f"asks for no tag of a version: {how.get('tag', 'there is none')}"
    return ""


def _common(root: Path) -> _Asked:
    lines = [line.strip() for line in (root / "common.txt").read_text(encoding="utf-8").splitlines()]
    asked = [line.partition(" @ ")[::2] for line in lines if line and not line.startswith("#")]
    yield from _all_there("common.txt", [name for name, _ in asked])
    for name, address in asked:
        if name in PACKAGES:
            parts = re.fullmatch(rf"git\+{re.escape(SHARED)}@(\S+)#subdirectory={PACKAGES[name]}", address)
            ref = parts.group(1) if parts else ""
            tag = ref.removeprefix("refs/tags/")
            if not parts:
                why = f"asks for {address or 'its name alone'}, and not for the tag of {SHARED} and its folder"
            elif re.fullmatch("[0-9a-f]{7,40}", ref):
                why = f"asks for a commit, and not for a tag: {ref}"
            elif tag == ref or not re.fullmatch(_TAG, tag):
                why = f"asks for {ref}, which can be a branch: a tag is refs/tags/v1.2.3"
            else:
                why = ""
            yield f"common.txt: {name}", tag, why


def _program(root: Path) -> _Asked:
    file = "app/pyproject.toml"
    wanted = [re.match(r"([\w.-]+)\s*(.*)", line).groups() for line in _read(root / file)["project"]["dependencies"]]
    asked = [(name, how) for name, how in wanted if name.startswith("ogr3d-")]
    yield from _all_there(file, [name for name, _ in asked])
    for name, how in asked:
        exact = re.fullmatch(r"==(\d+\.\d+\.\d+)", how)
        yield (f"{file}: {name}", f"v{exact.group(1)}" if exact else "",
               "" if exact else f"does not ask for the exact number of a tag: {how or 'any version'}")


def _all_there(file: str, names: list[str]) -> _Asked:
    for name in sorted({*names, *PACKAGES}):
        if name not in PACKAGES:
            yield f"{file}: {name}", "", "is not a package of the shared repository"
        elif names.count(name) != 1:
            yield f"{file}: {name}", "", f"has to be there once, and is there {names.count(name)} times"
