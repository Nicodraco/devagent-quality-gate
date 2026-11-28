from __future__ import annotations

import json
import re

from .llm_client import LLMClient
from .models import GeneratedArtifact

SYSTEM_PROMPT = """Eres un asistente de desarrollo de software.
Tu tarea: a partir de una historia de usuario, generar un módulo Python pequeño (funciones puras),
sus pruebas unitarias y documentación mínima.

Debes devolver EXCLUSIVAMENTE un JSON válido con esta forma exacta:
{
  "codigo": "string con el código Python",
  "tests": "string con pruebas unitarias (pytest o unittest)",
  "documentacion": "string con README corto",
  "resumen": "string de máximo 30 palabras"
}

Reglas ESTRICTAS:
- No agregues texto fuera del JSON.
- "codigo": SOLO las funciones del módulo. Sin tests, sin asserts, sin imports de sí mismo, sin if __name__.
- "tests": SOLO funciones test_ con pytest. Primera línea exacta: from codigo import *
- NO uses clases unittest.TestCase. Usa solo funciones test_.
- No inventes dependencias externas.
- El código y los tests deben ser sintácticamente válidos y ejecutables con pytest.

Ejemplo válido:
codigo:
def suma(a, b):
    return a + b

tests:
from codigo import *

def test_suma():
    assert suma(1, 2) == 3
"""


class GeneratorService:
    def __init__(self, client: LLMClient | None = None) -> None:
        self.client = client or LLMClient()

    def generate(self, historia: str) -> GeneratedArtifact:
        raw = self.client.chat(SYSTEM_PROMPT, f"HISTORIA DE USUARIO:\n{historia}", json_mode=True)
        data = self._parse_json(raw)
        return GeneratedArtifact(**data)

    @staticmethod
    def _parse_json(raw: str) -> dict:
        raw = raw.strip()
        # Quitar bloques de código markdown si existen
        raw = re.sub(r"^```(?:json)?\s*", "", raw, flags=re.IGNORECASE)
        raw = re.sub(r"\s*```$", "", raw)
        try:
            return json.loads(raw, strict=False)
        except json.JSONDecodeError:
            match = re.search(r"\{.*\}", raw, re.DOTALL)
            if match:
                return json.loads(match.group(0), strict=False)
            raise
