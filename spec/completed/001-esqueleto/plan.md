# Plan 001. Esqueleto

> Estado: aprobado por la propietaria el 2026-12-30.

Sin código. Cada apartado dice qué requisito cubre. Va con el [plan del común](https://github.com/samuelsl27/OGR-Core3D/blob/main/spec/completed/001-esqueleto/plan.md), que se hace a la vez y donde está lo que se ensayó antes de escribirlos.

## Decisiones

| Decisión | Alternativa descartada, y por qué | Requisito |
|---|---|---|
| **Dos paquetes de Python**: `ogr-slip3d-engine`, que lleva el motor compilado, y `ogr-slip3d`, con la ventana | Uno solo: quien cambia la ventana tendría que compilar | RF-2, H4 |
| El motor pide al común `ogr3d-base`, `ogr3d-terrain` y `ogr3d-door`, y tiene su propia puerta a Python | Usar la puerta del común: los dos motores tendrían que compilarse juntos, y dejarían de ser dos | RF-2, RF-5 |
| **La etiqueta se escribe en tres archivos**: el de Rust, con la etiqueta; `common.txt`, con los tres paquetes de Python y la misma etiqueta; y el del programa, con el número exacto. Una prueba falla si no dicen lo mismo | Solo en uno, y que una herramienta escriba los demás: otra pieza que mantener para cambiar tres líneas de vez en cuando | RF-9, RF-10 |
| **Dos maneras de instalar, con el mismo número.** Con Rust, se pide `common.txt`, que baja la etiqueta y la compila. Sin Rust, se instalan antes los paquetes compilados de esa etiqueta, desde una carpeta | Escribir la etiqueta como dependencia del programa, como en 2D: Python la compilaría siempre, aunque el paquete ya estuviera instalado | RF-7, RF-9 |
| Al instalar sin Rust, los paquetes del común se cogen **solo de la carpeta**, sin mirar en internet | Buscar en los dos sitios: en el almacén público de Python no están, y no hay que fiarse de un nombre igual | RF-7 |
| **Enlazar la carpeta del común** lo hace la herramienta que ofrece él. Aquí todo queda en `.linked/`, fuera de git, con una copia del archivo de versiones de Rust | Cambiar los archivos y deshacerlo después: un día se sube. Sin la copia, Rust reescribe el suyo, que está en git; se vio en el ensayo | RF-11 |
| Soltarlo es borrar `.linked/`, quitar los paquetes enlazados y volver a poner los de la etiqueta | Rehacer `.venv` entero: baja otra vez 1 GB | RF-11 |
| El motor lleva dentro la versión del común con la que se compiló y la huella de cada pieza. Al arrancar se compara con lo instalado y, si está enlazado, con la carpeta | Comparar solo versiones: con el común enlazado, el código cambia y el número no | RF-3, RF-6, RF-22 |
| **Lo prometido, en Rust, se comprueba mirando qué piezas se piden.** El común garantiza que todo lo que se alcanza en ellas está prometido, y el compilador impide usar lo demás | Leer el código de aquí buscando nombres: repetiría lo que ya hace el compilador | RF-16 |
| Lo prometido, en Python, se comprueba leyendo el código contra la lista que viaja con el común | Una copia de la lista: se quedaría vieja | RF-16 |
| **No usar otro programa**: de los paquetes que empiezan por `ogr` solo se admiten los del común y `ogr_ui`, y en las pruebas, `ogr_core` | Una lista de programas prohibidos: habría que acordarse de ampliarla con cada uno | RF-15 |
| La última etiqueta del común se le pregunta a su repositorio en cada pasada de pruebas. Si no contesta en unos segundos, se dice y se sigue | Guardarla en un archivo: no avisaría nunca | RF-13, RF-14 |
| Si falta el común, el aviso lo da Windows, sin Qt. En Linux, la consola | Un aviso con Qt: Qt llega con el común | Casos límite |
| Un identificador propio en Windows, para que la barra de tareas no lo agrupe con Python | Dejarlo: saldría con el nombre y el icono de Python | RF-1 |
| Los enlaces al común van en `AGENTS.md`, a su etiqueta. Los demás documentos remiten allí. **Las especificaciones cerradas y los planes no cuentan**: dicen lo que había | Repetirlos en cada documento | RF-23 |

## Capas y archivos

- `engine/`: el motor, con su archivo de versiones y el paquete `ogr_slip3d_engine`.
- `app/`: el paquete `ogr_slip3d`. El arranque, los datos del programa para la ventana común, la comprobación de los motores y los textos en español.
- `common.txt`: los tres paquetes del común, por su etiqueta.
- `tests/`: el lanzador y las pruebas.
- `CHANGELOG.md` y `THIRD_PARTY.md`.
- `.github/workflows/tests.yml`: se sustituye.
- `.gitignore`: una línea más, `.linked/`.

## Lo que se usa del común

Todo desde la **0.1.0**, y nada más que esto:

| Qué | Para qué |
|---|---|
| `ogr3d_gui`: los datos de un programa y abrir su ventana | RF-1, RF-3, RF-8 |
| `ogr3d_gui`: lo que necesita el lanzador de pruebas | RF-19 |
| `ogr3d_core`: comprobar un motor, y saber si está enlazado | RF-3, RF-6, RF-12, RF-22 |
| `ogr3d_core`: la lista de lo prometido | RF-16 |
| `ogr3d_core.checks`: licencia, lo que no es público, enlaces, Qt y veredicto | RF-12, RF-17 |
| `ogr3d_engine`: versión, piezas y operación de prueba | RF-3, RF-4 |
| Rust: `ogr3d-base`, `ogr3d-terrain` y `ogr3d-door` | RF-2, RF-4, RF-5 |

No falta nada que pedir: las dos especificaciones se hacen a la vez.

## Formatos

Ninguno. No se guarda ni se abre ningún modelo.

## Signos y unidades

Ninguna fila de los convenios aplica. La operación de prueba suma números sin unidad.

## Validación numérica

La columna 1, 2, …, *n* suma *n*(*n*+1)/2, exacto. Se comparan los bits, sin tolerancia: contra ese valor, y un motor contra el otro.

## Tiempo máximo

Abrir el programa, 2 s: se lanza aparte y él avisa cuando se ha dibujado, ya con los dos motores cargados. Mediana de cinco, después de una que no cuenta. Va en el archivo que el lanzador corre solo, y en GitHub se salta.

## Pruebas

- **Motor**: la suma exacta y los mismos errores que el común.
- **Los dos motores**: mismos bits; los dos a la vez desde dos hilos; de uno a otro solo pasan tablas y texto.
- **Fijar el común**: cada archivo con otra etiqueta, una rama, un commit o una carpeta; más de tres etiquetas por detrás; sin red. La lista de etiquetas de estos casos es inventada.
- **Enlazar y soltar**, sobre una copia: git no ve ningún cambio, «Acerca de» lo dice, el veredicto es «no vale», y al soltar no queda nada.
- **Motor desfasado**: un común con el código cambiado y el mismo número.
- **Reparto**: cada prueba de RF-10 a RF-17, RF-22 y RF-23, con su caso que falla (RF-18).
- **Instalar sin Rust**: en un Python vacío, sin Rust a la vista y en una carpeta con espacios, tildes y eñes.
- **Ventana, idiomas y temas**: nombre y versión, textos sin traducir, y que otro programa abierto conserva lo suyo. Además se mira en pantalla, en Windows y en Linux.

### En GitHub

Windows y Linux en cada cambio; Mac, con una etiqueta o a mano (RF-20). En Linux hace además capturas de la ventana, con la herramienta del común.

## Bibliotecas nuevas

Las del [plan del común](https://github.com/samuelsl27/OGR-Core3D/blob/main/spec/completed/001-esqueleto/plan.md#bibliotecas-nuevas), en la carpeta `.venv` de este repositorio: alrededor de 1 GB más. Ninguna otra.

## Cómo se contestan las tres preguntas

| Pregunta | Qué se sabe ya | Qué falta |
|---|---|---|
| 1. ¿Se juntan los dos motores, y cuánto se repite? | En Windows, sí. 214 kB cada uno | Linux, y la medida con el motor de verdad |
| 2. ¿Basta una etiqueta para Rust y para Python? | Sí, en Windows y con una etiqueta de ensayo en un repositorio local: Python y Rust la piden, las dos partes salen del mismo commit y pasan todas las pruebas | Con la etiqueta de verdad, en GitHub |
| 3. ¿Puede este repositorio leer el común en GitHub? | En privado, no sin una llave, según su ayuda. Por eso se abren los dos | Verlo en las máquinas de GitHub |

## Riesgos

- **Hasta que el común no ponga su etiqueta, esto se hace enlazado**, y ninguna pasada vale para publicar. La etiqueta pide subir el común a GitHub, y para eso hace falta permiso aparte.
- **Las instrucciones de instalar tienen dos caminos**, y se puede tomar el que no es. La comprobación al arrancar lo dice con las dos versiones.
