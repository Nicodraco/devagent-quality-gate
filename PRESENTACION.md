# Guion — DevAgent Quality Gate

**Límite oficial:** 4 minutos y 5 diapositivas. Guion sugerido, 4:00 en total:

1. **Problema y solución — 0:25.** La generación de código sin controles reduce la confianza; DevAgent añade validación y trazabilidad.
2. **Arquitectura — 0:55.** Mostrar el diagrama original exacto y compararlo con el flujo actual, que agrega revisión de requisitos antes de generar.
3. **Ingeniería y trazabilidad — 0:50.** Mostrar ramas, issues/PRs, 18 pruebas unitarias aprobadas, modelo de datos y specs.
4. **AI Development Log — 0:50.** Explicar prompts, decisiones técnicas y resultados comprobados; no presentar porcentajes de rendimiento sin una medición reproducible.
5. **Demo y conclusión — 1:00.** En la web, mostrar una suma aprobada y `Hazme un software entero.` en revisión manual, sin generar código hasta aclarar el alcance. Mencionar que tests/esquema fallidos se rechazan automáticamente. Cerrar con “acelerar sin sacrificar calidad”.

Probar Ollama y la interfaz antes de presentar. La ejecución de tests ocurre en un subprocess, directorio temporal y con timeout; no es aislamiento a nivel de sistema operativo.
