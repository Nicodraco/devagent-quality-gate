# AI Development Log — DevAgent Quality Gate

## Prompts y respuestas clave

### Prompt 1 — Generación inicial
- Prompt: SYSTEM_PROMPT (ver `src/devagent/generator.py`).
- Respuesta: JSON con codigo, tests, documentacion, resumen.
- Decisión: aceptado con validación.

### Prompt 2 — Decisión
- Prompt: DECISION_SYSTEM (ver `src/devagent/decision.py`).
- Respuesta: `{p_aprobar, motivo}`.
- Decisión: aplicar política por umbral.

### Prompt 3 — Guardrails
- Detectar patrones sospechosos en entrada.
- Bloquear imports peligrosos en salida.

## Decisiones registradas

- 2026-11-24: Se eligió Python + FastAPI para MVP.
- 2026-11-24: Se adoptó Ollama como fallback local.
- 2026-11-28: Se cambió modelo por defecto a qwen2.5-coder:3b.
- 2026-11-28: Se mejoró prompt para separar código y tests.

## Herramientas usadas
- OpenCode (agente) para desarrollo.
- Ollama (LLM local).
- pytest, ruff para validación.
- FastAPI + Uvicorn para interfaz web.
