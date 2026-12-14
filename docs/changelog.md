# Changelog — DevAgent Quality Gate

## [0.2.0] - 2026-12-14
### Added
- Revisión de requisitos antes de generar código; historias con omisiones explícitas o alcance abierto pasan a `REVISION_MANUAL` y producen preguntas de aclaración.
- Evidencia de revisiones previas a la generación, sin inventar una probabilidad ni guardar artefactos inexistentes.
- Pruebas deterministas para revisión manual, continuidad de historias completas y la interfaz.

### Changed
- Las operaciones aritméticas convencionales, como sumar dos números, se tratan como solicitudes suficientemente especificadas.
- Documentación de ejecución actualizada para Ollama `qwen2.5-coder:3b`.
- Presentación actualizada con el diagrama original exacto y el flujo actual de revisión de requisitos; sigue dentro del límite de cinco diapositivas.

## [0.1.0] - 2026-11-28
### Added
- Generador de código/tests/docs con LLM.
- Validación en sandbox (pytest + ruff).
- Decisor con umbrales configurables.
- Interfaz web (FastAPI).
- Guardrails de entrada/salida.
- Expediente de evidencia (Markdown/JSON).
- Documentación completa (PRD, arquitectura, specs, etc.).
- Tests unitarios (9 pasan).

### Changed
- Modelo por defecto: qwen2.5-coder:3b.
- Prompt mejorado con ejemplo válido.

### Fixed
- Separación de código y tests en artefacto.
- Manejo de JSON con caracteres de control.
