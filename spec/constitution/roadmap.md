# Hoja de ruta de OGR Slip3D

> Aprobado por la propietaria el 2026-12-30. El reparto en especificaciones se afina al escribir cada una.

«Común 004» es la especificación 004 del repositorio común. Los códigos (`CAL-09`, `RES-10`…) son los de las funciones que se quieren tener.

## En curso

Una fila por sesión, **antes de empezar**.

| Qué | Pieza | Desde |
|---|---|---|
| [001](../features/001-esqueleto/spec.md), esqueleto, a la vez que la del común | Todas | 2026-12-30 |

## 1. Primera entrega

**Qué se podrá hacer.** Abrir un terreno y unos sondeos, montar los estratos con la lista de piezas, poner un nivel de agua, buscar la superficie más desfavorable con Bishop y Spencer, y ver las columnas y el factor de seguridad.

**Con qué se da por buena.** Los seis casos de la primera entrega del [método](metodo.md#primera-entrega). Entre ellos, un talud muy ancho, que tiene que dar lo mismo que OGR Slip2D.

| N.º | Especificación | Funciones | Necesita | Estado |
|---|---|---|---|---|
| **001** | **Esqueleto.** Un programa que arranca con la ventana del común, y su propio motor vacío. Comprueba cómo se junta lo compilado de los dos, en Windows y Linux. Pruebas: que no usa a otro programa, que solo usa lo prometido por el común, y que no se publica con el común sin fijar | — | Común 001, a la vez | [Especificación](../features/001-esqueleto/spec.md) y [plan](../features/001-esqueleto/plan.md) aprobados; en [implementación](../features/001-esqueleto/tasks.md) |
| **002** | **Factor de seguridad de una superficie dada**: columnas, Bishop y Spencer, con la dirección como incógnita, sobre esferas | CAL-09 (Bishop y Spencer), CAL-10, CAL-12, CAL-13 (esfera) | 001 · Común 002 y 005 · *Común 004* | Sin empezar |
| **003** | **Búsqueda** en cuadrícula y por refinado, con sus límites y filtros | CAL-15, CAL-18 | 002 | Sin empezar |
| **004** | **Los datos de Slip3D en la ventana**: resistencia, agua, métodos y búsqueda; calcular, ver por dónde va y parar | — | 003 · Común 004 y 007 | Sin empezar |
| **005** | **Ver los resultados**: superficie crítica, mapa de seguridad, columnas y sus fuerzas | RES-10, RES-11 | 003 · Común 006 y 008 | Sin empezar |
| **006** | **Instaladores** | — | 004, 005 | Sin empezar |

En «Necesita», lo normal es una dependencia dura: sin ella no se empieza. En *cursiva*, una blanda.

**La 002 y la 003 se escriben y se prueban sin ventana**, en cuanto exista el formato del modelo. Usan terrenos descritos con una fórmula hasta que el común tenga la lista de piezas (Común 004). La 004 sí la necesita.

**La dirección de deslizamiento está en la primera entrega** aunque se pidió solo «Bishop y Spencer». Con la dirección fijada a mano, un talud que no es simétrico puede salir más seguro de lo que es.

## 2. Después, para completar la fase 1

| Asunto | Funciones |
|---|---|
| Janbu y GLE, con la función de fuerza entre columnas | CAL-09 (el resto), CAL-11 |
| Más formas de superficie: elipsoide, compuesta, dada y suavizada | CAL-13 (el resto) |
| Búsqueda por enjambre y optimización local | CAL-16, CAL-17 |
| Capas débiles, y material que ninguna superficie atraviesa | MAT-28, MAT-29 |
| Grieta de tracción y agua dentro de ella | CAL-20, AGU-15 |

## 3. Fases 2 y 3

| | Fase 1 | Fase 2 | Fase 3 | Total |
|---|---:|---:|---:|---:|
| En este repositorio | 15 | 13 | 14 | 42 |
| En el común | 57 | 27 | 11 | 95 |
| **Funciones de Slip3D** | **72** | **40** | **25** | **137** |

- **Fase 2**: refuerzos; desembalse rápido; cuñas y varios planos; coeficiente sísmico crítico y desplazamiento de Newmark; probabilidad de rotura; coeficientes parciales. La filtración la pone el común, y con ella entra el mallador en el instalador.
- **Fase 3**: bloques de roca en taludes y túneles, con sus juntas, su refuerzo, el vuelco y las etapas de excavación.

## 4. Preguntas abiertas

Las que frenan algo están en la hoja de ruta del común. Propia de este programa, ninguna.
