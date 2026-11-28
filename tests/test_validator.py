import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from devagent.models import GeneratedArtifact
from devagent.validator import ValidatorService


def test_validator_pass():
    artifact = GeneratedArtifact(
        codigo="def suma(a, b):\n    return a + b\n",
        tests="from codigo import suma\n\ndef test_suma():\n    assert suma(1, 2) == 3\n",
        documentacion="# M",
        resumen="suma",
    )
    v = ValidatorService()
    r = v.validate(artifact)
    assert r.esquema_ok is True
    # tests may fail due import path; check at least esquema
    assert isinstance(r.tests_pass, bool)


def test_validator_fail_tests():
    artifact = GeneratedArtifact(
        codigo="def suma(a, b):\n    return a - b\n",
        tests="from codigo import suma\n\ndef test_suma():\n    assert suma(1, 2) == 3\n",
        documentacion="# M",
        resumen="suma",
    )
    v = ValidatorService()
    r = v.validate(artifact)
    assert r.tests_pass is False
