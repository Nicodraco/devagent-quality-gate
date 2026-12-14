# Arquitectura actual — DevAgent Quality Gate

El diagrama original enviado al profesor se conserva en `diagrama_arquitectura.png` y se presenta como referencia histórica. El flujo actual añade una revisión de requisitos antes de generar código.

```mermaid
flowchart TD
    U[Usuario ingresa historia] --> I[Interfaz CLI / Web]
    I --> GRI[Guardrails de entrada]
    GRI --> R[Revisor de requisitos]
    R -->|Faltan reglas o alcance| M[REVISION_MANUAL<br/>Preguntas; no genera código]
    R -->|Requisitos suficientes| G[Generador LLM<br/>Código + tests + docs]
    G --> GRO[Verificación de salida]
    GRO --> V[Validador<br/>pytest + ruff]
    V --> D[Decisor<br/>Probabilidad + umbral]
    D --> E[Expediente Markdown / JSON]
    E --> U2[Usuario recibe resultado]

    subgraph LLMs[Modelos de lenguaje]
        O[Ollama local]
        A[OpenAI]
    end
    R --> O
    R --> A
    G --> O
    G --> A
    D --> O
    D --> A
```

## Roles

| Agente | Responsabilidad |
|---|---|
| Guardrails | Bloquea entradas sospechosas y revisa el código generado. |
| Revisor de requisitos | Detecta omisiones explícitas y alcance abierto; analiza otras historias y propone preguntas. |
| Generador | Produce código, pruebas y documentación en JSON estructurado. |
| Validador | Ejecuta tests y lint con pytest y ruff en un subprocess temporal con timeout. |
| Decisor | Rechaza tests/esquema fallidos y aplica la puntuación y el umbral. |
| Evidencia | Registra la historia, artefactos, validación y decisión. |

## Resultados de la revisión

- Si faltan reglas explícitamente o el alcance es abierto, el sistema devuelve `REVISION_MANUAL` antes de generar. Se guardan preguntas de aclaración y el expediente; la probabilidad es “No aplica” y no se ejecutan pruebas.
- Si los requisitos son suficientes, se genera el artefacto y continúa el flujo de validación.
- Después de generar, los tests o el esquema fallidos provocan rechazo automático. El umbral solo opera sobre artefactos que pasaron esas validaciones.
