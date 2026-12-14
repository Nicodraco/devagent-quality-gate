from __future__ import annotations

import json
import re

from .llm_client import LLMClient
from .models import RequirementsReview

_EXPLICITLY_UNSPECIFIED = re.compile(
    r"\b(?:no\s+(?:se\s+)?(?:especifica\w*|define\w*|determina\w*|indica\w*|"
    r"detalla\w*|establece\w*|aclara\w*|precisa\w*)|sin\s+(?:especificar|definir|"
    r"determinar|indicar|detallar|establecer|aclarar|precisar))\b",
    re.IGNORECASE,
)
_OPEN_ENDED_SCOPE = re.compile(
    r"\b(?:software|sistema|aplicaci[oó]n|app|plataforma|programa)\s+"
    r"(?:entero|entera|completo|completa)\b"
    r"|\btodo\s+(?:(?:el|la)\s+)?(?:software|sistema|aplicaci[oó]n|app|plataforma|programa)\b",
    re.IGNORECASE,
)

REQUIREMENTS_SYSTEM = """Eres un analista de requisitos de software.
Evalúa si la historia de usuario define suficiente información para implementar el
comportamiento solicitado sin inventar reglas de negocio.

Marca "completa": false si faltan decisiones que cambien el resultado esperado,
por ejemplo condiciones, límites, fórmulas, excepciones o criterios de aceptación.
Si el texto reconoce que una regla no está especificada, marca false y pregunta
qué debe definirse. Marca true solo cuando el comportamiento necesario está claro.
No solicites aclaraciones sobre convenciones simples que cualquier implementación
puede asumir sin cambiar el comportamiento esencial. Una historia breve como
"Función que suma dos números" está suficientemente especificada: asume dos entradas
numéricas y devuelve su suma aritmética. No la marques incompleta solo porque no indique
el tipo numérico o casos de prueba.
Una petición amplia como "hazme un software entero" tampoco define un producto
implementable: solicita propósito, usuarios, funciones prioritarias, plataforma y
criterios de aceptación antes de generar código.
Revisa cada regla de negocio mencionada por separado y enumera todas las que falten;
no te detengas tras encontrar la primera ambigüedad ni las combines en una pregunta genérica.
Por ejemplo, en una compra con descuento y envío gratis, revisa por separado el cálculo
y las condiciones del descuento, y los criterios para que el envío sea gratis. El envío
gratis no significa que el precio de los productos sea cero.

Devuelve EXCLUSIVAMENTE un JSON válido con esta forma:
{
  "completa": false,
  "ambiguedades": ["regla que no está definida"],
  "preguntas": ["pregunta concreta para aclararla"]
}

Si está completa, devuelve listas vacías para ambiguedades y preguntas.
"""


class RequirementsReviewService:
    def __init__(self, client: LLMClient | None = None) -> None:
        self.client = client or LLMClient()

    def review(self, historia: str) -> RequirementsReview:
        broad_scope = _OPEN_ENDED_SCOPE.search(historia)
        if broad_scope:
            scope = broad_scope.group(0)
            return RequirementsReview(
                completa=False,
                ambiguedades=[
                    f"El alcance '{scope}' no define un producto ni sus funciones."
                ],
                preguntas=[
                    "¿Qué problema debe resolver el software y quién lo utilizará?",
                    "¿Cuáles son las funciones principales que debe incluir la primera versión?",
                    "¿En qué plataforma se ejecutará y qué criterios definen que está terminado?",
                ],
            )

        explicit_gap = _EXPLICITLY_UNSPECIFIED.search(historia)
        if explicit_gap:
            missing_details = historia[explicit_gap.end() :].strip(" \t\r\n:,.!?;")
            detail = missing_details or "las reglas necesarias para implementar la historia"
            return RequirementsReview(
                completa=False,
                ambiguedades=[f"La historia deja sin definir: {detail}."],
                preguntas=[
                    (
                        "¿Qué reglas y condiciones concretas deben aplicarse en cada parte "
                        "que la historia indica como no especificada?"
                    )
                ],
            )

        raw = self.client.chat(
            REQUIREMENTS_SYSTEM,
            f"HISTORIA DE USUARIO:\n{historia}",
            json_mode=True,
        )
        review = RequirementsReview.model_validate(self._parse_json(raw))
        if not review.completa:
            if not review.ambiguedades:
                review.ambiguedades.append("Faltan detalles para definir el comportamiento esperado.")
            if not review.preguntas:
                review.preguntas.append(
                    "¿Qué reglas y condiciones deben cumplirse para considerar completa la historia?"
                )
        return review

    @staticmethod
    def _parse_json(raw: str) -> dict:
        raw = raw.strip()
        raw = re.sub(r"^```(?:json)?\s*", "", raw, flags=re.IGNORECASE)
        raw = re.sub(r"\s*```$", "", raw)
        try:
            data = json.loads(raw, strict=False)
        except json.JSONDecodeError:
            match = re.search(r"\{.*\}", raw, re.DOTALL)
            if not match:
                raise
            data = json.loads(match.group(0), strict=False)
        if not isinstance(data, dict):
            raise TypeError("La revisión de requisitos debe ser un objeto JSON.")
        return data
