"""Una imagen es una grilla de números. Dos ideas clave en una demo:

1) Parches: una imagen se corta en cuadraditos que hacen de "tokens visuales".
2) Difusión (parte "hacia adelante"): mezclar la imagen con ruido de a poco hasta que no se ve nada.
   Un modelo de difusión aprende el camino INVERSO: de ruido a imagen.

Uso:  python3 imagen_como_numeros.py
"""
import random

IMAGEN = [
    "....####....",
    "...######...",
    "..########..",
    "..########..",
    "...######...",
    "....####....",
    ".....##.....",
    ".....##.....",
    ".....##.....",
    "....####....",
    "...######...",
    "..########..",
]
GRILLA = [[1.0 if c == "#" else 0.0 for c in fila] for fila in IMAGEN]
ALTO, ANCHO = len(GRILLA), len(GRILLA[0])


def mostrar(grilla, titulo):
    print(f"\n{titulo}")
    for fila in grilla:
        print("  " + "".join("#" if v > 0.66 else "+" if v > 0.33 else "." for v in fila))


print("== 1. La imagen son números (0 = negro, 1 = blanco) ==")
for fila in GRILLA[:3]:
    print("  " + " ".join(f"{v:.0f}" for v in fila))
print(f"  ... {ALTO}x{ANCHO} = {ALTO * ANCHO} números")

print("\n== 2. Parches de 4x4: cada parche es como un 'token visual' ==")
parche = 4
parches = [
    [fila[c:c + parche] for fila in GRILLA[r:r + parche]]
    for r in range(0, ALTO, parche) for c in range(0, ANCHO, parche)
]
print(f"  {len(parches)} parches de {parche}x{parche} ({parche * parche} números cada uno)")

rng = random.Random(3)
for t in (0.0, 0.5, 0.85, 1.0):
    ruidosa = [[(1 - t) * v + t * rng.random() for v in fila] for fila in GRILLA]
    mostrar(ruidosa, f"== 3. Difusión hacia adelante: nivel de ruido {t:.0%} ==")
print("\nEntrenar un modelo de difusión = enseñarle a revertir cada paso: quitar un poco de ruido,")
print("guiado por el texto del pedido. Generar una imagen = partir de ruido puro y repetir ese paso.")
