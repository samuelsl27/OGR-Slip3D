# Plantilla de una especificación

Metodología [hello-sdd](https://github.com/mouredev/hello-sdd), adaptada a la suite.

Para cada funcionalidad se copia esta carpeta a `../NNN-nombre-en-kebab-case/`, con su número de la [hoja de ruta](../../constitution/roadmap.md), y se rellena:

| Archivo | Fase | Qué contiene | Qué **no** contiene |
|---|---|---|---|
| [`spec.md`](spec.md) | Especificación y clarificación | Qué y por qué: requisitos en EARS, casos límite, tiempo máximo, qué queda fuera, dudas | Bibliotecas, archivos, algoritmos, firmas |
| [`plan.md`](plan.md) | Plan | Cómo: decisiones con la alternativa descartada, capas, validación numérica, pruebas | Código |
| [`tasks.md`](tasks.md) | Tareas | Lista ordenada de tareas de media hora como mucho, con su «Hecho cuando» | Tareas que no se pueden comprobar |

Cada fase termina con la aprobación de la propietaria. Una funcionalidad pequeña puede juntar plan y tareas si la propietaria lo acepta.
