# PRD — DevAgent Quality Gate

## 1. Problema

Los equipos pequeños y medianas empresas necesitan entregar software rápido, pero la generación de código con IA suele producir artefactos **sin validación**: pruebas que no pasan, dependencias inventadas o documentación inconsistente. El resultado es deuda técnica y pérdida de confianza en la IA.

## 2. Visión

Ser el “quality gate” de la generación de código con IA: **acelerar la producción de módulos de software** y garantizar que cada entrega incluya código, pruebas y documentación **validados y auditables**.

## 3. Usuarios objetivo

- **Desarrollador individual / equipo pequeño** que quiere prototipar módulos rápido.
- **Tech lead** que necesita revisar entregas de IA con evidencia.
- **Empresa (SMB)** que busca reducir tiempo de desarrollo sin sacrificar calidad.

## 4. Casos de uso principales

1. **Generar módulo desde historia de usuario**
   - Input: “Función que calcula el total de una factura con propina opcional.”
   - Output: código + tests + README + evidencia.

2. **Validar artefacto generado**
   - Ejecutar tests, lint y verificar esquema de salida.
   - Registrar resultado en expediente.

3. **Decidir aprobación**
   - Política basada en probabilidad/umbral: aprobar, pedir revisión o rechazar.

4. **Revisar expediente**
   - Ver qué se generó, qué se validó y qué decidió el sistema/humano.

## 5. Requisitos funcionales

### RF-01 Generación
- El sistema recibe una historia de usuario en texto.
- Genera un módulo en Python con funciones acotadas.
- Genera pruebas unitarias ejecutables.
- Genera documentación mínima (README del módulo).

### RF-02 Validación determinista
- Ejecutar pruebas unitarias y reportar pass/fail.
- Ejecutar lint básico (estilo/formato).
- Verificar que la salida del LLM cumpla un esquema JSON tipado.

### RF-03 Decisión tipada
- Producir una decisión con probabilidad de “aprobación automática”.
- Aplicar política de negocio con umbrales configurables:
  - `p >= 0.80` → APROBADO
  - `0.45 <= p < 0.80` → REVISIÓN MANUAL
  - `p < 0.45` → RECHAZADO

### RF-04 Guardrails
- Validar entrada (texto no vacío, longitud razonable).
- Manejar salidas inválidas del LLM (reintentar o marcar como rechazado).
- No ejecutar código generado sin sandbox/limitación.

### RF-05 Evidencia y trazabilidad
- Guardar expediente con: input, artefactos generados, resultados de validación, decisión, acción final.
- Etiquetar como VISTO / INFERIDO / DESCONOCIDO cuando aplique.

### RF-06 Revisión humana
- Permitir al usuario aprobar/rechazar/modificar la decisión automática.
- Registrar la decisión humana en el expediente.

## 6. Requisitos no funcionales

- **Seguridad:** no ejecutar código generado en el host sin aislamiento; tratar salida del LLM como no confiable.
- **Privacidad:** no enviar código sensible a proveedores cloud sin consentimiento; soportar modelo local (Ollama).
- **Reproducibilidad:** mismas entradas + mismos parámetros → mismos artefactos (cuando sea determinista).
- **Observabilidad:** logs de ejecución y métricas básicas (tiempo, tasa de aprobación, tasa de fallos de tests).

## 7. Historias de usuario

- Como desarrollador, quiero generar un módulo con tests a partir de una descripción, para prototipar más rápido.
- Como tech lead, quiero ver evidencia de validación, para confiar en el artefacto.
- Como usuario, quiero poder ajustar el umbral de aprobación, para controlar el riesgo.

## 8. Criterios de aceptación (MVP)

- [ ] Dado un input válido, el sistema genera código + tests + README.
- [ ] Los tests generados se ejecutan y se reporta pass/fail.
- [ ] La salida del LLM se valida contra un esquema JSON.
- [ ] Se aplica política de decisión con umbral configurable.
- [ ] Se genera un expediente de evidencia en Markdown/HTML.
- [ ] Se maneja un caso ambiguo (probabilidad intermedia → revisión manual).
- [ ] Se maneja un intento de inyección de instrucciones sin romper el flujo.

## 9. Métricas de éxito

- Tasa de artefactos que pasan tests en primer intento.
- Tiempo promedio de generación + validación.
- % de decisiones que requieren revisión humana.
- Satisfacción del usuario (feedback simple).

## 10. Fuera de alcance (reiterado)

Integraciones con repositorios, multi-lenguaje, despliegue automático, backend empresarial completo.
