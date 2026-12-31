# SPDX-License-Identifier: AGPL-3.0-or-later
# Copyright (C) 2026 Samuel Sáez López
"""What this program may use: no other program of the suite, and of the shared
repository only what it promises. Each function takes a folder and gives one line
for each thing that is not so, with where it is."""
from __future__ import annotations

import ast
import re
import tomllib
from collections.abc import Iterator
from pathlib import Path

from _folders import files
from _pinned import PACKAGES, SHARED

_OWN = {"ogr_slip3d", "ogr_slip3d_engine"}
_SHARED = {name.replace("-", "_") for name in PACKAGES}
#: The packages of the suite that can be used, and those that only the tests can.
_ALLOWED, _IN_TESTS = _OWN | _SHARED | {"ogr_ui"}, {"ogr_core"}
#: The name of a module written as a text: it can be loaded that way.
_MODULE = re.compile(r"ogr\w*[^\W_](?:\.\w+)*", re.ASCII)
_KINDS = ("dependencies", "dev-dependencies", "build-dependencies")

# --------------------------------------------------- no other program is used


def others(root: Path) -> list[str]:
    """Another program of the suite, in Python, in Rust or in what is installed."""
    found = []
    for path in files(root, ".py"):
        where = path.relative_to(root).as_posix()
        allowed = _ALLOWED | _IN_TESTS if where.startswith("tests/") else _ALLOWED
        found += [f"{where}:{line}: it uses {name}" for line, name in _modules(path)
                  if name.lower().startswith("ogr") and name.split(".")[0] not in allowed]
    for path in files(root, "pyproject.toml"):
        project = tomllib.loads(path.read_text(encoding="utf-8")).get("project", {})
        extras = project.get("optional-dependencies", {})
        wanted = [(line, set()) for line in project.get("dependencies", ())]
        wanted += [(line, _IN_TESTS if extra == "test" else set()) for extra in extras for line in extras[extra]]
        found += [f"{path.relative_to(root).as_posix()}: it asks for {line}" for line, more in wanted
                  if _other_package(line, _OWN | _SHARED | more)]
    for path, name, how in _crates(root):
        said = f"{path.relative_to(root).as_posix()}: it asks for {name}"
        if "path" in how and not (path.parent / how["path"]).resolve().is_relative_to(root.resolve()):
            found.append(f"{said}, which is outside this repository: {how['path']}")
        elif how.get("git", SHARED) != SHARED:
            found.append(f"{said}, which is of {how['git']}")
        elif name.startswith("ogr") and not name.startswith(("ogr3d-", "ogr-slip3d-")):
            found.append(f"{said}, which is of another program")
    return found


def _modules(path: Path) -> Iterator[tuple[int, str]]:
    for node in ast.walk(ast.parse(path.read_text(encoding="utf-8"))):
        if isinstance(node, ast.Import):
            yield from ((node.lineno, alias.name) for alias in node.names)
        elif isinstance(node, ast.ImportFrom) and not node.level:
            yield node.lineno, node.module
        elif isinstance(node, ast.Constant) and isinstance(node.value, str) and _MODULE.fullmatch(node.value):
            yield node.lineno, node.value


def _other_package(line: str, allowed: set[str]) -> bool:
    """Whether what a line asks for is of the suite, by its name or by its address,
    and is not allowed. OGR GUI is not: the shared repository says its version."""
    name = re.split(r"[^\w.-]", line)[0]
    repositories = re.findall(r"/(ogr[\w-]*)", line, re.IGNORECASE)
    named = [_plain(one) for one in (name, *repositories) if one.lower().startswith("ogr")]
    return any(one not in allowed | {_plain(SHARED.rpartition("/")[2])} for one in named)


def _plain(name: str) -> str:
    """The name of a package or of a repository as that of a module."""
    return re.sub(r"[-.]+", "_", name).lower()


def _crates(root: Path) -> Iterator[tuple[Path, str, dict]]:
    """``(file, name, how)`` for each thing that the engine asks for."""
    for path in files(root / "engine", "Cargo.toml"):
        data = tomllib.loads(path.read_text(encoding="utf-8"))
        for table in (data, data.get("workspace", {}), *data.get("target", {}).values()):
            for name, how in (one for kind in _KINDS for one in table.get(kind, {}).items()):
                how = how if isinstance(how, dict) else {}
                if "workspace" not in how:
                    yield path, how.get("package", name), how


# --------------------------------- of the shared repository, what it promises


def not_promised(root: Path, python: dict[str, str], rust: dict[str, str]) -> list[str]:
    """What is used of the shared repository and is not in its list: in Python, each
    name; in Rust, each piece, because all that can be reached in one is promised."""
    pieces = {name.split("::")[0] for name in rust}
    found = [f"{path.relative_to(root).as_posix()}: {name} is not promised" for path, name, _ in _crates(root)
             if name.startswith("ogr3d-") and name.replace("-", "_") not in pieces]
    folders = {name.rpartition(".")[0] for name in python}
    folders |= {".".join(name.split(".")[:n]) for name in folders for n in range(1, name.count(".") + 1)}
    for path in files(root, ".py"):
        used = _used(ast.parse(path.read_text(encoding="utf-8")))
        found += [f"{path.relative_to(root).as_posix()}:{line}: {wrong} is not promised" for line, wrong
                  in dict.fromkeys((line, _wrong(name, python, folders)) for line, name in used) if wrong]
    return found


def _wrong(name: str, promised: dict[str, str], folders: set[str]) -> str:
    """The first part of ``name`` that is not promised, or nothing. What comes after
    something promised is of what it gives."""
    parts = name.split(".")
    for n in range(1, len(parts) + 1):
        now = ".".join(parts[:n])
        if now in promised or parts[n - 1] in ("__file__", "__name__", "__path__"):
            return ""
        if now not in folders:
            return now
    return ""


def _used(code: ast.Module) -> Iterator[tuple[int, str]]:
    """``(line, name in full)`` for each thing of the shared repository in ``code``."""
    names: dict[str, str] = {}  # what each name of the file is
    for node in ast.walk(code):
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name.split(".")[0] in _SHARED:
                    whole = alias.name.split(".")[0]
                    names[alias.asname or whole] = alias.name if alias.asname else whole
                    yield node.lineno, alias.name
        elif isinstance(node, ast.ImportFrom) and not node.level and node.module.split(".")[0] in _SHARED:
            for alias in node.names:
                names[alias.asname or alias.name] = f"{node.module}.{alias.name}"
                yield node.lineno, f"{node.module}.{alias.name}"

    def full(node: ast.AST) -> str:
        if isinstance(node, ast.Name):
            return names.get(node.id, "")
        inside = full(node.value) if isinstance(node, ast.Attribute) else ""
        return f"{inside}.{node.attr}" if inside else ""

    for node in ast.walk(code):
        if isinstance(node, ast.Attribute) and full(node):
            yield node.lineno, full(node)
        elif isinstance(node, ast.Constant) and isinstance(node.value, str) and _MODULE.fullmatch(node.value):
            if node.value.split(".")[0] in _SHARED:
                yield node.lineno, node.value
        elif isinstance(node, ast.Call) and len(node.args) > 1 and full(node.args[0]):
            # getattr(module, "name"), and those like it
            if isinstance(node.args[1], ast.Constant) and isinstance(node.args[1].value, str):
                yield node.lineno, f"{full(node.args[0])}.{node.args[1].value}"
