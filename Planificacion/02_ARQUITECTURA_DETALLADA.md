# 02 — Arquitectura Detallada

## Capas

### Capa 1: Interfaz (CLI)
- Comandos: `generate`, `validate`, `decide`, `review`, `report`.
- Salida: texto + archivos en `./out/<run_id>/`.

### Capa 2: Orquestador (core)
- `Pipeline.run(historia)` coordina todo.
- Manejo de errores y reintentos.

### Capa 3: Servicios
- `GeneratorService`: llama al LLM con prompt estructurado.
- `ValidatorService`: ejecuta tests/lint/esquema.
- `DecisionService`: obtiene probabilidad y aplica política.
- `EvidenceService`: genera expediente.

### Capa 4: Infraestructura
- `LLMClient`: OpenAI/Anthropic/Ollama (intercambiable).
- `SandboxRunner`: subprocess aislado.
- `Storage`: filesystem (JSON + Markdown).

## Flujo detallado

1. CLI recibe historia.
2. Orquestador valida entrada.
3. GeneratorService genera JSON.
4. ValidatorService valida esquema + ejecuta tests/lint.
5. DecisionService obtiene decisión (IA).
6. Si tests fallan → RECHAZADO (override).
7. EvidenceService genera expediente.
8. CLI muestra resultado y ruta del expediente.

## Configuración

- Variables de entorno: `LLM_PROVIDER`, `LLM_MODEL`, `LLM_API_KEY`, `OLLAMA_URL`.
- Archivo `config.yaml`: umbrales, timeouts, rutas.

## Seguridad

- Sandbox: directorio temporal + subprocess con timeout + sin red.
- No se ejecuta código del LLM directamente en el host.
- Validación estricta de JSON (pydantic).
- Logs sin secretos.
