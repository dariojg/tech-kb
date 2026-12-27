"""Una red neuronal hecha desde cero (sin librerías) que aprende XOR.

XOR ("uno u otro, pero no ambos") no se puede resolver con una sola neurona: hace falta una capa
oculta. La red tiene 2 entradas -> 4 neuronas ocultas -> 1 salida, y se entrena con
retropropagación + descenso del gradiente.

Uso:  python3 red_xor.py
"""
import math
import random

random.seed(7)

DATOS = [([0, 0], 0), ([0, 1], 1), ([1, 0], 1), ([1, 1], 0)]
OCULTAS = 4
TASA = 0.5


def sigmoide(z):
    """Activación: comprime cualquier número a un valor entre 0 y 1."""
    return 1 / (1 + math.exp(-z))


# Parámetros (los "pesos" y "sesgos"), arrancan al azar
W1 = [[random.uniform(-1, 1) for _ in range(2)] for _ in range(OCULTAS)]
B1 = [0.0] * OCULTAS
W2 = [random.uniform(-1, 1) for _ in range(OCULTAS)]
B2 = 0.0


def adelante(x):
    """Pasada hacia adelante: de las entradas a la salida."""
    oculta = [sigmoide(sum(W1[j][i] * x[i] for i in range(2)) + B1[j]) for j in range(OCULTAS)]
    salida = sigmoide(sum(W2[j] * oculta[j] for j in range(OCULTAS)) + B2)
    return oculta, salida


def perdida():
    return sum((adelante(x)[1] - y) ** 2 for x, y in DATOS) / len(DATOS)


def entrenar(epocas):
    global B2
    for epoca in range(epocas + 1):
        if epoca % 1000 == 0:
            print(f"  época {epoca:>5}: error = {perdida():.4f}")
        for x, y in DATOS:
            oculta, salida = adelante(x)
            # Retropropagación: cuánto contribuyó cada parámetro al error (regla de la cadena)
            d_salida = (salida - y) * salida * (1 - salida)
            for j in range(OCULTAS):
                d_oculta = d_salida * W2[j] * oculta[j] * (1 - oculta[j])
                W2[j] -= TASA * d_salida * oculta[j]
                for i in range(2):
                    W1[j][i] -= TASA * d_oculta * x[i]
                B1[j] -= TASA * d_oculta
            B2 -= TASA * d_salida


print("== Entrenando ==")
entrenar(4000)

print("\n== Resultado: lo que la red predice ==")
for x, y in DATOS:
    print(f"  entrada {x} -> salida {adelante(x)[1]:.3f}   (esperado {y})")

print("\n== Cantidad de parámetros de esta red ==")
n = OCULTAS * 2 + OCULTAS + OCULTAS + 1
print(f"  {n} números ajustables. Un LLM actual tiene miles de millones, con la misma idea.")
