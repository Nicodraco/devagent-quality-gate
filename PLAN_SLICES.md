# Plan de Slices Verticales — DevAgent Quality Gate

Principio: construir por **capas verticales** (cliente + servidor + validación + evidencia) para un caso pequeño, luego ampliar.

## Slice 1 — Generador básico (sin validación)
**Objetivo:** generar código + tests + docs desde una historia de usuario.
- Input texto.
- LLM devuelve JSON con código/tests/docs.
- Mostrar resultado en consola.
- **Verificación:** ejecutar manualmente y revisar formato.

## Slice 2 — Validación determinista
**Objetivo:** ejecutar tests y lint automáticamente.
- Guardar código/tests en archivos temporales.
- Ejecutar tests con subprocess + timeout.
- Reportar pass/fail y errores.
- **Verificación:** caso que pasa y caso que falla.

## Slice 3 — Esquema y guardrails
**Objetivo:** garantizar salida estructurada válida.
- Validar JSON contra esquema.
- Reintentar si falla; marcar rechazado si persiste.
- Validar entrada (no vacía, longitud).
- **Verificación:** caso ambiguo y caso con inyección de instrucciones.

## Slice 4 — Decisión tipada + política
**Objetivo:** decidir aprobación/revisión/rechazo.
- Implementar decisor (Ruta A o B).
- Aplicar umbrales configurables.
- Registrar decisión y motivo.
- **Verificación:** tabla de 5+ casos con decisión y acción.

## Slice 5 — Expediente de evidencia
**Objetivo:** trazabilidad y auditoría.
- Generar Markdown/HTML con input, artefactos, resultados, decisión.
- Etiquetar VISTO/INFERIDO/DESCONOCIDO.
- **Verificación:** revisar expediente de 3 casos.

## Slice 6 — Revisión humana + métricas
**Objetivo:** cerrar el ciclo.
- Permitir aprobar/rechazar/modificar decisión.
- Registrar decisión humana.
- Métricas básicas (tiempo, tasa de aprobación, fallos).
- **Verificación:** flujo completo end-to-end.

## Orden de implementación

1 → 2 → 3 → 4 → 5 → 6

Cada slice debe ser **playtestable** (ejecutable y verificable) antes de pasar al siguiente.
