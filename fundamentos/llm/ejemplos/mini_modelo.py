"""Un modelo de lenguaje de juguete: predice la próxima palabra mirando solo la palabra anterior.

Es un modelo de bigramas. Un LLM real usa el mismo principio (predecir el siguiente token a partir de
lo anterior), pero con miles de tokens de contexto y miles de millones de parámetros.

Uso:  python3 mini_modelo.py
"""
import random
from collections import Counter, defaultdict

CORPUS = """
el gato duerme en el sofa . el perro duerme en el jardin . el gato come pescado .
el perro come carne . el gato mira al perro . el perro mira al gato .
la casa tiene un jardin . la casa tiene un sofa . el gato juega en el jardin .
"""

# 1) ENTRENAR: contar qué palabra sigue a cuál. Estos conteos son los "parámetros" del modelo.
palabras = CORPUS.split()
siguientes = defaultdict(Counter)
for actual, proxima in zip(palabras, palabras[1:]):
    siguientes[actual][proxima] += 1


def distribucion(palabra, temperatura=1.0):
    """Devuelve {palabra_siguiente: probabilidad}. La temperatura reparte distinto la probabilidad."""
    conteos = siguientes[palabra]
    # elevar a 1/T: T<1 acentúa lo más probable, T>1 aplana la distribución
    pesos = {w: c ** (1.0 / temperatura) for w, c in conteos.items()}
    total = sum(pesos.values())
    return {w: p / total for w, p in pesos.items()}


def siguiente(palabra, temperatura=1.0, rng=random):
    dist = distribucion(palabra, temperatura)
    return rng.choices(list(dist), weights=list(dist.values()))[0]


def generar(inicio, largo=8, temperatura=1.0, semilla=0):
    rng = random.Random(semilla)
    salida = [inicio]
    for _ in range(largo):
        if not siguientes[salida[-1]]:
            break
        salida.append(siguiente(salida[-1], temperatura, rng))
    return " ".join(salida)


if __name__ == "__main__":
    print("== Distribución de probabilidad tras 'el' (T=1) ==")
    for w, p in sorted(distribucion("el").items(), key=lambda x: -x[1]):
        print(f"  {w:<10} {p:5.1%}  {'#' * int(p * 40)}")

    print("\n== La temperatura cambia la distribución (tras 'el') ==")
    for t in (0.3, 1.0, 3.0):
        d = distribucion("el", t)
        top = max(d, key=d.get)
        print(f"  T={t:<4} la más probable es '{top}' con {d[top]:.1%}")

    print("\n== Generar texto: misma palabra inicial, distintas semillas (T=1) ==")
    for semilla in range(3):
        print(f"  semilla {semilla}: {generar('el', temperatura=1.0, semilla=semilla)}")

    print("\n== Temperatura baja (0.1): mucho más predecible ==")
    for semilla in range(3):
        print(f"  semilla {semilla}: {generar('el', temperatura=0.1, semilla=semilla)}")

    print("\n== Lo que el modelo NO sabe: algo fuera del corpus ==")
    print("  siguiente de 'dragon':", dict(siguientes["dragon"]) or "(nunca lo vio: no puede predecir)")
