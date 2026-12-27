"""Uso de herramientas, simulado: el "modelo" pide una herramienta y el programa la ejecuta.

El modelo real no ejecuta nada: devuelve un pedido estructurado (JSON). Quien ejecuta es TU código.
Acá el "modelo" es una función falsa con reglas fijas, para ver el protocolo sin gastar nada.

Uso:  python3 tool_use_simulado.py
"""
import json

# 1) DEFINICIÓN de herramientas: es lo que se le describe al modelo
HERRAMIENTAS = [
    {
        "name": "calcular",
        "description": "Evalúa una operación aritmética simple. Usar para cualquier cuenta.",
        "input_schema": {"type": "object", "properties": {"expresion": {"type": "string"}}, "required": ["expresion"]},
    },
    {
        "name": "buscar_stock",
        "description": "Devuelve las unidades en stock de un producto por su nombre.",
        "input_schema": {"type": "object", "properties": {"producto": {"type": "string"}}, "required": ["producto"]},
    },
]


# 2) IMPLEMENTACIÓN real de cada herramienta (código nuestro)
def calcular(expresion):
    if not all(c in "0123456789+-*/(). " for c in expresion):
        return "error: expresión no permitida"
    return str(eval(expresion, {"__builtins__": {}}))


def buscar_stock(producto):
    return str({"silla": 12, "mesa": 0}.get(producto.lower(), "producto desconocido"))


IMPLEMENTACIONES = {"calcular": calcular, "buscar_stock": buscar_stock}


# 3) "MODELO" falso: decide si pedir una herramienta o responder
def modelo_falso(mensajes):
    ultimo = mensajes[-1]
    if ultimo["role"] == "user":
        texto = ultimo["content"]
        if "stock" in texto.lower():
            return {"tipo": "tool_use", "id": "t1", "name": "buscar_stock", "input": {"producto": "silla"}}
        return {"tipo": "tool_use", "id": "t2", "name": "calcular", "input": {"expresion": "17 * 23"}}
    if ultimo["role"] == "tool":
        return {"tipo": "texto", "texto": f"El resultado es {ultimo['content']}."}


def conversar(pregunta):
    print(f"\nUSUARIO: {pregunta}")
    mensajes = [{"role": "user", "content": pregunta}]
    while True:
        r = modelo_falso(mensajes)
        if r["tipo"] == "texto":
            print(f"MODELO : {r['texto']}")
            return
        print(f"MODELO pide herramienta: {json.dumps({'name': r['name'], 'input': r['input']}, ensure_ascii=False)}")
        resultado = IMPLEMENTACIONES[r["name"]](**r["input"])  # <- acá actúa NUESTRO código
        print(f"PROGRAMA ejecuta y devuelve: {resultado}")
        mensajes.append({"role": "assistant", "content": r})
        mensajes.append({"role": "tool", "content": resultado})


print("Herramientas descritas al modelo:", [h["name"] for h in HERRAMIENTAS])
conversar("¿Cuánto es 17 por 23?")
conversar("¿Hay stock de sillas?")
