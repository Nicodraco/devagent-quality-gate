from __future__ import annotations

import argparse
import sys
from pathlib import Path

from requests import RequestException

from .decision import DecisionService
from .evidence import EvidenceService
from .generator import GeneratorService
from .guardrails import validate_input, validate_output
from .models import Decision, GeneratedArtifact, ValidationResult
from .validator import ValidatorService


def _out_dir() -> Path:
    base = Path("out")
    base.mkdir(exist_ok=True)
    # run id simple
    import time

    run_id = f"run_{int(time.time())}"
    d = base / run_id
    d.mkdir(exist_ok=True)
    return d


def cmd_generate(args: argparse.Namespace) -> int:
    historia = args.historia
    ok, errs = validate_input(historia)
    if not ok:
        print("Entrada inválida:")
        for e in errs:
            print(f"  - {e}")
        return 2

    gen = GeneratorService()
    try:
        artifact: GeneratedArtifact = gen.generate(historia)
    except (RequestException, RuntimeError, ValueError, TypeError, KeyError, IndexError) as e:
        print(f"Error en generación: {e}")
        return 1

    out_ok, out_errs = validate_output(artifact.codigo)
    if not out_ok:
        print("Salida inválida (guardrails):")
        for e in out_errs:
            print(f"  - {e}")

    validator = ValidatorService()
    result = validator.validate(artifact)

    decider = DecisionService()
    decision = decider.decide(artifact, result)

    out = _out_dir()
    (out / "input.txt").write_text(historia, encoding="utf-8")
    (out / "artifact.json").write_text(artifact.model_dump_json(indent=2), encoding="utf-8")
    (out / "codigo.py").write_text(artifact.codigo, encoding="utf-8")
    (out / "tests.py").write_text(artifact.tests, encoding="utf-8")
    (out / "README.md").write_text(artifact.documentacion, encoding="utf-8")
    (out / "validacion.json").write_text(result.model_dump_json(indent=2), encoding="utf-8")
    (out / "decision.json").write_text(decision.model_dump_json(indent=2), encoding="utf-8")

    # Expediente de evidencia
    ev = EvidenceService()
    exp = ev.build(
        run_id=out.name,
        historia=historia,
        artifact=artifact,
        validation=result,
        decision=decision,
        accion_final=decision.tipo,
    )
    ev.save(out, exp)

    print("Generación exitosa.")
    print(f"Run ID: {out.name}")
    print(f"Ruta: {out.resolve()}")
    print("\n--- VALIDACIÓN ---")
    print(f"tests_pass: {result.tests_pass}")
    print(f"lint_ok: {result.lint_ok}")
    print(f"esquema_ok: {result.esquema_ok}")
    if result.errores:
        print("Errores:")
        for e in result.errores:
            print(f"  - {e}")
    print("\n--- DECISIÓN ---")
    print(f"tipo: {decision.tipo}")
    print(f"p_aprobar: {decision.p_aprobar}")
    print(f"motivo: {decision.motivo}")
    print("\n--- RESUMEN ---")
    print(artifact.resumen)
    return 0 if (result.tests_pass and result.esquema_ok) else 1


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="devagent", description="DevAgent Quality Gate")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_gen = sub.add_parser("generate", help="Generar módulo desde historia de usuario")
    p_gen.add_argument("historia", help="Historia de usuario en texto")
    p_gen.set_defaults(func=cmd_generate)

    p_dec = sub.add_parser("decide", help="Decidir aprobación de un run existente")
    p_dec.add_argument("run_id", help="ID del run (carpeta en out/)")
    p_dec.add_argument("--threshold", type=float, default=None, help="Umbral de aprobación")
    p_dec.set_defaults(func=cmd_decide)

    p_rev = sub.add_parser("review", help="Revisión humana de un run")
    p_rev.add_argument("run_id", help="ID del run")
    p_rev.add_argument("--action", choices=["approve", "reject", "modify"], required=True)
    p_rev.set_defaults(func=cmd_review)

    p_rep = sub.add_parser("report", help="Generar/mostrar expediente")
    p_rep.add_argument("run_id", help="ID del run")
    p_rep.add_argument("--format", choices=["md", "html"], default="md")
    p_rep.set_defaults(func=cmd_report)

    p_srv = sub.add_parser("serve", help="Levantar interfaz web")
    p_srv.add_argument("--host", default="127.0.0.1")
    p_srv.add_argument("--port", type=int, default=8000)
    p_srv.set_defaults(func=cmd_serve)

    args = parser.parse_args(argv)
    return args.func(args)


def cmd_decide(args: argparse.Namespace) -> int:
    run_dir = Path("out") / args.run_id
    if not run_dir.exists():
        print(f"Run no encontrado: {run_dir}")
        return 2
    artifact = GeneratedArtifact.model_validate_json((run_dir / "artifact.json").read_text(encoding="utf-8"))
    validation = ValidationResult.model_validate_json((run_dir / "validacion.json").read_text(encoding="utf-8"))
    decider = DecisionService(threshold=args.threshold)
    decision = decider.decide(artifact, validation)
    (run_dir / "decision.json").write_text(decision.model_dump_json(indent=2), encoding="utf-8")
    print(f"Decisión: {decision.tipo} (p={decision.p_aprobar})")
    print(f"Motivo: {decision.motivo}")
    return 0


def cmd_review(args: argparse.Namespace) -> int:
    run_dir = Path("out") / args.run_id
    if not run_dir.exists():
        print(f"Run no encontrado: {run_dir}")
        return 2
    decision = Decision.model_validate_json((run_dir / "decision.json").read_text(encoding="utf-8"))
    if args.action == "approve":
        decision.tipo = "APROBADO"
        decision.origen = "HUMANO"
        decision.motivo = "Aprobado por humano."
    elif args.action == "reject":
        decision.tipo = "RECHAZADO"
        decision.origen = "HUMANO"
        decision.motivo = "Rechazado por humano."
    elif args.action == "modify":
        decision.origen = "HUMANO"
        decision.motivo = "Modificado por humano."
    (run_dir / "decision.json").write_text(decision.model_dump_json(indent=2), encoding="utf-8")
    print(f"Decisión actualizada: {decision.tipo} (origen={decision.origen})")
    return 0


def cmd_report(args: argparse.Namespace) -> int:
    run_dir = Path("out") / args.run_id
    if not run_dir.exists():
        print(f"Run no encontrado: {run_dir}")
        return 2
    fmt = args.format or "md"
    if fmt == "md":
        path = run_dir / "expediente.md"
        if path.exists():
            print(path.read_text(encoding="utf-8"))
        else:
            print("Expediente no encontrado.")
        return 0
    if fmt == "html":
        md = (run_dir / "expediente.md").read_text(encoding="utf-8") if (run_dir / "expediente.md").exists() else ""
        html = f"<html><body><pre>{md}</pre></body></html>"
        (run_dir / "expediente.html").write_text(html, encoding="utf-8")
        print(f"Generado: {run_dir / 'expediente.html'}")
        return 0
    print(f"Formato no soportado: {fmt}")
    return 2


def cmd_serve(args: argparse.Namespace) -> int:
    try:
        import uvicorn
    except ImportError:
        print("Falta uvicorn. Instala: pip install fastapi uvicorn")
        return 2
    from .web import app

    print(f"Servidor en http://{args.host}:{args.port}")
    uvicorn.run(app, host=args.host, port=args.port)
    return 0


if __name__ == "__main__":
    sys.exit(main())
