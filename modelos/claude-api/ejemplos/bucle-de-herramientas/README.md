# Bucle de herramientas con la API de Claude

## Escenario
Querés que el modelo consulte tu inventario antes de responder "¿cuántas sillas hay?". El modelo no tiene acceso a tu inventario: te pide que lo consultes vos, y le devolvés el resultado.

## Archivos
- `bucle.py`: el bucle completo con el SDK de Python.
- `servidor_falso.py`: imita `POST /v1/messages` con dos respuestas guionadas, para probar el código sin clave y sin gasto.

## Requisitos
```bash
uv venv .venv
uv pip install --python .venv/bin/python anthropic
```

## Probarlo sin gastar (simulador)
```bash
.venv/bin/python servidor_falso.py &
ANTHROPIC_BASE_URL=http://127.0.0.1:8787 ANTHROPIC_API_KEY=x .venv/bin/python bucle.py
```
Salida:
```text
vuelta 1: stop_reason=tool_use | entrada=50 salida=20
  herramienta stock({'sku': 'silla'}) -> 12
vuelta 2: stop_reason=end_turn | entrada=50 salida=20
respuesta: Hay 12 sillas.
```
El simulador registra lo que recibió: en la segunda petición, el último bloque de mensaje es un `tool_result`. Esa es la comprobación de que el bucle arma bien la conversación. Las respuestas son fijas; el comportamiento del modelo real hay que verlo con una clave.

## Con la API real
```bash
export ANTHROPIC_API_KEY=...
.venv/bin/python bucle.py
```
Usa `claude-haiku-5-5` por defecto (cambialo con la variable `MODELO`). Cada ejecución consume crédito de API, poco, pero real.

## Qué mirar en el código
1. `for vuelta in range(5)`: el tope de seguridad.
2. `mensajes.append({"role": "assistant", "content": r.content})`: se devuelve el turno del asistente sin modificarlo.
3. `tool_result` con `tool_use_id`: así el modelo sabe a cuál pedido responde.
4. `is_error`: se informa si la herramienta falló.

## Variaciones
- Agregá una segunda herramienta y una pregunta que necesite las dos.
- Usá `usage` para calcular cuántos tokens consumió la conversación.
- Agregá `cache_control` al `system` y verificá `cache_read_input_tokens`.
- Reemplazá `stock` por una llamada a tu servidor MCP (`protocolos/fastmcp/`).
