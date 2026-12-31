# Faltas 001. Romper a propósito las pruebas del reparto

Tarea T18, [RF-18](spec.md). Hecho el 2026-12-31, en Windows 11, con el común enlazado en su commit `97d2e60`.

**Cómo se ha hecho.** Como en el común: se pone una falta en el código de verdad, se pasa la prueba que tiene que verla y se apunta lo que dice. Una cada vez, y siempre en una copia: las carpetas de trabajo no se han tocado. Antes de empezar, sin ninguna falta, esas mismas pruebas pasan en la copia, las 43.

**Resultado: 24 faltas, y las 24 se ven.** Hacen fallar una prueba todas menos las de RF-13 y RF-14, que solo avisan, como piden sus requisitos. Y todas las pasadas dicen además que el común está enlazado y que así no se publica (RF-12): `the shared repository is linked: it is used from its folder, and not from its tag`.

En la columna «Qué dijo», *(el nombre inventado)* está en lugar de lo que se escribió: si se dejara aquí, la comprobación lo encontraría también en este archivo.

## Cómo se pide el común

| Requisito | Qué se rompió | Qué dijo |
|---|---|---|
| RF-10 | Rust pide otra etiqueta que Python | `the shared repository is asked for in more than one version: v0.2.0 in engine/Cargo.toml: ogr3d-base; v0.1.0 in the others` |
| RF-10 | El programa pide otro número que la etiqueta | `the shared repository is asked for in more than one version: v0.2.0 in app/pyproject.toml: ogr3d-gui; v0.1.0 in the others` |
| RF-10 | Se pide una rama | `engine/Cargo.toml: ogr3d-base asks for a branch, and not for a tag: main` |
| RF-10 | Se pide un commit suelto | `common.txt: ogr3d-core asks for a commit, and not for a tag: 97d2e60` |
| RF-10 | Se pide una carpeta | `engine/Cargo.toml: ogr3d-base asks for a folder, and not for a tag: ../../OGR-Core3D/engine/base` |
| RF-13 | La etiqueta que se pide va cuatro por detrás de la última | Avisa y no falla: `v0.1.0 is 4 tags behind the last one of the shared repository, v0.5.0` |
| RF-14 | No se puede saber cuál es la última | Avisa y no falla: `the last tag of the shared repository is not known:` y lo que contestó git |
| RF-23 | Un documento enlaza al común en otra versión | `AGENTS.md:13: it links to the shared repository in main, and v0.1.0 is asked for` |

## Los motores

| Requisito | Qué se rompió | Qué dijo |
|---|---|---|
| RF-22 | Cambia el código de su motor y no se vuelve a compilar | `Slip3D engine: its code has changed since it was compiled: version 0.0.1.dev0 (ogr-slip3d-engine). What to do: compile it again: AGENTS.md says how` |
| RF-22 | Cambia el código del común, con el mismo número | Lo mismo de los dos motores, con la pieza que ha cambiado: `(ogr3d-terrain)` |
| RF-6 | El común instalado es de otra versión que el que lleva dentro el motor | `Slip3D engine: it was compiled with another version of the shared code: expected 0.2.0, found 0.1.0.dev0 (ogr3d-base). What to do: compile it again: AGENTS.md says how` |

## Lo que puede usar

| Requisito | Qué se rompió | Qué dijo |
|---|---|---|
| RF-15 | El programa usa OGR Slip2D | `app/ogr_slip3d/engines.py:12: it uses ogr_slip2d` |
| RF-15 | El motor usa el de OGR FEM2D | `engine/Cargo.toml: it asks for solver, which is of https://github.com/samuelsl27/OGR-FEM2D` |
| RF-15 | Al instalarlo se pide otro programa | `app/pyproject.toml: it asks for ogr-fem2d` |
| RF-16 | Usa algo del común que no se promete, en Python | `app/ogr_slip3d/engines.py:9: ogr3d_core.versions is not promised` |
| RF-16 | Usa una pieza del común que no se promete, en Rust | `engine/Cargo.toml: ogr3d-promised is not promised` |

## Las comprobaciones del común, pasadas aquí

| Requisito | Qué se rompió | Qué dijo |
|---|---|---|
| RF-17 | Un archivo sin su licencia | `licence: app/ogr_slip3d/spanish.py: it must start with «# SPDX-License-Identifier: AGPL-3.0-or-later»` |
| RF-17 | Un nombre prohibido en el código | `public: app/ogr_slip3d/engines.py:14: forbidden name:` *(el nombre inventado)* |
| RF-17 | Un nombre prohibido en un mensaje de commit | `commit 4f7c6c2, message: forbidden name:` *(el nombre inventado)* |
| RF-17 | Un enlace roto | `links: AGENTS.md:12: broken link: spec/constitution/camino.md` |
| RF-17 | Una parte de Qt que no está en su paquete básico | `qt: app/ogr_slip3d/engines.py:16: QtCharts is not in the basic package of Qt` |

## La ventana

No son del reparto, y el RF-18 no las pide. Se han roto porque son lo único que este programa pone en la ventana del común.

| Requisito | Qué se rompió | Qué dijo |
|---|---|---|
| RF-1 | Un texto sin su español | Fallan cuatro pruebas, y una nombra el texto: `The engine of Slip3D` |
| RF-8 | Las preferencias de otro programa | Falla `test_it_keeps_its_own_and_nobody_elses`, con el archivo que ha encontrado: `another-program.ini` |
| RF-3 | La ventana no mira su motor | Fallan tres pruebas, entre ellas la de «Acerca de» con los dos motores |
