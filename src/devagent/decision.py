from __future__ import annotations

import json
import os
import re

from requests import RequestException

from .llm_client import LLMClient
from .models import Decision, GeneratedArtifact, ValidationResult

DECISION_SYSTEM = """Eres un evaluador de calidad de código.
Dado un artefacto generado (código, tests, docs) y su resultado de validación, evalúa la probabilidad de que el artefacto sea aprobado automáticamente.

Devuelve EXCLUSIVAMENTE un JSON válido:
{
  "p_aprobar": 0.0,
  "motivo": "razón breve"
}

Donde p_aprobar es un número entre 0 y 1.
Considera: tests pasan, lint ok, claridad del código, cobertura de casos, documentación.
"""


class DecisionService:
    def __init__(self, client: LLMClient | None = None, threshold: float | None = None) -> None:
        self.client = client or LLMClient()
        self.threshold = threshold if threshold is not None else float(os.getenv("APPROVAL_THRESHOLD", "0.80"))

    def decide(
        self, artifact: GeneratedArtifact, validation: ValidationResult
    ) -> Decision:
        # Regla determinista: si tests fallan o esquema inválido → rechazar
        if not validation.tests_pass or not validation.esquema_ok:
            return Decision(
                tipo="RECHAZADO",
                p_aprobar=0.0,
                motivo="Tests o esquema fallaron; rechazo automático.",
                origen="IA",
            )

        # Pedir probabilidad al LLM
        user = (
            f"VALIDACIÓN:\n{validation.model_dump_json(indent=2)}\n\n"
            f"CÓDIGO:\n{artifact.codigo}\n\n"
            f"TESTS:\n{artifact.tests}\n\n"
            f"DOCS:\n{artifact.documentacion}\n"
        )
        try:
            raw = self.client.chat(DECISION_SYSTEM, user, json_mode=True)
            data = self._parse_json(raw)
            p = float(data.get("p_aprobar", 0.5))
            p = max(0.0, min(1.0, p))
            motivo = str(data.get("motivo", "Sin motivo."))
        except (
            RequestException,
            RuntimeError,
            ValueError,
            TypeError,
            AttributeError,
            KeyError,
            IndexError,
            OverflowError,
        ) as e:
            # Fallback heurístico
            p = 0.85 if validation.lint_ok else 0.6
            motivo = f"Fallback heurístico (error LLM: {e})"

        if p >= self.threshold:
            tipo = "APROBADO"
        elif p >= 0.45:
            tipo = "REVISION_MANUAL"
        else:
            tipo = "RECHAZADO"

        return Decision(tipo=tipo, p_aprobar=p, motivo=motivo, origen="IA")

    @staticmethod
    def _parse_json(raw: str) -> dict:
        raw = raw.strip()
        raw = re.sub(r"^```(?:json)?\s*", "", raw, flags=re.IGNORECASE)
        raw = re.sub(r"\s*```$", "", raw)
        try:
            return json.loads(raw, strict=False)
        except json.JSONDecodeError:
            match = re.search(r"\{.*\}", raw, re.DOTALL)
            if match:
                return json.loads(match.group(0), strict=False)
            raise
