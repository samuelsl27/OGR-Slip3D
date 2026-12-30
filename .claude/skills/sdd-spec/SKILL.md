---
name: sdd-spec
description: Crea, cambia o revisa una especificación de OGR-Slip3D (fases 1 y 7 del flujo SDD). Úsala cuando se pida una funcionalidad nueva, un cambio de requisitos o escribir o actualizar un spec.md. Entrevista, escribe spec/features/NNN-nombre/spec.md con requisitos en EARS y pide aprobación. No escribe código.
argument-hint: "<idea, o número de la especificación a cambiar>"
---

# Especificación (qué y por qué)

La especificación es el contrato: si algo no está en ella, no se implementa.

**Paso 0, dependencias.** En una nueva, rellena «Dependencias» (cada una que necesita, dura o blanda, y cuándo cuenta como hecha) y añádela a «La necesitan» de las suyas. En un cambio, comprueba si cambian y dilo en el diff.

## Proceso

1. **Lee el contexto**: `AGENTS.md`, `spec/constitution/` y, en el común, sus principios, sus convenios y su guía de interfaz, en la versión que este programa fija, y las especificaciones relacionadas en `spec/features/` y `spec/completed/`.
2. **Entrevista**: preguntas **de una en una**, seis como mucho, esperando cada respuesta. Casos límite, qué pasa si algo falla, referencia numérica, tiempo máximo y qué queda fuera. Sin soluciones técnicas. Sáltate lo que tenga un valor por defecto obvio.
3. **Número**: el que tenga en `spec/constitution/roadmap.md`; si no está, el siguiente libre de tres cifras. Copia `spec/features/000-plantilla/` a `NNN-nombre-en-kebab-case/`.
4. **Escribe** `spec.md` con la plantilla, sin saltarte apartados. Requisitos numerados RF-1, RF-2…, en EARS y verificables.
5. **Lo desconocido** se marca `[NECESITA ACLARACIÓN: pregunta concreta]`. Nunca rellenes un hueco inventando, y menos una fórmula.
6. **Pide aprobación.** No pases al plan ni escribas código sin ella. Actualiza la fila en la hoja de ruta.

**Cambio de una especificación que ya existe (fase 7)**: no toques código. Edita `spec.md`, enseña el diff y espera el sí.

## Reglas

- Solo qué y por qué: nada de bibliotecas, archivos, algoritmos ni firmas.
- Siempre «Fuera de alcance».
- Un requisito, una frase. Sin adjetivos que no se miden: «redibuja en menos de 400 ms», y no «rápido».
- Toda especificación de cálculo o de vista lleva su **tiempo máximo**: cuánto, con qué tamaño de modelo, con cuántos hilos y en qué equipo.
- Ningún nombre comercial: «el programa de referencia».

## EARS (una forma por requisito)

| Tipo | Forma |
|---|---|
| Ubicuo | EL SISTEMA <hará> |
| Evento | CUANDO <disparador>, EL SISTEMA <hará> |
| Estado | MIENTRAS <estado>, EL SISTEMA <hará> |
| Opcional | DONDE <característica>, EL SISTEMA <hará> |
| No deseado | SI <condición>, ENTONCES EL SISTEMA <hará> |
