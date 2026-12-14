from __future__ import annotations

from pathlib import Path

from .models import Decision, Expediente, GeneratedArtifact, RequirementsReview, ValidationResult


class EvidenceService:
    def build(
        self,
        run_id: str,
        historia: str,
        artifact: GeneratedArtifact | None,
        validation: ValidationResult | None,
        decision: Decision,
        accion_final: str,
        etiquetas: list[str] | None = None,
        revision_requisitos: RequirementsReview | None = None,
    ) -> Expediente:
        if etiquetas is None:
            etiquetas = (
                ["VISTO: codigo.py", "VISTO: tests.py", "INFERIDO: calidad"]
                if artifact
                else ["VISTO: historia de usuario", "REVISION: requisitos incompletos"]
            )
        return Expediente(
            id=run_id,
            historia=historia,
            artefacto=artifact,
            validacion=validation,
            decision=decision,
            revision_requisitos=revision_requisitos,
            accion_final=accion_final,
            etiquetas=etiquetas,
        )

    @staticmethod
    def to_markdown(exp: Expediente) -> str:
        lines = []
        lines.append(f"# Expediente {exp.id}\n")
        lines.append("## Historia\n")
        lines.append(exp.historia + "\n")
        if exp.revision_requisitos:
            lines.append("## Revisión de requisitos\n")
            lines.append(f"- completa: {exp.revision_requisitos.completa}")
            for ambiguity in exp.revision_requisitos.ambiguedades:
                lines.append(f"- ambigüedad: {ambiguity}")
            for question in exp.revision_requisitos.preguntas:
                lines.append(f"- pregunta: {question}")
            lines.append("")
        lines.append("## Artefacto\n")
        if exp.artefacto:
            lines.append("- codigo.py (VISTO)")
            lines.append("- tests.py (VISTO)")
            lines.append("- README.md (INFERIDO)\n")
        else:
            lines.append("- No generado: la historia requiere aclaraciones.\n")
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
        else:
            lines.append("- No ejecutada: revisión de requisitos previa a la generación.")
        lines.append("\n## Decisión\n")
        if exp.decision:
            lines.append(f"- tipo: {exp.decision.tipo}")
            p_aprobar = (
                exp.decision.p_aprobar
                if exp.decision.p_aprobar is not None
                else "No aplica (revisión previa a la generación)"
            )
            lines.append(f"- p_aprobar: {p_aprobar}")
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
