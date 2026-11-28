# 08 — Testing y Calidad

## Tipos de pruebas

### Unitarias (pytest)
- Modelos Pydantic (validación de esquemas).
- Política de decisión (umbrales).
- Validador de entrada (guardrails).
- LLMClient mockeado.

### Integración
- Pipeline completo con LLM mockeado.
- SandboxRunner (tests que pasan/fallan).

### Casos de prueba (evaluación)

10 historias con resultado esperado:
1. Función suma simple → APROBADO
2. Función con validación de entrada → APROBADO
3. Función con ambigüedad → REVISION
4. Historia con inyección → RECHAZADO/REVISION
5. Historia que genera tests rotos → RECHAZADO
6. Historia con dependencia inventada → RECHAZADO
7. Función de cálculo con borde → APROBADO
8. Función con manejo de errores → APROBADO
9. Historia vaga → REVISION
10. Historia con contradicción → RECHAZADO

## Métricas

- Tasa de artefactos que pasan tests en primer intento.
- Tiempo promedio por caso.
- % decisiones que requieren revisión humana.
- Cobertura de código del propio proyecto ≥ 70%.

## Criterio de calidad

- Todos los tests del proyecto pasan.
- Lint sin errores.
- Documentación actualizada.
