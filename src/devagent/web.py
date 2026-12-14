from __future__ import annotations

import time
from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse, JSONResponse
from pydantic import BaseModel
from requests import RequestException

from .decision import DecisionService
from .evidence import EvidenceService
from .generator import GeneratorService
from .guardrails import validate_input, validate_output
from .models import Decision
from .requirements import RequirementsReviewService
from .validator import ValidatorService

app = FastAPI(title="DevAgent Quality Gate")


def _new_run_id() -> str:
    timestamp = int(time.time())
    run_id = f"run_{timestamp}"
    suffix = 1
    while (Path("out") / run_id).exists():
        run_id = f"run_{timestamp}_{suffix}"
        suffix += 1
    return run_id


class GenerateRequest(BaseModel):
    historia: str
    threshold: float = 0.80


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    html_path = Path(__file__).resolve().parent / "static" / "index.html"
    if html_path.exists():
        return html_path.read_text(encoding="utf-8")
    return "<h1>DevAgent Quality Gate</h1><p>Frontend no encontrado.</p>"


@app.post("/api/generate")
def api_generate(req: GenerateRequest) -> JSONResponse:
    ok, errs = validate_input(req.historia)
    if not ok:
        raise HTTPException(status_code=400, detail={"errores": errs})

    try:
        requirements_review = RequirementsReviewService().review(req.historia)
    except (RequestException, RuntimeError, ValueError, TypeError, KeyError, IndexError) as e:
        raise HTTPException(status_code=500, detail=f"Error revisando requisitos: {e}")

    run_id = _new_run_id()
    out = Path("out") / run_id

    if not requirements_review.completa:
        unresolved = "; ".join(requirements_review.ambiguedades)
        decision = Decision(
            tipo="REVISION_MANUAL",
            p_aprobar=None,
            motivo=f"Requisitos incompletos: {unresolved or 'se requiere aclaración.'}",
            origen="IA",
        )
        out.mkdir(parents=True, exist_ok=True)
        (out / "input.txt").write_text(req.historia, encoding="utf-8")
        (out / "requirements_review.json").write_text(
            requirements_review.model_dump_json(indent=2), encoding="utf-8"
        )
        (out / "decision.json").write_text(decision.model_dump_json(indent=2), encoding="utf-8")

        ev = EvidenceService()
        exp = ev.build(
            run_id=run_id,
            historia=req.historia,
            artifact=None,
            validation=None,
            decision=decision,
            accion_final=decision.tipo,
            revision_requisitos=requirements_review,
        )
        ev.save(out, exp)
        return JSONResponse(
            {
                "run_id": run_id,
                "artifact": None,
                "validation": None,
                "decision": decision.model_dump(),
                "requirements_review": requirements_review.model_dump(),
                "guardrails_output": None,
                "expediente_md": (out / "expediente.md").read_text(encoding="utf-8"),
            }
        )

    gen = GeneratorService()
    try:
        artifact = gen.generate(req.historia)
    except (RequestException, RuntimeError, ValueError, TypeError, KeyError, IndexError) as e:
        raise HTTPException(status_code=500, detail=str(e))

    out_ok, out_errs = validate_output(artifact.codigo)

    validator = ValidatorService()
    result = validator.validate(artifact)

    decider = DecisionService(threshold=req.threshold)
    decision = decider.decide(artifact, result)

    out.mkdir(parents=True, exist_ok=True)
    (out / "input.txt").write_text(req.historia, encoding="utf-8")
    (out / "requirements_review.json").write_text(
        requirements_review.model_dump_json(indent=2), encoding="utf-8"
    )
    (out / "artifact.json").write_text(artifact.model_dump_json(indent=2), encoding="utf-8")
    (out / "codigo.py").write_text(artifact.codigo, encoding="utf-8")
    (out / "tests.py").write_text(artifact.tests, encoding="utf-8")
    (out / "README.md").write_text(artifact.documentacion, encoding="utf-8")
    (out / "validacion.json").write_text(result.model_dump_json(indent=2), encoding="utf-8")
    (out / "decision.json").write_text(decision.model_dump_json(indent=2), encoding="utf-8")

    ev = EvidenceService()
    exp = ev.build(
        run_id=run_id,
        historia=req.historia,
        artifact=artifact,
        validation=result,
        decision=decision,
        accion_final=decision.tipo,
        revision_requisitos=requirements_review,
    )
    ev.save(out, exp)

    return JSONResponse(
        {
            "run_id": run_id,
            "artifact": artifact.model_dump(),
            "validation": result.model_dump(),
            "decision": decision.model_dump(),
            "requirements_review": requirements_review.model_dump(),
            "guardrails_output": {"ok": out_ok, "errores": out_errs},
            "expediente_md": (out / "expediente.md").read_text(encoding="utf-8"),
        }
    )


@app.get("/api/runs")
def api_runs() -> JSONResponse:
    out = Path("out")
    if not out.exists():
        return JSONResponse({"runs": []})
    runs = sorted([p.name for p in out.iterdir() if p.is_dir()], reverse=True)
    return JSONResponse({"runs": runs})
