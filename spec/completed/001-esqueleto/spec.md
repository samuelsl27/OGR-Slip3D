# Especificación 001. Esqueleto

> Estado: aprobada por la propietaria el 2026-12-30, con la clarificación y el [plan](plan.md). **Hecha el 2026-12-31**: [validación](validacion.md)

«El común» es el repositorio que comparten los programas 3D, `OGR-Core3D`.

## Dependencias

Se comprueban antes de empezar cada fase. Si una **dura** no está hecha, no se empieza y se avisa. Una **blanda** no bloquea.

| Dependencia | Dónde | Tipo | Hecha cuando |
|---|---|---|---|
| 001 Esqueleto | el común | blanda para empezar, **dura para cerrar** | Está en su `spec/completed/`, y su primera etiqueta es la que fija este programa |
| Las pruebas en las máquinas de GitHub | este repositorio, ya público | **dura para cerrar** | Un trabajo de `tests` llega a ejecutar un paso |

Las dos 001 se hacen a la vez. Cada tarea de aquí espera a la del común que necesita, enlazando su carpeta. La especificación solo se cierra con la etiqueta fijada.

**Orden de cierre**: el común pone su primera etiqueta; Slip3D la fija y pasa sus pruebas con ella; se cierra la 001 del común, y después la de Slip3D.

La necesitan: 002 a 006 de este repositorio. La 001 del común, para cerrarse, necesita que las pruebas de aquí pasen con su primera etiqueta.

