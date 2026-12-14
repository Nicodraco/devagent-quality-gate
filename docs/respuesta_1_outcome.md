# ¿Qué resultado queremos conseguir para el usuario?

## Problema / Outcome

El usuario (desarrollador o equipo pequeño) necesita **acelerar la producción de módulos de software** sin perder calidad. El problema actual es que la IA generativa produce código sin validación: tests que no pasan, dependencias inventadas, documentación inconsistente y sin trazabilidad.

## Resultado esperado (Outcome)

- El usuario ingresa una **historia de usuario en lenguaje natural**.
- El sistema devuelve un **paquete de entrega verificado**:
  - Código Python (funciones puras, autocontenido).
  - Pruebas unitarias ejecutables (pytest).
  - Documentación mínima (README del módulo).
  - Expediente de evidencia (qué se generó, qué se validó, qué decidió la IA).
- Cada artefacto pasa por **validación determinista** (tests en sandbox, lint, esquema JSON).
- Se aplica una **decisión tipada** (APROBADO / REVISIÓN MANUAL / RECHAZADO) con probabilidad y umbral configurable.
- Se garantiza **trazabilidad y auditoría** (etiquetas VISTO/INFERIDO/DESCONOCIDO).

## Métricas de éxito

Son objetivos futuros, no resultados medidos del MVP:
- Tasa de artefactos que pasan tests en primer intento ≥ 70%.
- Tiempo promedio por caso < 60s.
- 100% de las ejecuciones de validación con timeout configurado.
- % de decisiones que requieren revisión humana entre 20-40%.
