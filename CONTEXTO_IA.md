# CONTEXTO_IA — DevAgent Quality Gate

> **PROTOCOLO OBLIGATORIO PARA LA IA (leer antes de hacer cualquier cosa):**
> 1. Al iniciar una sesión, leer este archivo completo primero.
> 2. Luego leer `TODO.md` y `Planificacion/INDEX.md`.
> 3. Antes de modificar código o docs, verificar "Estado actual" y "Próximos pasos".
> 4. Al finalizar cambios, actualizar la sección "Estado actual" y "Próximos pasos" de este archivo.
> 5. Marcar tareas completadas en `TODO.md`.
> 6. Registrar decisiones importantes en la sección "Decisiones registradas".
> 7. Si se pierde contexto, este archivo + `TODO.md` + `Planificacion/INDEX.md` son suficientes para continuar.
> 8. No cambiar el alcance del MVP sin actualizar `Planificacion/00_VISION_Y_ALCANCE.md`.
>
> Este archivo es la fuente de verdad del proyecto. Mantenerlo siempre actualizado.

## 1. Resumen del proyecto

**Nombre:** DevAgent Quality Gate
**Repositorio GitHub:** https://github.com/Nicodraco/devagent-quality-gate
**Curso:** Tópicos Especiales II — Prof. Regis Rivera (proyecto final individual)
**Estudiante:** Nicolas Athanasiadis
**Objetivo:** Acelerar el ciclo de desarrollo de software con IA generativa sin sacrificar calidad, produciendo código + tests + docs validados y auditables.

## 2. Idea (oración para Teams)

Plataforma SaaS que acelera el ciclo de desarrollo de software convirtiendo historias de usuario en código, pruebas unitarias y documentación, validados automáticamente (tests, lint y reglas de calidad) y revisados por un humano antes de integrarse, dirigida a equipos pequeños y medianas empresas.

## 3. Estructura de carpetas

```
Semestral/
├── README.md
├── PRD.md
├── ARQUITECTURA.md
├── PLAN_SLICES.md
├── MODELO_DECISION.md
├── RIESGOS.md
├── BUSINESS.md
├── ENTREGA_CHECKLIST.md
├── TODO.md
├── CONTEXTO_IA.md          ← este archivo (actualizar siempre)
└── Planificacion/
    ├── INDEX.md
    ├── 00_VISION_Y_ALCANCE.md
    ├── 01_LOGICA_NEGOCIO.md
    ├── 02_ARQUITECTURA_DETALLADA.md
    ├── 03_MODELO_DATOS.md
    ├── 04_API_CONTRATOS.md
    ├── 05_FLUJO_USUARIO.md
    ├── 06_SEGURIDAD_GUARDRAILS.md
    ├── 07_PLAN_DESARROLLO.md
    ├── 08_TESTING_CALIDAD.md
    ├── 09_DEPLOY_OPERACIONES.md
    └── 10_METRICAS_KPI.md
```

(Cuando se cree código, agregar carpeta `src/` y `tests/`.)

## 4. Stack tecnológico

- Python 3.10+
- pydantic, requests, pytest, ruff
- LLM: OpenAI/Anthropic (cloud) o Ollama (local fallback)
- Ejecución de tests en sandbox (subprocess + timeout)

## 5. Convenciones

- Código en `src/devagent/`
- Tests en `tests/`
- Salida de ejecuciones en `out/<run_id>/`
- Logs en `logs/`
- Prompts y respuestas documentados en `docs/prompts/`
- Evidencias en `docs/evidencias/`

## 6. Estado actual

**Fase:** Implementación y demo local verificadas. Antes de enviar quedan publicar los cambios actuales en GitHub, ensayar los 4 minutos y subir los archivos a Teams.

