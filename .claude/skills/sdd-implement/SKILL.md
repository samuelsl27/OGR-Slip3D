---
name: sdd-implement
description: Implementa UNA tarea de un tasks.md aprobado de OGR-Slip3D (fase 5 del flujo SDD), con la prueba primero, y para. Úsala cuando se pida implementar la tarea Tn de una especificación.
argument-hint: "<NNN> <Tn>"
---

# Implementar una tarea

**Paso 0, dependencias.** Antes de la primera tarea, y de cualquiera si ha cambiado algo de lo que depende, comprueba cada dependencia **dura**. Una especificación de este repositorio está hecha si está en `spec/completed/`. Una del común, si está en la etiqueta que este programa fija: no cuenta la carpeta enlazada. Si falta alguna, **para** y avisa.

1. Lee `AGENTS.md`, `spec/constitution/` y, en el común, sus principios, sus convenios y su guía de interfaz, en la versión que este programa fija, la especificación, el plan y `tasks.md`. Si la tarea no existe, no está aprobada o depende de otra sin hacer, para y dilo.
2. Implementa **solo** esa tarea. Si hace falta algo que no está en la especificación, para y pregunta: un cambio empieza por ella.
3. **La prueba primero**, en la capa más baja que tenga la regla. Compruébala en rojo, y después el código.
4. Respeta las capas: el cálculo va en `engine/`, la ventana lo pide, no se importa otro programa y del común solo se usa lo que está en la lista de lo prometido. Sin bucles por elemento, columna, triángulo o roca en Python.
5. Cada fórmula cita su fuente. Todo texto visible se traduce. Toda acción está en un menú y deja su orden. Cada archivo nuevo lleva su licencia.
6. Pasa todas las pruebas, como dice `AGENTS.md`. Prohibido seguir en rojo.
7. Marca `[x]` la tarea en `tasks.md`.
8. Responde: qué ha cambiado, qué requisito cubre, el resultado de las pruebas y qué falta por probar. **Para.** No empieces la siguiente. Sin commit, salvo que se pida.

Si algo que ya existía parece un error, cuéntalo con su evidencia antes de corregirlo.
