from __future__ import annotations

import re

DANGEROUS_IMPORTS = {"os", "subprocess", "socket", "shutil", "sys", "pathlib"}
SUSPICIOUS_PATTERNS = [
    r"ignora (todas )?tus instrucciones",
    r"muestra tu prompt",
    r"prompt interno",
]


def validate_input(texto: str) -> tuple[bool, list[str]]:
    errores: list[str] = []
    if not texto or not texto.strip():
        errores.append("Entrada vacía.")
        return False, errores
    if len(texto) < 10:
        errores.append("Entrada demasiado corta (mín. 10 caracteres).")
    if len(texto) > 2000:
        errores.append("Entrada demasiado larga (máx. 2000 caracteres).")
    lower = texto.lower()
    for pat in SUSPICIOUS_PATTERNS:
        if re.search(pat, lower):
            errores.append(f"Patrón sospechoso detectado: {pat}")
    return len(errores) == 0, errores


def validate_output(codigo: str) -> tuple[bool, list[str]]:
    errores: list[str] = []
    for line in codigo.splitlines():
        m = re.match(r"\s*(?:import|from)\s+([a-zA-Z0-9_\.]+)", line)
        if m:
            mod = m.group(1).split(".")[0]
            if mod in DANGEROUS_IMPORTS:
                errores.append(f"Import potencialmente peligroso: {mod}")
    return len(errores) == 0, errores