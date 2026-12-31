# OGR Slip3D: reglas para cualquier agente o persona

Programa de OpenGeoRock para la estabilidad de taludes en 3D por equilibrio límite. Es el primero de los cuatro programas 3D, y se apoya en el repositorio que comparten, **el común** (`OGR-Core3D`).

> **Estado: en curso la especificación 001, el esqueleto**, a la vez que la 001 del común. Se compila, se prueba y abre su ventana; todavía no calcula nada.

Autor: Samuel Sáez López. Licencia: AGPL-3.0-or-later.

## Qué leer, y en qué orden

1. Este archivo.
2. La [hoja de ruta](spec/constitution/roadmap.md): qué hay en curso y qué toca.
3. **En el común**, en la versión que este programa fija: su [`AGENTS.md`](https://github.com/samuelsl27/OGR-Core3D/blob/v0.1.1/AGENTS.md) y sus [principios](https://github.com/samuelsl27/OGR-Core3D/blob/v0.1.1/spec/constitution/principles.md), que valen también aquí. Su [tecnología](https://github.com/samuelsl27/OGR-Core3D/blob/v0.1.1/spec/constitution/tech-stack.md), si se toca una biblioteca. Los [convenios](https://github.com/samuelsl27/OGR-Core3D/blob/v0.1.1/spec/constitution/convenios.md), si se toca un signo o una unidad. La [guía de interfaz](https://github.com/samuelsl27/OGR-Core3D/blob/v0.1.1/spec/constitution/guia-de-interfaz.md), si se toca la ventana. No se copian, y los demás documentos remiten a esta lista.
4. La [misión](spec/constitution/mission.md) y el [método](spec/constitution/metodo.md) de este programa.
5. La especificación en la que se vaya a trabajar.

## Carpetas

| Carpeta | Qué lleva |
|---|---|
| `engine/` | El método de Slip3D, en Rust: columnas, equilibrio y búsqueda |
| `app/` | Los diálogos, las vistas y el instalador, en Python con Qt |
| `tests/` | Las pruebas de Python. Las de Rust van con el motor |
| `spec/` | Constitución, especificaciones en curso y terminadas |

## Cómo se prepara, se compila y se prueba

Hacen falta Python 3.14, git y Rust 1.99, que en Windows usa el compilador de C++ de Microsoft. Las órdenes son para PowerShell y se lanzan desde la carpeta del repositorio. En Linux, `python3.14` en lugar de `py -3.14` y `.venv/bin/python` en lugar de `.venv\Scripts\python`.

El común se puede tener de dos maneras. En las dos se bajan, una vez, alrededor de 1 GB de bibliotecas, y todo queda en `.venv`.

### Por su etiqueta

Es lo normal, y lo único que vale para publicar.

```powershell
py -3.14 -m venv .venv
.venv\Scripts\python -m pip install --no-deps -r common.txt
.venv\Scripts\python -m pip install --only-deps "./app[test]" "./engine[test]"
.venv\Scripts\python -m maturin develop --release --skip-install -m engine/Cargo.toml
```

**En ese orden**: los paquetes del común se ponen antes, para que nadie los busque por su nombre en la tienda pública de Python, donde no están. La última orden se repite cada vez que cambie algo de Rust.

### Enlazado con su carpeta

Para trabajar a la vez en los dos. El común tiene que estar al lado, en `OGR-Core3D`, y preparado como dice su `AGENTS.md`.

```powershell
py -3.14 -m venv .venv
.venv\Scripts\python -m pip install --only-deps "../OGR-Core3D/core[test]" ../OGR-Core3D/gui "../OGR-Core3D/engine/python[test]"
..\OGR-Core3D\.venv\Scripts\python ../OGR-Core3D/tools/link.py .
```

La última orden enlaza y compila. Se repite cuando cambie algo de Rust, aquí o en el común. Quien ya tenga el común por su etiqueta solo necesita esa. Git no ve ningún cambio, y **así no se publica**: lo dicen «Acerca de» y las pruebas.

**Para soltarlo**, la misma orden con `--undo`: vuelve a poner el común por su etiqueta. Después se compila, con la última orden del apartado anterior.

### Abrir y probar

```powershell
.venv\Scripts\python app/open.py
.venv\Scripts\python tests/_runner.py
```

Las ventanas de las pruebas no se ven en pantalla. Al acabar dicen si vale para publicar y, si no, por qué. Para pasar solo unas, se añade parte del nombre del archivo, o `-k` y parte del nombre de la prueba. Las que enlazan e instalan necesitan la carpeta del común al lado, y las de tiempo, que no haya otra cosa compilando ni calculando.

### Pedir otra versión del común

1. La etiqueta, en los tres sitios: [`common.txt`](common.txt), [`engine/Cargo.toml`](engine/Cargo.toml) y [`app/pyproject.toml`](app/pyproject.toml).
2. Los enlaces de este archivo y de [`THIRD_PARTY.md`](THIRD_PARTY.md). Si algo se queda atrás, una prueba dice qué.
3. Lo que pida su registro de cambios.
4. Las órdenes de «Por su etiqueta», menos la primera, y todas las pruebas. Al compilar se pone al día solo `engine/Cargo.lock`, que también se guarda en git.

### Instalar el programa sin Rust

Con los paquetes ya compilados del común y de este programa en una misma carpeta, y un Python 3.14 para él solo:

```text
python -m pip install --no-index --no-deps --find-links <carpeta> ogr3d-core ogr3d-engine ogr3d-gui ogr-slip3d-engine ogr-slip3d
python -m pip install ogr-slip3d
```

La primera orden no busca nada fuera de la carpeta. La segunda baja las bibliotecas que faltan, y para una de ellas, OGR-GUI, necesita git. Después se abre con `ogr-slip3d`.

Los paquetes del común los hace su `tools/packages.py`. Los de este programa los hace, por ahora, solo la prueba que lo instala así (`tests/test_install_v001.py`): repartirlo es de la especificación 006.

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
