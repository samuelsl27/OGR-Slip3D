# OGR Slip3D

**Slope stability in 3D by limit equilibrium.** Part of the
[OpenGeoRock](https://opengeorock.org) suite.

[Versión en español](README.es.md)

> **Status: the skeleton, in progress.** It compiles, tests itself and opens its window. It computes
> nothing yet.

## What it will do

Say **how safe a slope is and where it fails**, with a result that can be checked column by column.
The first release will open a terrain and some boreholes, build the strata, set a water level,
search for the most unfavourable surface with Bishop and Spencer, and show the columns and the
factor of safety.

Its results will be checked against published solutions, and a very wide slope has to give the same
as [OGR Slip2D](https://github.com/samuelsl27/OGR-Slip2D).

The ground model, the window and the files come from the repository the 3D programs share.

## How to build it

[`AGENTS.md`](AGENTS.md) has the orders to prepare, compile, test and open it, in Spanish. It needs
Python 3.14 and Rust 1.99. It is made for Windows 11 and for 64-bit Linux with glibc 2.34 or later
(Ubuntu 22.04, Debian 12). So far it has been tried on Windows 11 and on Ubuntu 22.04. What changes from one version to
the next is in [`CHANGELOG.md`](CHANGELOG.md).

## Where to read

The working documents are in Spanish:

- [Mission](spec/constitution/mission.md)
- [Method, and what it is compared with](spec/constitution/metodo.md)
- [Roadmap](spec/constitution/roadmap.md)

## Licence

**GNU Affero General Public License v3.0 or later** (AGPL-3.0-or-later). The full text is in
[`LICENSE`](LICENSE), and the works of others that it uses, in [`THIRD_PARTY.md`](THIRD_PARTY.md).

- You may use it freely, **including for professional engineering work**, and bill that work
  without paying or publishing anything.
- If you **modify** it and let others use your version **remotely over a network**, you must offer
  them the source of your version.
- **There is no warranty of any kind.** Results must be checked against independent calculations
  before anything is based on them. A project is signed by a person, not by a program.

Contributions are accepted under the terms of [`CLA.md`](CLA.md); see
[`CONTRIBUTING.md`](CONTRIBUTING.md).

© 2026 Samuel Sáez López.
