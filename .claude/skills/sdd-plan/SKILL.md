---
name: sdd-plan
description: Escribe el plan técnico de una especificación aprobada de OGR-Slip3D (fase 3 del flujo SDD). Úsala cuando la especificación esté aprobada y se pida planificar o decidir cómo implementarla. Produce plan.md sin código.
argument-hint: "<NNN de la especificación>"
---

# Plan (cómo)

**Paso 0, dependencias.** Comprueba cada dependencia **dura**. Una especificación de este repositorio está hecha si está en `spec/completed/`. Una del común, si está en la etiqueta que este programa fija: no cuenta la carpeta enlazada. Si falta alguna, **para** y avisa. Si «Última reevaluación» está vacía, o algo de lo que depende ha cambiado después, pide pasar antes por `/sdd-clarify`. De las blandas que falten, el plan dice cómo se conectan cuando lleguen.

La especificación tiene que estar **aprobada**. Si no, para y dilo.

1. Lee `AGENTS.md`, `spec/constitution/` y, en el común, sus principios, sus convenios y su guía de interfaz, en la versión que este programa fija, la especificación y el código de las capas afectadas: `engine` (Rust), `app` (Python con Qt) y lo que se use del común.
2. Escribe `spec/features/<NNN>-*/plan.md` con la plantilla. **Sin código.** Cada apartado dice qué requisito cubre.
3. Cada decisión lleva la alternativa descartada y el porqué.
4. Respeta las capas: el cálculo va en `engine/`, la ventana lo pide, no se importa otro programa y del común solo se usa lo que está en la lista de lo prometido.
5. Si hace falta algo que el común no ofrece, **para**: se pide allí con la evidencia, y no se copia ni se rodea aquí.
6. **Validación numérica**: la referencia externa de cada fórmula y la tolerancia. Sin referencia, márcalo como riesgo y pregunta. Lo que da un programa comercial es una comparación, no el valor esperado.
7. **Signos y unidades**: cita la fila de los convenios que aplica. Si falta una, se añade allí antes, con aprobación.
8. **Tiempo máximo**: cómo se mide y qué prueba lo vigila.
9. **Biblioteca nueva**: versión, licencia y por qué hace falta. No se instala sin el sí de la propietaria.
10. Pide aprobación. No escribas tareas ni código sin ella.
