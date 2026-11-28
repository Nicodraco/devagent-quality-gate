# 05 — Flujo de Usuario (End-to-End)

## Flujo principal

1. Usuario ejecuta `devagent generate "..."`.
2. Sistema valida entrada.
3. LLM genera artefacto (código/tests/docs).
4. Sistema valida esquema + tests + lint.
5. Decisor obtiene probabilidad.
6. Política decide acción.
7. Se genera expediente.
8. Usuario revisa expediente y puede aprobar/rechazar.

## Flujo de error

- Si generación falla (JSON inválido): reintentar 2x → RECHAZAR.
- Si tests fallan: RECHAZADO (override).
- Si LLM no disponible: usar fallback Ollama.
- Si timeout: RECHAZADO + log.

## Ejemplo de salida (expediente.md)

```
# Expediente run_001

## Historia
Función que calcula total de factura con propina opcional.

## Artefacto
- codigo.py (VISTO)
- tests.py (VISTO)
- README.md (INFERIDO)

## Validación
- tests_pass: true
- lint_ok: true
- esquema_ok: true

## Decisión
- tipo: APROBADO
- p_aprobar: 0.92
- origen: IA

## Acción final
APROBADO (flujo automático)
```
