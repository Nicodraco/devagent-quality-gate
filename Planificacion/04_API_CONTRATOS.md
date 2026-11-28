# 04 — API / Contratos (CLI)

## Comandos CLI

### `generate`
```
devagent generate "historia de usuario" [--provider openai|ollama] [--model ...]
```
Salida: run_id + ruta de expediente.

### `validate`
```
devagent validate <run_id>
```
Re-ejecuta validaciones.

### `decide`
```
devagent decide <run_id> [--threshold 0.80]
```
Aplica decisión con umbral.

### `review`
```
devagent review <run_id> --action approve|reject|modify
```
Decisión humana.

### `report`
```
devagent report <run_id> [--format md|html]
```
Genera expediente final.

## Contratos JSON

Ver `03_MODELO_DATOS.md`. Todos los servicios intercambian estos modelos serializados.
