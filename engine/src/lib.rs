// SPDX-License-Identifier: AGPL-3.0-or-later
// Copyright (C) 2026 Samuel Sáez López

//! The door from Python to the engine of OGR Slip3D: the module
//! `ogr_slip3d_engine._native`. Only the package `ogr_slip3d_engine` uses it.
//!
//! Tables of numbers and text go in and out, and nothing else: what one engine
//! gives can be given to the other, although each has its own copy of the pieces.

use ogr3d_base::{piece, Piece};
use ogr3d_door::Table;
use pyo3::prelude::*;

const PIECES: [Piece; 4] = [ogr3d_base::PIECE, ogr3d_terrain::PIECE, ogr3d_door::PIECE, piece!()];

#[pyfunction]
fn version() -> &'static str {
    env!("CARGO_PKG_VERSION")
}

#[pyfunction]
fn pieces() -> Vec<(&'static str, &'static str, &'static str)> {
    PIECES.iter().map(|piece| (piece.name, piece.version, piece.stamp)).collect()
}

#[pyfunction]
fn probe_table(py: Python<'_>, table: &Bound<'_, PyAny>) -> PyResult<(usize, Vec<f64>)> {
    let table = Table::from_python(table)?;
    let rows = table.rows();
    ogr3d_door::run(py, || ogr3d_terrain::probe_table(rows)).map(|probe| (probe.rows, probe.sums))
}

#[pymodule]
fn _native(module: &Bound<'_, PyModule>) -> PyResult<()> {
    module.add_function(wrap_pyfunction!(version, module)?)?;
    module.add_function(wrap_pyfunction!(pieces, module)?)?;
    module.add_function(wrap_pyfunction!(probe_table, module)?)
}
