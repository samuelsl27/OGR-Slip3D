# Misión de OGR Slip3D

> Aprobado por la propietaria el 2026-12-30.

Decir **cuánta seguridad tiene un talud en 3D y por dónde rompe**, por equilibrio límite, con un resultado que se puede revisar columna a columna.

Es el primero de los cuatro programas 3D de OpenGeoRock. Se empieza por él porque OGR Slip2D es el más avanzado de los programas 2D: sus métodos, sus búsquedas y sus casos ya están contrastados, y hay con qué comparar desde el primer día.

## Para quién

Quien proyecta o revisa un talud, un desmonte, una corta o una ladera en los que una sección 2D no basta: porque la forma, el terreno o el agua cambian a lo largo del talud.

## Qué abarca

| Fase | Qué |
|---|---|
| **1** | Métodos de columnas (Bishop, Janbu, Spencer y GLE), con la dirección de deslizamiento como incógnita. Búsqueda y optimización de la superficie crítica. Agua, cargas, sismo pseudoestático, grieta de tracción y capas débiles |
| **2** | Refuerzos, filtración calculada, resistencia anisótropa, desembalse rápido, desplazamiento sísmico, probabilidad y coeficientes parciales |
| **3** | Bloques de roca en taludes y en túneles |

La primera entrega es menos que la fase 1. Está en la [hoja de ruta](roadmap.md).

## Lo que busca, además de lo común

1. **Que se vea por qué sale ese factor.** Las columnas, sus fuerzas y si el cálculo convergió están a un clic del número.
2. **Que un talud muy ancho dé lo mismo que OGR Slip2D.** Si no, uno de los dos está mal.
3. **Que la dirección de deslizamiento la encuentre el programa.** Fijarla a mano puede dar más seguridad de la que hay si el talud no es simétrico.
4. **Que buscar no canse.** Se prueban miles de superficies, y se puede mirar y parar mientras tanto.

## Lo que no hace

- Tensiones y deformaciones: es de OGR FEM3D.
- Hasta dónde llega lo que se cae: es de OGR Move. Slip3D le pasa la masa que rompe.
- Lo que descarta la misión del común, que vale también aquí.

## Lo general está en el común

Los principios, la tecnología, los convenios y la guía de interfaz son los del repositorio común (`OGR-Core3D`), en la versión que este programa fija. **No se copian aquí**: los enlaces están en [`AGENTS.md`](../../AGENTS.md#qué-leer-y-en-qué-orden).

Lo propio de este programa son tres documentos: esta misión, su [método](metodo.md) y su [hoja de ruta](roadmap.md).
