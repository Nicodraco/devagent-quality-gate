from __future__ import annotations

import subprocess
import sys
import tempfile
from pathlib import Path


class SandboxRunner:
    def __init__(self, timeout: int = 30) -> None:
        self.timeout = timeout

    def run_tests(self, codigo: str, tests: str) -> tuple[bool, str]:
        with tempfile.TemporaryDirectory() as td:
            td_path = Path(td)
            (td_path / "codigo.py").write_text(codigo, encoding="utf-8")
            (td_path / "tests.py").write_text(tests, encoding="utf-8")
            # Make codigo importable
            (td_path / "conftest.py").write_text("", encoding="utf-8")
            try:
                proc = subprocess.run(
                    [sys.executable, "-m", "pytest", "-q", "tests.py"],
                    cwd=td_path,
                    check=False,
                    capture_output=True,
                    text=True,
                    timeout=self.timeout,
                )
            except subprocess.TimeoutExpired:
                return False, "TIMEOUT: la ejecución superó el límite."
            ok = proc.returncode == 0
            output = (proc.stdout or "") + "\n" + (proc.stderr or "")
            return ok, output.strip()

    def run_lint(self, codigo: str) -> tuple[bool, str]:
        with tempfile.TemporaryDirectory() as td:
            td_path = Path(td)
            (td_path / "codigo.py").write_text(codigo, encoding="utf-8")
            try:
                proc = subprocess.run(
                    [sys.executable, "-m", "ruff", "check", "codigo.py"],
                    cwd=td_path,
                    check=False,
                    capture_output=True,
                    text=True,
                    timeout=self.timeout,
                )
            except subprocess.TimeoutExpired:
                return False, "TIMEOUT en lint."
            # ruff returns 0 if no issues
            ok = proc.returncode == 0
            output = (proc.stdout or "") + "\n" + (proc.stderr or "")
            return ok, output.strip()
