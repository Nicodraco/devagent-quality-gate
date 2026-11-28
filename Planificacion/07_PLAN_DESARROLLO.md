# 07 — Plan de Desarrollo

## Sprints (semanas)

### Sprint 1 (Semana 1-2): Fundación
- Setup proyecto Python (pyproject.toml, ruff, pytest).
- Modelos Pydantic.
- LLMClient (OpenAI + Ollama).
- GeneratorService con prompt estructurado.

### Sprint 2 (Semana 3): Validación
- SandboxRunner.
- ValidatorService (tests + lint + esquema).
- Manejo de errores y reintentos.

### Sprint 3 (Semana 4): Decisión
- DecisionService (probabilidad + política).
- Umbrales configurables.
- Fallback local.

### Sprint 4 (Semana 5): Evidencia y CLI
- EvidenceService (expediente Markdown/JSON).
- CLI completa (generate/validate/decide/review/report).

### Sprint 5 (Semana 6): Hardening
- Guardrails de entrada/salida.
- Casos de prueba (ambiguo, inyección).
- Métricas y logs.

### Sprint 6 (Semana 7): Entrega
- Documentación final.
- Presentación (slides + demo).
- Empaquetado (ZIP).

## Dependencias

- Python 3.10+
- pydantic, requests, pytest, ruff
- Ollama (opcional, local)
