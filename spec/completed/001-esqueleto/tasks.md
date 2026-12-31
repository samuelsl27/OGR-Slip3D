# Tareas 001. Esqueleto

> Estado: aprobadas por la propietaria el 2026-12-30. Se le enseña el resultado **al acabar cada bloque**, y no tarea a tarea, por decisión suya.

En orden de dependencia. Media hora como mucho cada una, la prueba primero, y se marca `[x]` al terminarla con todas las pruebas en verde. Una cada vez.

«Común T21» es la tarea 21 de la lista del repositorio común. Hasta la T17 se trabaja con su carpeta enlazada, y ninguna pasada vale para publicar. Toda prueba del reparto lleva, en la misma tarea, **su caso que falla** (RF-18).

- [x] **T1** Los dos paquetes, `ogr_slip3d` y el del motor, vacíos, y el lanzador de pruebas, con el común enlazado. RF-11, RF-19. Espera a Común T21
  - Hecho cuando: `python tests/_runner.py` corre una prueba, y el resultado dice que el común está enlazado y que no vale para publicar.
- [x] **T2** El motor propio, con `base` y `terrain` del común dentro, y su puerta a Python. RF-2, RF-5
  - Hecho cuando: hace la operación de prueba, da los mismos errores que el común, y dice su versión, la del común con que se compiló y la huella de cada pieza.
- [x] **T3** Los dos motores juntos. RF-4, RF-5
  - Hecho cuando: dan los mismos bits, también a la vez desde dos hilos, y ninguna función recibe ni devuelve otra cosa que tablas, números y texto.
- [x] **T4** Fijar el común: los tres archivos y la prueba de que dicen lo mismo. RF-9, RF-10
  - Hecho cuando: falla con otra etiqueta en cada archivo, con una rama, con un commit y con una carpeta, y dice cuál.
- [x] **T5** Enlazar y soltar, visto desde aquí. RF-11, RF-12
  - Hecho cuando: sobre una copia, git no ve cambios, el resultado de las pruebas lo dice, y al soltar no queda rastro.
- [x] **T6** Un motor compilado con otra versión del común, o con otro código y el mismo número. RF-6, RF-22
  - Hecho cuando: los dos casos se distinguen, dicen las versiones y qué hay que hacer, y las pruebas lo avisan.
- [x] **T7** Cuántas etiquetas va por detrás. RF-13, RF-14
  - Hecho cuando: avisa con cuatro y calla con tres, y sin red o sin permiso lo dice, sin fallar en ningún caso. Las etiquetas del caso son inventadas.
- [x] **T8** No usar otro programa, y del común, solo lo prometido. RF-15, RF-16
  - Hecho cuando: falla con otro programa en Python y en Rust, y con algo del común que no está en su lista, y dice dónde.
- [x] **T9** Las comprobaciones que ofrece el común, y los enlaces a su etiqueta. RF-17, RF-23
  - Hecho cuando: pasan aquí sin copiar ninguna, y falla un documento que enlaza al común en otra versión.
- [x] **T10** El programa: abre la ventana del común con su nombre, su versión y los dos motores. RF-1, RF-3, RF-8. Espera a Común T32
  - Hecho cuando: «Acerca de» enseña los dos motores y si el común está enlazado, sus textos están en los dos idiomas, y no toca las preferencias de otro programa.
- [x] **T11** Si falta el motor, o falta el común. RF-3
  - Hecho cuando: sin motor, la ventana se abre y lo dice; sin el común, avisa Windows, o la consola en Linux, y sale con error.
- [x] **T12** El tiempo de abrir. Tope de 2 s
  - Hecho cuando: está medido con los dos motores cargados, y la prueba falla con un tope imposible.
- [x] **T13** Instalar sin Rust, en una carpeta con espacios, tildes y eñes. RF-7. Espera a Común T20
  - Hecho cuando: en un Python vacío se instala con los paquetes compilados, arranca, y los del común no se buscan en internet.
- [x] **T14** El trabajo de GitHub. RF-20
  - Hecho cuando: está escrito, da las mismas órdenes que `AGENTS.md`, y consta que no se ha podido comprobar allí.
- [x] **T15** `AGENTS.md` con cómo se compila, se enlaza y se prueba, `README`, `CHANGELOG.md` y `THIRD_PARTY.md`. RF-11
  - Hecho cuando: siguiéndolo desde una copia nueva se llega a la ventana, y ya no dice «se enlazará».
- [x] **T16** Todas las pruebas en Linux, y ver el programa en Windows y en Linux, en los dos idiomas y los dos temas. Linux, en las máquinas de GitHub. Espera a Común T39, porque allí se pide el común por su etiqueta
  - Hecho cuando: pasan todas, y la lista de interfaz está marcada.
- [x] **T17** Soltar la carpeta y fijar la etiqueta v0.1.0 del común. RF-9 a RF-12. Espera a Común T39
  - Hecho cuando: se instala desde GitHub por los dos caminos, y la pasada completa en Windows y en Linux dice «vale para publicar».
- [x] **T18** Romper a propósito, una a una, las pruebas del reparto. RF-18
  - Hecho cuando: está escrito qué dijo cada una, y todo vuelve a verde. En [faltas](faltas.md).
- [x] **T20** Pasar a la v0.1.1 del común, que pone el nombre del programa en la barra de tareas de Windows. Añadida el 2026-12-31, al validar
  - Hecho cuando: la piden Rust y Python, pasan todas las pruebas, y el botón de la barra dice «OGR Slip3D».
- [x] **T19** Validación final. Todos los requisitos. Espera a que se cierre la 001 del común
  - Hecho cuando: cada requisito tiene su prueba en verde, el tiempo está medido, está escrito cuánto ocupa cada motor y cuánto se repite, y qué ha salido de las tres preguntas, aquí y en el ADR-0001 del común; y la especificación está en `spec/completed/`.
