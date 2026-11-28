# 09 — Deploy y Operaciones

## MVP (local)

- Ejecución local con Python.
- Salida en `./out/<run_id>/`.
- No requiere servidor.

## Futuro (SaaS)

- API REST (FastAPI).
- Cola de generaciones (Celery/Redis).
- Almacenamiento (PostgreSQL + S3).
- Autenticación (JWT).
- Observabilidad (logs estructurados, métricas Prometheus).

## Operaciones mínimas

- Logs en `./logs/`.
- Métricas básicas en expediente (tiempo, pass/fail).
- Backup de expedientes (zip).

## Costos

- OpenAI/Anthropic: por token.
- Ollama: gratis (local, más lento).
- Infraestructura SaaS: fuera del MVP.
