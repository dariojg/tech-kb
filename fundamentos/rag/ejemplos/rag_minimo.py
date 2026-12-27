"""RAG mínimo: recuperar fragmentos relevantes y armar el prompt. Sin librerías ni modelo.

La búsqueda usa TF-IDF (peso de palabras raras) en lugar de embeddings, para que se vea sin
instalar nada. En un sistema real se reemplaza esa parte por embeddings (ver ../embeddings).

Uso:  python3 rag_minimo.py
"""
import math
import re
from collections import Counter

MANUAL = """
La garantía del producto cubre defectos de fabricación durante 24 meses desde la compra.
Para solicitar un cambio hay que presentar la factura y el producto en su caja original.
El servicio técnico atiende de lunes a viernes de 9 a 18 horas en la sucursal central.
Los reembolsos se acreditan en la tarjeta original dentro de los 10 días hábiles.
El producto no cubre daños por agua ni golpes ocasionados por el uso indebido.
"""


def palabras(t):
    """Minúsculas y un "stemming" rudimentario (saca la s final) para que reembolso = reembolsos.
    Sin esto, la búsqueda por palabras exactas no encuentra el fragmento correcto."""
    return [w.rstrip("s") for w in re.findall(r"\w+", t.lower())]


def fragmentar(texto):
    """Un fragmento por oración. En la práctica se usan trozos de unos cientos de tokens."""
    return [f.strip() for f in re.split(r"(?<=\.)\s+", texto.strip()) if f.strip()]


FRAGMENTOS = fragmentar(MANUAL)
N = len(FRAGMENTOS)
DF = Counter(w for f in FRAGMENTOS for w in set(palabras(f)))


def vector(texto):
    tf = Counter(palabras(texto))
    return {w: c * math.log((N + 1) / (DF.get(w, 0) + 1) + 1) for w, c in tf.items()}


def coseno(a, b):
    num = sum(a[k] * b.get(k, 0) for k in a)
    den = math.sqrt(sum(v * v for v in a.values())) * math.sqrt(sum(v * v for v in b.values()))
    return num / den if den else 0.0


def recuperar(pregunta, k=2):
    q = vector(pregunta)
    puntajes = sorted(((coseno(q, vector(f)), f) for f in FRAGMENTOS), reverse=True)
    return puntajes[:k]


def armar_prompt(pregunta, k=2):
    contexto = "\n".join(f"- {f}" for _, f in recuperar(pregunta, k))
    return (
        "Respondé usando SOLO la información de abajo. Si no alcanza, decí que no lo sabés.\n\n"
        f"INFORMACIÓN:\n{contexto}\n\nPREGUNTA: {pregunta}"
    )


if __name__ == "__main__":
    pregunta = "¿Cuánto tarda el reembolso?"
    print(f"Pregunta: {pregunta}\n")
    print("== Fragmentos recuperados (con puntaje) ==")
    for p, f in recuperar(pregunta):
        print(f"  {p:.2f}  {f}")
    print("\n== Prompt que se le enviaría al modelo ==")
    print(armar_prompt(pregunta))
