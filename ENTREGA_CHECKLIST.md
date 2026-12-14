# Checklist de entrega — Proyecto Final DSaIA

Revisada según la guía oficial `DSaIA-ProyectoFinal-1GS242.pdf`.

## Repositorio y desarrollo

- [x] Repositorio Git con ramas `main` y `dev`.
- [x] Issues, PRs y revisiones documentados en `docs/issues/` y `docs/prs/`.
- [x] Commits identificables por sus etiquetas de autoría humana/agente.
- [x] Pruebas automatizadas y unitarias: `python -m pytest -q` — 18 pasan.
- [x] Historial de cambios en `docs/changelog.md`.

## Artefactos requeridos

- [x] Modelo de datos en `Planificacion/03_MODELO_DATOS.md` y `src/devagent/models.py`.
- [x] Diagrama de arquitectura final en `docs/diagrama_arquitectura.png`.
- [x] README del proyecto.
- [x] AI Development Log en `specs/ai-log.md`.
- [x] Specs: outcome, architecture, business-rules, api, acceptance-criteria y ai-log.
- [x] Revisión de requisitos antes de generar: peticiones incompletas o de alcance abierto pasan a revisión manual sin generar código.

## Presentación y demo

- [x] PPTX con máximo 5 diapositivas; incluye una reconstrucción del diseño inicial y la arquitectura final.
- [ ] Confirmar que la reconstrucción coincide con el diagrama original enviado al profesor; no se encontró ese archivo exacto en las carpetas locales.
- [x] AI Development Log y artefactos requeridos incluidos.
- [x] Demo web local probada con Ollama `qwen2.5-coder:3b`: caso aprobado y caso de requisitos incompletos en revisión manual; tests, lint y esquema correctos.
- [ ] Ensayar para no exceder 4 minutos y probar la demo en el equipo de exposición.

## Antes de enviar

- [x] Repositorio `main` sincronizado con `origin/main` hasta `644db4b`.
- [x] Cambios de revisión de requisitos publicados en `origin/main`.
- [ ] Subir el ZIP y el enlace del repositorio a MS Teams, asignación “Proyecto Final”, antes del 16 de diciembre a las 5:30 PM.

La guía oficial no exige los PDFs adicionales de prompts y ajustes que aparecen en algunos checklists anteriores. Las métricas estadísticas de rendimiento se retiraron de la presentación porque no había datos suficientes para respaldarlas.
