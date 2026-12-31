# Validación 001. Esqueleto

Tarea T19. Hecha el 2026-12-31, primero sobre el commit `871b6a3`, con el común en su v0.1.0, y el mismo día otra vez con la v0.1.1, en el equipo de referencia y en las máquinas de GitHub.

**Veredicto**: los 22 requisitos se cumplen, y la lista de interfaz está marcada entera.

## Las pasadas

| Dónde | Resultado |
|---|---|
| Windows 11, el equipo de referencia | 65 de 65, «vale para publicar» |
| Una copia nueva, siguiendo `AGENTS.md` | Lo mismo, en unos seis minutos |
| Windows, Ubuntu 22.04 y Mac, en GitHub, [con la v0.1.0](https://github.com/samuelsl27/OGR-Slip3D/actions/runs/52978926539) y [con la v0.1.1](https://github.com/samuelsl27/OGR-Slip3D/actions/runs/52997134423) | 64 de 65. La que falta es la de tiempo, que allí se salta |
| `cargo fmt --check` y `cargo clippy --all-targets` | Sin avisos |

## El tiempo

| Qué | Como mucho | Medido |
|---|---|---|
| Abrir el programa, con los dos motores | 2 s | 0,66 s de mediana, de 0,64 a 0,70 en cinco pasadas, con la v0.1.0. Con la v0.1.1 tarda lo mismo: 1,13 s frente a 1,11 s, alternando las dos con el equipo ocupado en otros cálculos |

La ventana vacía del común, sin este programa, tarda 0,57 s en el mismo equipo.

## Requisito a requisito

Las pruebas están en `tests/`. Todas pasan.

| Requisito | Qué lo comprueba |
|---|---|
| RF-1, RF-3, RF-8 | `test_window` |
| RF-2 | `test_engine` |
| RF-4, RF-5 | `test_both_engines` |
| RF-6 | `test_current`, `test_window` y `test_link` |
| RF-7 | `test_install`. Además, instalado a mano con los paquetes que hizo GitHub |
| RF-9, RF-10 | `test_pinned` |
| RF-11 | `test_link`, `test_packages` |
| RF-12 | `test_link`, `test_window` |
| RF-13, RF-14 | `test_behind` |
| RF-15, RF-16 | `test_layers` |
| RF-17, RF-23 | `test_checks` |
| RF-18 | Un caso que falla en cada una, y las 24 [faltas a propósito](faltas.md) |
| RF-19 | El lanzador, que avisa si una prueba deja algo cambiado |
| RF-20 | `test_github`, y la pasada de arriba |
| RF-22 | `test_current`, `test_link` |

RF-21 se retiró. Los casos límite de la [especificación](spec.md#casos-límite) también tienen su prueba; el de la falta del común, en `test_start`.

**De dónde salen los valores esperados.** La suma, de *n*(*n*+1)/2, y un motor contra el otro, dígito a dígito.

## Las tres preguntas

| Pregunta | Qué ha salido |
|---|---|
| 1. ¿Se juntan los dos motores, y cuánto se repite? | **Sí**, en Windows, en Linux y en Mac. En Windows el del común ocupa 262 kB y el de aquí 250 kB. El de aquí no lleva todavía nada suyo: esos 250 kB son lo que se repite |
| 2. ¿Basta una etiqueta para Rust y para Python? | **Sí.** En los tres sistemas las dos partes reciben el mismo commit: `70c5852` con la v0.1.0, y `a53875e` con la v0.1.1 |
| 3. ¿Puede este repositorio leer el común en GitHub? | **Sí**, porque es público |

Lo que significa para el reparto está en el [ADR-0001](https://github.com/samuelsl27/OGR-Core3D/blob/v0.1.1/docs/decisiones/ADR-0001-cinco-repositorios-y-un-lenguaje-por-capa.md#lo-que-ha-salido-de-la-especificación-001) del común.

## La barra de tareas

Con la v0.1.0 del común, el botón de Windows se llamaba «Python», aunque el título de la ventana y «Acerca de» sí decían OGR Slip3D. Se arregló en el común, en su v0.1.1, sin cambiar nada del programa. Leído en la barra de Windows 11 con el programa abierto como dice `AGENTS.md`: «OGR Slip3D».

El icono propio es de la 006, con el instalador. Anclar el programa a la barra no se ha probado con el ratón.
