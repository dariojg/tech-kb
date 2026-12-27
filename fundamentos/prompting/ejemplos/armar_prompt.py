"""Arma un prompt estructurado con ejemplos (few-shot) y lo muestra como mensajes de chat.

No llama a ningún modelo: sirve para ver la estructura de un buen pedido.

Uso:  python3 armar_prompt.py
"""
import json

SISTEMA = (
    "Sos un asistente que clasifica comentarios de clientes. "
    "Respondé SOLO con un JSON: {\"sentimiento\": \"positivo|negativo|neutro\", \"motivo\": \"<máx 10 palabras>\"}."
)

EJEMPLOS = [
    ("La entrega llegó antes de lo prometido, excelente.", {"sentimiento": "positivo", "motivo": "entrega rápida"}),
    ("Pedí talle M y vino S. Nadie contesta mis mails.", {"sentimiento": "negativo", "motivo": "talle equivocado y sin respuesta"}),
    ("Recibí el paquete el martes.", {"sentimiento": "neutro", "motivo": "informa una recepción"}),
]

ENTRADA = "El producto es lindo pero el envoltorio llegó roto."


def armar(entrada):
    mensajes = [{"role": "system", "content": SISTEMA}]
    for texto, salida in EJEMPLOS:
        mensajes.append({"role": "user", "content": texto})
        mensajes.append({"role": "assistant", "content": json.dumps(salida, ensure_ascii=False)})
    mensajes.append({"role": "user", "content": entrada})
    return mensajes


if __name__ == "__main__":
    mensajes = armar(ENTRADA)
    print(json.dumps(mensajes, ensure_ascii=False, indent=2))
    palabras = sum(len(m["content"].split()) for m in mensajes)
    print(f"\n{len(mensajes)} mensajes, ~{palabras} palabras en total (cada turno de ejemplo se paga en cada llamada).")
