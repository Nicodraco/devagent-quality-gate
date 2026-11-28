from __future__ import annotations

from datetime import datetime
from typing import Literal

from pydantic import BaseModel, Field, field_validator


class GeneratedArtifact(BaseModel):
    codigo: str = Field(min_length=1)
    tests: str = Field(min_length=1)
    documentacion: str = Field(min_length=1)
    resumen: str = Field(min_length=1)


class ValidationResult(BaseModel):
    tests_pass: bool
    lint_ok: bool
    esquema_ok: bool
    errores: list[str] = Field(default_factory=list)
    duracion_s: float = 0.0


class Decision(BaseModel):
    tipo: Literal["APROBADO", "REVISION_MANUAL", "RECHAZADO"]
    p_aprobar: float = Field(ge=0.0, le=1.0)
    motivo: str
    origen: Literal["IA", "HUMANO"] = "IA"

    @field_validator("p_aprobar")
    @classmethod
    def _round(cls, v: float) -> float:
        return round(v, 4)


class Expediente(BaseModel):
    id: str
    historia: str
    artefacto: GeneratedArtifact
    validacion: ValidationResult | None = None
    decision: Decision | None = None
    accion_final: str = ""
    etiquetas: list[str] = Field(default_factory=list)
    creado_en: datetime = Field(default_factory=datetime.utcnow)
