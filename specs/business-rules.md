# Business Rules Spec — DevAgent Quality Gate

1. Entrada válida: texto no vacío, 10-2000 caracteres.
2. Generación: LLM debe devolver JSON válido; reintentar 2x, luego rechazar.
3. Validación: ejecutar tests en sandbox con timeout 30s; lint con ruff.
4. Decisión: si tests fallan o esquema inválido → RECHAZADO.
5. Política: p>=0.80 APROBADO; 0.45<=p<0.80 REVISIÓN; p<0.45 RECHAZADO.
6. Revisión humana puede sobrescribir decisión IA.
7. Toda ejecución genera expediente con etiquetas VISTO/INFERIDO/DESCONOCIDO.
8. Guardrails: rechazar entrada con patrones de inyección; bloquear imports peligrosos.
