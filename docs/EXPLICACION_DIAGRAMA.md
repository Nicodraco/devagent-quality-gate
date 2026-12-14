# Explicación del diagrama y del proyecto — DevAgent Quality Gate

## ¿Qué es el diagrama?

`docs/diagrama_arquitectura.png` es el **diagrama original enviado al profesor** y se conserva como referencia histórica. La diapositiva 2 de la presentación muestra esta imagen junto al flujo actual; la arquitectura actualizada también está en `docs/diagrama_arquitectura.md`.

---

## Los 8 pasos del diagrama original

| Paso | Componente | ¿Qué hace? | Conexión con el proyecto |
|---|---|---|---|
| **1** | **Usuario** | Ingresa una historia de usuario en texto (ej. "Función que suma dos números"). | Punto de entrada del sistema. |
| **2** | **Interfaz (CLI / Web)** | Recibe la historia por terminal o por la web (FastAPI). Valida que no esté vacía y tenga longitud razonable. | `src/devagent/cli.py` y `src/devagent/web.py`. |
| **3** | **Orquestador** | Coordina todo el pipeline: llama al generador, validador, decisor y evidencia. | Función `Pipeline.run()` en el core. |
| **4** | **Agente Generador (LLM)** | Interpreta la historia y produce un JSON con `codigo`, `tests`, `documentacion`, `resumen`. Usa OpenAI (nube) u Ollama (local). | `src/devagent/generator.py` + `llm_client.py`. |
| **5** | **Agente Validador (Sandbox)** | Ejecuta los tests en un entorno aislado (subprocess + timeout) y corre lint (ruff). Verifica que el código sea válido. | `src/devagent/validator.py` + `sandbox.py`. |
| **6** | **Agente Decisor (LLM + reglas)** | Calcula la probabilidad de aprobación (`p_aprobar`) y aplica la política por umbral (0.80 por defecto). Si tests fallan → rechazo automático. | `src/devagent/decision.py`. |
| **7** | **Agente de Evidencia** | Genera un expediente (Markdown + JSON) con todo: input, artefactos, validación, decisión, etiquetas VISTO/INFERIDO/DESCONOCIDO. | `src/devagent/evidence.py`. |
| **8** | **Usuario (salida)** | Recibe el código, tests, docs y el expediente. Puede registrar una decisión humana desde el CLI. | CLI `review`. |

---

## Flujo actual de la implementación

Antes de generar, la aplicación revisa si la historia define suficiente alcance. Si el usuario dice que faltan reglas o pide un producto abierto como “hazme un software entero”, se marca `REVISION_MANUAL`, se guardan preguntas en el expediente y no se genera código. Si los requisitos son suficientes, continúa el flujo del diagrama original.

## Componentes laterales (protegen el flujo principal)

| Componente | ¿Qué hace? | Conexión con el proyecto |
|---|---|---|
| **Guardrails** | Valida la entrada (detecta inyección de instrucciones) y la salida (bloquea imports peligrosos como `os`, `subprocess`). | `src/devagent/guardrails.py`. Se ejecuta antes de generar y antes de validar. |
| **LLM Nube (OpenAI)** | Proveedor remoto de modelo de lenguaje. Se usa cuando hay API key. | `LLMClient` con `provider="openai"`. |
| **LLM Local (Ollama)** | Proveedor local (qwen2.5-coder:3b). Se usa sin internet ni costos. | `LLMClient` con `provider="ollama"`. |

---

## ¿Cómo conecta todo con el proyecto?

```
Historia de usuario (texto)
        ↓
[Interfaz] → [Guardrails de entrada] → [Revisor de requisitos]
        ↓
[Si faltan requisitos: revisión manual; sin artefacto]
        o
[Si son suficientes: Generador]
        ↓
[Generador] ← usa LLM (OpenAI/Ollama)
        ↓
[Validador] ← ejecuta en sandbox (pytest + ruff)
        ↓
[Decisor] ← probabilidad + umbral (0.80)
        ↓
[Evidencia] ← expediente Markdown/JSON
        ↓
Usuario recibe todo + puede revisar
```

- **Guardrails** actúa como "filtro de seguridad" en entrada y salida.
- **LLMs** son intercambiables (nube o local).
- **Umbral** es la "perilla de riesgo": más alto = más revisión humana, menos riesgo.

---

## Conceptos clave para estudiar

### 1. ¿Por qué sandbox?
El código generado por la IA es **no confiable**. Ejecutarlo directamente en el host podría borrar archivos o abrir conexiones. El sandbox usa un directorio temporal y un subprocess con timeout.

### 2. ¿Por qué salida estructurada (JSON)?
Un LLM devuelve texto libre. Forzarlo a un esquema JSON (validado con Pydantic) garantiza que el software pueda procesar los campos sin ambigüedad.

### 3. ¿Por qué separar interpretación de decisión?
- **LLM interpreta** (semántica: qué quiere el usuario, qué tan bueno es el código).
- **Software decide** (reglas deterministas: umbral, tests, política).
Así una regla de negocio cambia sin re-entrenar nada.

### 4. ¿Por qué el umbral importa?
| Umbral | Efecto |
|---|---|
| Alto (0.95) | Más revisión humana, menos riesgo. |
| Medio (0.80) | Balance recomendado. |
| Bajo (0.65) | Más automatización, más riesgo. |

### 5. ¿Qué es el expediente de evidencia?
Es la "caja negra" del avión: registra qué entró, qué se generó, qué se validó y qué se decidió. Permite auditar y reproducir.

### 6. Etiquetas de evidencia
- **VISTO:** leído directamente (ej. tests ejecutados).
- **INFERIDO:** interpretación razonada (ej. calidad del código).
- **DESCONOCIDO:** no verificable con las fuentes disponibles.

---

## Para la presentación (máx. 4 min)

- **Inicio:** "El flujo empieza cuando el usuario ingresa una historia de usuario."
- **Fin:** "Termina cuando el usuario recibe el código, tests, docs y el expediente con la decisión."
- **Punto clave:** "El sistema no aprueba código con tests rotos ni salidas inválidas; eso es el quality gate."

### Guion sugerido (4 min)
1. **Problema (30 s):** código de IA sin validación = deuda técnica.
2. **Solución (45 s):** pipeline generate → validate → decide → evidence.
3. **Arquitectura (45 s):** mostrar el diagrama original a la izquierda y el flujo actual a la derecha; explicar la revisión previa de requisitos.
4. **Demo (90 s):** caso aprobado + caso rechazado.
5. **Conclusión (30 s):** acelera sin sacrificar calidad.
