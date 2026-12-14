# Agentes y Roles — DevAgent Quality Gate

## Director del proyecto (humano)
- Define alcance, decisiones de producto, revisión final.

## Agentes (roles)

1. **Agente de Requisitos**
   - Rol: comprobar que la historia tenga alcance suficiente y reglas de negocio definidas.
   - Herramienta: reglas deterministas para omisiones explícitas/alcance abierto y LLM para otros casos.
   - Salida: RequirementsReview con ambigüedades y preguntas; si faltan requisitos, deriva a revisión manual antes de generar.

2. **Agente Generador**
   - Rol: interpretar historia de usuario y generar código + tests + docs.
   - Herramienta: LLM (Ollama/OpenAI).
   - Salida: JSON estructurado.

3. **Agente Validador**
   - Rol: ejecutar tests, lint y verificar esquema en sandbox.
   - Herramienta: SandboxRunner + ruff + pytest.
   - Salida: ValidationResult.

4. **Agente Decisor**
   - Rol: calcular probabilidad de aprobación y aplicar política.
   - Herramienta: LLM + reglas deterministas.
   - Salida: Decision.

5. **Agente de Evidencia**
   - Rol: generar expediente de trazabilidad.
   - Herramienta: EvidenceService.
   - Salida: Markdown/JSON.

6. **Agente de Guardrails**
   - Rol: validar entrada/salida y detectar inyección.
   - Herramienta: guardrails.py.
   - Salida: lista de errores.

## Flujo multiagente

Historia → Guardrails de entrada → Revisión de requisitos → Generador → Validador → Decisor → Evidencia → Revisión humana.

Si la entrada activa un guardrail, se bloquea antes del análisis. Si faltan requisitos, se registra `REVISION_MANUAL` y no se genera código ni se ejecutan pruebas.
