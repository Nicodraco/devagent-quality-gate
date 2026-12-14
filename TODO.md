# TODO — DevAgent Quality Gate

Orden recomendado (slices verticales). Marcar [x] al completar.

## Sprint 1 — Fundación
- [x] Setup proyecto Python (`pyproject.toml`, ruff, pytest)
- [x] Modelos Pydantic (`GeneratedArtifact`, `ValidationResult`, `Decision`, `Expediente`)
- [x] `LLMClient` (OpenAI + Ollama)
- [x] `GeneratorService` con prompt estructurado
- [x] CLI base (`generate`) mostrando JSON

## Sprint 2 — Validación
- [x] `SandboxRunner` (subprocess + timeout + temp dir)
- [x] `ValidatorService` (tests + lint + esquema)
- [x] Manejo de errores y reintentos (2x) — en generator
- [x] Caso que pasa y caso que falla verificados

## Sprint 3 — Decisión
- [x] `DecisionService` (probabilidad + política)
- [x] Umbrales configurables
- [x] Fallback local (Ollama) — LLMClient
- [ ] Tabla de 5+ casos con decisión y acción (extra de laboratorio; no exigida en la guía oficial del proyecto final)

## Sprint 4 — Evidencia y CLI
- [x] `EvidenceService` (expediente Markdown/JSON)
- [x] CLI completa (`generate/validate/decide/review/report`)
- [x] Etiquetas VISTO/INFERIDO/DESCONOCIDO

## Sprint 5 — Hardening
- [x] Guardrails de entrada (longitud, patrones sospechosos)
- [x] Guardrails de salida (imports peligrosos)
- [x] Caso ambiguo y caso de inyección (guardrails implementados)
- [x] Métricas y logs (duracion_s en validación)

## Sprint 6 — Entrega
- [x] Documentación final (README, PRD, etc.)
- [x] Presentación (PPTX agregado por el usuario)
- [x] Interfaz web (FastAPI + HTML) para demo
- [x] Empaquetado limpio y organizado — Semestral_Entrega.zip
- [x] Repositorio GitHub público con `main`, `dev` y `v0.1.0`
- [x] Issues #1–#3 creados y cerrados en GitHub
- [x] PR #4–#5 creados y mergeados en `main`
- [x] Cambios finales publicados en `origin/main` (`ab178b7`)
- [ ] Enviar proyecto en MS Teams (antes del 16/12 5:30 PM)

## Tareas transversales
- [x] Mantener `CONTEXTO_IA.md` actualizado al final de cada sesión
- [x] Actualizar `TODO.md` al completar cada tarea
- [ ] Registrar prompts y respuestas (PDF; extra de laboratorio, no exigido en la guía oficial)
- [x] Guardar evidencias (capturas E2E y expedientes de ejecuciones)

## Git y trazabilidad (según PDF)
- [x] Repositorio GitHub: https://github.com/Nicodraco/devagent-quality-gate
- [x] Repositorio Git inicializado (branch main)
- [x] Commits identificables (humano/agente)
- [x] Issues documentados (docs/issues/)
- [x] PRs documentados (docs/prs/)
- [x] Historial de cambios (docs/changelog.md)
- [x] Modelo de datos (src/devagent/models.py)
- [x] Diagrama arquitectura (specs/architecture.md)
- [x] README
- [x] AI Development Log (specs/ai-log.md)
- [x] Specs (outcome, architecture, business-rules, api, acceptance-criteria, ai-log)

## Pendientes antes de entregar
- [ ] Ensayar la presentación en un máximo de 4 minutos.
- [ ] Subir `Semestral_Entrega.zip` y el enlace del repositorio a MS Teams antes del 16/12 a las 5:30 PM.
