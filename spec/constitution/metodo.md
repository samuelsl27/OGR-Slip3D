# Método de OGR Slip3D

> Aprobado por la propietaria el 2026-12-30. Dice con qué se calcula y contra qué se comprueba. Las ecuaciones van en cada especificación, con su fuente.

## 1. Con qué se calcula

**Equilibrio límite por columnas.** El terreno que hay encima de una superficie de rotura se divide en columnas verticales, y se busca el factor de seguridad que las deja en equilibrio. Es la extensión a 3D de las rebanadas de OGR Slip2D.

| Método | Qué equilibra | Cuándo entra |
|---|---|---|
| **Bishop simplificado** (Bishop, 1955; en 3D, Hungr et al., 1989) | Momentos | Primera entrega |
| **Spencer** (Spencer, 1967; en 3D, Huang y Tsai, 2000, y Cheng y Lau, 2014) | Momentos y fuerzas, con la misma inclinación entre todas las columnas | Primera entrega |
| Janbu simplificado | Fuerzas | Fase 1 |
| GLE / Morgenstern-Price | Momentos y fuerzas, con una función que reparte las fuerzas entre columnas | Fase 1 |

Bishop es para superficies esféricas o casi: en un bloque que desliza sobre planos no vale, y el programa lo dice.

**La superficie de rotura.** Esfera en la primera entrega. Elipsoide, compuesta, dada y suavizada, después.

**La búsqueda.** Primero, en cuadrícula y por refinado: siempre dan lo mismo y sirven para comprobar las demás. Después, por enjambre, y optimización local.

**Qué hay en cada columna** lo contesta el común, con la lista de piezas: no hace falta cortar volúmenes ni malla. Medido en el estudio previo, con una tabla hecha una vez: 0,05 ms por superficie.

**Bloques de roca, en la fase 3.** Con más de dos planos de contacto, la fuerza normal se reparte con la regla de Arwood (1996): bloque rígido, energía mínima, igual rigidez normal por unidad de área y ningún contacto a tracción. Aprobado por la propietaria el 2026-12-27.

## 2. Reglas propias

1. **La dirección de deslizamiento es una incógnita.** Se puede dar un rumbo de partida. Si se fija a mano, el resultado lo dice.
2. **La tolerancia se exige al factor y también a la inclinación entre columnas.** Si la inclinación no se ha afinado, se avisa, aunque el factor parezca quieto.
3. **Una superficie descartada dice por qué**: no convergió, tracción en la base, demasiado empinada, fuera de los límites. Se cuentan todas, y las cuentas cuadran con las que se probaron.
4. **Una búsqueda con azar enseña cuánto cambia de una pasada a otra**, en el factor y en la superficie, y guarda su semilla.
5. **El número de columnas se comprueba.** Cada caso de validación se calcula con al menos tres tamaños, y se ve hacia dónde va.
6. **Los tiempos máximos** los fija cada especificación: por superficie y por búsqueda completa.

## 3. Con qué se compara

### Primera entrega

| Caso | Valor publicado | Qué comprueba |
|---|---|---|
| Esfera en talud 2H:1V solo cohesivo (radio 1, centro a 0,5 del terreno, c = 0,1, γ = 1) | **1,402**, solución analítica de Baligh y Azzouz (1975), recogida por Cheng y Lau (2014) y por Reid et al. (2015) | Peso y base de las columnas, momentos |
| Esfera en talud 2H:1V, 12 m, φ = 20°, con c = 20 kPa y sin cohesión | 2,382 y 1,561 con un método riguroso (Wang y Lu, 2023); entre 2,297 y 2,385, y entre 1,538 y 1,567, en los trabajos que recoge | Spencer frente a otros métodos rigurosos |
| Corte vertical de 5 m con dos caras libres y superficie esférica | Bishop, 1,766 (Huang y Tsai, 2000) y de 1,781 a 1,801 (Cheng y Lau, 2014); Spencer, 1,803. Dirección, 45° | La dirección de deslizamiento |
| Búsqueda en talud sin cohesión, φ = 36°, a 30°, 45° y 60° | **tan φ / tan θ: 1,258, 0,727 y 0,419**, solución analítica | Que la búsqueda encuentra el mínimo |
| Búsqueda con esferas en terraplenes secos de 10 m, a 60° y 30° | Bishop: 4,72, 0,75 y 0,19; 6,38, 1,32 y 0,41 (Reid et al., 2015) | Que la búsqueda en cuadrícula encuentra lo que otra |
| **Un talud muy ancho** | Lo que dé **OGR Slip2D** con la misma sección | Que el 3D contiene al 2D |

En negrita, lo que tiene solución exacta. Lo demás son otros cálculos publicados, que no coinciden del todo entre sí: la prueba comprueba el intervalo y no un número.

### Después

| Caso | Fuente | Qué comprueba |
|---|---|---|
| Cuña de tres planos: **0,726**, dirección 45°. Bloque asimétrico: **0,2795**, dirección 63,4° | Cheng y Lau (2014), analítico | Superficies de planos, Janbu y GLE |
| Elipsoide de Zhang (1988), sin y con capa débil | Wang y Lu (2023), que reúne nueve cálculos | Elipsoide y capas débiles |
| Elipsoide a 45° con largo creciente | Wang y Lu (2023) | El paso del 3D al 2D |

### Avisos sobre los casos

- En la esfera cohesiva, Cheng y Lau sostienen que la ecuación de momentos de Hungr et al. usa un brazo que no es, y que corregida da 1,39 en vez de 1,42. **Se prueban las dos** antes de elegir, y la especificación dice cuál queda.
- En el elipsoide de Zhang, la cota de la capa débil no está escrita en la fuente, y el semieje transversal cambia de un trabajo a otro. Hasta resolverlo no sirve de prueba para ese caso.
- En el corte vertical, la posición del centro hay que leerla de una figura.

## 4. Fuentes

- Arwood (1996), para el reparto de la fuerza normal en bloques.
- Baligh y Azzouz (1975).
- Bishop (1955).
- Cheng y Lau (2014), *Slope Stability Analysis and Stabilization: New Methods and Insight*.
- Huang y Tsai (2000).
- Hungr et al. (1989).
- Reid et al. (2015), USGS *Techniques and Methods* 14-A1.
- Spencer (1967).
- Wang y Lu (2023), *PLOS ONE*.
- Zhang (1988).

La cita completa de cada una va en la especificación que la use.
