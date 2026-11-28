# Cómo levantar y revisar el proyecto — DevAgent Quality Gate

## 1. Requisitos previos

- Python 3.10 o superior.
- (Opcional) Ollama instalado para modelo local: https://ollama.com
- (Opcional) API key de OpenAI/Anthropic si no usas Ollama.

Verificar Python:
```powershell
python --version
```

## 2. Ubicación del proyecto

```
C:\Users\Usuario\Desktop\Topicos II\Semestral
```

## 3. Instalar dependencias

Abrir PowerShell en la carpeta del proyecto:

```powershell
cd "C:\Users\Usuario\Desktop\Topicos II\Semestral"
pip install -e .
```

Esto instala: pydantic, requests, ruff, pytest.

## 4. Configurar el modelo (LLM)

### Opción A — Ollama (local, recomendado para pruebas)
```powershell
# Instalar modelo (una sola vez)
ollama pull qwen3:4b

# Variables de entorno (en la misma sesión de PowerShell)
$env:LLM_PROVIDER="ollama"
$env:LLM_MODEL="qwen3:4b"
$env:OLLAMA_URL="http://localhost:11434"
```

### Opción B — OpenAI (cloud)
```powershell
$env:LLM_PROVIDER="openai"
$env:LLM_MODEL="gpt-4o-mini"
$env:LLM_API_KEY="tu_api_key_aqui"
```

## 5. Ejecutar los tests

```powershell
cd "C:\Users\Usuario\Desktop\Topicos II\Semestral"
$env:PYTHONPATH="src"
python -m pytest -q
```

Resultado esperado: `9 passed`.

## 6. Usar el CLI

### Ayuda general
```powershell
$env:PYTHONPATH="src"
python -m devagent.cli --help
```

### Generar un módulo
```powershell
python -m devagent.cli generate "Función que calcula el total de una factura con propina opcional"
```

Salida: run_id y ruta en `out\run_<timestamp>\`.

### Decidir aprobación con umbral
```powershell
python -m devagent.cli decide run_1234567890 --threshold 0.80
```

### Revisión humana
```powershell
python -m devagent.cli review run_1234567890 --action approve
```

### Ver expediente
```powershell
python -m devagent.cli report run_1234567890 --format md
```

## 6.5 Interfaz web (opcional, para presentación)

Instalar dependencias web:
```powershell
pip install fastapi uvicorn
```

Levantar servidor:
```powershell
cd "C:\Users\Usuario\Desktop\Topicos II\Semestral"
$env:PYTHONPATH="src"
python -m devagent.cli serve --host 127.0.0.1 --port 8000
```

Abrir en el navegador: http://127.0.0.1:8000

La interfaz permite ingresar la historia de usuario, generar y ver código, tests, docs, validación, decisión y expediente.

## 7. Revisar evidencias generadas

Cada ejecución crea una carpeta:
```
Semestral\out\run_<timestamp>\
├── input.txt
├── artifact.json
├── codigo.py
├── tests.py
├── README.md
├── validacion.json
├── decision.json
├── expediente.json
└── expediente.md
```

Abrir `expediente.md` para ver el resumen completo.

## 8. Revisar documentación

- `README.md` — resumen general.
- `TODO.md` — tareas y estado.
- `CONTEXTO_IA.md` — contexto completo (leer primero si se pierde contexto).
- `Planificacion\INDEX.md` — índice de docs técnicos.
- `PRESENTACION.md` — outline de la presentación.

## 9. Solución de problemas

### "ModuleNotFoundError: No module named 'devagent'"
Asegúrate de definir `PYTHONPATH=src`:
```powershell
$env:PYTHONPATH="src"
```

### "No se puede conectar a Ollama"
Verifica que Ollama esté corriendo:
```powershell
ollama list
```
Y que `OLLAMA_URL` apunte a `http://localhost:11434`.

### "Tests fallan por ruff no instalado"
```powershell
pip install ruff
```

### "Entrada inválida / patrón sospechoso"
El guardrail detectó un patrón de inyección. Usa una historia de usuario clara y sin instrucciones meta.

## 10. Flujo recomendado de revisión

1. Leer `CONTEXTO_IA.md`.
2. Revisar `TODO.md` (qué está completo).
3. Ejecutar tests (`pytest -q`).
4. Ejecutar `generate` con un caso simple.
5. Abrir `out\run_*\expediente.md`.
6. Revisar código en `src\devagent\`.
7. Consultar `Planificacion\` para detalles técnicos.
