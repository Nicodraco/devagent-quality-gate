# Arquitectura — DevAgent Quality Gate

## 1. Visión general

Arquitectura híbrida inspirada en los laboratorios del curso:

- **LLM generativo** para interpretar la historia de usuario y redactar código/tests/docs.
- **Modelo de decisión tipado** (o equivalente con LLM + validación) para decidir aprobación/escalamiento.
- **Software determinista** para validaciones, políticas y registro de evidencia.

Principio clave: **la IA interpreta; el software controla.**

## 2. Componentes

### 2.1 Frontend (CLI o Web mínima)
- Captura de historia de usuario.
- Visualización de artefactos y expediente.
- Aprobación/rechazo manual.

### 2.2 Orquestador (Backend)
- Valida entrada.
- Llama al generador (LLM).
- Ejecuta validaciones.
- Llama al decisor (modelo tipado o LLM validado).
- Aplica política de negocio.
- Genera expediente.

### 2.3 Generador (LLM)
- Prompt estructurado que produce JSON con:
  - `codigo`
  - `tests`
  - `documentacion`
  - `resumen`
- Debe devolver **solo JSON válido**.

### 2.4 Validador determinista
- Ejecuta tests en sandbox.
- Lint básico.
- Verifica esquema JSON (campos requeridos, tipos).

### 2.5 Decisor
- Ruta A (preferida): modelo tipado con probabilidad de aprobación (`p_aprobar`).
- Ruta B (fallback): LLM que devuelve `{aprobado: bool}` + validación explícita.

### 2.6 Registro de evidencia
- Guarda input, artefactos, resultados, decisión, acción final.
- Etiquetas: VISTO / INFERIDO / DESCONOCIDO.

## 3. Flujo de datos

```
Historia de usuario
        │
        ▼
[Validación de entrada]
        │
        ▼
[LLM Generador] ──► {codigo, tests, docs}
        │
        ▼
[Validador determinista] ──► resultados (tests, lint, esquema)
        │
        ▼
[Decisor] ──► p_aprobar + decisión tipada
        │
        ▼
[Política de negocio] ──► APROBADO / REVISIÓN / RECHAZADO
        │
        ▼
[Expediente de evidencia] ──► Markdown/HTML
        │
        ▼
[Revisión humana opcional]
```

## 4. Contratos (esquemas)

### 4.1 Salida del generador
```json
{
  "codigo": "string",
  "tests": "string",
  "documentacion": "string",
  "resumen": "string"
}
```

### 4.2 Salida del decisor (Ruta A)
```json
{
  "decision": "aprobar|revisar|rechazar",
  "p_aprobar": 0.0,
  "motivo": "string"
}
```

### 4.3 Resultado de validación
```json
{
  "tests_pass": true,
  "lint_ok": true,
  "esquema_ok": true,
  "errores": []
}
```

## 5. Seguridad

- Ejecutar tests y lint en un subprocess, dentro de un directorio temporal y con timeout.
- Esta separación no es aislamiento a nivel de sistema operativo ni una frontera de seguridad para código hostil.
- Tratar toda salida del LLM como no confiable (validación estricta).
- No almacenar API keys en el código; usar variables de entorno.

## 6. Fallback local

- Si no hay API key cloud, usar Ollama (modelo local) como en Lab 15.
- El fallback no ofrece probabilidad calibrada; se valida manualmente.

## 7. Escalabilidad (futura)

- Cola de generaciones.
- Cache de resultados por hash de input.
- Multi-tenant con autenticación (fuera del MVP).
