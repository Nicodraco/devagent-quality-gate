# Riesgos y Mitigaciones — DevAgent Quality Gate

## 1. Riesgos técnicos

| Riesgo | Impacto | Mitigación |
|---|---|---|
| Código generado no pasa tests | Alto | Validación obligatoria + rechazo automático |
| LLM devuelve JSON inválido | Medio | Validación de esquema + reintento + fallback |
| Inyección de instrucciones | Alto | Tratar salida como no confiable, guardrails, revisión humana |
| Ejecución de código hostil | Alto | Sandbox, timeout, directorio temporal |
| Dependencias inventadas | Medio | Lint/import check + tests |
| Falsa confianza en la IA | Alto | Evidencia + revisión humana + métricas |

## 2. Riesgos de negocio

| Riesgo | Impacto | Mitigación |
|---|---|---|
| Alcance inflado | Alto | MVP acotado, slices verticales |
| Falta de diferenciación | Medio | Enfoque en calidad verificable |
| Costos de API | Medio | Fallback local (Ollama) |
| Privacidad del código | Alto | Opción local + consentimiento |

## 3. Riesgos de proyecto (académico)

| Riesgo | Impacto | Mitigación |
|---|---|---|
| No entregar a tiempo | Alto | Slices playtestables, alcance claro |
| Evidencias incompletas | Medio | Checklist de entregables |
| Tema no aprobado | Alto | Enviar oración clara antes del 24 de noviembre |

## 4. Reglas mínimas de operación

- Analizar/ejecutar en entorno aislado.
- Mantener aprobación humana para acciones sensibles.
- Verificar origen y hash de dependencias.
- Tratar toda salida del LLM como texto no confiable.
- Auditar comandos antes de aprobarlos.
