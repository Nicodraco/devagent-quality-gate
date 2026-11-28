# Acceptance Criteria Spec — DevAgent Quality Gate

- [ ] Dado un input válido, el sistema genera código + tests + README.
- [ ] Los tests generados se ejecutan y se reporta pass/fail.
- [ ] La salida del LLM se valida contra esquema JSON.
- [ ] Se aplica política de decisión con umbral configurable.
- [ ] Se genera expediente de evidencia en Markdown/JSON.
- [ ] Se maneja caso ambiguo (probabilidad intermedia → revisión manual).
- [ ] Se maneja intento de inyección sin romper el flujo.
- [ ] 0 ejecuciones de código fuera de sandbox.
