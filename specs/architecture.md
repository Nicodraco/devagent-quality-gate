# Architecture Spec — DevAgent Quality Gate

## Arquitectura de alto nivel (final)

```mermaid
flowchart LR
    U[Usuario] --> CLI[CLI / Web]
    CLI --> O[Orquestador]
    O --> G[Agente Generador (LLM)]
    G --> V[Agente Validador (Sandbox)]
    V --> D[Agente Decisor (LLM + Reglas)]
    D --> E[Agente de Evidencia]
    E --> U
    G -.-> GR[Guardrails]
    V -.-> GR
```

## Componentes
- **Interfaz:** CLI + Web (FastAPI).
- **Orquestador:** coordina pipeline.
- **Generador:** LLM con prompt estructurado.
- **Validador:** subprocess aislado (pytest + ruff).
- **Decisor:** probabilidad + política de umbrales.
- **Evidencia:** expediente Markdown/JSON.

## Esquema de trabajo
- IA Local (Ollama) o Nube (OpenAI) o combinación.
- MCP: no integrado en MVP; documentado como futuro.
- Skills: docs en `docs/` y `specs/`.
```