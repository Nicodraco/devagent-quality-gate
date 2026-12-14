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

## Verificación reproducible

- 2026-12-14: `python -m pytest -q` → 9 pruebas aprobadas.
- 2026-12-14: demo CLI local con `qwen2.5-coder:3b` → generación aprobada; tests, lint y esquema correctos. Evidencia: `docs/evidencias/ejecuciones/cli-aprobado/`.
- 2026-12-14: interfaz web Playwright → flujo aprobado (`run_1797231015`, p=1.0) y entrada de inyección bloqueada antes del LLM (HTTP 400); ambos escenarios pasaron. Evidencia: `docs/evidencias/ejecuciones/web-aprobado/`.
- No se midieron tasa de éxito de generación, latencia promedio ni porcentaje de revisión humana; no se presentan como métricas del proyecto.
