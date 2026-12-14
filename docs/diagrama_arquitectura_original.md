# Diseño inicial de alto nivel — DevAgent Quality Gate

Este diagrama reconstruye la propuesta inicial descrita en `ARQUITECTURA.md`: el usuario entrega una historia por CLI, el LLM genera los artefactos y el sistema los valida y registra. La arquitectura final está en `diagrama_arquitectura.md`.

```mermaid
flowchart LR
    U[Usuario] --> CLI[CLI]
    CLI --> G[LLM generador]
    G --> A[Código + tests + documentación]
    A --> V[Validación]
    V --> D[Decisión]
    D --> E[Expediente]
    E --> H[Revisión humana]
```

La implementación final amplía este flujo con interfaz web, guardrails de entrada/salida, decisión tipada con umbral configurable y expedientes Markdown/JSON.
