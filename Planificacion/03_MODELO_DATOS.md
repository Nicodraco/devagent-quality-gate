# 03 — Modelo de Datos

## Esquemas (Pydantic)

### GeneratedArtifact
```python
class GeneratedArtifact(BaseModel):
    codigo: str
    tests: str
    documentacion: str
    resumen: str
```

### ValidationResult
```python
class ValidationResult(BaseModel):
    tests_pass: bool
    lint_ok: bool
    esquema_ok: bool
    errores: list[str] = []
    duracion_s: float
```

### Decision
```python
class Decision(BaseModel):
    tipo: Literal["APROBADO", "REVISION_MANUAL", "RECHAZADO"]
    p_aprobar: float
    motivo: str
    origen: Literal["IA", "HUMANO"]
```

### Expediente
```python
class Expediente(BaseModel):
    id: str
    historia: str
    artefacto: GeneratedArtifact
    validacion: ValidationResult
    decision: Decision
    accion_final: str
    etiquetas: list[str]
    creado_en: datetime
```

## Estructura de archivos generados

```
out/<run_id>/
├── input.txt
├── artifact.json
├── codigo.py
├── tests.py
├── README.md
├── validacion.json
├── decision.json
└── expediente.md
```
