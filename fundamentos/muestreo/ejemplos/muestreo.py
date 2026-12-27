"""Cómo se elige el siguiente token a partir de las probabilidades del modelo.

Parte de puntajes (logits) inventados para la frase "Mi mascota es un..." y muestra
temperatura, top-k y top-p.

Uso:  python3 muestreo.py
"""
import math
import random
from collections import Counter

LOGITS = {"perro": 4.0, "gato": 3.6, "loro": 2.0, "pez": 1.5, "dragón": 0.2, "escritorio": -2.0}


def softmax(logits, temperatura=1.0):
    mayor = max(logits.values())
    exps = {k: math.exp((v - mayor) / temperatura) for k, v in logits.items()}
    total = sum(exps.values())
    return {k: v / total for k, v in exps.items()}


def top_k(probs, k):
    elegidos = dict(sorted(probs.items(), key=lambda x: -x[1])[:k])
    total = sum(elegidos.values())
    return {w: p / total for w, p in elegidos.items()}


def top_p(probs, p):
    acumulado, elegidos = 0.0, {}
    for w, pr in sorted(probs.items(), key=lambda x: -x[1]):
        elegidos[w] = pr
        acumulado += pr
        if acumulado >= p:
            break
    total = sum(elegidos.values())
    return {w: pr / total for w, pr in elegidos.items()}


def muestrear(probs, n, semilla=1):
    rng = random.Random(semilla)
    return Counter(rng.choices(list(probs), weights=list(probs.values()), k=n))


def mostrar(titulo, probs):
    print(f"\n{titulo}")
    for w, p in sorted(probs.items(), key=lambda x: -x[1]):
        print(f"  {w:<11}{p:6.1%}  {'#' * int(p * 40)}")


mostrar("Probabilidades con temperatura 1.0", softmax(LOGITS, 1.0))
mostrar("Temperatura 0.3 (más decidido)", softmax(LOGITS, 0.3))
mostrar("Temperatura 2.0 (más parejo)", softmax(LOGITS, 2.0))

base = softmax(LOGITS, 1.0)
mostrar("Top-k = 2 (solo las 2 más probables)", top_k(base, 2))
mostrar("Top-p = 0.9 (las que suman 90 %)", top_p(base, 0.9))

print("\n== 1000 elecciones, para ver qué sale realmente ==")
for nombre, probs in [("T=1.0", base), ("T=0.3", softmax(LOGITS, 0.3)), ("T=2.0", softmax(LOGITS, 2.0))]:
    c = muestrear(probs, 1000)
    print(f"  {nombre}: " + ", ".join(f"{w} {n}" for w, n in c.most_common()))

print("\n== Elección voraz (greedy): siempre la más probable ==")
print("  ->", max(base, key=base.get), "(todas las veces: es el caso de temperatura 0)")
