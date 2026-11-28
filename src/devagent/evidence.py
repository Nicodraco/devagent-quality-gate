from __future__ import annotations

from pathlib import Path

from .models import Decision, Expediente, GeneratedArtifact, ValidationResult


class EvidenceService:
    def build(
        self,
        run_id: str,
        historia: str,
        artifact: GeneratedArtifact,
        validation: ValidationResult,
        decision: Decision,
        accion_final: str,
        etiquetas: list[str] | None = None,
    ) -> Expediente:
        return Expediente(
            id=run_id,
            historia=historia,
            artefacto=artifact,
            validacion=validation,
            decision=decision,
            accion_final=accion_final,
            etiquetas=etiquetas or ["VISTO: codigo.py", "VISTO: tests.py", "INFERIDO: calidad"],
        )

    @staticmethod
    def to_markdown(exp: Expediente) -> str:
        lines = []
        lines.append(f"# Expediente {exp.id}\n")
        lines.append("## Historia\n")
        lines.append(exp.historia + "\n")
        lines.append("## Artefacto\n")
        lines.append("- codigo.py (VISTO)")
        lines.append("- tests.py (VISTO)")
        lines.append("- README.md (INFERIDO)\n")
        lines.append("## Validación\n")
        if exp.validacion:
            lines.append(f"- tests_pass: {exp.validacion.tests_pass}")
            lines.append(f"- lint_ok: {exp.validacion.lint_ok}")
            lines.append(f"- esquema_ok: {exp.validacion.esquema_ok}")
            lines.append(f"- duracion_s: {exp.validacion.duracion_s}")
            if exp.validacion.errores:
                lines.append("- errores:")
                for e in exp.validacion.errores:
                    lines.append(f"  - {e}")
        lines.append("\n## Decisión\n")
        if exp.decision:
            lines.append(f"- tipo: {exp.decision.tipo}")
            lines.append(f"- p_aprobar: {exp.decision.p_aprobar}")
            lines.append(f"- motivo: {exp.decision.motivo}")
            lines.append(f"- origen: {exp.decision.origen}")
        lines.append(f"\n## Acción final\n{exp.accion_final}\n")
        lines.append("## Etiquetas\n")
        for t in exp.etiquetas:
            lines.append(f"- {t}")
        return "\n".join(lines)

    def save(self, run_dir: Path, exp: Expediente) -> None:
        run_dir.mkdir(parents=True, exist_ok=True)
        (run_dir / "expediente.json").write_text(exp.model_dump_json(indent=2), encoding="utf-8")
        (run_dir / "expediente.md").write_text(self.to_markdown(exp), encoding="utf-8")
