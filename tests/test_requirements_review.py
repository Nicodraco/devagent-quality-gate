import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from devagent.models import Decision, GeneratedArtifact, RequirementsReview, ValidationResult
from devagent.requirements import RequirementsReviewService


class StubClient:
    def __init__(self, response: str) -> None:
        self.response = response
        self.system_prompt = ""
        self.user_prompt = ""
        self.calls = 0

    def chat(self, system: str, user: str, json_mode: bool = False) -> str:
        self.calls += 1
        self.system_prompt = system
        self.user_prompt = user
        assert json_mode is True
        return self.response


def test_requirements_review_parses_structured_response():
    client = StubClient(
        '```json\n{"completa": false, "ambiguedades": ["Falta el mínimo '
        'para envío gratis."], "preguntas": ["¿Cuál es ese mínimo?"]}\n```'
    )

    review = RequirementsReviewService(client).review(
        "Compra con descuento y envío gratuito en ciertas compras."
    )

    assert review.completa is False
    assert review.preguntas == ["¿Cuál es ese mínimo?"]
    assert "HISTORIA DE USUARIO:" in client.user_prompt


def test_explicitly_unspecified_story_is_routed_to_manual_review_without_llm():
    client = StubClient('{"completa": true, "ambiguedades": [], "preguntas": []}')
    story = (
        "Calcula el precio final con descuento y envío gratis, pero no se especifican "
        "las reglas del descuento ni cuándo aplica el envío gratis."
    )

    review = RequirementsReviewService(client).review(story)

    assert review.completa is False
    assert "reglas del descuento ni cuándo aplica el envío gratis" in review.ambiguedades[0]
    assert review.preguntas
    assert client.calls == 0


def test_simple_sum_is_treated_as_a_conventional_complete_request():
    client = StubClient('{"completa": true, "ambiguedades": [], "preguntas": []}')

    review = RequirementsReviewService(client).review("Función que suma dos números.")

    assert review.completa is True
    assert client.calls == 1
    assert "suma dos números" in client.system_prompt


def test_open_ended_software_request_is_routed_to_manual_review_without_llm():
    client = StubClient('{"completa": true, "ambiguedades": [], "preguntas": []}')

    review = RequirementsReviewService(client).review("Hazme un software entero.")

    assert review.completa is False
    assert len(review.preguntas) >= 3
    assert "no define un producto" in review.ambiguedades[0]
    assert client.calls == 0


@pytest.mark.parametrize(
    "story",
    [
        (
            "Calcula el precio final con descuento y envío gratis, pero no se especifican "
            "las reglas del descuento ni cuándo aplica el envío gratis."
        ),
        "Hazme un software entero.",
    ],
)
def test_incomplete_story_returns_manual_review_without_generation(monkeypatch, tmp_path, story):
    pytest.importorskip("fastapi")
    from fastapi.responses import JSONResponse

    from devagent import web

    class UnexpectedGenerator:
        def __init__(self) -> None:
            pytest.fail("No debe generarse código mientras falten requisitos.")

    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(web, "validate_input", lambda historia: (True, []))
    monkeypatch.setattr(web, "GeneratorService", UnexpectedGenerator)

    response = web.api_generate(web.GenerateRequest(historia=story))
    data = json.loads(response.body)

    assert isinstance(response, JSONResponse)
    assert data["decision"]["tipo"] == "REVISION_MANUAL"
    assert data["decision"]["p_aprobar"] is None
    assert data["artifact"] is None
    assert data["validation"] is None
    assert data["requirements_review"]["completa"] is False
    assert data["requirements_review"]["preguntas"]
    assert "No generado" in data["expediente_md"]
    assert "No aplica" in data["expediente_md"]
    run_dir = Path("out") / data["run_id"]
    assert (run_dir / "requirements_review.json").exists()
    assert not (run_dir / "artifact.json").exists()


def test_complete_story_continues_through_existing_flow(monkeypatch, tmp_path):
    pytest.importorskip("fastapi")
    from devagent import web

    review = RequirementsReview(completa=True)
    artifact = GeneratedArtifact(
        codigo="def suma(a, b):\n    return a + b\n",
        tests="def test_suma():\n    assert suma(1, 2) == 3\n",
        documentacion="Suma dos números.",
        resumen="Suma dos números.",
    )
    validation = ValidationResult(tests_pass=True, lint_ok=True, esquema_ok=True)

    class StubRequirements:
        def review(self, historia: str) -> RequirementsReview:
            return review

    class StubGenerator:
        def generate(self, historia: str) -> GeneratedArtifact:
            return artifact

    class StubValidator:
        def validate(self, generated: GeneratedArtifact) -> ValidationResult:
            return validation

    class StubDecision:
        def __init__(self, threshold: float) -> None:
            self.threshold = threshold

        def decide(
            self, generated: GeneratedArtifact, result: ValidationResult
        ) -> Decision:
            return Decision(tipo="APROBADO", p_aprobar=0.9, motivo="Todo correcto.")

    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(web, "validate_input", lambda historia: (True, []))
    monkeypatch.setattr(web, "validate_output", lambda codigo: (True, []))
    monkeypatch.setattr(web, "RequirementsReviewService", StubRequirements)
    monkeypatch.setattr(web, "GeneratorService", StubGenerator)
    monkeypatch.setattr(web, "ValidatorService", StubValidator)
    monkeypatch.setattr(web, "DecisionService", StubDecision)

    response = web.api_generate(web.GenerateRequest(historia="Suma dos números."))
    data = json.loads(response.body)

    assert data["decision"]["tipo"] == "APROBADO"
    assert data["artifact"]["codigo"] == artifact.codigo
    assert data["requirements_review"]["completa"] is True
    assert data["validation"]["tests_pass"] is True


def test_new_run_id_does_not_overwrite_existing_run(monkeypatch, tmp_path):
    pytest.importorskip("fastapi")
    from devagent import web

    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(web.time, "time", lambda: 1234567890)
    (Path("out") / "run_1234567890").mkdir(parents=True)

    assert web._new_run_id() == "run_1234567890_1"


def test_web_page_explains_pre_generation_manual_review():
    pytest.importorskip("fastapi")
    from devagent.web import index

    page = index()

    assert "Requisitos por aclarar" in page
    assert "Probabilidad" in page
    assert "revisión manual antes de generar" in page
