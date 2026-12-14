# Proyecto Final — Tópicos Especiales II

**Repositorio:** https://github.com/Nicodraco/devagent-quality-gate

**Estudiante:** Nicolas Athanasiadis
**Curso:** Tópicos Especiales II — Prof. Regis Rivera
**Entrega:** Proyecto Final (tema libre, individual)

## Nombre del proyecto (idea)

**DevAgent Quality Gate** — Plataforma SaaS que acelera el ciclo de desarrollo de software convirtiendo historias de usuario en código, pruebas unitarias y documentación, validados automáticamente y revisados por un humano antes de integrarse.

## Resumen ejecutivo

DevAgent Quality Gate es un asistente de desarrollo con IA que recibe una historia de usuario en lenguaje natural y produce un **paquete de entrega** compuesto por:

1. Código fuente de un módulo pequeño y acotado.
2. Pruebas unitarias ejecutables.
3. Documentación mínima (README del módulo).
4. Un **expediente de evidencia** con resultados de validación y la decisión final.

La plataforma no busca “generar código sin control”. Antes de generar, revisa si la historia define suficiente alcance; requisitos faltantes o una petición abierta como “hazme un software entero” se derivan a revisión manual, sin generar código. Las historias suficientemente concretas pasan por validaciones deterministas (tests, lint, esquema) y una decisión tipada con umbral configurable.

## Objetivo del proyecto

Demostrar cómo utilizar IA generativa (apalancada con agentes) para acelerar el ciclo completo de desarrollo de software **sin sacrificar calidad**, aplicando los conceptos vistos en el semestre:

- IA generativa y agentes.
- Salida estructurada (JSON tipado).
- Modelo de decisión con probabilidad y umbrales.
- Separación entre reglas de interpretación (LLM) y reglas de negocio (software).
- Validación, guardrails y revisión humana.
- Pruebas unitarias y trazabilidad/evidencia.

## Alcance (MVP)

**Dentro del alcance**
- Entrada: una historia de usuario en texto.
- Revisión previa de requisitos para pedir aclaraciones cuando faltan reglas de negocio o alcance.
- Salida: módulo en **Python** (funciones acotadas) + pruebas unitarias con `unittest`/`pytest` + README corto.
- Validaciones automáticas: ejecución de tests, lint básico, verificación de esquema de salida.
- Decisión: `APROBADO` / `REVISIÓN MANUAL` / `RECHAZADO`, con umbral configurable.
- Interfaz: CLI o web mínima + reporte de evidencias en Markdown/HTML.
- Evidencias: capturas/logs de ejecución, tabla de decisiones, caso ambiguo, intento de inyección de instrucciones.

**Fuera del alcance (explícito)**
- Integración con GitHub/Jira/GitLab.
- Múltiples lenguajes de programación.
- Despliegue automático a producción.
- Backend empresarial multi-tenant completo.
- Clonación de productos de terceros.

## Estructura del repositorio de documentación

```
Semestral/
├── README.md                 # Este archivo
├── PRD.md                    # Requisitos del producto
├── ARQUITECTURA.md           # Arquitectura y flujo
├── PLAN_SLICES.md            # Plan de slices verticales
├── MODELO_DECISION.md        # Modelo de decisión y umbrales
├── RIESGOS.md                # Riesgos y mitigaciones
├── BUSINESS.md               # Modelo de negocio
├── ENTREGA_CHECKLIST.md      # Checklist de entrega final
├── TODO.md                   # Orden de implementación
├── CONTEXTO_IA.md            # Contexto para IA (leer/actualizar siempre)
├── COMO_LEVANTAR.md          # Cómo levantar y revisar el proyecto
└── Planificacion/            # Planificación detallada
    └── INDEX.md
```

## Estado

Implementación y pruebas verificadas (`18` pasan). La rama `main` se sincroniza con los cambios de revisión de requisitos incluidos en el paquete de entrega. Antes del envío, consulta `ENTREGA_CHECKLIST.md` y ensaya la exposición dentro del límite oficial de cuatro minutos. Repositorio: https://github.com/Nicodraco/devagent-quality-gate
