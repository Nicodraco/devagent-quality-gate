# 01 — Lógica de Negocio

## Entidades principales

### HistoriaDeUsuario
- `id`, `texto`, `creado_en`.

### ArtefactoGenerado
- `codigo`, `tests`, `documentacion`, `resumen`.

### ResultadoValidacion
- `tests_pass` (bool), `lint_ok` (bool), `esquema_ok` (bool), `errores` (list).

### Decision
- `tipo` (APROBADO | REVISION_MANUAL | RECHAZADO)
- `p_aprobar` (float 0-1)
- `motivo` (str)
- `origen` (IA | HUMANO)

### Expediente
- `id`, `historia_id`, `artefacto`, `validacion`, `decision`, `accion_final`, `etiquetas`.

## Reglas de negocio

1. **Entrada válida:** texto no vacío, longitud entre 10 y 2000 caracteres.
2. **Generación:** el LLM debe devolver JSON válido con los 4 campos; si no, reintentar hasta 2 veces y luego RECHAZAR.
3. **Validación determinista:**
   - Guardar código y tests en directorio temporal aislado.
   - Ejecutar tests con timeout de 30s.
   - Lint con ruff (si disponible).
   - Verificar esquema JSON.
4. **Decisión:**
   - Si `tests_pass == false` → RECHAZADO (sin importar probabilidad).
   - Si `esquema_ok == false` → RECHAZADO.
   - Si todo OK → aplicar política por `p_aprobar`.
5. **Política:**
   - `p >= 0.80` → APROBADO
   - `0.45 <= p < 0.80` → REVISION_MANUAL
   - `p < 0.45` → RECHAZADO
6. **Revisión humana:** puede sobrescribir la decisión IA; se registra origen HUMANO.
7. **Evidencia:** toda ejecución genera un expediente con etiquetas VISTO/INFERIDO/DESCONOCIDO.

## Estados del artefacto

```
RECIBIDO → GENERADO → VALIDADO → DECIDIDO → (APROBADO | REVISION | RECHAZADO) → CERRADO
```

## Invariantes

- No se aprueba un artefacto con tests fallidos.
- No se ejecuta código fuera de sandbox.
- Toda decisión queda registrada.
