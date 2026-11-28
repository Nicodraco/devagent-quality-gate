# Changelog — DevAgent Quality Gate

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
