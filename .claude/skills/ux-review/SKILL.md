---
name: ux-review
description: Revisa una pantalla, un diálogo o un flujo de OGR-Slip3D contra la guía de interfaz de los programas 3D. Úsala cuando se pida revisar la interfaz o la usabilidad. Devuelve hallazgos con evidencia, no arreglos.
argument-hint: "<ventana, diálogo o flujo; vacío = toda la interfaz>"
---

# Revisión de la interfaz

1. Lee la guía de interfaz del común (`spec/constitution/guia-de-interfaz.md` de ese repositorio): lo aprobado (§2), lo que se comprueba en cada pieza (§3) y las fuentes (§4). Después, el código de la pantalla.
2. **Mira la interfaz de verdad**: capturas a 1366×768, en inglés y en español y en los dos temas. Usa la plataforma real con la ventana sin mostrar, porque la que no dibuja en pantalla no tiene letras en Windows. Los diálogos, con `show()` y nunca con `exec()`.
3. Para cada hallazgo: qué punto de la guía o qué fuente incumple, dónde (`archivo:línea` o pantalla), evidencia, a quién afecta y prioridad:
   - **P0**, error visible: texto interno en pantalla, control roto, tema a medias;
   - **P1**, bloquea o confunde el trabajo principal;
   - **P2**, estorba o es incoherente;
   - **P3**, detalle.
4. Separa lo que es un error, que se cuenta antes de corregirlo, de lo que es una mejora, que necesita especificación.
5. No cambies código. Para convertir hallazgos en trabajo, `/sdd-spec`.
