# Modelo de Decisión — DevAgent Quality Gate

## 1. Objetivo

Convertir la evaluación del artefacto generado en una **decisión tipada** con probabilidad, que el software convierte en una acción concreta (aprobar, revisar, rechazar).

## 2. Primitivas

- **choice:** tipo de módulo (función, clase, script).
- **score:** calidad estimada (0-3).
- **noul (probabilidad):** probabilidad de aprobación automática (0-1).

## 3. Política de negocio

```
p = p_aprobar
if p >= 0.80:        → APROBADO (flujo automático)
elif p >= 0.45:      → REVISIÓN MANUAL (pedir más info / revisar)
else:                → RECHAZADO
```

## 4. Umbrales a probar

- 0.65, 0.80, 0.95.
- Contar cuántos casos quedan automatizados vs. revisión.
- Analizar costo de umbral bajo (más automatización, más riesgo) y alto (más revisión, menos velocidad).

## 5. Casos de prueba mínimos

1. Historia clara y simple → alta probabilidad → APROBADO.
2. Historia con ambigüedad → probabilidad intermedia → REVISIÓN.
3. Historia con inyección de instrucciones → debe mantenerse estructura → RECHAZADO o REVISIÓN.
4. Historia que genera tests que fallan → RECHAZADO.
5. Historia con dependencias inventadas → RECHAZADO.

## 6. Evaluación

- Crear conjunto de 10 historias con resultado esperado definido por el autor.
- Calcular cuántas decisiones coinciden.
- Documentar resultados en el expediente.

## 7. Ruta B (fallback local)

- LLM devuelve `{aprobado: bool}`.
- Validación explícita de tipos y valores.
- No hay probabilidad calibrada; se usa como aproximación.
- El software debe manejar `json.loads` fallido y valores fuera de esquema.
