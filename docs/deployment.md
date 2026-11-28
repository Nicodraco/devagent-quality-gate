# Deployment — DevAgent Quality Gate

## Local (MVP)
- Ejecutar con Python + Ollama/OpenAI.
- Interfaz web en http://127.0.0.1:8000.
- Salida en `out/<run_id>/`.

## Futuro (SaaS)
- API REST (FastAPI) + frontend web.
- Cola de generaciones (Celery/Redis).
- Almacenamiento (PostgreSQL + S3).
- Autenticación (JWT).
- Observabilidad (logs + métricas).

## Feedback y mejoras
- Mejorar prompt para reducir tests inválidos.
- Añadir más lenguajes de programación.
- Integrar con GitHub/Jira.
