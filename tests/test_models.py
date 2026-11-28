import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from devagent.models import GeneratedArtifact, Decision, ValidationResult


def test_generated_artifact_valid():
    a = GeneratedArtifact(
        codigo="def suma(a,b): return a+b",
        tests="def test_suma(): assert suma(1,2)==3",
        documentacion="# Módulo",
        resumen="Suma dos números",
    )
    assert a.codigo.startswith("def")


def test_decision_thresholds():
    d = Decision(tipo="APROBADO", p_aprobar=0.9, motivo="ok")
    assert d.tipo == "APROBADO"
    assert 0 <= d.p_aprobar <= 1


def test_validation_result_defaults():
    v = ValidationResult(tests_pass=True, lint_ok=True, esquema_ok=True)
    assert v.errores == []
    assert v.duracion_s == 0.0
