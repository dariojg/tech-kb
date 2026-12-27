"""Simula una conversación para ver por qué el contexto crece y cuesta cada vez más.

Un modelo no tiene memoria: en CADA turno hay que reenviarle toda la conversación.
Los "tokens" se estiman con una regla aproximada (no es un tokenizador real).

Uso:  python3 simulador_contexto.py
"""
VENTANA = 2000  # tamaño de ventana de juguete, en tokens


def tokens(texto):
    """Aproximación: ~1.3 tokens por palabra. Un tokenizador real da otro número."""
    return int(len(texto.split()) * 1.3) + 1


SISTEMA = "Sos un asistente que responde en español de forma breve y clara."
turnos = [
    ("¿Qué es un token?", "Un token es un fragmento de texto, a veces una palabra, a veces solo parte de una."),
    ("¿Y por qué importa?", "Porque los modelos leen y cobran por tokens, y tienen un límite de tokens por llamada."),
    ("Dame un ejemplo con números", "Una frase de diez palabras puede ser unos trece tokens, según el idioma y el modelo."),
    ("¿Cambia entre idiomas?", "Sí. En general el español usa más tokens por palabra que el inglés en muchos tokenizadores."),
    ("Resumilo todo", "Un token es un fragmento de texto; importa por el costo y los límites; varía por idioma."),
]

historial = []
total_enviado = 0
print(f"{'turno':<6}{'tokens enviados':>16}{'acumulado':>12}{'% ventana':>11}")
for i, (pregunta, respuesta) in enumerate(turnos, 1):
    historial.append(("usuario", pregunta))
    # lo que se ENVÍA en este turno: sistema + todo el historial + la pregunta actual
    enviado = tokens(SISTEMA) + sum(tokens(t) for _, t in historial)
    total_enviado += enviado
    print(f"{i:<6}{enviado:>16}{total_enviado:>12}{enviado / VENTANA:>10.0%}")
    historial.append(("asistente", respuesta))

print("\nLa respuesta de cada turno también entra al historial y se reenvía en los siguientes.")
print("Por eso el costo total crece más rápido que la cantidad de turnos.")

print("\n== Qué pasa si se llena la ventana ==")
extra = 0
while tokens(SISTEMA) + sum(tokens(t) for _, t in historial) + extra < VENTANA:
    extra += 200
print(f"Con un documento pegado de ~{extra} tokens, la conversación ya no entra en {VENTANA}.")
print("Opciones: resumir lo viejo, recortar, buscar solo lo relevante (RAG), o empezar de cero.")
