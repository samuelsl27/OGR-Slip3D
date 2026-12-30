---
name: sdd-tasks
description: Descompone en tareas el plan aprobado de una especificación de OGR-Slip3D (fase 4 del flujo SDD). Úsala cuando el plan esté aprobado y se pidan las tareas o el tasks.md.
argument-hint: "<NNN de la especificación>"
---

# Tareas

**Paso 0, dependencias.** Comprueba otra vez cada dependencia **dura**. Una especificación de este repositorio está hecha si está en `spec/completed/`. Una del común, si está en la etiqueta que este programa fija: no cuenta la carpeta enlazada. Si alguna falta o ha cambiado, **para** y avisa.

La especificación y el plan tienen que estar **aprobados**.

Escribe `spec/features/<NNN>-*/tasks.md` con la plantilla:

- En orden de dependencia, y de media hora como mucho cada una.
- Cada tarea: identificador **Tn**, qué hace, qué requisito cubre y una línea «Hecho cuando:» que se pueda comprobar.
- La prueba va en la misma tarea que el código que comprueba, y primero.
- Una ley de resistencia o un elemento lleva su versión de comprobación en Python **antes** que la de Rust.
- La última, **Validación final**: cada requisito con su prueba, el tiempo máximo medido, la lista de interfaz marcada y todas las pruebas en verde.
- Todos los requisitos salen en alguna tarea. Si alguno no, dilo.

Pide aprobación antes de implementar.