Última reevaluación: 2026-12-30, contra la 001 del común, OGR-GUI v0.2.11 y OGR-Core v0.2.39. Las respuestas están en [Aclaraciones](#aclaraciones).

## Contexto y objetivo

Slip3D es el primer programa que se apoya en el común, y nadie ha probado todavía que eso funcione. Esta especificación crea un Slip3D que **arranca y no calcula nada**: abre la ventana del común con su nombre y llama a dos motores compilados por separado, el común y el suyo.

Sirve para contestar tres preguntas antes de escribir ningún método:

1. ¿Se pueden juntar en un programa los dos motores compilados, en Windows y en Linux, y cuánto ocupa llevar piezas repetidas?
2. ¿Basta una etiqueta para fijar el común, la misma para Rust y para Python?
3. ¿Puede este repositorio leer el común en GitHub?

**Si alguna sale mal, se para y se cuenta.** No cubre ninguna función de la hoja de ruta.

## Historias

- H1: Como quien usa el programa, quiero que Slip3D se abra con su nombre, en mi idioma y con mi tema, para reconocerlo como parte de la suite.
- H2: Como quien desarrolla el motor de Slip3D, quiero usar piezas del común sin copiarlas, para no mantener dos versiones.
- H3: Como quien trabaja en los dos repositorios a la vez, quiero enlazar la carpeta del común, y que nada me deje publicar así por descuido.
- H4: Como quien cambia solo la ventana, quiero que me baste con Python.

## Requisitos funcionales

La **operación de prueba** es la del común: recibe una tabla de números y devuelve cuántas filas tiene y la suma de cada columna.

### El programa

- **RF-1** (evento): CUANDO se lance, EL SISTEMA abrirá la ventana del común con el nombre «OGR Slip3D» y su versión.
- **RF-2** (ubicuo): EL SISTEMA tendrá su propio motor, compilado aparte del motor común y con piezas del común dentro.
- **RF-3** (evento): CUANDO se lance, EL SISTEMA llamará a los dos motores y enseñará en «Acerca de» la versión de cada uno.
- **RF-4** (ubicuo): EL SISTEMA dará en la operación de prueba lo mismo, dígito a dígito, con su motor y con el común.
- **RF-5** (ubicuo): EL SISTEMA pasará de un motor al otro solo tablas de números y texto, y ningún objeto propio de Rust.
- **RF-6** (no deseado): SI su motor se compiló con una versión del común distinta de la instalada, ENTONCES EL SISTEMA abrirá la ventana y dirá las dos versiones y qué hay que hacer.
- **RF-7** (ubicuo): EL SISTEMA se instalará y arrancará en un equipo que no tenga Rust, con los paquetes ya compilados de la misma etiqueta que pide.
- **RF-8** (ubicuo): EL SISTEMA guardará su tema y su idioma sin tocar los de otros programas de la suite.

### Cómo se fija el común

- **RF-9** (ubicuo): EL SISTEMA pedirá el común por una etiqueta, la misma para la parte de Rust y para la de Python.
- **RF-10** (no deseado): SI las dos partes piden versiones distintas, o alguna pide una rama, un commit suelto o una carpeta, ENTONCES una prueba fallará y dirá cuál.
- **RF-11** (opcional): DONDE se trabaje en los dos repositorios a la vez, EL SISTEMA podrá usar la carpeta del común en lugar de la etiqueta, con un paso para enlazarla y otro para soltarla, escritos en `AGENTS.md`, sin cambiar ningún archivo del repositorio.
- **RF-12** (estado): MIENTRAS el común esté enlazado, EL SISTEMA lo dirá en «Acerca de» y en el resultado de las pruebas, que no valdrán para publicar ni para cerrar una especificación.
- **RF-22** (no deseado): SI el código del común ha cambiado desde que se compiló el motor de Slip3D, aunque el número de versión sea el mismo, ENTONCES EL SISTEMA dirá en «Acerca de» y en sus pruebas que hay que volver a compilarlo.
- **RF-13** (no deseado): SI la versión que se pide va más de tres etiquetas por detrás de la última del común, ENTONCES EL SISTEMA lo avisará en sus pruebas, sin que fallen.
- **RF-14** (no deseado): SI no se puede saber cuál es la última etiqueta, por falta de red o de permiso, ENTONCES EL SISTEMA lo dirá en sus pruebas, sin que fallen.

### Las pruebas del reparto

- **RF-15** (no deseado): SI el programa usa otro programa de la suite, 2D o 3D, ENTONCES una prueba fallará y dirá dónde.
- **RF-16** (no deseado): SI el programa usa algo del común que no está en su lista de lo prometido, en Python o en Rust, ENTONCES una prueba fallará y dirá qué. OGR-GUI se puede usar directamente, en la versión que fija el común.
- **RF-17** (ubicuo): EL SISTEMA pasará las comprobaciones de licencia, de lo que no puede ser público, de enlaces y de Qt que ofrece el común, sin copiarlas.
- **RF-23** (no deseado): SI un documento enlaza al común en una versión distinta de la que se pide, ENTONCES una prueba fallará y dirá cuál.
- **RF-18** (ubicuo): EL SISTEMA llevará, para cada prueba de RF-10 a RF-17 y para las de RF-22 y RF-23, un caso que la hace fallar.
- **RF-19** (ubicuo): EL SISTEMA dejará idioma, tema, preferencias y archivos como estaban después de cada prueba.

### Las pruebas en GitHub

- **RF-20** (evento): CUANDO se suba un cambio, EL SISTEMA lanzará todas las pruebas, menos las de tiempo, en Windows y en Linux; en Mac, solo al sacar una versión o a mano.
- **RF-21**: retirado. Pedía avisar si faltaba la llave para leer el común, y con el común público no hay llave.

## Tiempo máximo

| Qué | Tamaño | Hilos | Equipo | Como mucho |
|---|---|---|---|---|
| Abrir el programa, desde que se lanza hasta que se ve la ventana, con los dos motores cargados, si ya se abrió antes desde que se encendió el equipo | — | — | El de referencia del común: 16 núcleos, 64 GB, gráfica integrada y Windows 11 | 2 s |

Es el mismo tope que tiene la ventana vacía en el común: cargar un segundo motor no puede notarse.

## Contra qué se comprueba

No hay ningún cálculo de geotecnia. La operación de prueba tiene solución exacta: la columna 1, 2, …, *n* suma *n*(*n*+1)/2. Se compara sin tolerancia, y también un motor contra el otro.

## Lo que se usa del común

Desde su primera versión, la 0.1.0:

| Qué | De qué parte |
|---|---|
| La ventana vacía | `ogr3d_gui` |
| Comprobar que un motor es el esperado | `ogr3d_core` |
| El motor común: versión y operación de prueba | `ogr3d_engine` |
| Las comprobaciones de licencia, de lo público, de enlaces y de Qt | `ogr3d_core` |
| La lista de lo prometido | `ogr3d_core` |
| La base, la pieza de la operación de prueba y la que comparten las puertas a Python | Rust |

No falta nada que pedir: las dos especificaciones se escriben a la vez.

El paquete de Python de este programa se llama `ogr_slip3d`, como `ogr_slip2d` en el programa 2D. Su versión empieza en la 0.0.1, y la 0.1.0 queda para la primera entrega, que ya calcula.

## Interfaz

La ventana es la del común, que lleva su propia lista de comprobación. Aquí se mira:

- [x] El nombre del programa se ve en el título, en «Acerca de» y en la barra de tareas.
- [x] «Acerca de» enseña los dos motores, y dice si el común está enlazado.
- [x] Cada texto propio está en inglés y en español, y cabe en los dos.
- [x] Se ve bien en claro y en oscuro.

**Vista el 2026-12-31** en los dos idiomas y los dos temas: en Windows 11, y en Ubuntu 22.04 con las capturas que hacen las máquinas de GitHub. El nombre en la barra de tareas de Windows, con la v0.1.1 del común: con la v0.1.0 decía «Python».

## Casos límite

- Falta el motor de Slip3D: la ventana se abre y lo dice.
- Falta el común, y no hay ventana que abrir: en Windows lo dice un aviso del sistema, porque con un doble clic no hay consola; en Linux, la consola. En los dos sale con error.
- Los dos motores, pedidos a la vez desde dos hilos.
- El programa instalado en una carpeta con espacios, tildes y eñes.
- El común enlazado, y después soltado: no queda rastro del enlace.
- El común enlazado y cambiado, sin volver a compilar el motor de Slip3D.
- Una etiqueta que existe en Python y no en Rust, o al revés.

## Fuera de alcance

- Cualquier cálculo: columnas, métodos y búsqueda son de la 002 y la 003.
- El formato del modelo (Común 002), la vista 3D (Común 006) y las pestañas (Común 007).
- El instalador (006) y el icono propio del programa.
- **Mac.** Las pruebas se lanzan allí una vez y se escribe qué ha salido. Lo que falle no impide cerrar.

## Criterios de finalización

- Todos los requisitos con su prueba, y todas las pruebas en verde en **Windows** y en **Linux**. Linux se prueba en las máquinas de GitHub, y allí se confirma también RF-20.
- El tiempo máximo, medido.
- El programa, visto en los dos idiomas y los dos temas, en Windows y en Linux. El de Linux, en las capturas que hacen las máquinas de GitHub.
- El común, fijado por su primera etiqueta y sin enlazar.
- Escrito cuánto ocupa cada motor y cuánto se repite.
- Las pruebas del reparto, rotas a propósito una a una, con lo que dijo cada una.
- Escrito qué ha salido de las tres preguntas, aquí y en el ADR-0001 del común.
- `AGENTS.md` explica cómo se compila, cómo se enlaza el común y cómo se pasan las pruebas. Sus documentos enlazan al común en lugar de decir «se enlazará».

## Dudas abiertas

Ninguna. La propietaria decidió el 2026-12-30 que este repositorio y el común se hagan públicos con el esqueleto, y que Linux se pruebe en las máquinas de GitHub.

## Aclaraciones

Dudas de la revisión del 2026-12-30. La propietaria pidió que se contestaran con una propuesta.

| # | Duda | Respuesta | Dónde |
|---|---|---|---|
| 1 | Si el común se pide por etiqueta, instalarlo lo compila, y para eso hace falta Rust. ¿Cómo se instala sin él? | La etiqueta fija la versión, y hay dos maneras de cumplirla: compilar su código o instalar los paquetes que esa etiqueta ya trae compilados. Cómo se hace, en el plan | RF-7, RF-9 |
| 2 | Con el común enlazado, ¿falla la prueba que prohíbe pedir una carpeta? Entonces ninguna tarea terminaría en verde | No: el enlace va aparte y no cambia lo que se pide. Las pruebas pasan, dicen que está enlazado y no valen para publicar | RF-11, RF-12 |
| 3 | Con el común enlazado se cambia su código sin cambiar el número. ¿Cómo se sabe que el motor de Slip3D se ha quedado viejo? | Cada motor lleva una huella del código con el que se compiló | RF-22 |
| 4 | ¿Se puede usar OGR-GUI directamente, o solo a través del común? | Directamente, para no repetir sus piezas en el común. La versión la fija el común, y aquí no se pide otra | RF-16 |
| 5 | Si falta el común y se abre con doble clic, ¿dónde se ve el error? | En un aviso del sistema | Casos límite |
| 6 | ¿Qué número de versión lleva Slip3D? | 0.0.1. La 0.1.0 es la primera entrega | Lo que se usa del común |
| 7 | Los documentos tienen que enlazar al común en la versión que se pide. ¿Se cambian todos en cada subida? | Los enlaces van juntos en `AGENTS.md`, y los demás documentos remiten allí. Una prueba avisa si alguno se queda atrás | RF-23 |
| 8 | Al hacer la T2: la puerta a Python de Slip3D tiene que leer tablas y decir fila y columna, como la del común. ¿Se copia? | No. El común lo ofrece en una pieza, `door`, que solo usan las puertas. Decidido por la propietaria el 2026-12-30 | RF-2, RF-5 |
