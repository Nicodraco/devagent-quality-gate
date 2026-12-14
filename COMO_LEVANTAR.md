# Cómo levantar y revisar el proyecto — DevAgent Quality Gate

## 1. Requisitos previos

- Python 3.10 o superior.
- Ollama instalado y activo para el modelo local: https://ollama.com
- Modelo `qwen2.5-coder:3b` descargado.

Verificar Python:
```cmd
python --version
```

## 2. Ubicación del proyecto

```
C:\Users\Usuario\Desktop\Topicos II\Semestral
```

## 3. Instalar dependencias

Abrir CMD o PowerShell en la carpeta del proyecto:

```cmd
cd "C:\Users\Usuario\Desktop\Topicos II\Semestral"
python -m pip install -e ".[dev,web]"
```

Esto instala las dependencias del proyecto, pruebas y servidor web.

## 4. Configurar el modelo (LLM)

### Opción A — Ollama (local, recomendado para pruebas)
```cmd
# Instalar modelo (una sola vez)
ollama pull qwen2.5-coder:3b

# Variables de entorno en CMD (misma ventana que usará el servidor)
set "LLM_PROVIDER=ollama"
set "LLM_MODEL=qwen2.5-coder:3b"
set "OLLAMA_URL=http://localhost:11434"
```

### Opción B — OpenAI (cloud)
```powershell
$env:LLM_PROVIDER="openai"
$env:LLM_MODEL="gpt-4o-mini"
$env:LLM_API_KEY="tu_api_key_aqui"
```

El revisor LLM y el generador usan el mismo proveedor configurado.

## 5. Ejecutar los tests

```cmd
cd "C:\Users\Usuario\Desktop\Topicos II\Semestral"
set "PYTHONPATH=src"
python -m pytest -q
```

Resultado esperado: `18 passed`.

## 6. Usar el CLI

### Ayuda general
```cmd
set "PYTHONPATH=src"
python -m devagent.cli --help
```

### Generar un módulo
```cmd
python -m devagent.cli generate "Función que calcula el total de una factura con propina opcional"
```

Salida: run_id y ruta en `out\run_<timestamp>\`.

### Decidir aprobación con umbral
```cmd
python -m devagent.cli decide run_1234567890 --threshold 0.80
```

El umbral es el mínimo para aprobar automáticamente. Con el valor predeterminado `0.80`, una puntuación menor que `0.80` puede ser revisión manual (`0.45` a `<0.80`) o rechazo (`<0.45`). Si fallan los tests o el esquema, se rechaza automáticamente sin importar el umbral. **Poner el umbral en `0` no fuerza un rechazo**: toda puntuación válida (`0` a `1`) sería mayor o igual que cero y, si tests y esquema pasan, se aprobaría.

### Revisión humana
```cmd
python -m devagent.cli review run_1234567890 --action approve
```

### Ver expediente
```cmd
python -m devagent.cli report run_1234567890 --format md
```

## 6.5 Interfaz web (opcional, para presentación)

Levantar el servidor desde CMD:
```cmd
cd "C:\Users\Usuario\Desktop\Topicos II\Semestral"
set "PYTHONPATH=src"
set "LLM_PROVIDER=ollama"
set "LLM_MODEL=qwen2.5-coder:3b"
python -m devagent.cli serve --host 127.0.0.1 --port 8000
```

Abrir en el navegador: http://127.0.0.1:8000

La interfaz permite ingresar la historia de usuario, generar y ver código, tests, docs, validación, decisión y expediente.

Antes de generar, revisa los requisitos: “Hazme un software entero” o una historia que diga que faltan reglas de negocio produce `REVISION_MANUAL` y preguntas para precisar el alcance. No se genera código ni se aplica el umbral hasta aclarar la historia. Solicitudes convencionales, como sumar dos números, continúan al flujo normal.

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
```cmd
set "PYTHONPATH=src"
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
