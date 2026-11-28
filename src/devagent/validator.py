from __future__ import annotations

import time

from .models import GeneratedArtifact, ValidationResult
from .sandbox import SandboxRunner


class ValidatorService:
    def __init__(self, runner: SandboxRunner | None = None) -> None:
        self.runner = runner or SandboxRunner()

    def validate(self, artifact: GeneratedArtifact) -> ValidationResult:
        start = time.time()
        errores: list[str] = []

        # Esquema (ya validado por Pydantic al construir, pero verificamos campos no vacíos)
        esquema_ok = all(
            getattr(artifact, f) for f in ("codigo", "tests", "documentacion", "resumen")
        )
        if not esquema_ok:
            errores.append("Esquema incompleto: campos vacíos.")

        tests_pass, test_out = self.runner.run_tests(artifact.codigo, artifact.tests)
        if not tests_pass:
            errores.append(f"Tests fallaron:\n{test_out}")

        lint_ok, lint_out = self.runner.run_lint(artifact.codigo)
        if not lint_ok:
            errores.append(f"Lint falló:\n{lint_out}")

        return ValidationResult(
            tests_pass=tests_pass,
            lint_ok=lint_ok,
            esquema_ok=esquema_ok,
            errores=errores,
            duracion_s=round(time.time() - start, 3),
        )
