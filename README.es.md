# OGR Slip3D

**Estabilidad de taludes en 3D por equilibrio límite.** Parte de la suite
[OpenGeoRock](https://opengeorock.org).

[English version](README.md)

> **Estado: el esqueleto, en curso.** Se compila, se prueba y abre su ventana. Todavía no calcula nada.

## Qué hará

Decir **cuánta seguridad tiene un talud y por dónde rompe**, con un resultado que se puede revisar
columna a columna. La primera entrega abrirá un terreno y unos sondeos, montará los estratos, pondrá
un nivel de agua, buscará la superficie más desfavorable con Bishop y Spencer, y enseñará las columnas
y el factor de seguridad.

Sus resultados se comprobarán contra soluciones publicadas, y un talud muy ancho tiene que dar lo
mismo que [OGR Slip2D](https://github.com/samuelsl27/OGR-Slip2D).

El modelo del terreno, la ventana y los archivos vienen del repositorio que comparten los programas 3D.

## Cómo se compila

Las órdenes para prepararlo, compilarlo, probarlo y abrirlo están en [`AGENTS.md`](AGENTS.md). Pide
Python 3.14 y Rust 1.99. Está pensado para Windows 11 y para Linux de 64 bits con glibc 2.34 o posterior
(Ubuntu 22.04, Debian 12). Por ahora se ha probado en Windows 11 y en Ubuntu 22.04. Lo que cambia de una versión a otra
está en el [registro de cambios](CHANGELOG.md).

## Dónde leer

- [Misión](spec/constitution/mission.md)
- [Método, y con qué se compara](spec/constitution/metodo.md)
- [Hoja de ruta](spec/constitution/roadmap.md)

## Licencia

**GNU Affero General Public License v3.0 o posterior** (AGPL-3.0-or-later). El texto completo está en
[`LICENSE`](LICENSE), y las obras de otros que usa, en [`THIRD_PARTY.md`](THIRD_PARTY.md) (en inglés).

- Se puede usar libremente, **también para trabajo profesional de ingeniería**, y cobrar ese trabajo
  sin pagar ni publicar nada.
- Quien lo **modifique** y deje usar su versión **a distancia, por una red**, tiene que ofrecer el
  código de esa versión.
- **No hay garantía de ningún tipo.** Los resultados se contrastan con cálculos independientes antes
  de basar nada en ellos. Un proyecto lo firma una persona, no un programa.

Las contribuciones se aceptan en los términos de [`CLA.md`](CLA.md); ver
[`CONTRIBUTING.md`](CONTRIBUTING.md) (en inglés).

© 2026 Samuel Sáez López.