**Completado:**
- Idea y alcance definidos.
- Documentación de negocio y técnica.
- Plan de slices y sprints.
- TODO y contexto inicial.
- Setup del proyecto Python (pyproject.toml).
- Modelos Pydantic (models.py).
- LLMClient (OpenAI + Ollama).
- GeneratorService con prompt estructurado.
- CLI `generate` funcional con validación y decisión.
- SandboxRunner (subprocess + timeout + temp dir).
- ValidatorService (tests + lint + esquema).
- DecisionService (probabilidad + política + fallback).
- CLI `decide` con umbral configurable.
- EvidenceService (expediente Markdown/JSON).
- CLI `review` y `report`.
- Guardrails de entrada y salida.
- Interfaz web (FastAPI + HTML) para demo.
- Tests unitarios (9 pasan).
- Demo local con Ollama: generación aprobada con tests, lint y esquema correctos (`docs/evidencias/ejecuciones/cli-aprobado/`).
- Pruebas Playwright web: generación aprobada y guardrail E2E aprobado (`docs/evidencias/ejecuciones/web-aprobado/`).
- Guardrail de inyección verificado: la CLI rechaza la entrada antes de llamar al LLM.
- Presentación PPTX ajustada a 5 diapositivas, con diseño inicial y arquitectura final, guion de 4 minutos y datos verificables.
- Checklist contrastado con la guía oficial; métricas no comprobadas retiradas de las diapositivas.
- Repositorio GitHub público con `main`, `dev` y `v0.1.0`; issues #1–#3 cerrados y PR #4–#5 mergeados.
- Specs completas (outcome, architecture, business-rules, api, acceptance-criteria, ai-log).
- Multiagentes y roles documentados.
- Deployment y feedback documentados.
- ZIP de entrega limpio y organizado, sin ZIP anidado ni cachés (`Semestral_Entrega.zip`, junto a la carpeta `Semestral`).

**Pendiente (manual):**
- Enviar proyecto en MS Teams "Proyecto Final" antes del 16/12 5:30 PM.
- Presentación (máx. 4 min, 5 diapositivas) el 14/12.
- Asistir a exposiciones de compañeros.

## 7. Próximos pasos

1. Publicar en GitHub los commits locales y cambios finales, verificando `origin/main`.
2. Ensayar el guion para no superar cuatro minutos y probar la interfaz en el equipo de exposición.
3. Subir `Semestral_Entrega.zip` y el enlace del repositorio a MS Teams "Proyecto Final" antes del 16/12 5:30 PM.

## 8. Reglas para la IA

- Leer este archivo al inicio de cada sesión.
- Actualizar "Estado actual" y "Próximos pasos" al finalizar.
- No cambiar el alcance del MVP sin actualizar `00_VISION_Y_ALCANCE.md`.
- Registrar decisiones importantes en `CONTEXTO_IA.md`.
- Mantener `TODO.md` sincronizado con el progreso real.
- Si se pierde contexto, este archivo + `INDEX.md` + `TODO.md` son suficientes para continuar.

## 9. Decisiones registradas

- 2026-11-24: Implementado Slice 1 con LLMClient soportando OpenAI y Ollama; generador devuelve JSON validado con Pydantic.
- 2026-11-28: Inicializado repositorio Git con commits identificables (humano/agente), issues y PRs documentados.
- 2026-11-28: Agregados specs (outcome, architecture, business-rules, api, acceptance-criteria, ai-log) y docs (agents, deployment, feedback, changelog).
- 2026-12-14: Se verificó generación local y guardrail; se actualizaron las diapositivas para separar diseño inicial/final y usar solo cifras comprobables.

## 10. Referencias clave

- `Planificacion/INDEX.md` — índice de documentación técnica.
- `TODO.md` — orden de implementación.
- `ENTREGA_CHECKLIST.md` — entregables finales.
- `COMO_LEVANTAR.md` — cómo levantar y revisar el proyecto.
- Laboratorios del curso: Lab 14 (n8n), Lab 15 (Jev/LLM), Parcial 1/2.

## 11. Protocolo de actualización (para la IA)

Al finalizar cada sesión de trabajo, la IA debe:
1. Actualizar "Estado actual" con lo completado.
2. Actualizar "Próximos pasos" con las siguientes tareas.
3. Marcar checkboxes en `TODO.md`.
4. Agregar decisiones nuevas en "Decisiones registradas".
5. Guardar este archivo.

Si la IA pierde contexto, debe leer este archivo primero, luego `TODO.md`, luego `Planificacion/INDEX.md`, y continuar desde "Próximos pasos".
