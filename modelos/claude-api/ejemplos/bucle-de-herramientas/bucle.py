"""Bucle de herramientas con la API de Claude (SDK de Python).

Uso real:  ANTHROPIC_API_KEY=... python bucle.py
Pruebas:   ANTHROPIC_BASE_URL=http://127.0.0.1:8787 ANTHROPIC_API_KEY=x python bucle.py
"""
import os

import anthropic

MODELO = os.getenv("MODELO", "claude-haiku-5-5")
STOCK = {"SILLA": 12, "MESA": 3}

HERRAMIENTAS = [
    {
        "name": "stock",
        "description": "Devuelve las unidades disponibles de un producto por su codigo (ej. SILLA).",
        "input_schema": {
            "type": "object",
            "properties": {"sku": {"type": "string", "description": "Codigo del producto"}},
            "required": ["sku"],
        },
    }
]


def ejecutar(nombre: str, argumentos: dict) -> str:
    if nombre == "stock":
        return str(STOCK.get(argumentos["sku"].upper(), 0))
    raise ValueError(f"herramienta desconocida: {nombre}")


def main():
    client = anthropic.Anthropic()  # lee ANTHROPIC_API_KEY (y ANTHROPIC_BASE_URL si existe)
    mensajes = [{"role": "user", "content": "Cuantas sillas hay?"}]

    for vuelta in range(5):  # tope de seguridad: un agente sin limite es un riesgo de costo
        r = client.messages.create(
            model=MODELO, max_tokens=1024, tools=HERRAMIENTAS, messages=mensajes
        )
        print(f"vuelta {vuelta + 1}: stop_reason={r.stop_reason} | "
              f"entrada={r.usage.input_tokens} salida={r.usage.output_tokens}")

        if r.stop_reason != "tool_use":
            print("respuesta:", "".join(b.text for b in r.content if b.type == "text"))
            return

        # 1) devolver el turno del asistente tal cual; 2) responder cada tool_use con su tool_result
        mensajes.append({"role": "assistant", "content": r.content})
        resultados = []
        for bloque in r.content:
            if bloque.type == "tool_use":
                try:
                    salida, error = ejecutar(bloque.name, bloque.input), False
                except Exception as e:
                    salida, error = str(e), True
                print(f"  herramienta {bloque.name}({bloque.input}) -> {salida}")
                resultados.append({
                    "type": "tool_result", "tool_use_id": bloque.id,
                    "content": salida, "is_error": error,
                })
        mensajes.append({"role": "user", "content": resultados})

    print("se alcanzo el tope de vueltas sin respuesta final")


if __name__ == "__main__":
    main()
