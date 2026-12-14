# Arquitectura final — DevAgent Quality Gate

El diseño inicial resumido en `diagrama_arquitectura_original.md` evolucionó al flujo final siguiente, que añade interfaz web, guardrails y evidencia explícita.

## Diagrama de alto nivel

```mermaid
flowchart TD
    U[1. Usuario<br/>Ingresa historia de usuario] --> I[2. Interfaz<br/>CLI / Web FastAPI]
    I --> O[3. Orquestador<br/>Coordina pipeline]
    O --> G[4. Agente Generador<br/>LLM produce JSON]
    G --> V[5. Agente Validador<br/>Subprocess temporal: pytest + ruff]
    V --> D[6. Agente Decisor<br/>Probabilidad + umbral]
    D --> E[7. Agente de Evidencia<br/>Expediente Markdown/JSON]
    E --> U2[8. Usuario<br/>Recibe código + tests + docs + expediente]

    GR[Guardrails<br/>validación entrada/salida] -.-> G
    GR -.-> V

    subgraph LLMs["Modelos de Lenguaje"]
        L1[LLM Nube<br/>OpenAI]
        L2[LLM Local<br/>Ollama]
    end

    G --> L1
    G --> L2
    D --> L1
    D --> L2

    style U fill:#3498db,color:#fff
    style U2 fill:#3498db,color:#fff
    style G fill:#4a90d9,color:#fff
    style V fill:#50c878,color:#fff
    style D fill:#ff8c42,color:#fff
    style E fill:#9b59b6,color:#fff
    style GR fill:#e74c3c,color:#fff
    style L1 fill:#f1c40f,color:#000
    style L2 fill:#f1c40f,color:#000
```

## Leyenda de agentes

| Agente | Rol |
|---|---|
| Generador | Interpreta la historia de usuario y genera código, tests y documentación en JSON estructurado. |
| Validador | Ejecuta tests y lint con pytest y ruff en un subprocess temporal con timeout. |
| Decisor | Calcula la probabilidad de aprobación y aplica la política configurada por umbrales. |
| Evidencia | Crea el expediente de trazabilidad con los artefactos, resultados de validación y decisión en Markdown/JSON. |
| Guardrails | Comprueba la entrada (incluidos patrones de inyección) y la salida (incluidos imports peligrosos). |

## Componentes

- **Usuario (1):** proporciona la historia de usuario.
- **Interfaz (2):** acceso por CLI o Web (FastAPI).
- **Orquestador (3):** coordina las etapas.
- **Agente Generador (4):** produce código/tests/docs mediante LLM.
- **Agente Validador (5):** ejecuta pytest y ruff en un subprocess temporal con timeout.
- **Agente Decisor (6):** aplica probabilidad + umbral.
- **Agente de Evidencia (7):** genera expediente auditable.
- **Usuario (8):** recibe código + tests + docs + expediente.
- **Guardrails:** validación de entrada y salida.
- **LLM Nube (OpenAI):** modelo remoto.
- **LLM Local (Ollama):** modelo local.

## Flujo resumido

1. Usuario ingresa historia de usuario.
2. Interfaz recibe la solicitud.
3. Orquestador coordina el pipeline.
4. Generador produce código/tests/docs (JSON).
5. Validador ejecuta tests y lint en un subprocess temporal con timeout.
6. Decisor calcula probabilidad y aplica umbral.
7. Evidencia genera expediente.
8. Usuario recibe código + tests + docs + expediente.
