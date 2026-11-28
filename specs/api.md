# API Spec — DevAgent Quality Gate

## CLI
- `devagent generate <historia>` — generar módulo.
- `devagent decide <run_id> [--threshold]` — decidir.
- `devagent review <run_id> --action` — revisión humana.
- `devagent report <run_id> [--format]` — expediente.
- `devagent serve [--host] [--port]` — interfaz web.

## Web API
- `GET /` — frontend HTML.
- `POST /api/generate` — body `{historia, threshold}` → JSON con artefacto, validación, decisión, expediente.
- `GET /api/runs` — lista de runs.

## Contratos JSON
Ver `docs/modelo_datos.md` y `src/devagent/models.py`.
