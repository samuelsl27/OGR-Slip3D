---
name: sdd-clarify
description: Revisa con ojos de control de calidad una especificación de OGR-Slip3D antes del plan (fase 2 del flujo SDD). Úsala cuando se pida revisar, clarificar o auditar un spec.md. Solo detecta problemas; no propone soluciones ni reescribe.
argument-hint: "<NNN de la especificación>"
---

# Clarificación

**Paso 0, dependencias.** Comprueba cada dependencia **dura**. Una especificación de este repositorio está hecha si está en `spec/completed/`. Una del común, si está en la etiqueta que este programa fija: no cuenta la carpeta enlazada. Si falta alguna, **para** y avisa con la lista; no sigas sin la decisión de la propietaria.

Lee `AGENTS.md`, `spec/constitution/` y, en el común, sus principios, sus convenios y su guía de interfaz, en la versión que este programa fija y `spec/features/<NNN>-*/spec.md`. No la reescribas. Devuelve cinco bloques numerados:

1. **Ambigüedades**: requisitos con más de una lectura, adjetivos sin medida, términos sin definir. ¿Qué unidad? ¿Qué signo? ¿Tensión total o efectiva?
2. **Contradicciones**: entre requisitos, con otras especificaciones o con el código de hoy.
3. **Casos límite sin cubrir**: cero, negativos y extremos; terreno sin material; coordenadas grandes; español; tema oscuro; archivos antiguos; la misma acción por la API.
4. **Choques con la constitución**: principios y convenios del común, método, guía de interfaz, `AGENTS.md`, referencia numérica ausente, tiempo máximo ausente, código del común copiado aquí.
5. **Desfasado**: lo que da por supuesto y ya no es así, mirando el código y las especificaciones de las que depende como quedaron.

Cada punto cita el requisito o el apartado. **No propongas soluciones** hasta que se pidan. Después, con las respuestas, actualiza `spec.md`, apunta la fecha en «Última reevaluación», enseña el diff y espera la aprobación.
