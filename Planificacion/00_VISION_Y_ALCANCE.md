# 00 — Visión y Alcance (Planificación)

## Visión

DevAgent Quality Gate convierte una historia de usuario en un **paquete de entrega verificable**: código + tests + documentación + expediente de evidencia, con una decisión tipada y revisión humana.

## Alcance del MVP

- Lenguaje: Python.
- Tipo de módulo: funciones puras (sin I/O externo).
- Interfaz: CLI.
- Validaciones: tests (pytest/unittest), lint (ruff/flake8), esquema JSON.
- Decisión: modelo tipado o LLM validado con umbrales.
- Evidencia: Markdown + JSON.

## Fuera de alcance

- Multi-lenguaje, integraciones Git, despliegue, multi-tenant, billing real.

## Criterios de éxito del MVP

- 10 casos de prueba con decisión correcta ≥ 80%.
- Tiempo promedio < 60s por caso.
- 0 ejecuciones de código sin sandbox.
