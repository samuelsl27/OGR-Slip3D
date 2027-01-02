# Third-party notices

OGR Slip3D is released under the AGPL-3.0-or-later (see [`LICENSE`](LICENSE)). It uses works of others,
which are distributed under their own licences. All of them are compatible with it.

- **Inside what is compiled.** The engine, `ogr_slip3d_engine`, has pieces of
  [OGR Core3D](https://github.com/samuelsl27/OGR-Core3D) inside (AGPL-3.0-or-later, the same author) and,
  with them, the same libraries as the engine of OGR Core3D. The list, with its copyrights and the text of
  each licence, is in [its notices](https://github.com/samuelsl27/OGR-Core3D/blob/v0.1.2/THIRD_PARTY.md).
  Whoever hands out the compiled engine has to hand out that file with it.
- **Installed beside it.** NumPy, OGR Core with the libraries that it brings, OGR GUI and PySide6 (Qt),
  which come with OGR Core3D. They are in the same file, and are not in this repository nor in its packages.

## The way of working

The templates of `spec/features/000-plantilla/` and the skills `/sdd-*` of `.claude/` are an adaptation to
this suite, in Spanish, of [hello-sdd](https://github.com/mouredev/hello-sdd) (Apache-2.0). They are not in
the packages.
