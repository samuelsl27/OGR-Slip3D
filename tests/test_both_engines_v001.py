# SPDX-License-Identifier: AGPL-3.0-or-later
# Copyright (C) 2026 Samuel Sáez López
"""0.0.1 (spec 001, T3; RF-4, RF-5): the two engines in the same program. They give
the same bits and the same errors, also at once, and only tables, numbers and text
go from one to the other."""
from __future__ import annotations

import inspect
import threading
from concurrent.futures import ThreadPoolExecutor

import numpy as np
import ogr3d_engine
from _engine import engine

#: What is wrong in each one is said by the operation, or by the reading of the table.
WRONG = ([], [[], []], [[1.0, 2.0], [3.0]], [[1.0], [float("nan")]], [[1.0, float("-inf")]], [[1.0, "año"]],
         [[1.0], 2.0], 3.0, None, "text", np.empty((0, 3)), np.array([[1.0, np.inf]]), np.ones(3))


def _tables(count: int) -> list[np.ndarray]:
    """Tables where the order of the sums is seen in the last bits."""
    some = np.random.default_rng(20261230)
    return [some.normal(size=(20_000, 4)) * 10.0 ** some.integers(-12, 12, size=(20_000, 4)) for _ in range(count)]


def _said(probe, table) -> tuple:
    try:
        return probe(table)
    except Exception as error:
        return type(error), str(error)


class TestTheSame:
    def test_bit_by_bit(self):
        for table in _tables(5):
            for same in (table, np.asfortranarray(table), table[:50].tolist()):
                rows, sums = engine().probe_table(same)
                other, others = ogr3d_engine.probe_table(same)
                assert rows == other and [one.hex() for one in sums] == [one.hex() for one in others]

    def test_the_same_errors(self):
        for table in WRONG:
            ours, theirs = _said(engine().probe_table, table), _said(ogr3d_engine.probe_table, table)
            assert ours == theirs and ours[0] is ValueError and ours[1], (table, ours, theirs)

    def test_at_once(self):
        tables = _tables(2)
        alone = [ogr3d_engine.probe_table(table) for table in tables]
        together = threading.Barrier(4, timeout=30)

        def many(probe, table):
            together.wait()
            return [probe(table) for _ in range(30)]

        with ThreadPoolExecutor(4) as threads:
            jobs = [(threads.submit(many, probe, table), wanted)
                    for table, wanted in zip(tables, alone, strict=True)
                    for probe in (engine().probe_table, ogr3d_engine.probe_table)]
            for job, wanted in jobs:
                assert job.result() == [wanted] * 30


class TestWhatGoesThrough:
    def test_what_one_gives_goes_into_the_other(self):
        table = [[1.5, 2.0], [0.25, -4.0]]
        _, sums = ogr3d_engine.probe_table(table)
        assert engine().probe_table([sums]) == (1, sums)
        _, sums = engine().probe_table(table)
        assert ogr3d_engine.probe_table([sums]) == (1, sums)

    def test_only_tables_numbers_and_text(self):
        def plain(value) -> bool:
            if type(value) in (tuple, list):
                return all(map(plain, value))
            return type(value) in (int, float, str)

        native = engine()._native
        offered = {name: one for name, one in vars(native).items() if not name.startswith("__")}
        given = {"version": (), "pieces": (), "probe_table": ([[1.0, 2.0]],)}
        # a type of its own would be in the module, and a function that is new, not in the list above
        assert offered.keys() == given.keys() and all(map(inspect.isbuiltin, offered.values())), offered
        for name, asked in given.items():
            assert plain(offered[name](*asked)), name
