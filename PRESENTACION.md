# Guion — DevAgent Quality Gate

**Límite oficial:** 4 minutos y 5 diapositivas. Guion sugerido, 4:00 en total:

1. **Problema y solución — 0:25.** La generación de código sin controles reduce la confianza; DevAgent añade validación y trazabilidad.
2. **Arquitectura — 0:55.** Comparar el diseño inicial (usuario/CLI, generador, validación/decisión y expediente/revisión) con el flujo final, que explicita interfaz web, guardrails y evidencia.
3. **Ingeniería y trazabilidad — 0:50.** Mostrar ramas, issues/PRs, nueve pruebas unitarias aprobadas, modelo de datos y specs.
4. **AI Development Log — 0:50.** Explicar prompts, decisiones técnicas y resultados comprobados; no presentar porcentajes de rendimiento sin una medición reproducible.
5. **Demo y conclusión — 1:00.** En la web, generar una suma, mostrar tests/lint/esquema y el expediente; demostrar que el guardrail bloquea una entrada sospechosa. Cerrar con “acelerar sin sacrificar calidad”.

Probar Ollama y la interfaz antes de presentar. La ejecución de tests ocurre en un subprocess, directorio temporal y con timeout; no es aislamiento a nivel de sistema operativo.
