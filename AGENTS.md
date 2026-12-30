# OGR Slip3D: reglas para cualquier agente o persona

Programa de OpenGeoRock para la estabilidad de taludes en 3D por equilibrio límite. Es el primero de los cuatro programas 3D, y se apoya en el repositorio que comparten, **el común** (`OGR-Core3D`).

> **Estado: sin código.** Lo siguiente es la especificación 001, el esqueleto, a la vez que la 001 del común.

Autor: Samuel Sáez López. Licencia: AGPL-3.0-or-later.

## Qué leer, y en qué orden

1. Este archivo.
2. La [hoja de ruta](spec/constitution/roadmap.md): qué hay en curso y qué toca.
3. **En el común**, en la versión que este programa fija: su `AGENTS.md` y sus principios, que valen también aquí. Los convenios, si se toca un signo o una unidad. La guía de interfaz, si se toca la ventana. No se copian: se enlazarán cuando ese repositorio exista.
4. La [misión](spec/constitution/mission.md) y el [método](spec/constitution/metodo.md) de este programa.
5. La especificación en la que se vaya a trabajar.

## Carpetas

`engine/`, `app/` y `tests/` nacen con la especificación 001.

| Carpeta | Qué lleva |
|---|---|
| `engine/` | El método de Slip3D, en Rust: columnas, equilibrio y búsqueda |
| `app/` | Los diálogos, las vistas y el instalador, en Python con Qt |
| `tests/` | Las pruebas de Python. Las de Rust van con el motor |
| `spec/` | Constitución, especificaciones en curso y terminadas |

## Reglas propias

Las del común valen todas. Estas son de aquí:

1. **No se copia código del común**, ni «de momento». Si falta algo, se para y se pide allí, con la evidencia.
2. **Del común solo se usa lo que está en la lista de lo prometido.** Lo demás puede cambiar sin avisar.
3. **El común se fija por etiqueta, la misma para Rust y para Python.** Para trabajar en los dos a la vez se enlaza su carpeta, pero así no se publica ni se da por hecha una especificación.
4. **No se usa otro programa de la suite.** Con ellos se habla por archivos.
5. **OGR Slip2D se lee y no se edita.** Un método que ya esté allí se toma como referencia, con la fuente que cita. Un talud muy ancho tiene que dar lo mismo que él; si no, se cuenta.
6. **Cada método dice su fuente y contra qué se comprueba**, como en [método](spec/constitution/metodo.md). Lo que da un programa comercial es una comparación, nunca el valor esperado.
7. **La dirección de deslizamiento es una incógnita.** Si alguien la fija a mano, se ve junto al resultado.

## Varias sesiones a la vez

Como en el común: una sesión, una pieza y una copia de trabajo propia, con su fila en [«En curso»](spec/constitution/roadmap.md#en-curso) antes de empezar. Los mensajes de commit, en inglés y empezando por la pieza: `equilibrium: report why a surface was discarded`.

**Si un cambio pide tocar los dos repositorios**, primero va el del común, con su especificación. Aquí se usa cuando tenga etiqueta.

## Cómo se trabaja (SDD)

Cada fase termina con la aprobación de la propietaria: `/sdd-spec`, `/sdd-clarify`, `/sdd-plan`, `/sdd-tasks`, `/sdd-implement` (una tarea, y se para) y `/sdd-validate`. La interfaz se revisa con `/ux-review`. Las plantillas están en [`spec/features/000-plantilla/`](spec/features/000-plantilla/README.md).

Commit, subida y publicación, solo si la propietaria lo pide.

Cómo se compila y cómo se pasan las pruebas se escribirá aquí con la especificación 001.
