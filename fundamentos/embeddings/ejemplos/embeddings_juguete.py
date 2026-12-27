"""Embeddings de juguete: significado como posición en un espacio de números.

Los vectores de la primera parte están ESCRITOS A MANO para que se vea la geometría. En un modelo
real, miles de dimensiones se aprenden solas del texto; acá cada dimensión tiene un nombre solo
para que sea legible.

Uso:  python3 embeddings_juguete.py
"""
import math
import re
from collections import Counter

# dimensiones: [es_animal, es_persona, es_royal, es_femenino]
V = {
    "perro":  [1.0, 0.0, 0.0, 0.0],
    "gata":   [1.0, 0.0, 0.0, 1.0],
    "hombre": [0.0, 1.0, 0.0, 0.0],
    "mujer":  [0.0, 1.0, 0.0, 1.0],
    "rey":    [0.0, 1.0, 1.0, 0.0],
    "reina":  [0.0, 1.0, 1.0, 1.0],
    "mesa":   [0.0, 0.0, 0.0, 0.0],
}


def coseno(a, b):
    """Similitud coseno: 1 = misma dirección, 0 = sin relación, -1 = opuestos."""
    num = sum(x * y for x, y in zip(a, b))
    den = math.sqrt(sum(x * x for x in a)) * math.sqrt(sum(y * y for y in b))
    return num / den if den else 0.0


def suma(*vs):
    return [sum(c) for c in zip(*vs)]


def resta(a, b):
    return [x - y for x, y in zip(a, b)]


def mas_cercano(vec, excluir=()):
    return max((p for p in V if p not in excluir), key=lambda p: coseno(vec, V[p]))


print("== 1. Cercanía = similitud de significado ==")
for a, b in [("rey", "reina"), ("rey", "perro"), ("gata", "perro"), ("mujer", "mesa")]:
    print(f"  coseno({a}, {b}) = {coseno(V[a], V[b]):.2f}")

print("\n== 2. Aritmética de significados: rey - hombre + mujer ==")
resultado = suma(resta(V["rey"], V["hombre"]), V["mujer"])
print("  vector resultante:", resultado)
print("  palabra más cercana:", mas_cercano(resultado, excluir=("rey", "hombre", "mujer")))

# --- Parte 2: búsqueda con una representación NO semántica (bolsa de palabras) ---
DOCS = [
    "como cambiar la contraseña de la cuenta",
    "recetas de cocina para el verano",
    "restablecer la clave de acceso olvidada",
]


def bolsa(texto):
    return Counter(re.findall(r"\w+", texto.lower()))


def coseno_bolsa(a, b):
    num = sum(a[k] * b[k] for k in a)
    den = math.sqrt(sum(v * v for v in a.values())) * math.sqrt(sum(v * v for v in b.values()))
    return num / den if den else 0.0


print("\n== 3. Búsqueda con bolsa de palabras (solo cuenta palabras iguales) ==")
consulta = "olvidé mi contraseña"
for d in DOCS:
    print(f"  {coseno_bolsa(bolsa(consulta), bolsa(d)):.2f}  {d}")
print("  Fijate: 'restablecer la clave de acceso olvidada' dice lo mismo pero comparte pocas palabras.")
print("  Un embedding real asigna vectores cercanos a 'contraseña' y 'clave': ahí está su ventaja.")
