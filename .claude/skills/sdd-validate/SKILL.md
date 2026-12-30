---
name: sdd-validate
description: Valida una especificación terminada de OGR-Slip3D contra sus requisitos (fase 6 del flujo SDD). Úsala cuando todas las tareas estén hechas y se pida validar, cerrar o dar por terminada una especificación.
argument-hint: "<NNN de la especificación>"
---

# Validación

**Paso 0, dependencias.** Comprueba cada dependencia **dura**. Una especificación de este repositorio está hecha si está en `spec/completed/`. Una del común, si está en la etiqueta que este programa fija: no cuenta la carpeta enlazada. Si falta alguna, el veredicto es **incompleta**, y se dice por qué.

1. Pasa todas las pruebas y apunta el resultado. Las de tiempo, solas, sin otra cosa en marcha.
2. Recorre la especificación requisito a requisito:

   | Requisito | Prueba que lo cubre | Resultado |
   |---|---|---|

   Un requisito sin prueba es un hueco: dilo, no lo des por bueno.
3. Compara lo medido con el **tiempo máximo**. Un resultado correcto que se pasa de tiempo no está terminado.
4. Comprueba que cada valor esperado sale de una fuente externa y no de lo que imprime el código.
5. Si toca la interfaz, marca su lista mirando la ventana de verdad, en inglés y en español y en los dos temas.
6. Comprueba los criterios de finalización y los «Hecho cuando» de `tasks.md`.
7. Veredicto: **completa** o **incompleta**, con la lista de lo que falta. Si es completa, propón actualizar el estado y la hoja de ruta, y espera el sí.
8. Con el sí, y si no queda nada pendiente, mueve la carpeta con `git mv` a `spec/completed/` y corrige los enlaces que apunten a ella.
