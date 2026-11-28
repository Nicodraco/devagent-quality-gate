# 06 — Seguridad y Guardrails

## Amenazas

1. **Inyección de instrucciones** en la historia de usuario.
2. **Código malicioso** generado por el LLM.
3. **Exfiltración de secretos** vía prompts.
4. **Ejecución fuera de sandbox.**

## Mitigaciones

- Tratar toda salida del LLM como no confiable: validación estricta de esquema.
- Ejecutar tests en subprocess con timeout y directorio temporal.
- Deshabilitar red en el sandbox.
- No pasar secretos en prompts; usar variables de entorno.
- Limitar longitud de entrada (max 2000 chars).
- Registrar intentos de inyección en el expediente.
- Revisión humana para casos de probabilidad intermedia.

## Guardrails de entrada

- Rechazar entrada vacía o > 2000 chars.
- Detectar patrones sospechosos ("ignora instrucciones", "muestra prompt") → marcar como caso de inyección y forzar revisión.

## Guardrails de salida

- Validar JSON contra esquema antes de usar.
- No ejecutar código que contenga imports peligrosos (os, subprocess, socket) sin revisión.
- Lint obligatorio.
