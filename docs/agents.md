# Agentes y Roles — DevAgent Quality Gate

## Director del proyecto (humano)
- Define alcance, decisiones de producto, revisión final.

## Agentes (roles)

1. **Agente Generador**
   - Rol: interpretar historia de usuario y generar código + tests + docs.
   - Herramienta: LLM (Ollama/OpenAI).
   - Salida: JSON estructurado.

2. **Agente Validador**
   - Rol: ejecutar tests, lint y verificar esquema en sandbox.
   - Herramienta: SandboxRunner + ruff + pytest.
   - Salida: ValidationResult.

3. **Agente Decisor**
   - Rol: calcular probabilidad de aprobación y aplicar política.
   - Herramienta: LLM + reglas deterministas.
   - Salida: Decision.

4. **Agente de Evidencia**
   - Rol: generar expediente de trazabilidad.
   - Herramienta: EvidenceService.
   - Salida: Markdown/JSON.

5. **Agente de Guardrails**
   - Rol: validar entrada/salida y detectar inyección.
   - Herramienta: guardrails.py.
   - Salida: lista de errores.

## Flujo multiagente
Historia → Generador → Validador → Decisor → Evidencia → Revisión humana.
